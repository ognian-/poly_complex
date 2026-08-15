"""Experiment 89 -- Work 74 sharing, extended formulations, and PIT.

Run in Environment A::

    sage -python experiments/exp89_sharing_ef_pit.py

All arithmetic and polyhedral checks are exact.  The cube panel is replayed
for ``n=0,...,8``; both direct and recursive H-form projections are validated
over ``QQ`` by Sage.  FKPT supplies the lower bound through its pinned
slack/nonnegative-rank theorem.  Connectivity remains conditional.
"""

from __future__ import annotations

from dataclasses import replace
from fractions import Fraction
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import circuit_polyhedra as CP
from apoly import complexity as CX
from apoly import detour_dictionary as DD
from apoly import uapoly as UA
from apoly.circuit import Circuit, Const, Op, Var, add, const, mul, neg, var
from apoly.newton import cube_vertices


PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    condition = bool(condition)
    print(f"  [{'PASS' if condition else 'FAIL'}] {label}"
          + (f" -- {detail}" if detail != "" else ""))
    if not condition:
        raise AssertionError(label)
    PASS += 1


def rejects(function, exception, text: str = "") -> bool:
    try:
        function()
    except exception as error:
        return not text or text in str(error)
    return False


def equivalent_profile(report: CP.CubeCircuitEFReport) -> tuple[int, ...]:
    return (
        report.literal_support_count,
        report.factored_dag_operations,
        report.reachable_nodes,
        report.explicit_copy_operations,
        report.explicit_copy_reachable_nodes,
    )


def section_a() -> None:
    section("A. Positive circuit syntax and exact recursive Newton semantics")
    specs = CP.decision_problem_specs()
    check("A1 PIT, scalar equality, and geometric connectivity are separate types",
          tuple(item.name for item in specs)
          == ("arithmetic-circuit PIT",
              "scalar semantic-kernel equality",
              "geometric move connectivity")
          and len({item.input_type for item in specs}) == 3)
    check("A2 only the first two problems are definitionally interreducible",
          "definitionally interreducible" in specs[0].equivalence_status
          and "defined by evaluator equality" in specs[1].equivalence_status
          and "conditional" in specs[2].equivalence_status)

    for n in range(9):
        circuit = CX.factored_cube_dag(n)
        names = tuple(f"x{index}" for index in range(n))
        certificate = CP.certify_newton_semantics(circuit, names)
        check(f"A{n}a p_{n} has a replayable positive-circuit certificate",
              certificate.verify()
              and certificate.add_nodes == n
              and certificate.mul_nodes == max(0, n - 1))
        check(f"A{n}b recursive Newton semantics gives the exact {n}-cube",
              certificate.output_vertices == cube_vertices(n)
              == certificate.evaluator_vertices)

    x = var("x")
    cancellation = add(x, neg(var("x")))
    check("A3 subtraction/cancellation syntax is rejected by Newton recursion",
          rejects(lambda: CP.validate_monotone_circuit(
              cancellation, ("x",)), ValueError, "unsupported operation")
          and rejects(lambda: CP.validate_monotone_circuit(
              const(-1), ()), ValueError, "zero/negative")
          and rejects(lambda: CP.validate_monotone_circuit(
              const(0), ()), ValueError, "zero/negative"))
    check("A4 the same cancellation remains a well-typed PIT instance",
          CP.CircuitPITInstance(cancellation, ("x",)).answer)

    malformed = Circuit(
        nodes={0: Var("x"), 1: Op("add", (0, 2))}, outputs=[1]
    )
    check("A5 malformed references and nonbinary gates fail closed",
          rejects(lambda: CP.validate_monotone_circuit(
              malformed, ("x",)), ValueError, "topologically earlier")
          and rejects(lambda: CP.validate_monotone_circuit(
              Circuit(nodes={0: Const(1), 1: Var("x"),
                             2: Op("add", (0, 1, 1))}, outputs=[2]),
              ("x",)), ValueError, "binary"))


def section_b() -> None:
    section("B. Literal H-forms for points, convex hulls, and Minkowski sums")
    point0 = CP.point_formulation((0,), name="p0")
    point1 = CP.point_formulation((1,), name="p1")
    check("B1 a point leaf declares one equality and no inequality",
          point0.variables == point0.projected_variables == ("p0.x0",)
          and point0.inequality_count == 0
          and point0.equation_count == 1
          and CP.certify_projection(point0, ((0,),)).exact_match)

    segment = CP.convex_hull_formulation(point0, point1, name="segment")
    segment_projection = CP.certify_projection(segment, ((0,), (1,)))
    check("B2 Balas ADD contributes exactly two nonnegativity inequalities",
          segment.inequality_count == 2
          and segment.equation_count == 4
          and segment_projection.bounded_extension
          and segment_projection.exact_match)
    check("B3 every Balas variable, equation, and inequality is explicit",
          len(segment.variables) == 5
          and len(segment.auxiliary_variables) == 4
          and all(variable in segment.variables
                  for item in segment.inequalities + segment.equations
                  for variable, _ in item.coefficients))

    doubled = CP.minkowski_sum_formulation(segment, segment, name="double")
    doubled_projection = CP.certify_projection(
        doubled, ((0,), (1,), (2,))
    )
    check("B4 MUL adds no inequalities and projects to the Minkowski sum",
          doubled.inequality_count == 4
          and doubled.equation_count == 9
          and doubled_projection.projected_vertices
          == ((Fraction(0),), (Fraction(2),))
          and doubled_projection.exact_match)

    check("B5 the fixed FKPT convention excludes every displayed equation",
          segment.size(CP.FKPT_COUNT_CONVENTION) == 2
          and segment.size(CP.ALL_CONSTRAINTS_CONTROL) == 6
          and not CP.FKPT_COUNT_CONVENTION.count_equations)
    check("B6 malformed H-forms and ambient mismatches are rejected",
          rejects(lambda: CP.ExtendedFormulation(
              "bad", 1, ("x",), ("x",),
              (CP.relation("unknown", {"y": 1}, 0),), tuple(), "bad"),
              ValueError, "undeclared variable")
          and rejects(lambda: CP.convex_hull_formulation(
              point0, CP.point_formulation((0, 0), name="q")),
              ValueError, "same ambient"))
    check("B7 an exact wrong projection target is detected, not rounded",
          not CP.certify_projection(segment, ((0,), (2,))).exact_match)
    check("B8 floating relation data are rejected at the trust boundary",
          rejects(lambda: CP.relation("float", {"x": 0.5}, 1),
                  TypeError, "exact rational"))


def section_c() -> tuple[CP.CubeCircuitEFReport, ...]:
    section("C. The exact p_n panel, n=0,...,8")
    reports = tuple(CP.cube_circuit_ef_report(n) for n in range(9))
    for report in reports:
        n = report.n
        expected_operations = 0 if n == 0 else 2 * n - 1
        expected_reachable = 1 if n == 0 else 3 * n
        expected_copy_operations = 0 if n == 0 else 3 * n - 2
        expected_copy_nodes = 1 if n == 0 else 4 * n - 1
        check(f"C{n}a support and reachable DAG formulas replay exactly",
              report.verify()
              and report.literal_support_count == 2 ** n
              and report.factored_dag_operations == expected_operations
              and report.reachable_nodes == expected_reachable)
        check(f"C{n}b the explicit-COPY convention is separately counted",
              report.implicit_sharing_excess == max(0, n - 1)
              and report.explicit_copy_operations == expected_copy_operations
              and report.explicit_copy_reachable_nodes == expected_copy_nodes)
        check(f"C{n}c direct and recursive H-forms both have exactly 2n inequalities",
              report.direct_cube_inequalities
              == report.recursive_ef_inequalities == 2 * n)
        check(f"C{n}d recursive equations/variables expose the additive constants",
              report.recursive_ef_equations == 4 * n * n
              and report.recursive_ef_variables == 4 * n * n + n
              and report.all_constraint_control_count == 4 * n * n + 2 * n)
        direct, recursive = CP.cube_extended_formulations(n)
        direct_projection = CP.certify_projection(direct, cube_vertices(n))
        recursive_projection = CP.certify_projection(
            recursive, cube_vertices(n)
        )
        check(f"C{n}e Sage validates both coordinate projections exactly",
              direct_projection.exact_match
              and recursive_projection.exact_match
              and direct_projection.projected_vertices
              == recursive_projection.projected_vertices)

    check("C9 the n=0 row uses the explicit point conventions",
          equivalent_profile(reports[0]) == (1, 0, 1, 0, 1)
          and reports[0].direct_cube_inequalities == 0
          and not reports[0].xc_import.imported)
    check("C10 n>0 imports xc(cube_n)=2n only through the pinned FKPT theorem",
          all(report.xc_import.verify()
              and report.xc_import.imported
              and report.xc_import.source_id == CP.FKPT_SOURCE_ID
              and "nonnegative rank" in report.xc_import.proof_route
              and not report.xc_import.projected_facets_argument_valid
              for report in reports[1:]))
    source = next(item for item in DD.source_manifest()
                  if item.identifier == CP.FKPT_SOURCE_ID)
    check("C11 the imported locator is exactly the Work-68 source pin",
          all(report.xc_import.locator == source.locator
              for report in reports[1:])
          and source.locator
          == "Theorems 2.5-2.6 and Proposition 5.9")

    report3 = reports[3]
    check("C12 counting equations destroys the apparent 2n-1 versus 2n proximity",
          report3.factored_dag_operations == 5
          and report3.recursive_ef_inequalities == 6
          and report3.all_constraint_control_count == 42)
    check("C13 a forged projected-facet lower-bound route fails replay",
          not replace(
              reports[3].xc_import,
              projected_facets_argument_valid=True,
          ).verify()
          and not replace(
              reports[3].xc_import,
              proof_route="facets of projections come from facets",
          ).verify())
    return reports


def section_d(reports: tuple[CP.CubeCircuitEFReport, ...]) -> None:
    section("D. Work-66 regression and the corrected shared-DAG bound")
    work66 = tuple(CX.cube_family_report(n) for n in range(9))
    check("D1 all nine Work-66 support and circuit rows agree proportionally",
          all(
              len(old.support) == new.literal_support_count
              and old.factored_circuit.operation_size
              == new.factored_dag_operations
              and old.factored_circuit.total_nodes == new.reachable_nodes
              and old.factored_circuit.explicit_copy_operation_size
              == new.explicit_copy_operations
              for old, new in zip(work66, reports)
          ))
    check("D2 the Work-66 theorem remains a circuit upper bound, not xc equality",
          all(new.factored_dag_operations != new.xc_import.extension_complexity
              for new in reports[2:])
          and reports[1].factored_dag_operations == 1
          and reports[1].xc_import.extension_complexity == 2)

    for n in range(2, 9):
        circuit = CX.factored_cube_dag(n)
        audit = CP.sharing_audit(
            circuit, tuple(f"x{index}" for index in range(n))
        )
        check(f"D{n} p_{n} shares only the zero-exponent constant point leaf",
              len(audit.fanout_nodes) == 1
              and audit.fanout_nodes == audit.safe_inline_point_leaves
              and not audit.nonpoint_fanout_nodes
              and not audit.construction_unrolls_nonpoint_fanout
              and audit.unrolled_add_occurrences == audit.reachable_adds == n)

    fixture, names = CP.nonpoint_fanout_fixture()
    audit = CP.sharing_audit(fixture, names)
    certificate = CP.certify_circuit_ef(
        fixture, names, validate_projection=True
    )
    sharing_control = CP.fanout_sharing_control()
    check("D10 the selected shared diamond has exact unrolled duplication",
          audit.reachable_operations == 5
          and audit.unrolled_operation_occurrences == 11
          and audit.reachable_adds == 3
          and audit.unrolled_add_occurrences == 8
          and audit.construction_unrolls_nonpoint_fanout)
    check("D11 the supplied recursive construction uses 2*unrolled ADDs",
          certificate.inequality_formula_holds
          and certificate.formulation.inequality_count == 16
          and audit.recursive_inequality_bound == 16
          and audit.reachable_add_candidate == 6
          and certificate.formulation.inequality_count
          > 2 * audit.reachable_operations)
    check("D12 the corrected unrolled EF still projects to the exact Newton interval",
          certificate.newton.output_vertices == ((0,), (4,))
          and certificate.newton_projection is not None
          and certificate.newton_projection.exact_match)
    check("D13 sharing is positive on the interval but fails on the 3D control",
          sharing_control.verify()
          and sharing_control.literal_shared_projection_exact
          and sharing_control.literal_shared_inequalities == 6
          and sharing_control.differently_scaled_lift_pair_exists
          and not sharing_control.lift_pair_loss_implies_projection_loss
          and sharing_control.failure_unrolled_projection_exact
          and not sharing_control.failure_shared_projection_exact
          and sharing_control.failure_unrolled_inequalities == 8
          and sharing_control.failure_shared_inequalities == 6
          and len(sharing_control.failure_true_vertices) == 7
          and len(sharing_control.failure_shared_vertices) == 3)


def identity_fixtures() -> tuple[
    CP.ScalarKernelEqualityInstance,
    CP.ScalarKernelEqualityInstance,
]:
    left = mul(var("x"), add(var("y"), const(1)))
    right = add(mul(var("x"), var("y")), var("x"))
    unequal = add(right, const(1))
    return (
        CP.ScalarKernelEqualityInstance(left, right, ("x", "y")),
        CP.ScalarKernelEqualityInstance(left, unequal, ("x", "y")),
    )


def section_e() -> None:
    section("E. Explicit PIT <-> scalar semantic-kernel reductions")
    equal, unequal = identity_fixtures()
    check("E1 distributivity is equal in the evaluator-kernel quotient",
          equal.answer and equal.left_polynomial == equal.right_polynomial)
    check("E2 the perturbed pair is an exact no-instance",
          not unequal.answer
          and unequal.left_polynomial != unequal.right_polynomial)

    mapped_equal_pit = CP.map_scalar_kernel_to_pit(equal)
    mapped_unequal_pit = CP.map_scalar_kernel_to_pit(unequal)
    equal_pit, equal_forward = CP.scalar_kernel_to_pit(equal)
    unequal_pit, unequal_forward = CP.scalar_kernel_to_pit(unequal)
    check("E3 the pure scalar-to-PIT syntax map has additive node overhead two",
          mapped_equal_pit.input_nodes == equal.input_nodes + 2
          and mapped_unequal_pit.input_nodes == unequal.input_nodes + 2)
    check("E4 exact bounded verification checks the difference-circuit reduction",
          equal_forward.verify() and unequal_forward.verify()
          and equal_pit.polynomial == 0
          and unequal_pit.polynomial != 0
          and equal_forward.target_nodes <= equal_forward.source_nodes + 2)

    mapped_equal_back = CP.map_pit_to_scalar_kernel(equal_pit)
    mapped_unequal_back = CP.map_pit_to_scalar_kernel(unequal_pit)
    equal_back, equal_reverse = CP.pit_to_scalar_kernel(equal_pit)
    unequal_back, unequal_reverse = CP.pit_to_scalar_kernel(unequal_pit)
    check("E5 the pure PIT-to-scalar syntax map adds one zero node",
          mapped_equal_back.input_nodes == equal_pit.input_nodes + 1
          and mapped_unequal_back.input_nodes == unequal_pit.input_nodes + 1)
    check("E6 exact verification checks equality with the explicit zero circuit",
          equal_reverse.verify() and unequal_reverse.verify()
          and equal_back.answer and not unequal_back.answer
          and equal_reverse.target_nodes <= equal_reverse.source_nodes + 1)
    check("E7 both reductions preserve yes and no answers exactly",
          (equal_forward.source_answer, equal_forward.target_answer,
           equal_reverse.source_answer, equal_reverse.target_answer)
          == (True, True, True, True)
          and (unequal_forward.source_answer, unequal_forward.target_answer,
               unequal_reverse.source_answer, unequal_reverse.target_answer)
          == (False, False, False, False))
    check("E8 the reduction certificate names the definitional quotient boundary",
          equal_forward.definitionally_evaluator_kernel
          and equal_reverse.definitionally_evaluator_kernel
          and CP.SCALAR_KERNEL_DEFINITION
          == "do two typed circuits have equal exact integer-polynomial evaluation?")
    check("E9 malformed PIT types, variables, and multiple outputs are rejected",
          rejects(lambda: CP.CircuitPITInstance(const(1), ("x", "x")),
                  ValueError, "unique")
          and rejects(lambda: CP.CircuitPITInstance(var("z"), ("x",)),
                      ValueError, "absent")
          and rejects(lambda: CP.CircuitPITInstance(
              Circuit(nodes={0: Const(0)}, outputs=[0, 0]), ()),
              ValueError, "exactly one"))


def section_f() -> None:
    section("F. Work-67 connectivity obstruction and missing hypotheses")
    encoding_screen = CP.circuit_geometry_encoding_screen()
    check("F0 the smallest circuit-to-geometry search stops at a typed boundary",
          encoding_screen.verify()
          and encoding_screen.fixture_polynomials == ("1", "x + 1", "0", "x**2")
          and not encoding_screen.typed_encoder_constructed
          and not encoding_screen.soundness_testable
          and not encoding_screen.kernel_completeness_testable)
    check("F0b Work-67 string objects are not promoted to a circuit encoding",
          not encoding_screen.work67_fixture_is_circuit_encoding
          and encoding_screen.target_object_type == "UNDECLARED"
          and encoding_screen.target_move_family == "UNDECLARED"
          and "CircuitPITInstance" in encoding_screen.first_obstruction)
    obstruction = CP.work67_connectivity_obstruction()
    check("F1 the imported three-object fixture independently replays",
          obstruction.verify()
          and obstruction.components == (("a", "b"), ("c",))
          and obstruction.semantic_fibers == (("a", "b", "c"),))
    check("F2 its moves are sound while equal semantics remain disconnected",
          obstruction.moves_sound
          and not obstruction.kernel_complete
          and obstruction.semantic_equal
          and not obstruction.connected)

    contract = CP.connectivity_reduction_contract()
    check("F3 the connectivity reduction is explicitly conditional",
          contract.verify()
          and not contract.completeness_preserving_encoding_constructed
          and not contract.unconditional_reduction_claimed)
    check("F4 the exact missing list includes typing, size, soundness, completeness",
          len(contract.missing_hypotheses) == 4
          and "total typed encoding" in contract.missing_hypotheses[0]
          and "polynomial bound" in contract.missing_hypotheses[1]
          and "soundness" in contract.missing_hypotheses[2]
          and "kernel completeness" in contract.missing_hypotheses[3])
    check("F5 forging connectivity completeness or an unconditional claim fails",
          not replace(
              contract, completeness_preserving_encoding_constructed=True,
          ).verify()
          and not replace(
              contract, unconditional_reduction_claimed=True,
          ).verify())

    completed_presentation = UA.FiniteGeometricPresentation(
        ("a", "b", "c"),
        (("a", "x + 1"), ("b", "x + 1"), ("c", "x + 1")),
        (UA.FiniteGeometricMove("a-to-b", "a", "b"),
         UA.FiniteGeometricMove("b-to-c", "b", "c")),
    )
    completed = UA.certify_finite_geometric_quotient(completed_presentation)
    check("F6 adding the missing finite move demonstrates the completeness hypothesis",
          completed.verify() and completed.sound and completed.complete
          and CP.GeometricConnectivityInstance(
              completed_presentation, "a", "c").answer)
    check("F7 malformed connectivity endpoints fail before any hardness claim",
          rejects(lambda: CP.GeometricConnectivityInstance(
              obstruction.presentation, "a", "missing"),
              ValueError, "declared objects"))


def main() -> None:
    print("Experiment 89 -- sharing, explicit EFs, and the PIT shadow")
    section_a()
    section_b()
    reports = section_c()
    section_d(reports)
    section_e()
    section_f()
    section("G. Deterministic theorem/negative conclusion")
    print(f"  exact assertions passed                  : {PASS}")
    print("  recursive positive-circuit EF size       : 2 * unrolled ADD occurrences")
    print("  p_n recursive/direct inequalities        : 2n / 2n")
    print("  p_n recursive equations                  : 4n^2 (excluded by convention)")
    print("  cube lower bound                         : imported FKPT slack/nonnegative rank")
    print("  PIT <-> scalar-kernel equality           : explicit linear-size reductions")
    print("  scalar equality -> move connectivity     : conditional; encoding absent")
    print()
    print(f"ALL {PASS} WORK-74 ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
