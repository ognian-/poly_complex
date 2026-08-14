"""Experiment 77 -- independent preregistered bounded ``B3`` census.

This Work-62 driver exhausts pure complexes without any seed or move graph,
recounts in reverse order, compares an independent incidence-graph carrier
oracle, checks all label-preserving classes and exact semantic fibres, and
freezes the digest consumed by Work 63.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import ast
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import sys
from unittest import mock

import networkx as nx

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import apoly.ball_census as BC  # noqa: E402
from apoly.ball_census import (  # noqa: E402
    CensusBounds,
    FROZEN_WORK62_BOUNDS,
    FROZEN_WORK62_DIGEST,
    canonical_labelled_key,
    enumerate_ball_census,
    next_vertex_bound_raw_upper_estimate,
    relabel_labelled_key,
)
from apoly.global_recognition import recognize_b3  # noqa: E402
from apoly.recognition import (  # noqa: E402
    AbstractSimplicial3,
    simplicial_to_regina,
)


PASSED = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(condition: bool, label: str, detail=None) -> None:
    global PASSED
    if not condition:
        raise AssertionError(label if detail is None else f"{label}: {detail!r}")
    PASSED += 1
    suffix = "" if detail is None else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}")


def check_raises(exception, function, *args, **kwargs) -> None:
    try:
        function(*args, **kwargs)
    except exception:
        return
    except Exception as exc:  # pragma: no cover - fail-fast diagnostic
        raise AssertionError(
            f"expected {exception.__name__}, received {type(exc).__name__}"
        ) from exc
    raise AssertionError(f"expected {exception.__name__}")


def incidence_graph(tetrahedra):
    graph = nx.Graph()
    vertices = sorted({vertex for tet in tetrahedra for vertex in tet})
    graph.add_nodes_from((("v", vertex), {"kind": "v"}) for vertex in vertices)
    for index, tetrahedron in enumerate(tetrahedra):
        node = ("t", index)
        graph.add_node(node, kind="t")
        graph.add_edges_from((node, ("v", vertex)) for vertex in tetrahedron)
    return graph


def graph_isomorphic(left, right):
    return nx.is_isomorphic(
        incidence_graph(left),
        incidence_graph(right),
        node_match=lambda a, b: a["kind"] == b["kind"],
    )


def independent_carrier_oracle():
    """Group every raw carrier by NetworkX incidence-graph isomorphism."""

    representatives = []
    raw_balls = []
    statistics = Counter()
    for vertex_count in range(4, FROZEN_WORK62_BOUNDS.max_vertices + 1):
        facets = tuple(itertools.combinations(range(vertex_count), 4))
        for tetrahedron_count in range(
            1, min(FROZEN_WORK62_BOUNDS.max_tetrahedra, len(facets)) + 1
        ):
            for tetrahedra in itertools.combinations(facets, tetrahedron_count):
                statistics["raw"] += 1
                if {v for tet in tetrahedra for v in tet} != set(range(vertex_count)):
                    statistics["unused"] += 1
                    continue
                counts = {}
                for tet in tetrahedra:
                    for face in itertools.combinations(tet, 3):
                        counts[face] = counts.get(face, 0) + 1
                if any(count > 2 for count in counts.values()):
                    statistics["incidence"] += 1
                    continue
                complex_ = AbstractSimplicial3.from_tetrahedra(tetrahedra)
                if not complex_.local_certificate().valid:
                    statistics["local"] += 1
                    continue
                total_answer = recognize_b3(complex_)
                direct_answer = bool(simplicial_to_regina(complex_).isBall())
                if total_answer != direct_answer:
                    raise AssertionError("independent raw oracle found recognizer mismatch")
                if not total_answer:
                    statistics["nonball"] += 1
                    continue
                statistics["ball"] += 1
                raw_balls.append(tuple(tetrahedra))
                if not any(graph_isomorphic(tetrahedra, old) for old in representatives):
                    representatives.append(tuple(tetrahedra))
    return dict(statistics), tuple(raw_balls), tuple(representatives)


def carrier_automorphisms(tetrahedra):
    vertices = tuple(sorted({vertex for tet in tetrahedra for vertex in tet}))
    target = {frozenset(tet) for tet in tetrahedra}
    automorphisms = []
    for image_order in itertools.permutations(vertices):
        mapping = dict(zip(vertices, image_order))
        image = {
            frozenset(mapping[vertex] for vertex in tetrahedron)
            for tetrahedron in tetrahedra
        }
        if image == target:
            automorphisms.append(image_order)
    return tuple(automorphisms)


def independent_label_orbit_key(labels, automorphisms):
    candidates = []
    for image_order in automorphisms:
        transported = [None] * len(labels)
        for old, new in enumerate(image_order):
            transported[new] = labels[old]
        candidates.append(tuple(transported))
    return min(candidates)


def permutation_cycle_count(permutation):
    unseen = set(range(len(permutation)))
    cycles = 0
    while unseen:
        cycles += 1
        current = min(unseen)
        while current in unseen:
            unseen.remove(current)
            current = permutation[current]
    return cycles


def independent_semantics(record):
    incidence = Counter(
        tuple(sorted(face))
        for tetrahedron in record.tetrahedra
        for face in itertools.combinations(tetrahedron, 3)
    )
    boundary = tuple(sorted(face for face, count in incidence.items() if count == 1))
    coefficients = Counter()
    for face in boundary:
        sign = 1
        exponents = [0, 0]
        killed = False
        for vertex in face:
            token = record.label_tokens[vertex]
            if token == "0":
                killed = True
                break
            if token == "-1":
                sign = -sign
            elif token == "a":
                exponents[0] += 1
            elif token == "b":
                exponents[1] += 1
        if not killed:
            coefficients[tuple(exponents)] += sign
    coefficients = {key: value for key, value in coefficients.items() if value}
    signature_terms = []
    for (a_exponent, b_exponent), coefficient in coefficients.items():
        monomial = tuple(
            (name, exponent)
            for name, exponent in (("a", a_exponent), ("b", b_exponent))
            if exponent
        )
        signature_terms.append((monomial, coefficient))
    signature_key = tuple(sorted(signature_terms))
    phi_key = tuple(
        (exponents, coefficient)
        for exponents, coefficient in sorted(
            coefficients.items(),
            reverse=True,
        )
    )
    return (
        signature_key,
        phi_key,
        sum(abs(coefficient) for coefficient in coefficients.values()),
        len(boundary),
    )


def independent_digest(bounds, carriers, records):
    payload = {
        "bounds": {
            "alphabet": list(bounds.alphabet),
            "max_coefficient_l1": bounds.max_coefficient_l1,
            "max_raw_carrier_candidates": bounds.max_raw_carrier_candidates,
            "max_raw_label_assignments": bounds.max_raw_label_assignments,
            "max_tetrahedra": bounds.max_tetrahedra,
            "max_vertices": bounds.max_vertices,
            "memory_ceiling_bytes": bounds.memory_ceiling_bytes,
        },
        "carriers": [
            {
                "boundary_triangles": carrier.boundary_triangle_count,
                "tetrahedra": [list(tetrahedron) for tetrahedron in carrier.tetrahedra],
            }
            for carrier in carriers
        ],
        "records": [
            {
                "labels": list(record.label_tokens),
                "phi": [
                    [list(monomial), coefficient]
                    for monomial, coefficient in record.phi_key
                ],
                "signature": [
                    [
                        [[name, exponent] for name, exponent in monomial],
                        coefficient,
                    ]
                    for monomial, coefficient in record.signature_key
                ],
                "tetrahedra": [
                    list(tetrahedron) for tetrahedron in record.tetrahedra
                ],
            }
            for record in records
        ],
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def phi_partition(census):
    return {
        frozenset(record.canonical_key for record in records)
        for records in census.phi_fibers().values()
    }


def signature_partition(census):
    return {
        frozenset(record.canonical_key for record in records)
        for records in census.signature_fibers().values()
    }


print("Experiment 77 -- independent preregistered bounded B3 census")

section("A. Preregistered bounds, resource gates, and stop decision")

bounds = FROZEN_WORK62_BOUNDS
check(
    bounds.alphabet == ("-1", "0", "1", "a", "b")
    and (bounds.max_vertices, bounds.max_tetrahedra,
         bounds.max_coefficient_l1) == (5, 4, 6),
    "A1 the finite alphabet and mathematical bounds are literal preregistered data",
)
check(
    bounds.memory_ceiling_bytes == 256 * 1024 * 1024
    and bounds.max_raw_carrier_candidates == 1_000
    and bounds.max_raw_label_assignments == 20_000,
    "A2 memory and both raw stop thresholds are fixed before enumeration",
)
check(
    FROZEN_WORK62_DIGEST
    == "601c3a79e5201b9c5e19419315a9059512c07d2e7ec736b2c14fd10af37d1073",
    "A3 the Work-63 universe has one literal expected SHA-256 digest",
)
check(
    sum(math.comb(math.comb(6, 4), count) for count in range(1, 5)) * 5**6
    == next_vertex_bound_raw_upper_estimate(bounds)
    == 30_312_500
    and next_vertex_bound_raw_upper_estimate(bounds)
    > bounds.max_raw_label_assignments,
    "A4 the six-vertex upper estimate exceeds the preregistered stop threshold",
)
check(
    check_raises(ValueError, CensusBounds,
                 ("a", "a"), 5, 4, 6, 10, 10, 10) is None
    and check_raises(ValueError, CensusBounds,
                     ("x",), 5, 4, 6, 10, 10, 10) is None
    and check_raises(ValueError, CensusBounds,
                     ("a",), True, 4, 6, 10, 10, 10) is None,
    "A5 duplicate/unknown labels and Boolean numerical bounds fail closed",
)
check(
    check_raises(ValueError, CensusBounds,
                 (True,), 5, 4, 6, 10, 10, 10) is None
    and check_raises(ValueError, CensusBounds,
                     (1.0,), 5, 4, 6, 10, 10, 10) is None
    and check_raises(ValueError, CensusBounds,
                     ("a",), 5.0, 4, 6, 10, 10, 10) is None,
    "A6 Boolean/float alphabet tokens and floating resource fields are rejected",
)
check(
    check_raises(TypeError, enumerate_ball_census, object()) is None
    and check_raises(ValueError, enumerate_ball_census, bounds, order="random") is None
    and check_raises(ValueError, enumerate_ball_census, bounds, order=1) is None
    and check_raises(TypeError, enumerate_ball_census, bounds,
                     freeze_for_work63=1) is None
    and check_raises(TypeError, next_vertex_bound_raw_upper_estimate, object()) is None,
    "A7 wrong bounds, order, freeze flag, and estimate inputs are rejected",
)

section("B. Complete lexicographic census and independent carrier oracle")

work61_calls = []
real_work61_recognizer = BC.recognize_b3


def recording_work61_recognizer(complex_):
    answer = real_work61_recognizer(complex_)
    work61_calls.append((complex_.serialize(), answer))
    return answer


with mock.patch.object(
    BC,
    "recognize_b3",
    side_effect=recording_work61_recognizer,
):
    lex = enumerate_ball_census(bounds, order="lex", freeze_for_work63=True)
check(
    lex.canonical_digest == FROZEN_WORK62_DIGEST
    and lex.frozen_for_work63
    and lex.payload_verifies()
    and lex.is_frozen_work62_universe(),
    "B1 the complete lex census matches the frozen digest",
)
check(
    independent_digest(bounds, lex.carriers, lex.records)
    == lex.canonical_digest
    == FROZEN_WORK62_DIGEST,
    "B2 an independently serialized SHA-256 payload reproduces the frozen digest",
)
expected_statistics = {
    "raw_carrier_subsets": 31,
    "unused_vertex_pruned": 5,
    "carrier_isomorphism_duplicates": 22,
    "canonical_carrier_candidates": 4,
    "triangle_incidence_pruned": 0,
    "local_gate_pruned": 0,
    "local_manifold_carriers": 4,
    "recognized_nonballs": 0,
    "recognized_balls": 4,
    "recognizer_disagreements": 0,
    "raw_label_assignments": 10_000,
    "label_isomorphism_duplicates": 8_530,
    "coefficient_bound_pruned": 0,
    "retained_labelled_balls": 1_470,
}
check(
    dict(lex.statistics) == expected_statistics,
    "B3 every enumeration and pruning count is exact",
    dict(lex.statistics),
)
check(
    len(lex.carriers) == 4
    and tuple(carrier.tetrahedron_count for carrier in lex.carriers) == (1, 2, 3, 4)
    and tuple(carrier.vertices for carrier in lex.carriers) == (4, 5, 5, 5),
    "B4 the four unlabelled carriers attain every tetrahedron count 1 through 4",
)
check(
    tuple(carrier.boundary_triangle_count for carrier in lex.carriers)
    == (4, 6, 6, 4)
    and all(carrier.local_kind == "3_manifold_with_boundary"
            for carrier in lex.carriers),
    "B5 exact boundary counts and local kinds are retained",
)
check(
    all(carrier.recognized_b3 and carrier.direct_backend_b3
        for carrier in lex.carriers)
    and len(work61_calls) == 8
    and all(answer is True for _, answer in work61_calls)
    and Counter(serialization for serialization, _ in work61_calls)
    == Counter({
        AbstractSimplicial3.from_tetrahedra(carrier.tetrahedra).serialize(): 2
        for carrier in lex.carriers
    }),
    "B6 Work-61 retains and payload-replays exactly the four canonical B3 carriers",
)

oracle_statistics, raw_balls, independent_carriers = independent_carrier_oracle()
check(
    oracle_statistics.get("raw") == 31
    and oracle_statistics.get("unused") == 5
    and oracle_statistics.get("incidence", 0) == 0
    and oracle_statistics.get("local", 0) == 0
    and oracle_statistics.get("nonball", 0) == 0
    and oracle_statistics.get("ball") == len(raw_balls) == 26,
    "B7 a separate raw loop independently recounts every prune and all 26 raw balls",
)
check(
    len(independent_carriers) == 4
    and all(
        sum(graph_isomorphic(record.tetrahedra, candidate)
            for candidate in independent_carriers) == 1
        for record in lex.carriers
    )
    and all(
        sum(graph_isomorphic(record.tetrahedra, candidate)
            for record in lex.carriers) == 1
        for candidate in independent_carriers
    ),
    "B8 the four canonical carriers biject with the NetworkX oracle classes",
)
check(
    all(
        (BC._canonical_unlabelled(left) == BC._canonical_unlabelled(right))
        is graph_isomorphic(left, right)
        for left in raw_balls
        for right in raw_balls
    ),
    "B9 exhaustive pair comparison proves unlabelled-key iff NetworkX isomorphism",
)
module_tree = ast.parse(Path(BC.__file__).read_text())
imported_modules = {
    node.module
    for node in ast.walk(module_tree)
    if isinstance(node, ast.ImportFrom) and node.module is not None
} | {
    alias.name
    for node in ast.walk(module_tree)
    if isinstance(node, ast.Import)
    for alias in node.names
}
check(
    not ({"apoly.completeness", "completeness", "networkx", "ball_kernel"}
         & imported_modules)
    and not hasattr(BC, "explore_ball_graph")
    and not hasattr(BC, "enum_moves"),
    "B10 the census source imports no seed graph, move enumerator, or connectivity layer",
)

section("C. Reverse recount, label isomorphism, and brute sub-bound")

reverse = enumerate_ball_census(bounds, order="reverse")
check(
    reverse.canonical_digest == lex.canonical_digest
    and reverse.carriers == lex.carriers
    and reverse.records == lex.records
    and reverse.payload_verifies()
    and not reverse.is_frozen_work62_universe(),
    "C1 reverse carrier and label enumeration reproduces the literal census",
)
check(
    dict(reverse.statistics) == expected_statistics,
    "C2 every reverse-order pruning count agrees",
)

distribution = Counter(record.tetrahedron_count for record in lex.records)
check(
    distribution == {1: 70, 2: 525, 3: 525, 4: 350},
    "C3 labelled isomorphism classes have the exact orbit distribution",
    dict(distribution),
)

automorphism_sizes = []
burnside_distribution = {}
labelled_key_is_complete = True
for carrier in lex.carriers:
    automorphisms = carrier_automorphisms(carrier.tetrahedra)
    automorphism_sizes.append(len(automorphisms))
    burnside_distribution[carrier.tetrahedron_count] = sum(
        len(bounds.alphabet) ** permutation_cycle_count(permutation)
        for permutation in automorphisms
    ) // len(automorphisms)
    orbit_to_keys = {}
    key_to_orbits = {}
    generated_keys = set()
    for labels in itertools.product(
        range(len(bounds.alphabet)),
        repeat=carrier.vertices,
    ):
        orbit = independent_label_orbit_key(labels, automorphisms)
        key = canonical_labelled_key(carrier.tetrahedra, labels)
        orbit_to_keys.setdefault(orbit, set()).add(key)
        key_to_orbits.setdefault(key, set()).add(orbit)
        generated_keys.add(key)
    stored_keys = {
        record.canonical_key
        for record in lex.records
        if BC._canonical_unlabelled(record.tetrahedra) == carrier.tetrahedra
    }
    labelled_key_is_complete = labelled_key_is_complete and (
        all(len(keys) == 1 for keys in orbit_to_keys.values())
        and all(len(orbits) == 1 for orbits in key_to_orbits.values())
        and generated_keys == stored_keys
    )
check(
    tuple(automorphism_sizes) == (24, 12, 12, 24)
    and burnside_distribution == {1: 70, 2: 525, 3: 525, 4: 350}
    and 10_000 - sum(burnside_distribution.values()) == 8_530,
    "C4 independent automorphism groups and Burnside recount all labelled orbits",
)
check(
    labelled_key_is_complete,
    "C5 on all 10,000 assignments, labelled-key equality iff automorphism orbit",
)

samples = tuple(
    next(
        record
        for record in lex.records
        if BC._canonical_unlabelled(record.tetrahedra) == carrier.tetrahedra
    )
    for carrier in lex.carriers
)
check(
    all(
        relabel_labelled_key(
            record.tetrahedra,
            record.canonical_key[0],
            permutation,
        ) == record.canonical_key
        for record in samples
        for permutation in itertools.permutations(range(record.vertices))
    ),
    "C6 every vertex relabelling preserves one sample from each carrier class",
)
check(
    check_raises(ValueError, canonical_labelled_key,
                 ((0, 1, 2, 3),), (0, 1, 2)) is None
    and check_raises(ValueError, canonical_labelled_key,
                     ((0, 1, 2, 3),), (0, 1, 2, True)) is None
    and check_raises(ValueError, canonical_labelled_key,
                     ((0, 1, 2, 3),), (0, 1, 2, 3.0)) is None
    and check_raises(ValueError, canonical_labelled_key,
                     ((0, 1, 2, True),), (0, 1, 2, 3)) is None
    and check_raises(ValueError, canonical_labelled_key,
                     ((0, 1, 2, 3), (3, 2, 1, 0)), (0, 1, 2, 3)) is None
    and check_raises(ValueError, relabel_labelled_key,
                     ((0, 1, 2, 3),), (0, 1, 2, 3), (False, 1, 2, 3)) is None
    and check_raises(ValueError, relabel_labelled_key,
                     ((0, 1, 2, 3),), (0, 1, 2, 3), (0.0, 1, 2, 3)) is None
    and check_raises(ValueError, relabel_labelled_key,
                     ((0, 1, 2, 3),), (0, 1, 2, 3), (0, 0, 2, 3)) is None,
    "C7 duplicate/Boolean/float labels, facets, and permutations fail closed",
)

sub_bounds = replace(
    bounds,
    max_vertices=4,
    max_tetrahedra=1,
    max_raw_carrier_candidates=10,
    max_raw_label_assignments=1_000,
)
sub = enumerate_ball_census(sub_bounds)
filtered = tuple(record for record in lex.records if record.vertices == 4)
check(
    len(sub.carriers) == 1 and len(sub.records) == len(filtered) == 70,
    "C8 the preregistered four-vertex sub-bound has exactly 70 labelled balls",
)
check(
    {record.canonical_key for record in sub.records}
    == {record.canonical_key for record in filtered},
    "C9 a fresh brute-force sub-bound recount equals the filtered full census",
)
check(
    check_raises(ValueError, enumerate_ball_census, sub_bounds,
                 freeze_for_work63=True) is None,
    "C10 altered bounds cannot be mislabeled as the frozen Work-63 universe",
)

section("D. Exact signed signatures and Phi fibres")

check(
    len(lex.signature_fibers()) == len(lex.phi_fibers()) == 298,
    "D1 the census has 298 exact signed-signature/Phi fibres",
)

independent_values = {
    record.canonical_key: independent_semantics(record) for record in lex.records
}
independent_signature_fibers = {}
independent_phi_fibers = {}
for canonical_key, (signature_key, phi_key, _, _) in independent_values.items():
    independent_signature_fibers.setdefault(signature_key, set()).add(canonical_key)
    independent_phi_fibers.setdefault(phi_key, set()).add(canonical_key)
check(
    all(
        independent_values[record.canonical_key]
        == (
            record.signature_key,
            record.phi_key,
            record.coefficient_l1,
            record.boundary_triangle_count,
        )
        for record in lex.records
    ),
    "D2 raw boundary faces independently reconstruct all 1,470 semantic records",
)
check(
    len(independent_signature_fibers) == len(independent_phi_fibers) == 298
    and set(map(frozenset, independent_signature_fibers.values()))
    == set(map(frozenset, independent_phi_fibers.values()))
    and max(map(len, independent_phi_fibers.values())) == 366,
    "D3 the independent semantics reproduce all 298 fibres and maximum 366",
)
check(
    signature_partition(lex) == phi_partition(lex)
    == set(map(frozenset, independent_phi_fibers.values())),
    "D4 stored signature/Phi partitions equal the independent partition",
)
check(
    max(map(len, lex.phi_fibers().values())) == 366,
    "D5 the largest exact Phi fibre has 366 isomorphism classes",
)
zero_key = ()
check(
    len(lex.phi_fibers()[zero_key])
    == len(independent_phi_fibers[zero_key])
    == 366,
    "D6 the largest fibre is exactly the independently reconstructed Phi=0",
)
check(
    max(record.coefficient_l1 for record in lex.records) == 6
    and all(record.coefficient_l1 <= bounds.max_coefficient_l1
            for record in lex.records),
    "D7 the coefficient-l1 boundary six is attained and never exceeded",
)
check(
    any(coefficient < 0
        for record in lex.records
    for _, coefficient in record.signature_key)
    and any(record.signature_key == () for record in lex.records),
    "D8 negative signed coefficients and complete cancellations both occur",
)
check(
    all((record.signature_key == ()) is (record.phi_key == ())
        for record in lex.records)
    and all(coefficient != 0
            for record in lex.records
            for _, coefficient in record.signature_key)
    and all(coefficient != 0
            for record in lex.records
            for _, coefficient in record.phi_key),
    "D9 zero is encoded only by an empty sparse tuple, never an explicit term",
)
check(
    any(len({record.tetrahedron_count for record in fiber}) > 1
        for fiber in lex.phi_fibers().values()),
    "D10 at least one exact Phi fibre crosses distinct carrier sizes",
)

nonzero_index, nonzero_record = next(
    (index, record)
    for index, record in enumerate(lex.records)
    if record.signature_key
)
semantic_forgery_record = replace(
    nonzero_record,
    signature_key=(),
    phi_key=(),
    coefficient_l1=0,
)
semantic_forgery_records = list(lex.records)
semantic_forgery_records[nonzero_index] = semantic_forgery_record
semantic_forgery = replace(lex, records=tuple(semantic_forgery_records))
semantic_forgery = replace(
    semantic_forgery,
    canonical_digest=BC.census_digest(
        semantic_forgery.bounds,
        semantic_forgery.carriers,
        semantic_forgery.records,
    ),
)
explicit_zero_record = replace(
    nonzero_record,
    signature_key=(((('a', 1),), 0),),
    phi_key=(((1, 0), 0),),
    coefficient_l1=0,
)
explicit_zero_records = list(lex.records)
explicit_zero_records[nonzero_index] = explicit_zero_record
explicit_zero_forgery = replace(lex, records=tuple(explicit_zero_records))
explicit_zero_forgery = replace(
    explicit_zero_forgery,
    canonical_digest=BC.census_digest(
        explicit_zero_forgery.bounds,
        explicit_zero_forgery.carriers,
        explicit_zero_forgery.records,
    ),
)
check(
    not semantic_forgery.payload_verifies()
    and not explicit_zero_forgery.payload_verifies(),
    "D11 self-hashed semantic replacement and explicit-zero encodings fail replay",
)
check(
    max(value[2] for value in independent_values.values()) == 6
    and not any(value[2] > bounds.max_coefficient_l1
                for value in independent_values.values())
    and lex.statistic("coefficient_bound_pruned") == 0,
    "D12 independent coefficients prove the recorded coefficient-prune count zero",
)

section("E. Boundary attainment, ceilings, and frozen handoff")

check(
    any(record.vertices == bounds.max_vertices for record in lex.records)
    and any(record.tetrahedron_count == bounds.max_tetrahedra
            for record in lex.records)
    and any(set(record.label_tokens) == set(bounds.alphabet)
            for record in lex.records),
    "E1 vertex, tetrahedron, and full-alphabet boundaries are all attained",
)
check(
    lex.measured_peak_bytes < bounds.memory_ceiling_bytes
    and reverse.measured_peak_bytes < bounds.memory_ceiling_bytes,
    "E2 both enumeration orders remain below the 256 MiB ceiling",
    (lex.measured_peak_bytes, reverse.measured_peak_bytes),
)

carrier_stop = replace(bounds, max_raw_carrier_candidates=30)
label_stop = replace(bounds, max_raw_label_assignments=1)
memory_stop = replace(bounds, memory_ceiling_bytes=1)
with mock.patch.object(BC, "BallCensus", wraps=BC.BallCensus) as census_constructor:
    carrier_aborted = (
        check_raises(RuntimeError, enumerate_ball_census, carrier_stop) is None
    )
    label_aborted = (
        check_raises(RuntimeError, enumerate_ball_census, label_stop) is None
    )
    reverse_label_aborted = (
        check_raises(
            RuntimeError,
            enumerate_ball_census,
            label_stop,
            order="reverse",
        ) is None
    )
    memory_aborted = (
        check_raises(MemoryError, enumerate_ball_census, memory_stop) is None
    )
    partial_constructor_calls = census_constructor.call_count
check(
    carrier_aborted and label_aborted and reverse_label_aborted,
    "E3 carrier and both lex/reverse label stops abort at their exact ceilings",
)
check(
    memory_aborted and partial_constructor_calls == 0,
    "E4 no stop or memory failure reaches the BallCensus result constructor",
)
check(
    lex.statistic("recognizer_disagreements") == 0
    and lex.statistic("coefficient_bound_pruned") == 0
    and lex.statistic("retained_labelled_balls") == len(lex.records),
    "E5 zero-valued pruning/disagreement rules remain explicitly recorded",
)
check(
    check_raises(KeyError, lex.statistic, "connectivity_components") is None,
    "E6 no connectivity result has been inspected or stored before the freeze",
)
check(
    lex.canonical_digest == FROZEN_WORK62_DIGEST
    and next_vertex_bound_raw_upper_estimate(bounds) == 30_312_500,
    "E7 Work 63 receives exactly this digest and no post-connectivity bound change",
)
check(
    not replace(lex, canonical_digest="0" * 64).payload_verifies()
    and not replace(lex, records=lex.records[:-1]).payload_verifies(),
    "E8 digest and record deletion forgeries fail the frozen-payload verifier",
)

forged_carrier = replace(
    lex.carriers[0],
    vertices=999,
    tetrahedron_count=999,
    local_kind="forged",
)
forged_record = replace(
    lex.records[0],
    coefficient_l1=0,
    boundary_triangle_count=999,
)
forged_statistics = tuple(
    sorted(
        (name, 999 if name == "raw_carrier_subsets" else value)
        for name, value in lex.statistics
    )
)
metadata_forgeries = (
    replace(lex, carriers=(forged_carrier, *lex.carriers[1:])),
    replace(lex, records=(forged_record, *lex.records[1:])),
    replace(lex, statistics=forged_statistics),
    replace(lex, measured_peak_bytes=0),
)
check(
    all(
        not forged.payload_verifies()
        and not forged.is_frozen_work62_universe()
        for forged in metadata_forgeries
    ),
    "E9 digest-excluded carrier, record, statistic, and resource forgeries fail replay",
)
malformed_statistics = (
    replace(lex, statistics=lex.statistics[:-1]),
    replace(lex, statistics=lex.statistics + (lex.statistics[-1],)),
    replace(
        lex,
        statistics=tuple(
            (name, False if name == "recognized_balls" else value)
            for name, value in lex.statistics
        ),
    ),
)
check(
    all(not forged.payload_verifies() for forged in malformed_statistics),
    "E10 missing, duplicate, and Boolean-valued pruning counters fail closed",
)
sub_payload_with_frozen_digest = replace(
    sub,
    canonical_digest=lex.canonical_digest,
    frozen_for_work63=True,
)
check(
    not sub_payload_with_frozen_digest.payload_verifies()
    and not sub_payload_with_frozen_digest.is_frozen_work62_universe(),
    "E11 a sub-bound payload cannot be spliced to the frozen digest or handoff flag",
)

EXPECTED_CHECKS = 50
if PASSED != EXPECTED_CHECKS:
    raise AssertionError(f"check-count drift: {PASSED} != {EXPECTED_CHECKS}")
print(f"\nexp77 summary: {PASSED}/{EXPECTED_CHECKS} checks passed")
print(f"Frozen Work-63 universe: {len(lex.records)} labelled balls, digest {lex.canonical_digest}")
print("This complete finite census makes no connectivity or global-enumeration claim.")
