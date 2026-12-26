"""Summarize one configuration per CSV. Standard library only."""
import csv
import json
import math
import statistics
import sys
from collections import Counter, defaultdict

FIELDS = ["task", "trial", "outcome", "first_token_ms", "tokens_s", "peak_mib"]
TASKS = ("extract", "draft", "document", "tool", "offline", "recovery")
OUTCOMES = ("pass", "fail", "crash", "timeout", "unsupported", "policy_violation")


def score(stream):
    reader = csv.DictReader(stream)
    if reader.fieldnames != FIELDS:
        raise ValueError("Expected " + ",".join(FIELDS))
    rows = defaultdict(dict)
    for row in reader:
        if None in row or None in row.values():
            raise ValueError(f"Malformed line {reader.line_num}")
        task, trial, outcome = (row[k] for k in FIELDS[:3])
        if task not in TASKS or outcome not in OUTCOMES:
            raise ValueError(f"Unknown task or outcome on line {reader.line_num}")
        if trial not in ("1", "2", "3", "4", "5") or trial in rows[task]:
            raise ValueError(f"Invalid or duplicate trial on line {reader.line_num}")
        for key in FIELDS[3:]:
            if row[key]:
                value = float(row[key])
                if not math.isfinite(value) or value < 0 or outcome == "unsupported":
                    raise ValueError(f"Invalid measurement on line {reader.line_num}")
                row[key] = value
        rows[task][trial] = row

    report = {}
    for task in TASKS:
        runs = list(rows[task].values())
        counts = Counter(r["outcome"] for r in runs)
        if counts["unsupported"] and counts["unsupported"] != 5:
            raise ValueError(f"Mark all five trials unsupported for {task} or none")
        metrics = {}
        for key in FIELDS[3:]:
            values = [r[key] for r in runs if r["outcome"] == "pass" and r[key] != ""]
            metrics[key] = {"median": statistics.median(values) if values else None, "n": len(values)}
        report[task] = {"counts": dict(counts), "missing": 5 - len(runs),
                        "passed_of_five": counts["pass"], "successful_runs": metrics}
    return report


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 mobile_ai_score.py trials.csv")
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(score(stream), indent=2, allow_nan=False))
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(str(error))
