import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.check_release import CHECKS


class ReleaseTest(unittest.TestCase):
    def test_report_cli(self):
        with tempfile.TemporaryDirectory() as folder:
            apk = Path(folder) / "fixture.apk"
            report = Path(folder) / "report.json"
            apk.write_bytes(b"fixture")
            head = "a" * 40
            data = dict(commit=head, sha256=hashlib.sha256(b"fixture").hexdigest(),
                        checks=dict.fromkeys(CHECKS, "pass"))

            def run(raw, expected=2):
                report.write_text(raw, encoding="utf-8")
                result = subprocess.run([sys.executable, "scripts/check_release.py",
                                         report, head, apk], capture_output=True)
                self.assertEqual(result.returncode, expected, result.stderr)

            good = json.dumps(data)
            run(good, 0)
            run(good.replace(head, "b" * 40))
            run('{"commit":"bad",' + good[1:])
            run("invalid")
            run("[]")
            for key in CHECKS:
                checks = data["checks"].copy()
                del checks[key]
                run(json.dumps(dict(data, checks=checks)))
                for value in ("pending", "failed", True):
                    checks[key] = value
                    run(json.dumps(dict(data, checks=checks)))
            apk.write_bytes(b"changed")
            run(good)
            apk.unlink()
            run(good)
