#!/usr/bin/env python3
"""Work 2262: three explicit tame apartments and their common fixed cone."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import fixed_cone, shear
from valuation_coset_common import affine_class, compose, variables

IDENTIFIER = "Coh_poly/work2262-triple-tame-apartment-overlap/v1"
ARCHIVE = "evidence/Triple-tame-apartment-overlap-v1.json"


def build(write: bool = False):
    x, y = variables(2); identity = (x, y)
    charts = tuple(shear(k) for k in range(3))
    weights = tuple((a, b) for a in range(1, 9) for b in range(1, 5))
    common = tuple(w for w in weights if fixed_cone(*w))
    checks = {
        "three_distinct_coordinate_systems": len(set(map(str, charts))) == 3,
        "every_chart_is_tame_with_explicit_inverse": all(compose(shear(-k), charts[k]) == identity for k in range(3)),
        "all_retain_same_partial_coordinate": len({affine_class((chart[1],)) for chart in charts}) == 1,
        "triple_fixed_cone_nonempty": len(common) == 16,
        "cone_rule_exact_on_panel": set(common) == {(a, b) for a, b in weights if a >= 2*b},
        "cone_closed_under_positive_scaling_in_panel": all((2*a, 2*b) not in weights or fixed_cone(2*a, 2*b) for a, b in common),
        "boundary_weight_present": (2, 1) in common,
        "strict_interior_present": (3, 1) in common,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteTripleShearApartmentFixedCone",
        "charts": ("(x,y)", "(x+y^2,y)", "(x+2y^2,y)"),
        "common_fixed_cone": "a >= 2b > 0",
        "panel_size": len(weights), "common_panel_size": len(common),
        "retained_coset_vertex": "[y]",
        "scope": "finite weight panel plus symbolic cone inequality",
        "historical_work_replays": 0,
        "authority": "exact sparse polynomial calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

