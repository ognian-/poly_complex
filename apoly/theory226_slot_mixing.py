#!/usr/bin/env python3
"""Exact two-slot metric transport for Theory226."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory226_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def sage_analysis():
    source = r'''
import json
from sage.all import SR, matrix, vector
x=SR.var('x')
K=matrix(SR,[[1,1/x],[1/x,1]])
dK=K.apply_map(lambda z:z.derivative(x))
Gamma=(K.inverse()*dK)/2
residual=dK-Gamma.transpose()*K-K*Gamma
plus=vector(SR,[1,1]); minus=vector(SR,[1,-1])
def scalar(v,M): return ((v*M*v.column())[0]/2).factor()
def rows(M): return [[str(M[i,j].factor()) for j in range(M.ncols())] for i in range(M.nrows())]
print(json.dumps({
 "determinant":str(K.det().factor()), "Gamma":rows(Gamma), "residual":rows(residual),
 "eigenvalues":[str(scalar(plus,K)),str(scalar(minus,K))],
 "connection_eigenvalues":[str(scalar(plus,Gamma)),str(scalar(minus,Gamma))],
 "hostile_residual":rows(dK), "hostile_rank":int(dK.rank()),
 "checks":{
   "determinant":bool((K.det()-(x-1)*(x+1)/x**2).simplify_full()==0),
   "Gamma":bool(Gamma==matrix(SR,[[1/x,-1],[-1,1/x]])/(2*(x**2-1))),
   "metric":bool(residual==0),
   "eigenvalues":bool(scalar(plus,K)==(x+1)/x and scalar(minus,K)==(x-1)/x),
   "connection_eigenvalues":bool(scalar(plus,Gamma)==-1/(2*x*(x+1)) and scalar(minus,Gamma)==1/(2*x*(x-1))),
   "off_diagonal":bool(Gamma[0,1]!=0),
 }
},sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=120)
    if run.returncode:
        raise RuntimeError(run.stderr[-4000:] + run.stdout[-1000:])
    return json.loads(run.stdout.strip().splitlines()[-1])


def build(write=False):
    parent = load("theory225-metric.json")
    exact = sage_analysis()

    result = seal({
        "schema": "Theory226-two-slot-metric-transport-v1",
        "parent": {"path": "theory225-metric.json", "digest": parent["digest"]},
        "bundle": {
            "base": "real chamber x>1", "frame": ["addressed cup line s", "addressed cup line t"],
            "Gram_matrix": [["1", "1/x"], ["1/x", "1"]],
            "determinant": exact["determinant"], "eigenvalues": exact["eigenvalues"],
            "meaning": "the off-diagonal entry is the exact normalized correlation of two distinct cup lines",
        },
        "canonical_connection": {
            "formula": "Gamma=(1/2)K^{-1}dK",
            "matrix": exact["Gamma"],
            "metric_identity": "dK=Gamma^T K+K Gamma",
            "metric_residual": exact["residual"],
            "off_diagonal_nonzero": True,
        },
        "eigenline_transport": {
            "symmetric_line": {
                "Gram_eigenvalue": exact["eigenvalues"][0], "connection_eigenvalue": exact["connection_eigenvalues"][0],
                "parallel_scale_a_to_b": "sqrt((1+1/a)/(1+1/b))"},
            "antisymmetric_line": {
                "Gram_eigenvalue": exact["eigenvalues"][1], "connection_eigenvalue": exact["connection_eigenvalues"][1],
                "parallel_scale_a_to_b": "sqrt((1-1/a)/(1-1/b))"},
            "coordinate_slots_parallel": False,
            "interpretation": (
                "The changing angle is absorbed by an exact rank-two slot-mixing connection; "
                "the invariant directions are the symmetric and antisymmetric combinations, not the individual slots."),
        },
        "hostile_cross_incidence_erasure": {
            "erased_Gram": [[1, 0], [0, 1]], "erased_connection": [[0, 0], [0, 0]],
            "true_metric_residual_under_erased_connection": [
                row for row in exact["hostile_residual"]],
            "residual_rank": exact["hostile_rank"],
            "verdict": "erasing cross-incidence falsely makes the coordinate slot lines parallel",
        },
        "scope": {
            "proved": "exact rank-two transport for every pair of distinct normalized degree-one cup lines on x>1",
            "open": ["simultaneous seven-slot connection", "compatibility with caps and planar rotation",
                     "all-degree native geometric connection"],
        },
        "automatic_promotions": 0,
    })
    checks = {
        "parent_digest_valid": valid_digest(parent),
        "positive_chamber_determinant": exact["checks"]["determinant"],
        "connection_formula": exact["checks"]["Gamma"],
        "metric_compatibility": exact["checks"]["metric"],
        "correct_eigenvalues": exact["checks"]["eigenvalues"],
        "correct_connection_eigenvalues": exact["checks"]["connection_eigenvalues"],
        "nontrivial_slot_mixing": exact["checks"]["off_diagonal"],
        "hostile_residual_detected": exact["hostile_rank"] == 2,
        "scope_stays_rank_two": "simultaneous seven-slot connection" in result["scope"]["open"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory226-two-slot-metric-transport-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory226-slot-mixing.json", result)
        write_json(ROOT / "theory226-slot-mixing-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "connection": result["canonical_connection"],
                      "eigenlines": result["eigenline_transport"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
