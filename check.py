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
print("Sample and invalid input checks passed.")

sample = json.loads((root / "sample.json").read_text(encoding="utf-8"))

def run_case(data, *, error=False, encoding="utf-8"):
    with TemporaryDirectory() as directory:
        fixture = Path(directory) / "case.json"
        if isinstance(data, bytes):
            fixture.write_bytes(data)
        else:
            fixture.write_text(json.dumps(data), encoding=encoding)
        run = subprocess.run([*command, str(fixture)], cwd=root, capture_output=True, text=True)
        if error:
            assert run.returncode == 2, run
            return run.stderr
        assert run.returncode == 0, run.stderr
        return json.loads(run.stdout)


geometry = run_case({**sample, "includeGeometry": True})
assert geometry["targetGeometry"] == {"area": 4, "centroid": [1, 1], "bounds": {"min": [0, 0], "max": [2, 2]}}
assert geometry["breakdown"][0]["centroid"] == [4/3, 2/3]
lo, hi = 1e7 - .01, 1e7
square = [[lo, lo], [hi, lo], [hi, hi], [lo, hi]]
far = run_case({"target": square, "pieces": [{"name": "reversed", "points": square[::-1]}], "includeGeometry": True})
assert far["matches"] and abs(far["targetArea"] - .0001) < 1e-11
assert far["targetGeometry"]["centroid"] == [1e7 - .005, 1e7 - .005]
print("Review regression checks passed.")
