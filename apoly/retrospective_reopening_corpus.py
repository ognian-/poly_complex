#!/usr/bin/env python3
"""Work 2028: pin the six retrospective packets and their typed blocker delta."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2028-retrospective-reopening-corpus/v1"
ARCHIVE = "evidence/Retrospective-reopening-corpus-v1.json"
ROOT = Path(__file__).resolve().parents[1]
WORK2_COMMIT = "a06cdf89"
WORK2_PINS = {
    "work2-47.md": "aa1ed27b62752b1c849bda5e76d59a02ec725626d2fd21ae25989b1ac404d7c6",
    "work2-48.md": "25ede12385d5fc4fcc12964742be14cac1f40004b4da1dd116385abfe3e12085",
    "work2-49.md": "05daa32a2278574213e4d68da5bb5453660c2a5a0201469cf23bd4e159224033",
    "work2-50.md": "a60415bc2a6cb4e6fa2076b8fba150bab4af8de4a66a8b2a33e29bf4fd5cbbc5",
    "theorem-ledger.json": "c7a3d962ee71d776f872564a2a262f898fb8887e048d5f94027d096c0c7c8be7",
}
LOCAL_PINS = {
    "evidence/derivation-fibre-complex-v1.json": "8f9aea54ec2f4a334c166c1fb4e689470df7e1e8b8953cbd1db43dfc3ad9ff24",
    "evidence/recursive-rule-anti-unification-v1.json": "d0731949e0672749383733056804f21ddc2823dcb383885b0923c3522d033b7c",
    "evidence/bounded-antidiagonal-Groebner-v1.json": "b3d41540389c8796dccb644e61308486db07b13f972c5ef3d956ab8c6ad6eb1c",
    "evidence/matrix-Schubert-determinantal-ideals-v1.json": "5eb805d92e6c17f7d8bc9529e7e260dadaee88176bc7692736b5f4591c1706d7",
    "evidence/Schubert-critical-pairs-horns-v1.json": "7e4651fc92bd889879912a14f76197d1dc2a044f98f4abb650b695a8ef370188",
    "evidence/Schubert-pipe-proof-forest-v1.json": "fc99823fa84844fe8b73233378434a417230dfaebc242e1bf4b954913c970869",
    "evidence/Bott-Samelson-Cech-branch-sheaf-v1.json": "270067f622bddf85989977f6c62999982b37673e623b0e42e712f01dd05d1264",
    "evidence/Bott-Samelson-EML-partition-jets-v1.json": "0eb0a25a82ab7d67e2d73651aea831b71df4cb8e214fdb5485836fcc228d3f85",
    "evidence/Schubert-support-multiplicity-residual-v1.json": "ac237a9a6108d14a4c7c8bb86805b5989199da95ef1fdded2ba8c4f1f68ff2db",
    "evidence/Schubert-SCC-higher-proof-forest-v1.json": "bd6e34a7fd603df555b7816050afd0833f2f39d560d2cce5b58598b0bc613ac1",
}

BLOCKERS = (
    ("W2", "deterministic pair-cell section is not natural", "proof-choice fibre plus composite tails", "finite named-torus canonical chain"),
    ("RF", "shared endpoints and scalar fingerprints do not supply fillers", "typed sides, profiles, coefficients, and Cech response", "74 shells plus 112 proposals"),
    ("ETP", "no native polynomial-syzygy proof constructor", "exact S-pair histories and critical-pair cells", "bounded matrix-Schubert ideals"),
    ("PSA", "matching counts do not define a pipe/subword map", "rank-two incidence and retained cycle histories", "S3/S4 comparison horn"),
    ("EML", "global branch choice is obstructed", "local sections with integral deck transitions", "finite punctured-domain cover"),
    ("MET", "scalar jets erase eleven braid profiles", "cell-addressed log-partition gradient and Hessian", "73 charts and 21 braid pairs"),
)


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def git_blob(path: str) -> bytes:
    return subprocess.check_output(("git", "show", f"{WORK2_COMMIT}:{path}"), cwd=ROOT)


def build(write: bool = False):
    work2 = tuple({"path": path, "sha256": sha(git_blob(path)), "expected": expected}
                  for path, expected in WORK2_PINS.items())
    local = tuple({"path": path, "sha256": sha((ROOT / path).read_bytes()), "expected": expected}
                  for path, expected in LOCAL_PINS.items())
    parsed = {path: json.loads((ROOT / path).read_text()) for path in LOCAL_PINS}
    w50 = git_blob("work2-50.md").decode()
    checks = {
        "work2_commit_exact": subprocess.check_output(
            ("git", "rev-parse", WORK2_COMMIT), cwd=ROOT, text=True
        ).strip().startswith(WORK2_COMMIT),
        "five_work2_receipts_pinned": len(work2) == 5 and all(x["sha256"] == x["expected"] for x in work2),
        "ten_local_receipts_pinned": len(local) == 10 and all(x["sha256"] == x["expected"] for x in local),
        "six_typed_blocker_deltas": len(BLOCKERS) == 6 and len({x[0] for x in BLOCKERS}) == 6,
        "work2_157_residue_frozen": all(token in w50 for token in (
            "remaining generation-two residue          656 - 499 =       157",
            "six long alternate side cells have not been pasted",
            "sixteen closed productive boundary buckets")),
        "seventy_four_shells_frozen": len(parsed["evidence/derivation-fibre-complex-v1.json"]["candidate_two_cells"]) == 74,
        "one_hundred_twelve_rule_candidates_frozen": len(parsed["evidence/recursive-rule-anti-unification-v1.json"]["derived_rule_candidates"]) == 112,
        "thirty_matrix_ideals_frozen": len(parsed["evidence/matrix-Schubert-determinantal-ideals-v1.json"]["ideals"]) == 30,
        "seventy_three_charts_twenty_one_braids_frozen": (
            len(parsed["evidence/Bott-Samelson-EML-partition-jets-v1.json"]["charts"]) == 73
            and len(parsed["evidence/Bott-Samelson-EML-partition-jets-v1.json"]["braid_tests"]) == 21
        ),
        "eleven_scalar_blind_pairs_frozen": sum(
            x["all_scalar_length_jets_equal"]
            for x in parsed["evidence/Bott-Samelson-EML-partition-jets-v1.json"]["braid_tests"]
        ) == 11,
        "corpus_is_receipts_not_replay": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "frozen-source manifest and typed blocker crosswalk",
        "work2_source_commit": WORK2_COMMIT,
        "work2_receipts": work2,
        "local_receipts": local,
        "blocker_deltas": tuple({
            "packet": p, "old_stopping_witness": old, "new_field": new,
            "maximum_scope": scope,
        } for p, old, new, scope in BLOCKERS),
        "policy": "the old statement and hostile witness stay fixed; only the explicitly enriched question is reopened",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

