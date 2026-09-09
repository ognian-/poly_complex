#!/usr/bin/env python3
"""Work 2274: rational fillability can hide an integral torsion obstruction."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import in_rational_span, integer_multiple_membership

IDENTIFIER = "Coh_poly/work2274-integral-torsion-filling-refinement/v1"
ARCHIVE = "evidence/Integral-torsion-filling-refinement-v1.json"


def build(write: bool = False):
    boundary_column=((2,),)
    checks = {
        "unit_cycle_rationally_fillable": in_rational_span(boundary_column,(1,)),
        "unit_cycle_not_integrally_fillable": not integer_multiple_membership(2,1),
        "double_cycle_integrally_fillable": integer_multiple_membership(2,2),
        "negative_double_integrally_fillable": integer_multiple_membership(2,-2),
        "torsion_class_has_order_two": not integer_multiple_membership(2,1) and integer_multiple_membership(2,2),
        "rational_sieve_cannot_reject_torsion": in_rational_span(boundary_column,(1,)),
        "integral_divisibility_restores_decision": all(integer_multiple_membership(2,n) == (n%2==0) for n in range(-8,9)),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "RankOneIntegralTorsionFillingCriterion",
        "complex": "C2=Z --times2--> C1=Z --0--> C0=0",
        "hostile_cycle": 1,
        "rational_status": "fillable by coefficient 1/2",
        "integral_status": "not fillable; nonzero class in Z/2",
        "consequence": "the homological sieve must be coefficient-typed",
        "scope": "rank-one integral boundary map; general Smith form remains open",
        "historical_work_replays": 0,
        "authority": "exact integral divisibility calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

