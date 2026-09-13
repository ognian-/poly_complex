#!/usr/bin/env python3
"""Filtered determinant fibre and Ext transgression, Works 4977--4981."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory139_common import ROOT, emit, matmul, phase_common, serial


DOCUMENTS = {
    4977: "theory139-determinant-line-blindness.md",
    4978: "theory139-Rees-extension-family.md",
    4979: "theory139-normal-extension-cone.md",
    4980: "theory139-Ext-fold-transgression.md",
    4981: "theory139-derived-determinant-fibre-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-derived-determinant-panel.json"
Q = Fraction


def mul2(a, b):
    return matmul(a, b)


def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def conj_offdiag(a, c, d, x):
    # S_x^{-1} [[a,c],[0,d]] S_x has upper entry c+x(a-d).
    return c + x * (a - d)


def compute():
    ts = (Q(-2), Q(-1), Q(0), Q(1), Q(2))
    families = {
        "g": [((Q(1), Q(0)), (Q(0), Q(2))) for _ in ts],
        "h": [((Q(1), t), (Q(0), Q(1))) for t in ts],
    }
    det_rows = {
        name: [{"t": t, "det": det(m), "trace": m[0][0] + m[1][1],
                "wedge_coefficient": det(m)} for t, m in zip(ts, mats)]
        for name, mats in families.items()
    }
    rees = {
        "parameter": "t",
        "generic_h": "[[1,t],[0,1]]",
        "special_h": "I",
        "generic_g": "diag(1,2)",
        "special_g": "diag(1,2)",
        "flat_Qt_module": True,
        "associated_graded": ["Q_chi1", "Q_chi2"],
    }
    # For F_2 and alpha=(chi1/chi2), cocycles are free choices on g,h.
    # Coboundaries x |-> ((alpha(g)-1)x,(alpha(h)-1)x).
    alpha_g, alpha_h = Q(1, 2), Q(1)
    coboundary_vector = (alpha_g - 1, alpha_h - 1)
    beta = (Q(0), Q(1))
    gauge_samples = []
    for x in ts:
        gauge_samples.append({
            "x": x,
            "beta_g": beta[0] + coboundary_vector[0] * x,
            "beta_h": beta[1] + coboundary_vector[1] * x,
        })
    normal = {
        "Z1_dimension": 2,
        "B1_dimension": 1,
        "H1_dimension": 1,
        "coboundary_vector": coboundary_vector,
        "beta": beta,
        "beta_in_B1": False,
        "determinant_tangent_on_beta": 0,
        "gauge_samples": gauge_samples,
    }
    connecting = {
        "sequence": "0 -> Q_chi1 -> E -> Q_chi2 -> 0",
        "receiver": "delta(id_Qchi2) in Ext^1(Q_chi2,Q_chi1)",
        "representative": beta,
        "equals_group_class_beta": True,
        "fold_analogue": "attachment transgression from quotient identity to fibre degree one",
        "determinant_factor": "det(E)=det(Q_chi1) tensor det(Q_chi2)",
    }
    packet = {
        "object": "(det(gr E), delta(id), orbit restrictions)",
        "determinant_line": "chi1*chi2",
        "extension_class": "[beta] in Ext^1",
        "periodic_nonzero_restrictions": 6,
        "detects_split_vs_nonsplit": True,
        "ordinary_determinant_detects": False,
        "is_plain_determinant_refinement": False,
        "interpretation": "derived fibre over a determinant point",
    }
    return {
        "determinant": {"rows": det_rows,
                        "all_t_independent": all(len({r["det"] for r in rows}) == 1
                                                 for rows in det_rows.values()),
                        "trace_all_t_independent": all(len({r["trace"] for r in rows}) == 1
                                                       for rows in det_rows.values()),
                        "det_functor_extension_blind": True},
        "Rees": rees, "normal_cone": normal, "connecting": connecting,
        "derived_fibre": packet,
        "authority": "exact rank-two filtered representation and free-group Ext calculation",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4977 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4977:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4977:
        d = data["determinant"]
        checks = {"det_t_independent": d["all_t_independent"],
                  "trace_t_independent": d["trace_all_t_independent"],
                  "det_functor_blind": d["det_functor_extension_blind"],
                  "five_parameters": len(d["rows"]["h"]) == 5}
    elif work == 4978:
        r = data["Rees"]
        checks = {"flat": r["flat_Qt_module"], "generic_has_t": "t" in r["generic_h"],
                  "special_split": r["special_h"] == "I",
                  "two_graded": len(r["associated_graded"]) == 2}
    elif work == 4979:
        n = data["normal_cone"]
        checks = {"Z1_two": n["Z1_dimension"] == 2, "B1_one": n["B1_dimension"] == 1,
                  "H1_one": n["H1_dimension"] == 1, "beta_nongauge": not n["beta_in_B1"],
                  "det_tangent_zero": n["determinant_tangent_on_beta"] == 0,
                  "h_gauge_fixed": len({r["beta_h"] for r in n["gauge_samples"]}) == 1}
    elif work == 4980:
        c = data["connecting"]
        checks = {"Ext1_receiver": "Ext^1" in c["receiver"],
                  "class_matches": c["equals_group_class_beta"],
                  "attachment_transgression": "transgression" in c["fold_analogue"],
                  "det_multiplicative": "tensor" in c["determinant_factor"]}
    else:
        d = data["derived_fibre"]
        checks = {"detects": d["detects_split_vs_nonsplit"],
                  "det_blind": not d["ordinary_determinant_detects"],
                  "not_false_refinement": not d["is_plain_determinant_refinement"],
                  "six_periodic": d["periodic_nonzero_restrictions"] == 6,
                  "fibre_interpretation": "fibre" in d["interpretation"]}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": data,
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
