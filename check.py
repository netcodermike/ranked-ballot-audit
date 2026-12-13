from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys

root = Path(__file__).resolve().parent
spec = json.loads((root / "check.json").read_text(encoding="utf-8"))
command = [sys.executable if item == "{python}" else item for item in spec["command"]]
result = subprocess.run([*command, "sample.json"], cwd=root, check=True, capture_output=True, text=True)
report = json.loads(result.stdout)
assert all(report[key] == value for key, value in spec["expected"].items()), report
invalid = subprocess.run([*command, "check.json"], cwd=root, capture_output=True, text=True)
assert invalid.returncode == 2 and invalid.stderr, "Malformed input was accepted"
with TemporaryDirectory() as directory:
    fixture = Path(directory) / "test.json"
    cases = [
        {"candidates": ["Ada", "Ben", "Cam"], "ballots": [["Ada"], ["Ben"], ["Cam", "Ada"], []]},
        {"candidates": ["Ada"], "ballots": {}},
        {"candidates": ["  "], "ballots": []},
        {"candidates": ["Ada"], "ballots": [[{}]]},
        {"candidates": ["Ada"], "ballots": [[], []]},
    ]
    reports = []
    for index, case in enumerate(cases):
        fixture.write_text(json.dumps(case), encoding="utf-8")
        result = subprocess.run([*command, str(fixture)], cwd=root, capture_output=True, text=True)
        if index in (0, 4):
            assert result.returncode == 0, result.stderr
            reports.append(json.loads(result.stdout))
        else:
            assert result.returncode == 2 and result.stderr
    tied, exhausted = reports
    assert tied["winner"] == "Ada" and tied["rounds"][0]["eliminated"] == "Cam"
    assert tied["rounds"][0]["eliminationTie"] == ["Ada", "Ben", "Cam"]
    assert tied["rounds"][0]["majorityNeeded"] == 2
    assert exhausted["winner"] is None and exhausted["rounds"][0]["majorityNeeded"] is None
print("Sample, tie, exhausted ballot, and invalid input checks passed.")
