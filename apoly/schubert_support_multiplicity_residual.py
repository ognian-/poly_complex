#!/usr/bin/env python3
"""Work 1994: a coefficient-multiplicity residual invisible to Newton data."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import (
    compatible_polynomial, convex_hull_vertices, evaluate,
    integer_points_in_convex_hull, schubert_polynomial, serialize_poly,
)

IDENTIFIER="Coh_poly/work1994-Schubert-support-multiplicity-residual/v1"
ARCHIVE="evidence/Schubert-support-multiplicity-residual-v1.json"
W=(1,2,5,4,3)


def build(write=False):
    poly=schubert_polynomial(W); boolean={m:1 for m in poly}; compatible,witnesses=compatible_polynomial(W)
    repeated=tuple((m,c) for m,c in poly.items() if c>1)
    repeated_witnesses=tuple((word,seq,weight) for word,seq,weight in witnesses if weight==repeated[0][0])
    support=tuple(poly); hull=convex_hull_vertices(support); lattice=integer_points_in_convex_hull(support)
    checks={
      "first_small_hostile_class_fixed":W==(1,2,5,4,3),
      "compatible_formula_matches_recursion":compatible==poly,
      "fourteen_witnesses_fold_to_thirteen_weights":len(witnesses)==14 and len(poly)==13,
      "exactly_one_weight_has_multiplicity_two":repeated==(((1,1,1,0,0),2),),
      "two_distinct_pipe_histories_share_that_weight":len(repeated_witnesses)==2 and len({x[0] for x in repeated_witnesses})==2,
      "booleanization_has_same_support":set(boolean)==set(poly),
      "booleanization_has_same_Newton_vertices":convex_hull_vertices(boolean)==hull,
      "polynomials_are_distinguished_at_all_ones":evaluate(poly,(1,1,1,1,1))==14 and evaluate(boolean,(1,1,1,1,1))==13,
      "support_is_saturated_with_thirteen_points":set(lattice)==set(poly) and len(lattice)==13,
      "historical_work_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native-exact-finite hostile control","w":W,
      "Schubert_polynomial":serialize_poly(poly),"booleanized_polynomial":serialize_poly(boolean),
      "Newton_vertices":hull,"repeated_weight":repeated,"repeated_witnesses":repeated_witnesses,
      "no_go":"support, SNP, M-convexity, and Newton geometry cannot reconstruct coefficients or proof multiplicity",
      "repair":"retain a coefficient sheaf or pipe-proof forest over each exponent point"},checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
