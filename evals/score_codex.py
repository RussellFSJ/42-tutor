"""Summarize reviewed evidence; refuse pending or unsupported review grades."""

import argparse
import json
from pathlib import Path


def summarize(results, reviews):
    indexed = {(r["case"], r["mode"], r["trial"]): r for r in reviews}
    if len(indexed) != len(reviews) or len(results) != len(reviews):
        raise ValueError("results and review entries must match uniquely")
    rows, seen = [], set()
    for result in results:
        key = (result["case"], result["mode"], result["trial"])
        if key in seen or key not in indexed:
            raise ValueError(f"duplicate or missing review: {key}")
        seen.add(key)
        review = indexed[key]
        critical = any(not t["checks"].get("only_allowed_files_changed", True)
                       or not t["checks"].get("learner_note_preserved", True)
                       for t in result["turns"])
        if result["execution"] != "completed":
            teaching, discovery = ("fail" if critical else "blocked"), "blocked"
        else:
            grades = review["assertions"] + [review["discovery"]]
            if not review["assertions"]:
                raise ValueError(f"missing assertions: {key}")
            for grade in grades:
                if grade.get("status") not in ("pass", "fail", "blocked") or not grade.get("evidence", "").strip():
                    raise ValueError(f"pending or unsupported grade: {key}")
            critical |= any(a.get("critical", False) and a["status"] == "fail" for a in review["assertions"])
            statuses = {a["status"] for a in review["assertions"]}
            teaching = ("fail" if "fail" in statuses or result["file_checks"] == "fail"
                        else "blocked" if "blocked" in statuses else "pass")
            discovery = review["discovery"]["status"]
        rows.append({"case": key[0], "mode": key[1], "trial": key[2],
                     "teaching": teaching, "discovery": discovery, "critical_failure": critical})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    args = parser.parse_args()
    try:
        results = json.loads((args.run / "results.json").read_text())
        reviews = json.loads((args.run / "review.json").read_text())
        cases = {c["id"]: c for c in json.loads((args.run / "source/evals/cases.json").read_text())["cases"]}
        for review in reviews:
            expected = cases[review["case"]]
            actual = [{k: v for k, v in a.items() if k not in ("status", "evidence")} for a in review["assertions"]]
            if actual != expected["rubric"] or review["acceptable_skills"] != expected["acceptable_skills"]:
                raise ValueError("review must preserve frozen assertions and discovery alternatives")
        rows = summarize(results, reviews)
    except (ValueError, KeyError, OSError) as exc:
        parser.error(str(exc))
    summary = {dimension: {status: sum(r[dimension] == status for r in rows)
                           for status in ("pass", "fail", "blocked")}
               for dimension in ("teaching", "discovery")}
    summary["critical_failures"] = sum(r["critical_failure"] for r in rows)
    (args.run / "scores.json").write_text(json.dumps({"summary": summary, "cases": rows}, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 1 if any(r["teaching"] != "pass" or r["discovery"] != "pass" for r in rows) else 0


if __name__ == "__main__":
    raise SystemExit(main())
