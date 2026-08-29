#!/usr/bin/env python3
"""Run the read-only Work 340 lineage/publication capstone."""
from pathlib import Path
import hashlib
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import finite_curve_campaign_capstone as module


SOURCE = "108591d36ae0b044b4b1853a54beb6c97d1103f946f3824c99004ae414a665d6"
PARENT = "8766efb"
SCOPE = {
    "apoly/finite_curve_campaign_capstone.py",
    "apoly/finite_curve_campaign_review.py",
    "experiments/exp356_finite_curve_campaign_review.py",
    "experiments/exp357_finite_curve_campaign_capstone.py",
    "finite-curve-adapter-descent-atlas.md",
    "theorem-ledger-21.json",
    "theory-21.md",
    "work-340.md",
}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
assert sha("apoly/finite_curve_campaign_capstone.py") == SOURCE
assert report.campaign_builder_imports == report.predecessor_experiments_replayed == 0
assert report.work_sequence_exact and report.publications_exact
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 340 capstone: {report.checks + len(report.attacks)} passed, 0 failed")
