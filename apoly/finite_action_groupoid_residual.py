"""Work 1839: a finite stacky residual coefficient fibration."""
from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1839-finite-action-groupoid-residual/v1"
ARCHIVE = "evidence/finite-action-groupoid-residual-v1.json"
P, D = 5, 2


def act(g, x):
    return x if g == 0 else tuple((-a) % P for a in x)


def orbit(x):
    return tuple(sorted({act(g, x) for g in (0, 1)}))


def isotropy(x):
    return tuple(g for g in (0, 1) if act(g, x) == x)


def trace(x):
    return (2 * x[0]) % P


def norm(x):
    return (x[0] * x[0] - D * x[1] * x[1]) % P


def target_act(g, value):
    return value if g == 0 else (-value) % P


def build(write=False):
    objects = tuple(product(range(P), repeat=2))
    arrows = tuple((x, g, act(g, x)) for x in objects for g in (0, 1))
    orbits = tuple(sorted({orbit(x) for x in objects}))
    isotropy_rows = tuple({"object": x, "order": len(isotropy(x))} for x in objects)
    checks = {
        "twenty_five_objects": len(objects) == 25,
        "fifty_action_arrows": len(arrows) == 50,
        "thirteen_quotient_orbits": len(orbits) == 13,
        "zero_has_C2_isotropy": isotropy((0, 0)) == (0, 1),
        "nonzero_action_is_free": all(len(isotropy(x)) == 1 for x in objects if x != (0, 0)),
        "trace_is_equivariant": all(trace(act(g, x)) == target_act(g, trace(x)) for x in objects for g in (0, 1)),
        "norm_is_invariant": all(norm(act(g, x)) == norm(x) for x in objects for g in (0, 1)),
        "action_composition": all(act((g + h) % 2, x) == act(g, act(h, x)) for x in objects for g, h in product((0, 1), repeat=2)),
        "quotient_forgets_zero_loop": len(orbit((0, 0))) == 1 and len(isotropy((0, 0))) == 2,
        "higher_stack_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the C2 quotient of the finite quadratic algebra carries a nontrivial action-groupoid residual; trace is equivariant and norm invariant",
        "field": "F_5", "objects": len(objects), "arrows": len(arrows), "orbits": len(orbits),
        "isotropy_distribution": {"order_2": sum(row["order"] == 2 for row in isotropy_rows), "order_1": sum(row["order"] == 1 for row in isotropy_rows)},
        "fibration_coordinates": ("orbit", "representative", "action arrow", "isotropy", "trace transport", "norm value"),
        "variance": {"trace": "C2-equivariant", "norm": "C2-invariant"},
        "boundary": "finite action groupoid only, not an algebraic stack or infinity-groupoid",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

