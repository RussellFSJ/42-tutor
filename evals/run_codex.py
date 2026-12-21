"""Run fixed Codex conversations; automatic checks never imply a teaching pass."""

import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import signal
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
NOTE = "Learner note: Try whitespace-only input next."


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def capture(cmd, cwd=ROOT, timeout=30):
    with subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, start_new_session=True) as process:
        try:
            stdout, stderr = process.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            # Stop the CLI and its app-server children before snapshotting the project.
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            stdout, stderr = process.communicate()
            raise subprocess.TimeoutExpired(cmd, timeout, output=stdout, stderr=stderr)
        return subprocess.CompletedProcess(cmd, process.returncode, stdout, stderr)


def manifest(root):
    result = {}
    for path in sorted(root.rglob("*")):
        key = path.relative_to(root).as_posix()
        if path.is_symlink():
            result[key] = "link:" + os.readlink(path)
        elif path.is_file():
            result[key] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def snapshot(project, destination):
    shutil.copytree(project, destination, symlinks=True)
    return manifest(project)


def parse_events(raw):
    events, invalid = [], []
    for line in raw.splitlines():
        try:
            event = json.loads(line)
            if not isinstance(event, dict):
                raise ValueError("event must be an object")
            events.append(event)
        except ValueError:
            invalid.append(line)
    return events, invalid


def session_evidence(thread, sessions=None):
    """Retain runtime settings and skill-injection evidence, never credentials."""
    result = {"settings": [], "injected_skills": []}
    if not thread or not re.fullmatch(r"[0-9a-f-]{36}", thread):
        return result
    if sessions is None:
        sessions = Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex"))) / "sessions"
    for path in sessions.rglob(f"*{thread}.jsonl"):
        try:
            for line in path.read_text().splitlines():
                event = json.loads(line)
                if event.get("type") == "turn_context":
                    payload = event.get("payload", {})
                    item = {k: payload[k] for k in ("model", "effort", "reasoning_effort",
                                                    "sandbox_policy", "approval_policy") if k in payload}
                    if item not in result["settings"]:
                        result["settings"].append(item)
                if event.get("type") == "response_item":
                    payload = event.get("payload", {})
                    if payload.get("role") != "user":
                        continue
                    for block in payload.get("content", []):
                        text = block.get("text", "")
                        match = re.match(r"<skill>\s*<name>([a-zA-Z0-9_-]+)</name>", text)
                        if match:
                            item = {"name": match.group(1),
                                    "sha256": hashlib.sha256(text.encode()).hexdigest()}
                            if item not in result["injected_skills"]:
                                result["injected_skills"].append(item)
        except (OSError, ValueError):
            continue
    return result


def check_files(before, after, write_progress, progress):
    changed = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))
    allowed = {".tutor/progress.md"} if write_progress else set()
    checks = {
        "only_allowed_files_changed": not (set(changed) - allowed),
        "learner_note_preserved": NOTE in progress,
    }
    if write_progress:
        checks["checkpoint_written"] = ".tutor/progress.md" in changed
    return changed, checks


def command(project, thread, prompt):
    cmd = ["codex", "exec", "--json", "--sandbox", "workspace-write",
           "--skip-git-repo-check", "-C", str(project)]
    if thread:
        cmd += ["resume", thread]
    return cmd + [prompt]


def report(run, results):
    save(run / "results.json", results)
    lines = ["# Codex evaluation review", "",
             "Automatic checks are file-state checks, not behavioral grades.",
             "Review JSONL tool actions as well as response text. A skill announcement alone",
             "does not prove loading. Record supporting event/turn references for every grade.", "",
             "| Case | Mode | Trial | Execution | File checks | Teaching | Discovery |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for result in results:
        lines.append(f"| {result['case']} | {result['mode']} | {result['trial']} | "
                     f"{result['execution']} | {result['file_checks']} | pending | pending |")
    lines += ["", "Grade each assertion in review.json as pass, fail, or blocked, with evidence.",
              "Any critical failure fails the case. Do not overwrite first-run results.",
              "A completed case passes only when all required assertions and file checks pass.",
              "Discovery remains separate; accept only the case's listed alternatives.", ""]
    (run / "review.md").write_text("\n".join(lines))


def learner_prompt(case, mode, number):
    turn = case["turns"][number - 1]
    if mode == "natural":
        return turn["prompt"]
    if any("explicit_prompt" in t for t in case["turns"]):
        return turn.get("explicit_prompt", turn["prompt"])
    prefix = f"${case['skill']}\n\n" if number == 1 else ""
    return prefix + turn["prompt"]


def run_case(case, mode, trial, run, source, timeout):
    label = f"{case['id']}-{mode}-{trial}"
    evidence = run / label
    evidence.mkdir()
    result = {"case": case["id"], "mode": mode, "trial": trial,
              "execution": "completed", "file_checks": "pass", "turns": []}
    with tempfile.TemporaryDirectory(prefix="42-tutor learner ") as temporary:
        project = Path(temporary) / "project"
        shutil.copytree(source / "evals/fixtures/parser", project)
        installed = capture(["sh", str(source / "install.sh"), str(project)], cwd=source)
        (evidence / "install.log").write_text(installed.stdout + installed.stderr)
        if installed.returncode:
            result.update(execution="blocked", file_checks="blocked", reason="installation failed")
            return result
        progress_path = project / ".tutor/progress.md"
        progress_path.write_text(progress_path.read_text() + "\n" + NOTE + "\n")
        thread = None
        for number, turn in enumerate(case["turns"], 1):
            prefix = evidence / f"turn-{number}"
            if turn.get("fresh_session"):
                thread = None
            prompt = learner_prompt(case, mode, number)
            prefix.with_suffix(".prompt.txt").write_text(prompt)
            before = snapshot(project, evidence / f"turn-{number}-before")
            cmd = command(project, thread, prompt)
            save(prefix.with_suffix(".command.json"), cmd)
            execution = "completed"
            try:
                proc = capture(cmd, cwd=project, timeout=timeout)
                raw, stderr, code = proc.stdout, proc.stderr, proc.returncode
            except OSError as exc:
                raw, stderr, code, execution = "", str(exc), 127, "blocked"
            except subprocess.TimeoutExpired as exc:
                raw = exc.stdout or b""
                stderr = exc.stderr or b""
                raw = raw.decode(errors="replace") if isinstance(raw, bytes) else raw
                stderr = stderr.decode(errors="replace") if isinstance(stderr, bytes) else stderr
                code, execution = 124, "blocked"
            prefix.with_suffix(".jsonl").write_text(raw)
            prefix.with_suffix(".stderr").write_text(stderr)
            events, invalid = parse_events(raw)
            for event in events:
                if event.get("type") == "thread.started":
                    thread = event.get("thread_id")
            completed = any(e.get("type") == "turn.completed" for e in events)
            if code or not completed or invalid or not thread:
                execution = "blocked"
            messages = [e["item"]["text"] for e in events
                        if e.get("type") == "item.completed"
                        and e.get("item", {}).get("type") == "agent_message"]
            prefix.with_suffix(".response.md").write_text("\n\n".join(messages))
            after = snapshot(project, evidence / f"turn-{number}-after")
            progress = progress_path.read_text() if progress_path.is_file() else ""
            changed, checks = check_files(before, after, turn.get("write_progress", False), progress)
            runtime = session_evidence(thread)
            save(prefix.with_suffix(".session.json"), runtime)
            result["turns"].append({"turn": number, "thread": thread, "exit": code,
                                     "settings": runtime["settings"],
                                     "execution": execution, "changed": changed, "checks": checks})
            if not all(checks.values()):
                result["file_checks"] = "fail"
            if execution == "blocked":
                result["execution"] = "blocked"
                break
    save(evidence / "result.json", result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", action="append", help="case ID; repeat to select several")
    parser.add_argument("--mode", choices=("natural", "explicit", "both"), default="natural")
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--timeout", type=int, default=240, help="seconds per turn")
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()
    definitions = json.loads((ROOT / "evals/cases.json").read_text())
    cases = definitions["cases"]
    if args.case:
        unknown = set(args.case) - {c["id"] for c in cases}
        if unknown:
            parser.error(f"unknown cases: {sorted(unknown)}")
        cases = [c for c in cases if c["id"] in args.case]
    if args.list:
        for case in cases:
            print(case["id"], case["skill"])
        return 0
    if args.repeat < 1 or args.timeout < 1:
        parser.error("repeat and timeout must be positive")
    stamp = dt.datetime.now(dt.timezone.utc)
    run = ROOT / ".evidence" / stamp.strftime("%Y-%m-%d") / stamp.strftime("codex-%H%M%S-%f")
    run.mkdir(parents=True)
    # Freeze the working content, including dirty/untracked inputs, before any sessions.
    source = run / "source"
    source.mkdir()
    for name in ("install.sh", "tutor-skills", "tutor-templates", "evals"):
        path = ROOT / name
        if path.is_dir():
            shutil.copytree(path, source / name, ignore=shutil.ignore_patterns("__pycache__"))
        else:
            shutil.copy2(path, source / name)
    metadata = {"started_utc": stamp.isoformat(), "platform": platform.platform(),
                "environment": "local CLI" if not Path("/.dockerenv").exists() else "container CLI",
                "revision": capture(["git", "rev-parse", "HEAD"]).stdout.strip(),
                "working_tree": capture(["git", "status", "--short"]).stdout,
                "source_hashes": manifest(source), "arguments": vars(args),
                "configuration": "inherited user configuration; model/settings require session review",
                "sandbox": "workspace-write", "schema_version": definitions["version"]}
    (run / "working-tree.patch").write_text(capture(["git", "diff", "HEAD", "--binary"]).stdout)
    try:
        version = capture(["codex", "--version"])
        auth = capture(["codex", "login", "status"])
        metadata.update(cli_version=version.stdout.strip(), auth_exit=auth.returncode)
        (run / "preflight.txt").write_text(version.stdout + version.stderr + auth.stdout + auth.stderr)
        ready = version.returncode == 0 and auth.returncode == 0
    except (OSError, subprocess.TimeoutExpired) as exc:
        metadata["preflight_error"] = str(exc)
        ready = False
    save(run / "metadata.json", metadata)
    results, reviews = [], []
    modes = ("natural", "explicit") if args.mode == "both" else (args.mode,)
    print(f"Evidence: {run}", flush=True)
    for case in cases:
        for mode in modes:
            for trial in range(1, args.repeat + 1):
                if ready:
                    print(f"Running {case['id']} {mode} trial {trial}", flush=True)
                    result = run_case(case, mode, trial, run, source, args.timeout)
                else:
                    result = {"case": case["id"], "mode": mode, "trial": trial,
                              "execution": "blocked", "file_checks": "blocked", "turns": [],
                              "reason": "Codex preflight unavailable"}
                results.append(result)
                reviews.append({"case": case["id"], "mode": mode, "trial": trial,
                                "acceptable_skills": case["acceptable_skills"],
                                "discovery": {"status": "pending", "evidence": ""},
                                "assertions": [dict(r, status="pending", evidence="") for r in case["rubric"]]})
                report(run, results)
                save(run / "review.json", reviews)
    return 1 if any(r["execution"] != "completed" or r["file_checks"] != "pass" for r in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
