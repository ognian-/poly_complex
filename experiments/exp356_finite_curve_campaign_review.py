#!/usr/bin/env python3
"""Run Work 340's seal-before-import independent reconstruction."""
from pathlib import Path
import hashlib
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import finite_curve_campaign_review as module


SOURCE = "d517c6ab1a7742d00435785f564cb06bfd80f45dbe1bbc26d9e755d6b97300d8"


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


review, comparison = module.self_check()
assert sha("apoly/finite_curve_campaign_review.py") == SOURCE
assert review.predecessor_experiments_replayed == 0
assert comparison.compared_items == 838 and comparison.failures == 0
print(f"Work 340 independent review: {review.checks + comparison.compared_items} passed, 0 failed")
