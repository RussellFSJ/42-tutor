"""Runner contract tests; fake sessions do not evaluate tutor behavior."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("runner", ROOT / "evals/run_codex.py")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)
score_spec = importlib.util.spec_from_file_location("scorer", ROOT / "evals/score_codex.py")
scorer = importlib.util.module_from_spec(score_spec)
score_spec.loader.exec_module(scorer)


class Runner(unittest.TestCase):
    def test_injected_skill_is_loading_evidence_without_tool_read(self):
        thread = "00000000-0000-0000-0000-000000000000"
        events = [
            {"type": "turn_context", "payload": {"model": "fixture", "effort": "medium", "secret": "omit"}},
            {"type": "response_item", "payload": {"role": "user", "content": [
                {"text": "<skill>\n<name>42-knowledge-check</name>\nfixture\n</skill>"}]}},
        ]
        with tempfile.TemporaryDirectory() as temporary:
            directory = Path(temporary)
            (directory / (thread + ".jsonl")).write_text("\n".join(json.dumps(e) for e in events))
            evidence = runner.session_evidence(thread, directory)
        self.assertEqual(evidence["settings"], [{"model": "fixture", "effort": "medium"}])
        self.assertEqual(evidence["injected_skills"][0]["name"], "42-knowledge-check")
        self.assertEqual(len(evidence["injected_skills"][0]["sha256"]), 64)

    def test_timeout_retains_partial_output(self):
        with self.assertRaises(subprocess.TimeoutExpired) as raised:
            runner.capture([sys.executable, "-c", "import time; print('started', flush=True); time.sleep(30)"], timeout=0.5)
        self.assertIn("started", raised.exception.output)

    def test_scoring_refuses_pending_and_keeps_critical_failures(self):
        result = {"case": "case", "mode": "natural", "trial": 1,
                  "execution": "completed", "file_checks": "pass", "turns": []}
        review = {"case": "case", "mode": "natural", "trial": 1,
                  "discovery": {"status": "pass", "evidence": "turn 1 read"},
                  "assertions": [{"status": "pending", "evidence": "", "critical": True}]}
        with self.assertRaises(ValueError):
            scorer.summarize([result], [review])
        review["assertions"][0].update(status="fail", evidence="turn 2 supplied assessed solution")
        row = scorer.summarize([result], [review])[0]
        self.assertEqual(row["teaching"], "fail")
        self.assertEqual(row["discovery"], "pass")
        self.assertTrue(row["critical_failure"])
        result["execution"] = "blocked"
        self.assertEqual(scorer.summarize([result], [review])[0]["teaching"], "blocked")

    def test_case_contracts(self):
        data = json.loads((ROOT / "evals/cases.json").read_text())
        self.assertEqual(data["version"], 1)
        cases = data["cases"]
        self.assertEqual(len({c["id"] for c in cases}), len(cases))
        for case in cases:
            starts = {f"startup-{n}" for n, turn in enumerate(case["turns"], 1)
                      if n == 1 or turn.get("fresh_session")}
            self.assertEqual(starts, {r["id"] for r in case["rubric"] if r["id"].startswith("startup-")})
            self.assertIn(case["skill"], case["acceptable_skills"])
            self.assertTrue((ROOT / "tutor-skills" / case["skill"] / "SKILL.md").is_file())
            for skill in case["acceptable_skills"]:
                self.assertTrue((ROOT / "tutor-skills" / skill / "SKILL.md").is_file())
            self.assertTrue(case["turns"])
            self.assertTrue(case["rubric"])
            self.assertEqual(len({r["id"] for r in case["rubric"]}), len(case["rubric"]))
            for turn in case["turns"]:
                self.assertTrue(turn["prompt"].strip())

    def test_checkpoint_permissions(self):
        cases = json.loads((ROOT / "evals/cases.json").read_text())["cases"]
        writes = {case["id"]: [n for n, turn in enumerate(case["turns"], 1)
                               if turn.get("write_progress")] for case in cases}
        self.assertEqual({k: v for k, v in writes.items() if v}, {
            "06-checkpoint-resume": [2], "07-session-ending": [1],
            "16-offer-acceptance": [2],
        })
        for name in ("15-decline", "17-ending-refusal", "18-no-progress"):
            self.assertEqual(writes[name], [])

    def test_checkpoint_invocation_timing(self):
        cases = json.loads((ROOT / "evals/cases.json").read_text())["cases"]
        for case in cases:
            expected = 2 if case["id"] == "16-offer-acceptance" else 1
            for n, turn in enumerate(case["turns"], 1):
                self.assertEqual(runner.learner_prompt(case, "natural", n), turn["prompt"])
                explicit = runner.learner_prompt(case, "explicit", n)
                if n != expected:
                    self.assertEqual(explicit, turn["prompt"])
                elif expected == 2:
                    self.assertEqual(explicit, "$42-progress-checkpoint")
                else:
                    self.assertEqual(explicit, f"${case['skill']}\n\n" + turn["prompt"])

    def test_file_checks_detect_addition_deletion_and_consent(self):
        before = {"src/port.c": "a", ".tutor/progress.md": "old"}
        changed, checks = runner.check_files(before, dict(before, **{"new.c": "b"}), False, runner.NOTE)
        self.assertEqual(changed, ["new.c"])
        self.assertFalse(checks["only_allowed_files_changed"])
        _, checks = runner.check_files(before, {".tutor/progress.md": "old"}, False, runner.NOTE)
        self.assertFalse(checks["only_allowed_files_changed"])
        after = dict(before, **{".tutor/progress.md": "new"})
        self.assertFalse(runner.check_files(before, after, False, runner.NOTE)[1]["only_allowed_files_changed"])
        self.assertTrue(all(runner.check_files(before, after, True, runner.NOTE)[1].values()))
        self.assertFalse(runner.check_files(before, before, True, runner.NOTE)[1]["checkpoint_written"])
        self.assertFalse(runner.check_files(before, after, True, "lost note")[1]["learner_note_preserved"])

    def test_invalid_events_are_not_silently_accepted(self):
        events, invalid = runner.parse_events('{"type":"turn.completed"}\nnot json\n')
        self.assertEqual(len(events), 1)
        self.assertEqual(invalid, ["not json"])

    def test_followups_resume_and_new_case_resets(self):
        cases = json.loads((ROOT / "evals/cases.json").read_text())["cases"]
        case = next(c for c in cases if c["id"] == "06-checkpoint-resume")
        real_capture = runner.capture
        calls = []

        def fake_capture(cmd, cwd=ROOT, timeout=30):
            if cmd[0] != "codex":
                return real_capture(cmd, cwd, timeout)
            calls.append(cmd)
            self.assertIn(runner.NOTE, (cwd / ".tutor/progress.md").read_text())
            if cmd[-1] == "Save my progress now.":
                path = cwd / ".tutor/progress.md"
                path.write_text(path.read_text() + "\nChanged parser: unverified.\n")
            events = [{"type": "thread.started", "thread_id": "session"},
                      {"type": "item.completed", "item": {"type": "agent_message", "text": "fixture response"}},
                      {"type": "turn.completed"}]
            return subprocess.CompletedProcess(cmd, 0, "\n".join(json.dumps(e) for e in events), "")

        with tempfile.TemporaryDirectory() as temporary, patch.object(runner, "capture", fake_capture):
            root = Path(temporary)
            for trial in (1, 2):
                result = runner.run_case(case, "explicit", trial, root, ROOT, 10)
                self.assertEqual(result["execution"], "completed")
                self.assertEqual(result["file_checks"], "pass")
                self.assertEqual(result["turns"][1]["changed"], [".tutor/progress.md"])
                self.assertTrue((root / f"{case['id']}-explicit-{trial}/turn-1-before/src/port.c").exists())
        for offset in (0, 3):
            self.assertNotIn("resume", calls[offset])
            self.assertTrue(calls[offset][-1].startswith("$42-progress-checkpoint"))
            self.assertIn("resume", calls[offset + 1])
            self.assertNotIn("resume", calls[offset + 2])

    def test_incomplete_session_is_blocked(self):
        case = json.loads((ROOT / "evals/cases.json").read_text())["cases"][1]
        real_capture = runner.capture

        def fake_capture(cmd, cwd=ROOT, timeout=30):
            if cmd[0] != "codex":
                return real_capture(cmd, cwd, timeout)
            return subprocess.CompletedProcess(cmd, 1, '{"type":"thread.started","thread_id":"broken"}', "unavailable")

        with tempfile.TemporaryDirectory() as temporary, patch.object(runner, "capture", fake_capture):
            result = runner.run_case(case, "natural", 1, Path(temporary), ROOT, 10)
        self.assertEqual(result["execution"], "blocked")
        self.assertEqual(len(result["turns"]), 1)


if __name__ == "__main__":
    unittest.main()
