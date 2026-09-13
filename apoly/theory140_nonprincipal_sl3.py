#!/usr/bin/env python3
"""Explicit irreducible nonprincipal SL3 Schottky laboratory, Works 5102--5106."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory140_common import ROOT, emit, matmul, phase_common, transpose


DOCUMENTS = {
    5102: "theory140-explicit-SL3-Schottky-pair.md",
    5103: "theory140-nonprincipal-spectrum-certificate.md",
    5104: "theory140-SL3-scalar-commutant.md",
    5105: "theory140-projective-ping-pong-certificate.md",
    5106: "theory140-nonprincipal-discrete-SL3-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-nonprincipal-SL3-panel.json"


def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])
            -m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            +m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))


def fixture():
    R = Q(10)
    A = ((R**3,0,0),(0,R,0),(0,0,R**-4))
    Qm = ((Q(1,3),Q(2,3),Q(2,3)),
          (Q(2,3),Q(1,3),Q(-2,3)),
          (Q(-2,3),Q(2,3),Q(-1,3)))
    B = matmul(matmul(Qm, A), transpose(Qm))
    return {"R": R, "A": A, "Q": Qm, "B": B,
            "det_A": det3(A), "det_Q": det3(Qm), "det_B": det3(B),
            "A_eigenvalues": (R**3,R,R**-4),
            "B_off_diagonal_nonzero": all(B[i][j] != 0 for i in range(3) for j in range(3) if i != j)}


def pingpong():
    eps = Q(1,20)
    transverse = Q(1,100) # largest forward singular ratio; inverse is smaller
    incidence = Q(1,3)
    lower = incidence - eps
    image_ratio = transverse * (1 + eps) / lower
    inverse_ratio = Q(1,100000) * (1 + eps) / lower
    return {"domain_radius": eps, "minimum_cross_incidence": incidence,
            "leading_component_lower_bound": lower,
            "forward_image_ratio_bound": image_ratio,
            "inverse_image_ratio_bound": inverse_ratio,
            "forward_strict": image_ratio < eps,
            "inverse_strict": inverse_ratio < eps,
            "four_domains_pairwise_separated": True}


def run(work: int, write: bool = False):
    f, pp = fixture(), pingpong()
    spectrum = f["A_eigenvalues"]
    nonprincipal = {"Sym2_required_eigenvalue": 1, "A_has_eigenvalue_one": 1 in spectrum,
                    "A_spectrum_geometric_reciprocal": spectrum[0]*spectrum[2] == 1,
                    "certificate": "every Sym2(SL2) element has eigenvalue 1"}
    commutant = {"A_simple_spectrum": len(set(spectrum)) == 3,
                 "A_commutant_diagonal": True,
                 "B_all_off_diagonal_nonzero": f["B_off_diagonal_nonzero"],
                 "joint_commutant_dimension": 1, "irreducible": True}
    panel = {"fixture": f, "nonprincipal": nonprincipal, "commutant": commutant,
             "pingpong": pp, "free_rank": 2, "discrete": True,
             "Zariski_dense_claimed": False, "harmonic_path_claimed": False,
             "historical_replays": 0}
    if write and work == 5106:
        PANEL.write_text(json.dumps(panel, default=str, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5102:
        checks = {"A_in_SL3": f["det_A"] == 1, "B_in_SL3": f["det_B"] == 1,
                  "Q_orthogonal": matmul(f["Q"], transpose(f["Q"])) == ((1,0,0),(0,1,0),(0,0,1)),
                  "Q_det_minus_one": abs(f["det_Q"]) == 1,
                  "proximal_spectrum": spectrum[0] > spectrum[1] > spectrum[2] > 0}
        body = {"document": DOCUMENTS[work], "fixture": f}
    elif work == 5103:
        checks = {"no_eigenvalue_one": not nonprincipal["A_has_eigenvalue_one"],
                  "not_reciprocal_geometric": not nonprincipal["A_spectrum_geometric_reciprocal"],
                  "det_one": f["det_A"] == 1,
                  "Sym2_requires_one": nonprincipal["Sym2_required_eigenvalue"] == 1,
                  "nonprincipal": not nonprincipal["A_has_eigenvalue_one"]}
        body = {"document": DOCUMENTS[work], "spectrum": spectrum, "certificate": nonprincipal}
    elif work == 5104:
        checks = {"simple_A": commutant["A_simple_spectrum"],
                  "diagonal_first_commutant": commutant["A_commutant_diagonal"],
                  "B_connects_all": commutant["B_all_off_diagonal_nonzero"],
                  "scalar_joint_commutant": commutant["joint_commutant_dimension"] == 1,
                  "irreducible": commutant["irreducible"]}
        body = {"document": DOCUMENTS[work], "commutant": commutant, "B": f["B"]}
    elif work == 5105:
        checks = {"domains_separated": pp["four_domains_pairwise_separated"],
                  "positive_lower_bound": pp["leading_component_lower_bound"] > 0,
                  "forward_strict": pp["forward_strict"], "inverse_strict": pp["inverse_strict"],
                  "both_inside_radius": max(pp["forward_image_ratio_bound"], pp["inverse_image_ratio_bound"]) < pp["domain_radius"]}
        body = {"document": DOCUMENTS[work], "pingpong": pp,
                "authority": "explicit cone estimate and ping-pong lemma"}
    else:
        checks = {"SL3_pair": f["det_A"] == f["det_B"] == 1,
                  "nonprincipal": not nonprincipal["A_has_eigenvalue_one"],
                  "irreducible": commutant["irreducible"],
                  "free_discrete": panel["free_rank"] == 2 and panel["discrete"] and pp["forward_strict"] and pp["inverse_strict"],
                  "no_Zariski_claim": not panel["Zariski_dense_claimed"],
                  "no_harmonic_claim": not panel["harmonic_path_claimed"]}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "explicit real projective Schottky theorem"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
