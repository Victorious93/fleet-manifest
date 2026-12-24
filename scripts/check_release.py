"""Check an Android test report against a trusted commit and local APK."""
import argparse
import hashlib
import json
import re
from pathlib import Path

CHECKS = ("build", "unit", "install", "cold_start", "navigation",
          "permission_denial", "recreation", "upgrade", "offline",
          "crash_log", "signature", "required_ci")


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def validate(report, head, apk):
    if not isinstance(report, dict) or not isinstance(report.get("checks"), dict):
        raise ValueError("expected a report with a checks object")
    if not re.fullmatch("[0-9a-f]{40}", head) or report.get("commit") != head:
        raise ValueError("invalid or stale commit")
    digest = hashlib.sha256()
    with apk.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    if not apk.stat().st_size or report.get("sha256") != digest.hexdigest():
        raise ValueError("empty artifact or SHA-256 mismatch")
    failed = [k for k in CHECKS if report["checks"].get(k) != "pass"]
    if failed:
        raise ValueError("missing or unsuccessful checks: " + ", ".join(failed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("head")
    parser.add_argument("apk", type=Path)
    args = parser.parse_args()
    try:
        report = json.loads(args.report.read_text(encoding="utf-8"), object_pairs_hook=unique)
        validate(report, args.head, args.apk)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print("Report consistent with supplied commit and artifact. Phone review still required.")


if __name__ == "__main__":
    main()
