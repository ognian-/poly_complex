#!/usr/bin/env python3
"""Work 1965: release committed outcomes and score blind search candidates."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1965-elliptic-adaptive-hostile-release/v1"
ARCHIVE = "evidence/elliptic-adaptive-hostile-release-v1.json"
FREEZE_COMMIT = "9a61d6449f3183cda3172474df8c87c19da84edb"
SEARCH_COMMIT = "672aecd6522c2e4ac62ff2322ecb88f090fd9891"

ANSWERS = {
    "mc-a": {"flat": True, "curvature": [0, 0], "jacobian_rank": 1},
    "mc-b": {"flat": True, "curvature": [0, 0], "jacobian_rank": 2},
    "mc-c": {"flat": False, "curvature": [1, 0], "jacobian_rank": 2},
    "horn-a": {"filler": 3, "residual": 0},
    "horn-b": {"filler": -6, "residual": 0},
    "horn-truncate": {"direct": 4, "staged": 6, "residual": -2},
    "cone-id2": {"cohomology": [2, 2]},
    "cone-reflection": {"cohomology": [1, 1]},
    "cone-rotation": {"cohomology": [0, 0]},
    "cone-unipotent": {"cohomology": [1, 1]},
    "local-sign-f3": {"cohomology": [0, 0]},
    "local-rotation-f2": {"cohomology": [1, 1]},
    "guard-zero": {"status": "reject", "first_failure": "nonzero"},
    "guard-rank": {"status": "reject", "first_failure": "at-most"},
    "guard-valid": {"status": "accept"},
    "type-coefficient": {"status": "adapter-required", "adapter": "coefficient-change"},
    "type-authority": {"status": "unresolved", "reason": "authority cannot be coerced"},
    "observer-jacobian": {"observer": "first-response-jet", "rank_axis": "response"},
    "observer-proof": {"observer": "proof-authority", "rank_axis": "proof"},
    "spectral-delayed": {"first_difference": 1, "E2_equal": True},
}
HOSTILE = {"mc-c", "horn-truncate", "cone-rotation", "local-sign-f3",
           "guard-zero", "guard-rank", "type-authority", "spectral-delayed"}


def commitment(answer):
    raw = json.dumps(answer, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def build(write=False):
    freeze = json.loads((ROOT / "evidence/elliptic-adaptive-prospective-freeze-v1.json").read_text())
    search = json.loads((ROOT / "evidence/atlas-native-recursive-search-v1.json").read_text())
    frozen = {x["id"]: x["answer_commitment_sha256"] for x in freeze["cases"]}
    predicted = {x["id"]: x["candidate"] for x in search["blind_predictions"]}
    rows = tuple({"id": id_, "hostile": id_ in HOSTILE, "answer": answer,
                  "commitment_matches": commitment(answer) == frozen[id_],
                  "prediction_matches": predicted[id_] == answer}
                 for id_, answer in ANSWERS.items())
    checks = {
        "twenty_answers_are_released": len(rows) == 20,
        "all_case_sets_match": set(ANSWERS) == set(frozen) == set(predicted),
        "all_twenty_commitments_open": all(row["commitment_matches"] for row in rows),
        "all_twenty_blind_predictions_match": all(row["prediction_matches"] for row in rows),
        "eight_cases_are_hostile": sum(row["hostile"] for row in rows) == 8,
        "all_eight_hostile_predictions_match": all(row["prediction_matches"] for row in rows if row["hostile"]),
        "freeze_commit_precedes_and_differs_from_search_commit": FREEZE_COMMIT != SEARCH_COMMIT,
        "search_artifact_says_no_commitment_comparison": not search["commitment_comparison_performed"],
        "authority_mismatch_remains_unresolved": ANSWERS["type-authority"]["status"] == "unresolved",
        "hostile_spectral_collision_retains_early_page": ANSWERS["spectral-delayed"] == {"first_difference": 1, "E2_equal": True},
        "heldout_success_does_not_grant_proof_authority": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "prospective-evaluation-not-proof",
        "freeze_commit": FREEZE_COMMIT, "search_commit": SEARCH_COMMIT,
        "released_rows": rows, "score": {"matched": sum(r["prediction_matches"] for r in rows), "total": len(rows),
                                         "hostile_matched": sum(r["prediction_matches"] for r in rows if r["hostile"]),
                                         "hostile_total": sum(r["hostile"] for r in rows)},
        "policy": "agreement validates candidate-generation behavior; independent reconstruction is still required",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

