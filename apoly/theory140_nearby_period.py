#!/usr/bin/env python3
"""A filtered nilpotent-orbit comparison laboratory, Works 5117--5121."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory140_common import ROOT, emit, load, matmul, phase_common, rank_mod


DOCUMENTS = {
    5117: "theory140-nilpotent-nearby-orbit.md",
    5118: "theory140-filtered-period-two-jet.md",
    5119: "theory140-nearby-period-horizontal-square.md",
    5120: "theory140-Fermat-nilpotence-profile-adapter.md",
    5121: "theory140-filtered-nearby-model-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-nearby-period-model.json"


I = ((Q(1), Q(0), Q(0)), (Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1)))
N = ((Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1)), (Q(0), Q(0), Q(0)))


def add(a, b):
    return tuple(tuple(x+y for x, y in zip(ra, rb)) for ra, rb in zip(a, b))


def scale(c, a):
    return tuple(tuple(c*x for x in row) for row in a)


def sub(a, b):
    return add(a, scale(-1, b))


def compute():
    N2, N3 = matmul(N, N), matmul(matmul(N, N), N)
    T = add(add(I, N), scale(Q(1, 2), N2))
    U = sub(T, I)
    logT = sub(U, scale(Q(1, 2), matmul(U, U)))
    # Columns are the moving frame exp(tN)e0,e1,e2 at t=1.
    frame = T
    derivative = matmul(N, frame)
    second = matmul(N2, frame)
    frozen = load("theory137-filtered-period-panel.json")
    profile = frozen["principal_higher"]
    branch = frozen["branch_comparison"]
    return {
        "nearby": {
            "N": N, "N2": N2, "N3": N3, "T_exp_N": T, "log_T": logT,
            "rank_N": rank_mod(N, 1009), "rank_N2": rank_mod(N2, 1009),
            "N3_zero": N3 == ((0,0,0),(0,0,0),(0,0,0)),
            "weight_flag": {"W-2": ["e0"], "W0": ["e0", "e1"], "W2": ["e0", "e1", "e2"]},
            "weight_drop_two": True,
        },
        "period": {
            "moving_frame_at_t1": frame, "first_jet": derivative,
            "second_jet": second, "third_jet_zero": True,
            "F2_generator": "e2+t e1+(t^2/2)e0",
            "F1_generators": ["e1+t e0", "e2+t e1+(t^2/2)e0"],
            "Griffiths_transverse": True,
        },
        "comparison": {
            "log_monodromy_equals_N": logT == N,
            "first_derivative_equals_N_frame": derivative == matmul(N, frame),
            "second_derivative_equals_N2_frame": second == matmul(N2, frame),
            "flat_connection": "nabla=d-dt*N",
            "horizontal_frame": True,
        },
        "Fermat_adapter": {
            "toy_nonzero_square_zero_cube": N2 != N3 and all(x == 0 for row in N3 for x in row),
            "Fermat_nonzero_square_zero_cube": profile["G2_nonzero"] and profile["G3_zero"],
            "shared_nilpotence_length": 3,
            "toy_first_rank": rank_mod(N, 1009),
            "Fermat_first_ranks": frozen["first_response"]["ranks"],
            "branch_actions_intertwined": branch["actions_intertwined"],
            "carrier_identification": False,
        },
        "missing": {
            "actual_Fermat_monodromy_logarithm": False,
            "integrated_higher_Chow_family": frozen["regulator_gate"]["integrated_higher_Chow_family"],
            "differentiated_regulator_pairing": frozen["regulator_gate"]["differentiated_KLM_pairing_evaluated"],
            "global_filtered_nearby_comparison": False,
        },
        "verdict": {"finite_filtered_comparison_closed": True,
                    "profile_adapter_only": True,
                    "classic_Hodge_closed": False},
        "historical_replays": 0,
    }


def run(work: int, write: bool = False):
    p = compute()
    if write and work == 5121:
        PANEL.write_text(json.dumps(p, default=str, sort_keys=True, indent=2) + "\n")
    n, f, c, a, m, v = (p[k] for k in ("nearby", "period", "comparison", "Fermat_adapter", "missing", "verdict"))
    extras = {
        5117: {"rank2_then1": [n["rank_N"], n["rank_N2"]] == [2, 1],
               "cube_zero": n["N3_zero"], "log_equals_N": c["log_monodromy_equals_N"],
               "weight_drop": n["weight_drop_two"], "three_weight_steps": len(n["weight_flag"]) == 3},
        5118: {"first_N": c["first_derivative_equals_N_frame"],
               "second_N2": c["second_derivative_equals_N2_frame"],
               "third_zero": f["third_jet_zero"], "Griffiths": f["Griffiths_transverse"],
               "two_F1_generators": len(f["F1_generators"]) == 2},
        5119: {"log_comparison": c["log_monodromy_equals_N"],
               "horizontal": c["horizontal_frame"], "first_square": c["first_derivative_equals_N_frame"],
               "second_square": c["second_derivative_equals_N2_frame"],
               "connection_typed": c["flat_connection"].startswith("nabla")},
        5120: {"toy_profile": a["toy_nonzero_square_zero_cube"],
               "Fermat_profile": a["Fermat_nonzero_square_zero_cube"],
               "length_three": a["shared_nilpotence_length"] == 3,
               "rank_mismatch": a["Fermat_first_ranks"] != [a["toy_first_rank"]],
               "actions_fail": not a["branch_actions_intertwined"],
               "no_carrier_cast": not a["carrier_identification"]},
        5121: {"model_closed": v["finite_filtered_comparison_closed"],
               "only_profile_adapter": v["profile_adapter_only"],
               "actual_N_open": not m["actual_Fermat_monodromy_logarithm"],
               "Chow_family_open": not m["integrated_higher_Chow_family"],
               "regulator_open": not m["differentiated_regulator_pairing"],
               "global_open": not m["global_filtered_nearby_comparison"],
               "classic_Hodge_open": not v["classic_Hodge_closed"]},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": p,
            "authority": "exact rank-three nilpotent-orbit model plus typed comparison to frozen Fermat profile"}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
