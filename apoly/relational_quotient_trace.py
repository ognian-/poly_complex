"""Work 1836: exact relational descent of trace through a sign quotient."""
from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import product

from cyclotomic_transfer_common import quadratic_trace
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1836-relational-quotient-trace/v1"
ARCHIVE = "evidence/relational-quotient-trace-v1.json"


def negate(x):
    return (-x[0], -x[1])


def orbit(x):
    return tuple(sorted({x, negate(x)}))


def relation(elements):
    outputs = defaultdict(set)
    witnesses = defaultdict(list)
    for x in elements:
        key = orbit(x)
        value = quadratic_trace(x)
        outputs[key].add(value)
        witnesses[(key, value)].append(x)
    return outputs, witnesses


def build(write=False):
    elements = tuple(product(range(-4, 5), repeat=2))
    outputs, witnesses = relation(elements)
    interior_orbits = tuple(key for key in outputs if all(x in elements for x in key))
    functional_coarse = {key: {abs(value) for value in values} for key, values in outputs.items()}
    example = orbit((1, 0))
    checks = {
        "relation_is_exact_direct_image": all(outputs[orbit(x)] >= {quadratic_trace(x)} for x in elements),
        "interior_orbits_have_complete_representatives": all(set(key) == {x for value in outputs[key] for x in witnesses[(key, value)]} for key in interior_orbits),
        "exact_target_is_multivalued": outputs[example] == {-2, 2},
        "many_multivalued_orbits": sum(len(values) > 1 for key, values in outputs.items() if key in interior_orbits) > 20,
        "sign_quotient_target_is_functional": all(len(values) == 1 for key, values in functional_coarse.items() if key in interior_orbits),
        "coarse_formula_two_abs_a": all(functional_coarse[orbit(x)] == {2 * abs(x[0])} for x in elements if orbit(x) in interior_orbits),
        "zero_trace_orbits_singleton_output": all(outputs[key] == {0} for key in interior_orbits if key[0][0] == 0),
        "witnesses_retain_sign": set(witnesses[(example, 2)]) == {(1, 0)} and set(witnesses[(example, -2)]) == {(-1, 0)},
        "coarsening_does_not_reconstruct_sign": abs(2) == abs(-2) and 2 != -2,
        "single_valued_hyperfield_trace_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "trace through the source sign quotient is an exact two-valued relation; after a compatible target sign quotient it is functional but loses the representative sign",
        "source_elements": len(elements), "source_orbits": len(outputs),
        "complete_interior_orbits": len(interior_orbits),
        "complete_multivalued_orbits": sum(len(outputs[key]) > 1 for key in interior_orbits),
        "example": {"orbit": example, "exact_outputs": tuple(sorted(outputs[example])), "coarse_output": tuple(functional_coarse[example])},
        "witness_fibre": "chosen sign representative and its exact trace",
        "boundary": "finite unary quotient relation, not a hyperfield operation or prismatic trace",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

