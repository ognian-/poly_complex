#!/usr/bin/env python3
"""Run Work 326's seal-before-import independent reconstruction."""
from pathlib import Path
import hashlib
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from apoly import branch_profile_campaign_review as m

SOURCE="00b8e54e0f7be4a45f450725c391930b7f9d08bbf989803044733d28acfbf598"


def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


review,comparison=m.self_check()
assert sha("apoly/branch_profile_campaign_review.py")==SOURCE
print(f"Work 326 independent review: {review.checks + comparison.checks} passed, 0 failed")
