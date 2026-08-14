"""Experiment 81 -- exact geometry, Newton/tropical, and circuit complexity.

This Work-66 driver has two scopes:

* the unbounded family ``p_n=prod_i(1+x_i)``, whose literal signed-monomial
  coefficient ``l1`` is ``2^n`` and whose displayed shared/factored binary DAG
  has ``2n-1`` operation nodes for ``n>0``;
* the complete frozen Work-62 ``n in {4,5}`` panel, with exact semantic-fibre
  Pareto frontiers and every acyclic boundary Morse matching exhausted.

All arithmetic is integral/rational.  The experiment retains explicit
counterexamples to both naive directions of a Morse-critical/circuit bound.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import replace
from fractions import Fraction
import itertools
import math
from pathlib import Path
import subprocess
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from apoly.ball_census import (  # noqa: E402
    FROZEN_WORK62_DIGEST,
    enumerate_ball_census,
)
from apoly.complexity import (  # noqa: E402
    DECLARED_VERTEX_COUNTS,
    PARETO_COORDINATES,
    alternative_carrier_presentations,
    build_frozen_pareto_panel,
    build_morse_circuit_panel,
    coefficient_l1,
    cube_family_report,
    cube_tropical_factorized_value,
    cube_tropical_polynomial,
    dominates,
    factored_cube_dag,
    failed_bound_counterexamples,
    geometry_metrics,
    phi_key_expression,
    product_one_plus,
    shared_polynomial_dag,
)
from apoly.circuit import eval_circuit  # noqa: E402
from apoly.core import ArithComplex, Mono, make_vars  # noqa: E402
from apoly.morse import (  # noqa: E402
    algebraic_morse_transfer,
    arithmetic_cocycle,
    cellular_boundary,
    enumerate_acyclic_matchings,
    is_acyclic_matching,
)
from apoly.newton import (  # noqa: E402
    ExactTropicalPolynomial,
    cube_normal_fan,
    cube_segment_summands,
    cube_vertices,
    decomposition_matches,
    exact_tropical_polynomial,
    lattice_width,
    support_points,
    var_order,
)
from apoly.tropical import minkowski_indecomposable_2d  # noqa: E402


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


def boundary_triangles(tetrahedra):
    incidence = Counter(
        tuple(sorted(face))
        for tetrahedron in tetrahedra
        for face in itertools.combinations(tetrahedron, 3)
    )
    return tuple(sorted(face for face, count in incidence.items() if count == 1))


def unit_surface(tetrahedra):
    boundary = boundary_triangles(tetrahedra)
    vertices = sorted({vertex for face in boundary for vertex in face})
    complex_ = ArithComplex(
        {vertex: 1 for vertex in vertices},
        list(boundary),
        "independent unit-labelled Work-66 surface",
    )
    return cellular_boundary(complex_)


print("Experiment 81 -- exact geometry, Newton/tropical, and circuit complexity")


section("A. Parametric flat-face versus shared-DAG separation")

family = tuple(cube_family_report(n) for n in range(9))
check(
    all(row.coefficient_l1 == len(row.support) == 2 ** row.n for row in family),
    "A1 p_n has exactly 2^n unit coefficients and coefficient-l1=2^n",
)
check(
    all(row.support == cube_vertices(row.n)
        and row.newton_vertices == cube_vertices(row.n) for row in family),
    "A2 support and exact Newton vertices are literally the Boolean cube",
)
check(
    all(
        row.factored_circuit.operation_size
        == (0 if row.n == 0 else 2 * row.n - 1)
        and row.factored_circuit.n_add == row.n
        and row.factored_circuit.n_mul == max(0, row.n - 1)
        for row in family
    ),
    "A3 the displayed binary factored DAG has n adds and n-1 multiplies",
)
check(
    all(
        row.expanded_circuit.operation_size
        == (1 if row.n == 0 else 2 ** row.n)
        for row in family
    ),
    "A4 canonical expanded circuit size follows the 2^n support",
)
check(
    all(
        row.factored_circuit.operation_size < row.flat_active_face_lower_bound
        for row in family if row.n >= 3
    ),
    "A5 the concrete n=3..8 rows already exhibit the exponential separation",
)
check(
    all(row.verifies() for row in family),
    "A6 every immutable family report replays from its exact definitions",
)

for row in family:
    expected_summands = cube_segment_summands(row.n)
    if row.minkowski_summands != expected_summands:
        raise AssertionError("coordinate-segment decomposition drift")
check(
    all(
        decomposition_matches(
            row.newton_vertices, row.minkowski_summands, ambient_dim=row.n
        )
        for row in family
    ),
    "A7 [0,1]^n is exactly the Minkowski sum of n coordinate segments",
)
check(
    all(row.coordinate_widths == (1,) * row.n for row in family),
    "A8 all coordinate lattice widths of the Newton cube are exactly one",
)
directions = ((2, -3, 0, 5), (-1, -1, -1, -1), (7, 0, 0, 0))
check(
    all(
        lattice_width(cube_vertices(4), direction, ambient_dim=4)
        == sum(abs(value) for value in direction)
        for direction in directions
    ),
    "A9 arbitrary integral cube width is sum_i |u_i|",
)

check(
    all(
        row.normal_fan_cones == 3 ** row.n
        and row.maximal_normal_cones == 2 ** row.n
        and row.tropical_terms == 2 ** row.n
        and row.factorized_tropical_summands == row.n
        for row in family
    ),
    "A10 the full fan/support see 3^n/2^n while decompositions use n factors",
)
fan4 = cube_normal_fan(4)
face_distribution = Counter(cone.face_dimension for cone in fan4)
check(
    face_distribution
    == Counter({dimension: math.comb(4, dimension) * 2 ** (4 - dimension)
                for dimension in range(5)}),
    "A11 the complete cube normal fan has the exact face/cone distribution",
    face_distribution,
)

tropical4 = cube_tropical_polynomial(4)
weights = (
    (Fraction(1, 2), -3, 2, Fraction(-5, 7)),
    (-4, -3, -2, -1),
    (0, 0, 0, 0),
)
check(
    all(
        tropical4.evaluate(weight) == cube_tropical_factorized_value(weight)
        == sum(min(Fraction(0), Fraction(value)) for value in weight)
        for weight in weights
    ),
    "A12 exact tropical expansion equals sum_i min(0,w_i)",
)
fan3 = cube_normal_fan(3)
normal_faces_match = True
for cone in fan3:
    weight = tuple(1 if state == -1 else -1 if state == 1 else 0
                   for state in cone.face_state)
    expected = tuple(
        point for point in cube_vertices(3)
        if all(state == 0 or point[index] == (1 if state == 1 else 0)
               for index, state in enumerate(cone.face_state))
    )
    normal_faces_match &= tropical4.__class__(
        ("x0", "x1", "x2"), cube_vertices(3)
    ).active_set(weight) == expected
check(
    normal_faces_match,
    "A13 every one of the 27 normal cones selects its exact cube face",
)

expanded, variables = product_one_plus(5)
permuted_order = tuple(reversed(variables))
check(
    set(support_points(expanded, permuted_order))
    == {tuple(reversed(point)) for point in support_points(expanded, variables)},
    "A14 variable permutation transports every exponent coordinate exactly",
)
check(
    factored_cube_dag(5).readers()
    and family[5].factored_circuit.maximum_fanout == 5
    and family[5].factored_circuit.sharing_excess == 4,
    "A15 the single constant-one leaf is genuinely shared across five factors",
)

a, b = make_vars(("a", "b"))
zero_signature = {Mono.from_iter(((a, 1),)): 1,
                  Mono.from_iter(((b, 7),)): 0}
check(
    var_order(zero_signature) == (a,)
    and support_points(zero_signature, (a, b)) == [(1, 0)]
    and exact_tropical_polynomial(zero_signature, (a, b)).support == ((1, 0),),
    "A16 an explicit zero coefficient is absent from Newton/tropical support",
)
check_raises(TypeError, support_points,
             {Mono.from_iter(((a, 1),)): 1.0}, (a,))
check(True, "A17 floating signature coefficients fail closed")
check_raises(ValueError, lattice_width, cube_vertices(2), (0, 0), ambient_dim=2)
check(True, "A18 the zero lattice direction is rejected")
check_raises(TypeError, tropical4.evaluate, (0, 0, 0, 0.5))
check(True, "A19 floating tropical weights are rejected")
check(
    not decomposition_matches(
        cube_vertices(2), (((0, 0), (1, 0)),), ambient_dim=2
    )
    and minkowski_indecomposable_2d(((0, 0), (1, 0), (0, 1))),
    "A20 a missing cube summand fails while the unit simplex control is indecomposable",
)
forged_family = replace(family[4], coefficient_l1=999)
check(
    not forged_family.verifies()
    and not replace(
        ExactTropicalPolynomial(("x",), ((0,), (1,))),
        support=((0,), (0,)),
    ).verifies(),
    "A21 forged family and malformed tropical records fail replay",
)
check_raises(TypeError, product_one_plus, True)
check_raises(ValueError, product_one_plus, 2, names=("x", "x"))
check(True, "A22 Boolean dimensions and repeated variable names fail closed")
check_raises(ValueError, coefficient_l1, expanded, (variables[0], variables[0]))
check_raises(TypeError, coefficient_l1, 1.0, ())
check(
    not replace(
        family[4], coefficient_l1=float(family[4].coefficient_l1)
    ).verifies(),
    "A23 duplicate coordinates, floats, and numerically equal forged fields fail closed",
)


section("B. Complete frozen Work-62 geometry and Pareto panel")

census = enumerate_ball_census(freeze_for_work63=True)
pareto = build_frozen_pareto_panel(census)
check(
    census.canonical_digest == FROZEN_WORK62_DIGEST
    and census.is_frozen_work62_universe()
    and len(census.records) == len(pareto.metrics) == 1470,
    "B1 the input is exactly the complete frozen 1,470-record Work-62 universe",
)
check(
    pareto.declared_vertex_counts == DECLARED_VERTEX_COUNTS == (4, 5)
    and len(PARETO_COORDINATES) == 8,
    "B2 the Pareto problem declares n in {4,5} and all eight coordinates",
)
check(
    all(metric.verifies(record)
        for metric, record in zip(pareto.metrics, census.records)),
    "B3 every geometry row replays directly from its labelled carrier",
)
f_vectors = {
    record.tetrahedron_count: metric.cell_counts
    for record, metric in zip(census.records, pareto.metrics)
}
check(
    f_vectors == {
        1: (4, 6, 4, 1),
        2: (5, 9, 7, 2),
        3: (5, 10, 9, 3),
        4: (5, 10, 10, 4),
    },
    "B4 the four complete-carrier f-vectors are exact",
    f_vectors,
)
check(
    all(
        metric.total_faces == metric.cell_counts[2]
        and metric.total_cells == sum(metric.cell_counts)
        and metric.active_boundary_faces + metric.zero_scaffolding
        == metric.boundary_faces
        for metric in pareto.metrics
    ),
    "B5 total faces/cells and zero-scaffolding conservation hold on every row",
)
check(
    Counter(metric.maximum_face_valence for metric in pareto.metrics)
    == Counter({3: 1470})
    and Counter(metric.maximum_vertex_valence for metric in pareto.metrics)
    == Counter({4: 1400, 3: 70}),
    "B6 maximum face valence is three; one-skeleton valence is retained separately",
)
check(
    all(record.coefficient_l1 <= metric.active_boundary_faces
        for record, metric in zip(census.records, pareto.metrics)),
    "B7 signed cancellation never violates the literal active-face l1 bound",
)
check(
    pareto.phi_fibers == 298
    and pareto.frontier_metric_classes == 298
    and pareto.frontier_presentations == 336
    and len(pareto.vertex_slice_frontiers) == 349,
    "B8 exact Pareto totals are 298 fibres/classes, 336 presentations, 349 n-slices",
)
check(
    all(len(frontier) == 1 for _, frontier in pareto.fiber_frontiers)
    and len(pareto.metrics) - pareto.frontier_presentations == 1134,
    "B9 every fibre has one nondominated metric vector and 1,134 rows are dominated",
)

# Independent all-pairs dominance oracle on metric vectors, with no call to
# ``dominates`` or ``pareto_classes``.
by_phi = defaultdict(list)
for metric in pareto.metrics:
    by_phi[metric.phi_key].append(metric)
independent_frontiers = {}
for phi_key, values in by_phi.items():
    vectors = sorted({value.pareto_vector for value in values})
    independent_frontiers[phi_key] = tuple(
        vector for vector in vectors
        if not any(
            other != vector
            and all(left <= right for left, right in zip(other, vector))
            and any(left < right for left, right in zip(other, vector))
            for other in vectors
        )
    )
production_frontiers = {
    phi_key: tuple(metric_class.vector for metric_class in frontier)
    for phi_key, frontier in pareto.fiber_frontiers
}
check(
    independent_frontiers == production_frontiers,
    "B10 independent exhaustive all-pairs dominance reproduces every frontier",
)

left, right = alternative_carrier_presentations(pareto)
check(
    left.phi_key == right.phi_key == (((0, 0), -4),)
    and left.cell_counts == (4, 6, 4, 1)
    and right.cell_counts == (5, 10, 10, 4)
    and dominates(left, right)
    and not dominates(right, left),
    "B11 equal-Phi alternative carrier presentations retain a strict dominator",
)
zero_frontier = next(frontier for phi_key, frontier in pareto.fiber_frontiers
                     if not phi_key)
check(
    zero_frontier[0].vector == (4, 4, 0, 3, 4, 6, 4, 1)
    and len(zero_frontier[0].member_keys) == 1,
    "B12 the zero-polynomial fibre has its literal unique frontier class",
)

sample = census.records[321]
permutation = tuple(reversed(range(sample.vertices)))
mapping = dict(enumerate(permutation))
permuted_labels = [None] * sample.vertices
for old, new in mapping.items():
    permuted_labels[new] = sample.label_tokens[old]
permuted_record = replace(
    sample,
    tetrahedra=tuple(sorted(tuple(sorted(mapping[v] for v in tet))
                              for tet in sample.tetrahedra)),
    label_tokens=tuple(permuted_labels),
)
sample_metrics = geometry_metrics(sample)
permuted_metrics = geometry_metrics(permuted_record)
check(
    sample_metrics.pareto_vector == permuted_metrics.pareto_vector
    and sample_metrics.active_boundary_faces == permuted_metrics.active_boundary_faces,
    "B13 a carrier vertex permutation preserves all numerical geometry metrics",
)
swapped_record = replace(
    sample,
    label_tokens=tuple("b" if token == "a" else "a" if token == "b" else token
                       for token in sample.label_tokens),
)
swapped_metrics = geometry_metrics(swapped_record)
check(
    sample_metrics.pareto_vector == swapped_metrics.pareto_vector,
    "B14 swapping variables a and b preserves presentation geometry",
)
forged_metric = replace(sample_metrics, total_faces=999)
check(
    not forged_metric.verifies(sample)
    and not dominates(sample_metrics, sample_metrics),
    "B15 forged metrics fail replay and Pareto dominance is strict",
)
check_raises(TypeError, dominates, sample_metrics, (1, 2, 3))
check(True, "B16 malformed dominance operands fail closed")
float_metric = replace(
    pareto.metrics[0], total_faces=float(pareto.metrics[0].total_faces)
)
forged_pareto = replace(
    pareto, metrics=(float_metric,) + pareto.metrics[1:]
)
check(
    pareto.verifies(census)
    and not float_metric.verifies(census.records[0])
    and not forged_pareto.verifies(census),
    "B17 complete panel replay rejects numerically equal floating forgeries",
)


section("C. Exhaustive decorated Morse minima and failed circuit bounds")

morse_panel = build_morse_circuit_panel(census)
expected_catalogues = (
    ((4, 6, 4), 5097, 4333, 764),
    ((5, 9, 6), 277928, 234732, 43196),
    ((5, 9, 6), 277928, 234732, 43196),
    ((4, 6, 4), 5097, 4333, 764),
)
check(
    tuple((cells, total, acyclic, cyclic)
          for _, cells, total, acyclic, cyclic in morse_panel.catalogue_summaries)
    == expected_catalogues,
    "C1 every matching on all four carrier boundaries is exhaustively classified",
)
check(
    len(morse_panel.comparisons) == 1470
    and {comparison.canonical_key for comparison in morse_panel.comparisons}
    == {record.canonical_key for record in census.records},
    "C2 the Morse/circuit comparison covers every labelled presentation exactly once",
)
check(
    Counter(comparison.minimum_relative_critical_cells
            for comparison in morse_panel.comparisons)
    == Counter({2: 500, 4: 200, 6: 160, 8: 210, 12: 400}),
    "C3 exact minimum relative critical-cell distribution is frozen",
)
check(
    Counter(comparison.minimum_relative_decorated_faces
            for comparison in morse_panel.comparisons)
    == Counter({0: 300, 1: 200, 2: 200, 3: 160, 4: 210, 6: 400}),
    "C4 exact relative decorated-critical-face distribution is frozen",
)
check(
    Counter(comparison.minimum_transferred_decorated_faces
            for comparison in morse_panel.comparisons)
    == Counter({0: 366, 1: 1104}),
    "C5 unrestricted transfer leaves zero/one decorated face according to Phi=0/nonzero",
)
check(
    all(
        comparison.relative_acyclic_matchings
        <= comparison.relative_enumerated_matchings
        <= comparison.unrestricted_enumerated_matchings
        and comparison.minimum_relative_decorated_faces == comparison.active_faces
        and all(sum(vector) == comparison.minimum_relative_critical_cells
                for vector in comparison.relative_critical_vectors)
        for comparison in morse_panel.comparisons
    ),
    "C6 every per-record minimum and enumeration conservation law replays",
)
check(
    Counter(comparison.shared_circuit_operations
            for comparison in morse_panel.comparisons)
    == Counter({0: 526, 1: 188, 2: 276, 3: 116, 4: 228,
                5: 96, 6: 34, 7: 4, 8: 2})
    and Counter(comparison.shared_explicit_copy_operations
                for comparison in morse_panel.comparisons)
    == Counter({0: 526, 1: 168, 2: 116, 3: 144, 4: 68, 5: 72,
                6: 88, 7: 114, 8: 42, 9: 50, 10: 22, 11: 24,
                12: 16, 13: 8, 14: 10, 17: 2})
    and all(
        comparison.shared_explicit_copy_operations
        == comparison.shared_circuit_operations
        + comparison.shared_circuit_excess_fanout
        for comparison in morse_panel.comparisons
    ),
    "C7 implicit-fanout and explicit-copy DAG operation counts are exact",
)
check(
    all(
        sp.expand(eval_circuit(shared_polynomial_dag(phi_key))
                  - phi_key_expression(phi_key)) == 0
        for phi_key in census.phi_fibers()
    ),
    "C8 every distinct shared DAG evaluates to its exact sparse Phi key",
)

# Reverse traversal on one representative of each boundary type yields the
# identical canonical mask catalogue, independently of the Work-66 panel run.
representatives = (census.carriers[0], census.carriers[1])
reverse_recounts = []
for carrier in representatives:
    cb = unit_surface(carrier.tetrahedra)
    lex = enumerate_acyclic_matchings(cb, order="lex")
    reverse = enumerate_acyclic_matchings(cb, order="reverse")
    reverse_recounts.append(lex == reverse and lex.verifies(cb))
check(
    all(reverse_recounts),
    "C9 lexicographic and reverse exhaustive traversals give identical catalogues",
)

tet_cb = unit_surface(census.carriers[0].tetrahedra)
tet_catalogue = enumerate_acyclic_matchings(tet_cb)
forged_catalogue = replace(
    tet_catalogue,
    enumerated_matchings=tet_catalogue.enumerated_matchings + 1,
)
maximum_pairs = max(mask.bit_count() for mask in tet_catalogue.acyclic_masks)
nonoptimal_masks = tuple(
    mask for mask in tet_catalogue.acyclic_masks
    if mask.bit_count() < maximum_pairs
)
omitted_optima = replace(
    tet_catalogue,
    acyclic_masks=nonoptimal_masks,
    cyclic_matchings=tet_catalogue.enumerated_matchings - len(nonoptimal_masks),
)
floating_catalogue = replace(
    tet_catalogue,
    cell_counts=tuple(float(value) for value in tet_catalogue.cell_counts),
)
check_raises(ValueError, omitted_optima.profile, tet_cb)
check(
    not forged_catalogue.verifies(tet_cb)
    and not omitted_optima.verifies(tet_cb)
    and not floating_catalogue.verifies(tet_cb)
    and not is_acyclic_matching(
        tet_cb,
        ((('V', 0), ('E', 0)), (('V', 0), ('E', 1))),
    ),
    "C10 omitted optima, floating/forged catalogues, and repeated cells fail closed",
)
check_raises(ValueError, tet_catalogue.profile, tet_cb, freeze_faces=(999,))
check(True, "C11 out-of-range frozen Morse cells are rejected")

# Exact algebraic transfer on one maximal witness: one surviving face carries
# the whole polynomial.  Use a literal representative carrier so face indices
# and decoration are not transported through an isomorphism here.
transfer_record = next(
    record for record in census.records
    if record.tetrahedra == census.carriers[0].tetrahedra and record.phi_key
)
token_values = {"-1": -1, "0": 0, "1": 1, "a": a, "b": b}
transfer_complex = ArithComplex(
    {index: token_values[token]
     for index, token in enumerate(transfer_record.label_tokens)},
    list(boundary_triangles(transfer_record.tetrahedra)),
)
transfer_cb = cellular_boundary(transfer_complex)
transfer_catalogue = enumerate_acyclic_matchings(transfer_cb)
transfer_profile = transfer_catalogue.profile(transfer_cb)
transfer = algebraic_morse_transfer(
    transfer_cb,
    arithmetic_cocycle(transfer_complex),
    transfer_profile.witness,
)
check(
    transfer["eq37_holds"]
    and transfer["num_critical"] == 1
    and transfer_profile.verifies(transfer_catalogue, transfer_cb)
    and not replace(
        transfer_profile,
        minimum_total_critical_cells=float(
            transfer_profile.minimum_total_critical_cells
        ),
    ).verifies(transfer_catalogue, transfer_cb)
    and sp.expand(transfer["phi_M"] - phi_key_expression(transfer_record.phi_key)) == 0,
    "C12 one perfect transfer and its type-sensitive matching profile replay exactly",
)

counterexamples = failed_bound_counterexamples(morse_panel)
check(
    set(counterexamples) == {
        "relative-critical >= shared-circuit",
        "relative-critical <= shared-circuit",
        "transferred-decorated >= shared-circuit",
        "relative-decorated <= shared-circuit",
    },
    "C13 witnesses are retained for four failed naive Morse/circuit bounds",
)
lower = counterexamples["relative-critical >= shared-circuit"]
upper = counterexamples["relative-critical <= shared-circuit"]
check(
    (lower.minimum_relative_critical_cells, lower.shared_circuit_operations)
    == (4, 5)
    and (upper.minimum_relative_critical_cells, upper.shared_circuit_operations)
    == (8, 0),
    "C14 literal counterexamples refute both total-critical inequality directions",
)
check(
    counterexamples["transferred-decorated >= shared-circuit"]
    .minimum_transferred_decorated_faces == 1
    < counterexamples["transferred-decorated >= shared-circuit"]
    .shared_circuit_operations == 2
    and counterexamples["relative-decorated <= shared-circuit"]
    .minimum_relative_decorated_faces == 4
    > counterexamples["relative-decorated <= shared-circuit"]
    .shared_circuit_operations == 0,
    "C15 transferred and relative decorated-face counts also obey no universal direction",
)

forged_comparison = replace(
    morse_panel.comparisons[0],
    active_faces=float(morse_panel.comparisons[0].active_faces),
)
forged_morse_panel = replace(
    morse_panel,
    comparisons=(forged_comparison,) + morse_panel.comparisons[1:],
)
check(
    morse_panel.verifies(census) and not forged_morse_panel.verifies(census),
    "C16 complete panel replay rejects a numerically equal floating comparison",
)

comparison_by_key = {
    comparison.canonical_key: comparison
    for comparison in morse_panel.comparisons
}
independent_active_faces = {
    record.canonical_key: sum(
        all(record.label_tokens[vertex] != "0" for vertex in face)
        for face in boundary_triangles(record.tetrahedra)
    )
    for record in census.records
}
check(
    all(
        comparison_by_key[key].active_faces == active
        and comparison_by_key[key].minimum_relative_decorated_faces == active
        for key, active in independent_active_faces.items()
    ),
    "C17 raw labelled boundaries independently recover every frozen decoration count",
)

check_raises(
    ValueError,
    shared_polynomial_dag,
    (((0, 0), 1), ((2, 0), 1)),
)
check_raises(ValueError, shared_polynomial_dag, (((0, 0), True),))
check_raises(ValueError, shared_polynomial_dag, (((0, 0), 1.0),))
check(True, "C18 noncanonical, Boolean, and floating sparse Phi keys fail closed")

transferred_lower = counterexamples["transferred-decorated >= shared-circuit"]
relative_upper = counterexamples["relative-decorated <= shared-circuit"]
check(
    phi_key_expression(lower.phi_key) == a**2 * b + a * b**2
    and phi_key_expression(upper.phi_key) == -4
    and phi_key_expression(transferred_lower.phi_key) == 3 * a - 3
    and phi_key_expression(relative_upper.phi_key) == -4,
    "C19 all four retained failed-bound witnesses have their documented exact Phi",
)


section("D. Genuine Lean theorem and source-boundary controls")

lean_path = ROOT / "env-lean" / "EnvLean" / "CarrierSignature.lean"
lean_source = lean_path.read_text(encoding="utf-8")
check(
    all(name in lean_source for name in (
        "product_one_add_expansion",
        "coefficientL1_le_activeFaces",
        "cube_activeFaces_lower_bound",
        "expandedSignature_activeFaces",
        "sharedDAGSize_exact",
        "sharedDAGSize_lt_two_pow",
        "flat_face_vs_shared_dag",
        "flat_face_strict_gap",
        "sharedDAGSize_lt_activeFaces",
    )),
    "D1 the Lean file exposes the product, lower-bound, sharpness, and DAG theorems",
)
code_without_comments = "\n".join(
    line.split("--", 1)[0] for line in lean_source.splitlines()
)
check(
    "sorry" not in code_without_comments
    and "axiom " not in code_without_comments
    and ": True" not in code_without_comments,
    "D2 no sorry, axiom, or theorem-shaped True placeholder enters the proof",
)
lean_run = subprocess.run(
    [str(ROOT / "lean-env.sh"), "lake", "env", "lean",
     "EnvLean/CarrierSignature.lean"],
    cwd=ROOT,
    text=True,
    capture_output=True,
    check=False,
)
check(
    lean_run.returncode == 0,
    "D3 CarrierSignature.lean compiles against pinned Lean/Mathlib",
    lean_run.stderr.strip() or "exit 0",
)

print(f"\nexp81 summary: {PASSED}/{PASSED} checks passed")
