#!/usr/bin/env python3
"""Work 2277: coefficient valuations translate a Newton wall."""
from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import valued_initial

IDENTIFIER = "Coh_poly/work2277-coefficient-lifted-newton-wall/v1"
ARCHIVE = "evidence/Coefficient-lifted-newton-wall-v1.json"


def build(write: bool = False):
    P={(1,0):1,(0,2):2}
    panel=tuple((Fraction(a,2),Fraction(b,2)) for a in range(-2,9) for b in range(-2,5))
    ties=tuple(w for w in panel if len(valued_initial(P,w)[1]) == 2)
    trivial_ties=tuple(w for w in panel if w[0] == 2*w[1])
    expected=tuple(w for w in panel if w[0] == 1+2*w[1])
    checks = {
        "lifted_wall_equation_exact": set(ties) == set(expected),
        "coefficient_trivial_wall_differs": set(ties) != set(trivial_ties),
        "walls_are_parallel": all(w[0]-2*w[1] == 1 for w in ties),
        "wall_translation_is_one_v2_unit": all(w[0]-1 == 2*w[1] for w in ties),
        "both_open_regions_present": any(w[0] < 1+2*w[1] for w in panel) and any(w[0] > 1+2*w[1] for w in panel),
        "finite_panel_has_six_lifted_wall_points": len(ties) == 6,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "CoefficientLiftedNewtonWallTranslation",
        "polynomial": "x+2y^2", "prime": 2,
        "valued_wall": "w_x=1+2w_y", "coefficient_trivial_wall": "w_x=2w_y",
        "lifted_Newton_points": ((1,0,0),(0,2,1)),
        "panel_points": len(panel), "ties": tuple(map(str,ties)),
        "historical_work_replays": 0,
        "authority": "exact rational weighted-initial calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)
