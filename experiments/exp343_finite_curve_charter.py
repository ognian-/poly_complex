#!/usr/bin/env python3
from pathlib import Path
import hashlib
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import finite_curve_charter as module


PARENT = "4e7491d4ebe11de9e4f492feb582112b62757a65"
SOURCE = "0b29aa44efdb21eb3a53689a7eb4a359a979bc0e02f1206b83158b24b38891f0"
SCOPE = {"apoly/finite_curve_charter.py", "experiments/exp343_finite_curve_charter.py", "work-327.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
assert report.weight == 71 and len(report.probes) == 14
assert not report.theorem_preclaimed and report.tournament_after_evidence
assert sha("apoly/finite_curve_charter.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print("Work 327: 19 passed, 0 failed")
