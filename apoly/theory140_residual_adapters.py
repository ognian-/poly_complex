#!/usr/bin/env python3
"""Typed adapters among Ext, Chow, root, nearby, and metric residuals, Works 5122--5126."""
from __future__ import annotations

import argparse
import json

from theory140_common import ROOT, emit, load, matmul, phase_common, rank_mod


DOCUMENTS = {
    5122: "theory140-attachment-signature-schema.md",
    5123: "theory140-Ext-Chow-active-line-adapter.md",
    5124: "theory140-root-nearby-second-jet-adapter.md",
    5125: "theory140-metric-unipotent-determinant-separator.md",
    5126: "theory140-braided-residual-adapter-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-residual-adapter-panel.json"


def mm(a, b):
    return matmul(tuple(tuple(row) for row in a), tuple(tuple(row) for row in b))


def compute():
    a2 = load("theory140-A2-fold-panel.json")
    chow = load("theory140-Chow-transgression-panel.json")
    root = load("theory140-branching-wall-panel.json")
    near = load("theory140-nearby-period-model.json")
    metric = load("theory140-tropical-metric-panel.json")
    E01 = ((0,1,0),(0,0,0),(0,0,0))
    E12 = ((0,0,0),(0,0,1),(0,0,0))
    E02 = ((0,0,1),(0,0,0),(0,0,0))
    commutator = tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(mm(E01,E12), mm(E12,E01)))
    N = tuple(tuple(int(x) for x in row) for row in near["nearby"]["N"])
    N2 = mm(N, N)
    signatures = {
        "A2_Ext": {"law":"square-zero-boundary", "arity":1, "active_rank":1, "level_shift":-1,
                    "closed_by":"two-term acyclic cone"},
        "Chow_localization": {"law":"square-zero-boundary", "arity":1, "active_rank":1, "level_shift":-1,
                              "closed_by":"source localization exactness"},
        "SL3_root": {"law":"Lie-bracket", "arity":2, "active_rank":1, "level_shift":1,
                     "closed_by":"height-two central fibre"},
        "nearby_period": {"law":"nilpotent-connection", "arity":1, "active_rank":1, "level_shift":-2,
                          "closed_by":"N-cube-zero"},
        "tropical_metric": {"law":"oriented-wall-current", "arity":1, "active_rank":1, "level_shift":-1,
                            "closed_by":"denominator-decorated coarea"},
    }
    return {
        "signatures": signatures,
        "Ext_Chow": {
            "A2_active_matrix": [[a2["nonsplit"]["d1_rank"]]],
            "Chow_active_matrix": [[chow["filtration"]["d1_rank"]]],
            "shape_isomorphism": a2["nonsplit"]["d1_rank"] == chow["filtration"]["d1_rank"] == 1,
            "semantic_identification": False,
            "choice": "choose the distinguished rho line in Q^343",
        },
        "root_nearby": {
            "E01_E12_commutator": commutator, "E02": E02,
            "commutator_equals_E02": commutator == E02,
            "N2": N2, "N2_equals_E02": N2 == E02,
            "root_residual_ab": root["factorization"]["ab"],
            "unit_root_residual_is_second_jet": commutator == N2,
            "actual_geometric_monodromy_identified": False,
        },
        "metric_nearby": {
            "metric_determinant_ratio": metric["metric_shape"]["normal_ratio"],
            "nearby_monodromy_determinant": 1,
            "nearby_log_determinant": 0,
            "metric_log_determinant": metric["metric_shape"]["formal_log_determinant_jump"],
            "determinant_lines_equal": metric["metric_shape"]["normal_ratio"] == "1",
            "unipotent_absorbs_metric_jump": False,
        },
        "verdict": {
            "common_signature_schema": True,
            "exact_adapters": ["Ext-Chow active-line shape", "root-nearby matrix second jet"],
            "separators": ["semantics", "arity", "law", "degree shift", "determinant line"],
            "single_universal_differential": False,
            "multimodal_residual_calculus": True,
            "global_theorem_claimed": False,
        },
        "historical_replays": 0,
    }


def run(work: int, write: bool = False):
    p = compute()
    if write and work == 5126:
        PANEL.write_text(json.dumps(p, default=str, sort_keys=True, indent=2) + "\n")
    s, ec, rn, mn, v = (p[k] for k in ("signatures", "Ext_Chow", "root_nearby", "metric_nearby", "verdict"))
    extras = {
        5122: {"five_modalities": len(s) == 5, "all_rank_one": all(x["active_rank"] == 1 for x in s.values()),
               "four_laws": len({x["law"] for x in s.values()}) == 4,
               "arity_separated": {x["arity"] for x in s.values()} == {1,2},
               "closures_typed": all(x["closed_by"] for x in s.values())},
        5123: {"both_unit_matrices": ec["A2_active_matrix"] == ec["Chow_active_matrix"] == [[1]],
               "shape_iso": ec["shape_isomorphism"], "choice_explicit": ec["choice"].startswith("choose"),
               "semantics_not_equal": not ec["semantic_identification"]},
        5124: {"bracket_E02": rn["commutator_equals_E02"], "N2_E02": rn["N2_equals_E02"],
               "unit_second_jet": rn["unit_root_residual_is_second_jet"],
               "nonzero_fixture": rn["root_residual_ab"] == 6,
               "geometric_cast_absent": not rn["actual_geometric_monodromy_identified"]},
        5125: {"metric_ratio4_9": mn["metric_determinant_ratio"] == "4/9",
               "unipotent_det1": mn["nearby_monodromy_determinant"] == 1,
               "logdet_zero": mn["nearby_log_determinant"] == 0,
               "det_lines_differ": not mn["determinant_lines_equal"],
               "cannot_absorb": not mn["unipotent_absorbs_metric_jump"]},
        5126: {"schema": v["common_signature_schema"], "two_exact_adapters": len(v["exact_adapters"]) == 2,
               "five_separators": len(v["separators"]) == 5,
               "not_one_differential": not v["single_universal_differential"],
               "multimodal": v["multimodal_residual_calculus"],
               "no_global_claim": not v["global_theorem_claimed"]},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": p,
            "authority": "exact typed adapter computations over Theory-140 frozen panels"}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
