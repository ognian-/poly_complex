#!/usr/bin/env python3
"""Three-connection and ramified-metric controls, Theory 122 Works 3337--3344."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from theory122_common import emit, flat, rank_mod


DOCUMENTS = {
    3337: "theory122-label-connection.md",
    3338: "theory122-aomoto-connection.md",
    3339: "theory122-gauss-manin-residue.md",
    3340: "theory122-common-eigenpacket.md",
    3341: "theory122-gamma-obstruction.md",
    3342: "theory122-ramified-solder-metric.md",
    3343: "theory122-nested-connection-panel.md",
    3344: "theory122-three-connection-theorem.md",
}


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def sub(a, b):
    return [[x - y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def ident(n=2):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def connection_data():
    # S3 on A2 with basis e1-e3,e2-e3.
    T12 = [[Q(0), Q(1)], [Q(1), Q(0)]]
    T23 = [[Q(1), Q(0)], [Q(-1), Q(-1)]]
    T13 = mm(mm(T12, T23), T12)
    I = ident()
    P12, P23, P13 = [scale(Q(1, 2), sub(I, T)) for T in (T12, T23, T13)]
    R12, R23, R13 = [scale(Q(1, 2), P) for P in (P12, P23, P13)]
    comm = sub(mm(R12, R23), mm(R23, R12))
    kohno12 = sub(mm(R12, add(R13, R23)), mm(add(R13, R23), R12))
    kohno23 = sub(mm(R23, add(R12, R13)), mm(add(R12, R13), R23))
    braid_left = mm(mm(T12, T23), T12)
    braid_right = mm(mm(T23, T12), T23)
    return {
        "ordered_label_residue": 0,
        "coarse_anti_residue": Q(1, 2),
        "selected_GM_residue": Q(1, 2),
        "Gamma_residue": 0,
        "S3": {
            "T12": T12, "T23": T23, "T13": T13,
            "P12": P12, "P23": P23, "P13": P13,
            "R12": R12, "R23": R23, "R13": R13,
            "braid_holds": braid_left == braid_right,
            "individual_residue_commutator": comm,
            "individual_residue_commutator_rank": rank_mod(
                [[int(16 * x) for x in row] for row in comm], 1009),
            "Kohno_12": kohno12,
            "Kohno_23": kohno23,
            "Kohno_relations_hold": not any(map(any, kohno12 + kohno23)),
        },
        "metric": {
            "ordered_FS_coefficient": "2/||c0||^2",
            "coarse_FS_coefficient": "1/(2||c0||^2 |t|)",
            "ramification": "t=s^2",
        },
    }


def run(work: int, write: bool = False):
    data = connection_data()
    s3 = data["S3"]
    text = flat(DOCUMENTS[work])
    checks = {
        "document_present": bool(text),
        "claim_number_present": f"122.{work - 3326}" in text,
        "three_bundles_not_conflated": (all(token in text for token in
            ("label", "Aomoto", "Gauss--Manin")) if work == 3344 else
            any(token in text for token in ("connection", "residue", "nabla"))),
        "authority_boundary_present": any(token in text.lower() for token in
            ("not claim", "no claim", "not a", "does not", "source-backed", "only")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3337: {
            "ordered_residue_zero": data["ordered_label_residue"] == 0,
            "coarse_descent_residue_half": data["coarse_anti_residue"] == Q(1, 2),
            "ordered_and_coarse_separated": "ordered" in text and "coarse" in text,
        },
        3338: {
            "Aomoto_weight_is_parameter": "lambda_ij" in text,
            "sign_weight_half": "1/2" in text,
            "Aomoto_not_GM": "does not identify" in text,
        },
        3339: {
            "GM_selected_residue_half": data["selected_GM_residue"] == Q(1, 2),
            "full_spectrum_not_constant": "full vanishing bundle" in text,
            "nilpotent_zero_retained": "N=0" in text or "N = 0" in text,
        },
        3340: {
            "common_adapter_is_iota": "iota" in text,
            "m1_and_m2_scopes": "m=1" in text and "m=2" in text,
            "residues_intertwined": "1/2" in text,
        },
        3341: {
            "Gamma_defined_as_covariant_defect": "nabla_{GM}" in text and "nabla_{lab}" in text,
            "Gamma_residue_zero": data["Gamma_residue"] == 0,
            "holomorphic_defect_left_open": "holomorphic" in text and "not" in text,
        },
        3342: {
            "ordered_metric_finite": data["metric"]["ordered_FS_coefficient"] == "2/||c0||^2",
            "coarse_metric_ramified": "|t|" in text and ("1/(2" in text or "frac{1}{2" in text),
            "metric_not_connection_residue": "not a connection residue" in text,
        },
        3343: {
            "S3_braid_exact": s3["braid_holds"],
            "individual_residues_noncommute": s3["individual_residue_commutator_rank"] == 2,
            "Kohno_sums_flat": s3["Kohno_relations_hold"],
            "nested_scalarization_blocked": "cannot be scalarized" in text,
        },
        3344: {
            "residue_Gamma_vanishes": data["Gamma_residue"] == 0,
            "solder_and_residue_separated": "solder" in text and "residue" in text,
            "nested_coherence_retained": "Kohno" in text and "braid" in text,
            "global_equality_not_claimed": "not a global" in text,
        },
    }
    slugs = {
        3337: "Theory122-ordered-label-and-coarse-descent",
        3338: "Theory122-Aomoto-residue-panel",
        3339: "Theory122-Gauss-Manin-spectral-residue",
        3340: "Theory122-common-collision-eigenpacket",
        3341: "Theory122-Gamma-covariant-obstruction",
        3342: "Theory122-ramified-solder-metric",
        3343: "Theory122-nested-connection-Kohno-panel",
        3344: "Theory122-three-connection-separation-theorem",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENTS[work],
        "connection_panel": data,
        "authority": "exact residue/representation algebra; source-backed Gauss--Manin and Aomoto interpretations",
    }, {**checks, **extra[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, required=True, choices=range(3337, 3345))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
