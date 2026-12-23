# R1 · Android release evidence

Run from the repository root with Python 3.10+ and an independently obtained full lowercase Git commit ID for the candidate.

```sh
python3 -m unittest discover -s tests
python3 scripts/check_release.py report.json "$EXPECTED_HEAD" candidate.apk
```

A trusted producer should emit a UTF-8 JSON object with these fields.

- `commit` holds the full 40-character revision that produced the artifact.
- `sha256` holds the lowercase SHA-256 of the signed APK tested.
- `checks` maps each of the following names to an outcome. Only the exact string `pass` satisfies a check.

| Keys | Producer evidence |
|---|---|
| build, unit | Clean build and test job for that revision |
| install, cold_start, navigation | Install and launch the candidate and exercise primary screens |
| permission_denial, recreation, offline | Deny optional access, recreate activity and relaunch disconnected |
| upgrade, crash_log | Verify seeded data survives upgrade and inspect crash logs |
| signature | Verify APK signing and match the approved certificate |
| required_ci | Confirm required checks for the current PR head independently of this validator |

Exit 0 means the supplied fields agree with the artifact and head. Exit 2 indicates validation or usage failure. The checker trusts the producer. It does not authenticate reports, validate APK structure or signatures, query GitHub, run Android tests, merge or publish. Never accept PR-authored reports as proof. Generate reports from trusted CI results outside untrusted code, retain run links and device details, recheck the head before merging and keep phone review separate. The unit test uses synthetic bytes.
