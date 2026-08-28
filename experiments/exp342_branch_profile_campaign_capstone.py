#!/usr/bin/env python3
"""Work 326 independent reconstruction, publication, and capstone gate."""
from pathlib import Path
import hashlib
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import branch_profile_campaign_capstone as capstone
from apoly import branch_profile_campaign_review as review


PARENT = "71bef0bf0bc62c50f0cedc40cdbb68387114ac2b"
REVIEW_SOURCE = "00b8e54e0f7be4a45f450725c391930b7f9d08bbf989803044733d28acfbf598"
CAPSTONE_SOURCE = "6ec89f84c4e55d724ff70645f1f4f635fdd450249952b8778f2f56d3a4d0abd4"
PUBLICATIONS = {
    "theory-20.md": "ff01dfb704ca8ec02ed6a38e17b4b589936836a8264859af87eb6bf64f4d15e9",
    "theorem-ledger-20.json": "fece51685e066c284d5f8b560e87ec1af14b19000a99b9273fc5fa3b6bdb9789",
    "branched-cover-hurwitz-fox-atlas.md": "e74f11588edea1bb37861a19d0e802c1c50b7cd32339cea4faecdd407cb99f79",
}
SCOPE = {
    "apoly/branch_profile_campaign_review.py",
    "experiments/exp341_branch_profile_campaign_review.py",
    "apoly/branch_profile_campaign_capstone.py",
    "experiments/exp342_branch_profile_campaign_capstone.py",
    "theory-20.md",
    "theorem-ledger-20.json",
    "branched-cover-hurwitz-fox-atlas.md",
    "work-326.md",
}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


clean, comparison = review.self_check()
assert clean.campaign_absent_before_seal
assert clean.failures == comparison.failures == 0
checks = clean.checks + comparison.checks

report = capstone.self_check()
assert report.predecessor_experiments_replayed == 0
assert report.campaign_builder_imports == 0
checks += report.checks

assert sha("apoly/branch_profile_campaign_review.py") == REVIEW_SOURCE
assert sha("apoly/branch_profile_campaign_capstone.py") == CAPSTONE_SOURCE
checks += 2
for path, digest in PUBLICATIONS.items():
    assert sha(path) == digest
    checks += 1

changed = set(
    subprocess.run(
        ("git", "diff", "--name-only", PARENT),
        cwd=ROOT,
        text=True,
        check=True,
        stdout=subprocess.PIPE,
    ).stdout.split()
)
changed |= set(
    subprocess.run(
        ("git", "ls-files", "--others", "--exclude-standard"),
        cwd=ROOT,
        text=True,
        check=True,
        stdout=subprocess.PIPE,
    ).stdout.split()
)
assert changed == SCOPE, changed ^ SCOPE
checks += 1

print(f"Work 326: {checks} passed, 0 failed")
