"""Disposable installer checks; run from the Tutor root inside 42-devbox.

Optionally pass --devbox-entrypoint to check the current devbox startup script.
These filesystem checks do not establish agent runtime discovery.
"""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
ENTRYPOINT = None


def snapshot(path):
    result = {}
    for item in sorted(path.rglob("*")):
        name = str(item.relative_to(path))
        if item.is_symlink():
            result[name] = ("link", os.readlink(item))
        elif item.is_file():
            result[name] = ("file", item.read_bytes())
        else:
            result[name] = ("dir",)
    return result


class Installation(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory(prefix="42-tutor check ")
        self.addCleanup(self.scratch.cleanup)
        self.base = Path(self.scratch.name)
        self.source = self.base / "Tutor checkout"
        self.source.mkdir()
        shutil.copy2(ROOT / "install.sh", self.source)
        for name in ("tutor-skills", "tutor-templates"):
            shutil.copytree(ROOT / name, self.source / name)
        maintainer = self.source / ".agents/skills/42-maintainer-only"
        maintainer.mkdir(parents=True)
        (maintainer / "SKILL.md").write_text("Maintainer only\n")
        self.names = sorted(p.name for p in (self.source / "tutor-skills").glob("42-*"))
        self.project = self.base / "learner project"
        self.project.mkdir()

    def install(self, claude=False, policy=False, success=True):
        args = ["sh", str(self.source / "install.sh")]
        if claude:
            args.append("--claude")
        if policy:
            args.append("--policy-only")
        result = subprocess.run(args + [str(self.project)], cwd=self.base,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def reset_project(self):
        shutil.rmtree(self.project)
        self.project.mkdir()

    def test_modes_and_reinstallation(self):
        for claude in (False, True):
            for policy in (False, True):
                with self.subTest(claude=claude, policy=policy):
                    self.reset_project()
                    self.install(claude, policy)
                    for template, target in (
                        ("AGENTS.md", "AGENTS.md"),
                        ("learning-journey.md", ".tutor/learning-journey.md"),
                        ("progress.md", ".tutor/progress.md"),
                    ):
                        path = self.project / target
                        self.assertEqual(path.read_bytes(),
                                         (self.source / "tutor-templates" / template).read_bytes())
                        with path.open("a") as stream:
                            stream.write("\nLearner note / custom instruction\n")
                    if claude:
                        self.assertEqual((self.project / "CLAUDE.md").read_text(), "@AGENTS.md\n")
                    parent = ".claude" if claude else ".agents"
                    skills = self.project / parent / "skills"
                    if policy:
                        self.assertFalse((self.project / parent).exists())
                    else:
                        self.assertEqual(sorted(p.name for p in skills.iterdir()), self.names)
                        for name in self.names:
                            self.assertEqual(snapshot(skills / name),
                                             snapshot(self.source / "tutor-skills" / name))
                    before = snapshot(self.project)
                    self.assertIn("merge", self.install(claude, policy))
                    self.assertEqual(before, snapshot(self.project))
                    self.install(claude, policy=True)
                    self.assertEqual(before, snapshot(self.project))

    def test_shared_layout_for_antigravity(self):
        gemini = self.project / "GEMINI.md"
        gemini.write_text("Custom instructions\n")
        for policy in (True, False):
            output = self.install(policy=policy)
            self.assertIn("Antigravity", output)
            self.assertTrue((self.project / "AGENTS.md").is_file())
            self.assertEqual(gemini.read_text(), "Custom instructions\n")
            self.assertFalse((self.project / "CLAUDE.md").exists())
            self.assertEqual((self.project / ".agents/skills").is_dir(), not policy)

    def test_conflicts_do_not_partially_install(self):
        for claude in (False, True):
            parent = ".claude" if claude else ".agents"
            paths = ["AGENTS.override.md", ".tutor", "AGENTS.md",
                     ".tutor/learning-journey.md", ".tutor/progress.md",
                     parent, parent + "/skills", parent + "/skills/" + self.names[0]]
            if claude:
                paths.append("CLAUDE.md")
            for name in paths:
                for kind in ("conflicting-entry", "symlink", "broken-symlink"):
                    with self.subTest(claude=claude, path=name, kind=kind):
                        self.reset_project()
                        path = self.project / name
                        path.parent.mkdir(parents=True, exist_ok=True)
                        if kind == "conflicting-entry":
                            if name.endswith(".md") and name != "AGENTS.override.md":
                                path.mkdir()
                            else:
                                path.write_text("preserve me\n")
                        else:
                            destination = self.base / ("missing" if kind == "broken-symlink" else "sentinel")
                            if kind == "symlink":
                                destination.write_text("preserve destination\n")
                            path.symlink_to(destination)
                        before = snapshot(self.project)
                        self.assertIn("conflict", self.install(claude, success=False))
                        self.assertEqual(before, snapshot(self.project))

    def test_custom_skill_and_claude_policy(self):
        for claude in (False, True):
            with self.subTest(claude=claude):
                self.reset_project()
                self.install(claude)
                parent = ".claude" if claude else ".agents"
                skill = self.project / parent / "skills" / self.names[0] / "SKILL.md"
                skill.write_text(skill.read_text() + "\nCustom teaching preference\n")
                before = snapshot(self.project)
                self.install(claude, success=False)
                self.assertEqual(before, snapshot(self.project))
                self.install(claude, policy=True)
                self.assertEqual(before, snapshot(self.project))
        self.reset_project()
        (self.project / "CLAUDE.md").write_text("Custom Claude instructions\n")
        output = self.install(claude=True)
        self.assertIn("Add @AGENTS.md", output)
        self.assertEqual((self.project / "CLAUDE.md").read_text(), "Custom Claude instructions\n")

    def test_incomplete_checkout_does_not_install(self):
        for missing in ("tutor-templates/progress.md", "tutor-skills/" + self.names[0] + "/SKILL.md"):
            with self.subTest(missing=missing):
                path = self.source / missing
                content = path.read_bytes()
                path.unlink()
                self.install(success=False)
                self.assertEqual(snapshot(self.project), {})
                path.write_bytes(content)

    def test_devbox_links_and_preserves_conflicts(self):
        if not ENTRYPOINT:
            self.skipTest("pass --devbox-entrypoint to check devbox startup")
        for agent, parent in (("codex", ".agents"), ("claude", ".claude"),
                              ("agy", ".gemini/config")):
            with self.subTest(agent=agent):
                home = self.base / (agent + " home")
                skills = home / parent / "skills"
                skills.mkdir(parents=True)
                env = dict(os.environ, HOME=str(home), CLAUDE_CONFIG_DIR=str(home / ".claude"),
                           TUTOR_DIR=os.path.relpath(self.source, "/workspace"))

                def startup():
                    result = subprocess.run(["sh", str(ENTRYPOINT), agent, "true"], env=env,
                                            capture_output=True, text=True, check=True)
                    return result.stdout

                startup()
                self.assertEqual(sorted(p.name for p in skills.iterdir()), self.names)
                for name in self.names:
                    self.assertTrue((skills / name).is_symlink())
                    self.assertEqual((skills / name).resolve(), self.source / "tutor-skills" / name)
                before = snapshot(home)
                self.assertIn("Skills linked: 0", startup())
                self.assertEqual(before, snapshot(home))
                # Stale and broken old-layout links, unrelated links and custom directories
                # must survive; the current devbox intentionally does not migrate them.
                for name, kind in zip(self.names, ("old", "broken", "unrelated", "directory")):
                    target = skills / name
                    target.unlink()
                    if kind == "directory":
                        target.mkdir()
                        (target / "SKILL.md").write_text("Custom skill\n")
                    else:
                        destination = self.source / ".agents/skills" / name
                        if kind == "unrelated":
                            destination = self.base / "unrelated"
                        if kind != "broken":
                            destination.mkdir(parents=True, exist_ok=True)
                            (destination / "SKILL.md").write_text("Preserve\n")
                        target.symlink_to(destination)
                before = snapshot(home)
                self.assertIn("Conflicts: 4", startup())
                self.assertEqual(before, snapshot(home))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--devbox-entrypoint", type=Path)
    args, remaining = parser.parse_known_args()
    ENTRYPOINT = args.devbox_entrypoint
    unittest.main(argv=[__file__] + remaining)
