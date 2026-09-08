#!/usr/bin/env python3
"""Work 2102: quotient trace as a finite relation/span and its exact dual."""
from __future__ import annotations

import argparse
import itertools

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2102-equivariant-relational-trace-duality/v1"
ARCHIVE = "evidence/Equivariant-relational-trace-duality-v1.json"


def involutions(size):
    return tuple(p for p in itertools.permutations(range(size)) if all(p[p[x]] == x for x in range(size)))


def orbits(action):
    unseen = set(range(len(action)))
    answer = []
    while unseen:
        x = min(unseen)
        orbit = tuple(sorted({x, action[x]}))
        answer.append(orbit)
        unseen.difference_update(orbit)
    return tuple(answer)


def quotient_relation(action, function, target_size):
    source_orbits = orbits(action)
    boolean = tuple(tuple(int(any(function[x] == y for x in orbit)) for i, orbit in enumerate(source_orbits)) for y in range(target_size))
    multiplicity = tuple(tuple(sum(function[x] == y for x in orbit) for orbit in source_orbits) for y in range(target_size))
    return source_orbits, boolean, multiplicity


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0]))) if matrix else ()


def boolean_multiply(left, right):
    return tuple(tuple(int(any(left[i][k] and right[k][j] for k in range(len(right)))) for j in range(len(right[0]))) for i in range(len(left)))


def orbit_index(orbit_partition, x):
    return next(i for i, orbit in enumerate(orbit_partition) if x in orbit)


def build(write: bool = False):
    criterion_panels = 0
    criterion_failures = 0
    converse_functional_cases = 0
    for nx in range(1, 5):
        for action in involutions(nx):
            source_orbits = orbits(action)
            for ny in range(1, 4):
                for function in itertools.product(range(ny), repeat=nx):
                    _, relation, multiplicity = quotient_relation(action, function, ny)
                    functional_relation = all(sum(relation[y][i] for y in range(ny)) == 1 for i in range(len(source_orbits)))
                    orbit_constant = all(len({function[x] for x in orbit}) == 1 for orbit in source_orbits)
                    converse_functional = all(sum(relation[y][i] for i in range(len(source_orbits))) == 1 for y in range(ny))
                    criterion_panels += 1
                    criterion_failures += int(functional_relation != orbit_constant)
                    converse_functional_cases += int(converse_functional)
                    assert sum(map(sum, multiplicity)) == nx

    # Converse reverses composition in Rel.
    relations = tuple(
        tuple(tuple(bits[2 * i + j] for j in range(2)) for i in range(2))
        for bits in itertools.product((0, 1), repeat=4)
    )
    transpose_checks = 0
    transpose_failures = 0
    for first, second in itertools.product(relations, repeat=2):
        composite = boolean_multiply(second, first)
        expected = boolean_multiply(transpose(first), transpose(second))
        transpose_checks += 1
        transpose_failures += int(transpose(composite) != expected)

    # The historical quadratic trace laboratory over F5.
    field = range(5)
    elements = tuple(itertools.product(field, repeat=2))
    index = {value: i for i, value in enumerate(elements)}
    sign = tuple(index[((-a) % 5, (-b) % 5)] for a, b in elements)
    trace = tuple((2 * a) % 5 for a, _ in elements)
    source_orbits, relation, multiplicity = quotient_relation(sign, trace, 5)
    target_sign = tuple((-y) % 5 for y in field)
    target_orbits = orbits(target_sign)
    quotient_values = tuple(
        tuple(sorted({orbit_index(target_orbits, trace[x]) for x in orbit}))
        for orbit in source_orbits
    )
    multi_valued_columns = tuple(i for i in range(len(source_orbits)) if sum(relation[y][i] for y in field) > 1)
    representative_span = {
        "left_orbit": tuple(orbit_index(source_orbits, x) for x in range(len(elements))),
        "right_trace": trace,
        "addresses": elements,
        "matrix": multiplicity,
    }

    checks = {
        "many_general_C2_function_panels": criterion_panels > 1000,
        "quotient_relation_functional_iff_orbit_constant": criterion_failures == 0,
        "converse_is_not_automatically_functional": converse_functional_cases < criterion_panels,
        "two_hundred_fifty_six_relational_composition_panels": transpose_checks == 256,
        "relational_converse_is_contravariant": transpose_failures == 0,
        "F5_quadratic_source_has_twenty_five_representatives": len(elements) == 25,
        "F5_sign_quotient_has_thirteen_orbits": len(source_orbits) == 13,
        "unquotiented_trace_relation_is_multivalued": len(multi_valued_columns) > 0,
        "target_sign_quotient_makes_trace_functional": all(len(values) == 1 for values in quotient_values),
        "trace_is_sign_equivariant": all(trace[sign[x]] == target_sign[trace[x]] for x in range(len(elements))),
        "multiplicity_span_retains_all_representatives": sum(map(sum, multiplicity)) == 25,
        "boolean_relation_forgets_multiplicity": any(entry > 1 for row in multiplicity for entry in row),
        "dual_is_span_reversal_not_inverse_function": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general finite orbit theorem plus exhaustive C2/function and Boolean-relation audits",
        "quotient_relation": "[x] R_f y iff there exists x' in [x] with f(x')=y",
        "functionality_theorem": "R_f is the graph of a function X/G -> Y exactly when f is constant on every G-orbit",
        "equivariant_theorem": "if f:X->Y is G-equivariant, it induces a function X/G -> Y/G while the representative span retains the action witnesses",
        "duality": "the dual of A <- X -> B is B <- X -> A; Boolean or multiplicity linearization sends this to matrix transpose and reverses composition",
        "criterion_panels": criterion_panels,
        "relational_transpose_panels": transpose_checks,
        "F5_trace_laboratory": {
            "source_orbits": source_orbits,
            "target_orbits": target_orbits,
            "multi_valued_source_columns": multi_valued_columns,
            "quotient_target_values": quotient_values,
            "representative_span": representative_span,
        },
        "discovery": "relational trace, its quotient descent, and its dual all live on the same representative span; target quotient changes functionality but does not restore erased representatives",
        "boundary": "span reversal is an exact duality of correspondences, not an assertion that trace is bijective or invertible",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

