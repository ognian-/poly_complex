"""Experiment 108 -- AC-modulo and frozen-geometric square atlases.

This no-argument gate independently audits the Work-93 boundary/filler split,
the exact finite raw-generator overlap cuts, the Work-72 inclusion/collapse,
and every required frozen-geometric family.  Equal endpoints are never
accepted as filler evidence.
"""

from __future__ import annotations

from dataclasses import replace
import hashlib
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import ac_equation_proofs as pac  # noqa: E402
from apoly import ac_modulo_squares as acs  # noqa: E402
from apoly import ac_rewrite as raw  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import coherence_modulo as old  # noqa: E402
from apoly import geometric_interchange as gis  # noqa: E402
from apoly import kernel_gadgets as gadgets  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp108 accepts no arguments")


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def digest(value: object) -> str:
    return hashlib.sha256(repr(value).encode("utf-8")).hexdigest()


def reseal(record, field: str):
    provisional = replace(record, **{field: ""})
    return replace(provisional, **{field: digest(provisional.canonical_payload)})


# Experiment-local term traversal and first-order unification.  It does not
# call production address traversal or production first_order_unifier.
def variables(term: raw.Term) -> frozenset[str]:
    if isinstance(term, raw.Var):
        return frozenset((term.name,))
    if isinstance(term, (raw.Zero, raw.One)):
        return frozenset()
    return variables(term.left) | variables(term.right)


def substitute(term: raw.Term, mapping: dict[str, raw.Term]) -> raw.Term:
    if isinstance(term, raw.Var):
        return mapping.get(term.name, term)
    if isinstance(term, (raw.Zero, raw.One)):
        return term
    constructor = raw.Add if isinstance(term, raw.Add) else raw.Mul
    return constructor(substitute(term.left, mapping), substitute(term.right, mapping))


def rename(term: raw.Term, prefix: str) -> raw.Term:
    return substitute(term, {name: raw.Var(prefix + name) for name in variables(term)})


def addresses(term: raw.Term) -> tuple[tuple[str, ...], ...]:
    result = []

    def visit(current: raw.Term, address: tuple[str, ...]) -> None:
        if isinstance(current, raw.Var):
            return
        result.append(address)
        if isinstance(current, (raw.Add, raw.Mul)):
            visit(current.left, address + ("left",))
            visit(current.right, address + ("right",))

    visit(term, ())
    return tuple(result)


def subterm(term: raw.Term, address: tuple[str, ...]) -> raw.Term:
    current = term
    for slot in address:
        if not isinstance(current, (raw.Add, raw.Mul)):
            raise ValueError("independent address left the raw tree")
        current = current.left if slot == "left" else current.right
    return current


def resolve(
    term: raw.Term,
    bindings: dict[str, raw.Term],
    active: frozenset[str] = frozenset(),
) -> raw.Term:
    if isinstance(term, raw.Var) and term.name in bindings:
        if term.name in active:
            raise ValueError("cycle in experiment-local unifier")
        return resolve(bindings[term.name], bindings, active | {term.name})
    if isinstance(term, (raw.Var, raw.Zero, raw.One)):
        return term
    constructor = raw.Add if isinstance(term, raw.Add) else raw.Mul
    return constructor(resolve(term.left, bindings, active),
                       resolve(term.right, bindings, active))


def unify(left: raw.Term, right: raw.Term):
    domain = tuple(sorted(variables(left) | variables(right)))
    bindings: dict[str, raw.Term] = {}
    equations = [(left, right)]
    while equations:
        first, second = equations.pop()
        first, second = resolve(first, bindings), resolve(second, bindings)
        if first == second:
            continue
        if isinstance(first, raw.Var):
            if first.name in variables(second):
                return None
            bindings[first.name] = second
            continue
        if isinstance(second, raw.Var):
            if second.name in variables(first):
                return None
            bindings[second.name] = first
            continue
        if type(first) is not type(second) or isinstance(first, (raw.Zero, raw.One)):
            return None
        equations.extend(((first.left, second.left), (first.right, second.right)))
    solved = tuple((name, resolve(raw.Var(name), bindings)) for name in domain)
    common = substitute(left, dict(solved))
    if common != substitute(right, dict(solved)):
        raise AssertionError("experiment-local unifier did not close")
    return solved, common


def independent_e_overlap_keys() -> frozenset[tuple[object, ...]]:
    result = set()
    for outer_index, outer in enumerate(pac.E_SCHEMAS):
        outer_lhs = rename(outer.lhs, f"ee_o{outer_index}_")
        for inner_index, inner in enumerate(pac.E_SCHEMAS):
            inner_lhs = rename(inner.lhs, f"ee_i{inner_index}_")
            for address in addresses(outer_lhs):
                witness = unify(subterm(outer_lhs, address), inner_lhs)
                if witness is not None:
                    solved, common = witness
                    result.add((
                        outer.generator.value, inner.generator.value, address,
                        tuple((name, raw.term_key(value)) for name, value in solved),
                        raw.term_key(common),
                    ))
    return frozenset(result)


def production_e_overlap_keys(rows) -> frozenset[tuple[object, ...]]:
    return frozenset((
        row.outer_generator.value, row.inner_generator.value,
        tuple(slot.value for slot in row.address.slots),
        tuple((name, raw.term_key(value))
              for name, value in row.unifier.substitution.bindings),
        raw.term_key(row.unifier.common_instance),
    ) for row in rows)


def independent_work72_h1(
    boundary: tuple[int, int, int],
) -> tuple[tuple[int, tuple[int, ...]], tuple[int, ...], int]:
    """Compute H1 from the literal saturated cycle lattice and exact SNF."""

    d1 = sp.Matrix(((-1, -1, 0), (1, 0, 1), (0, 1, -1)))
    cycles = sp.Matrix((1, -1, -1))
    column = sp.Matrix(boundary)
    if d1 * column != sp.zeros(3, 1):
        raise ValueError("the proposed Work-72 boundary is not a cycle")
    coordinates = cycles.gauss_jordan_solve(column)[0]
    if coordinates.shape != (1, 1) or not coordinates[0, 0].is_Integer:
        raise ArithmeticError("the proposed column is not in the integral cycle lattice")
    smith = smith_normal_form(coordinates, domain=ZZ)
    invariants = tuple(
        abs(int(smith[i, i]))
        for i in range(min(smith.rows, smith.cols))
        if smith[i, i] != 0
    )
    # Here the relation matrix is 1x1, so its only maximal minor is its entry.
    maximal_minor_gcd = abs(int(coordinates[0, 0]))
    h1 = (1 - len(invariants), tuple(value for value in invariants if value > 1))
    return h1, invariants, maximal_minor_gcd


def independent_doubled_work72_fixture() -> old.ProofComplex:
    """Build the nonprimitive attachment without a Work-93 factory call."""

    current = old.candidate_fixture(attach_missing_cell=False)
    cell = old.ProofCell(
        "experiment-double-gamma", old.CellKind.REWRITE_EQUATION,
        (("az-source", 2), ("add-comm", -2),
         ("az-after-comm", -2)),
        "experiment-local exact doubled integral boundary",
    )
    return old.ProofComplex(
        current.vertices, current.edges, (cell,),
        current.cycle_basis, current.spanning_tree_edges,
    )


def aggregate_panel(ac_atlas: acs.ACSquareAtlas, geo: gis.GeometricSquareAtlas) -> None:
    section("A. Frozen aggregates and boundary/filler separation")
    check("A1 the complete AC square atlas replays", ac_atlas.verifies())
    check("A2 the complete geometric square atlas replays", geo.verifies())
    check("A3 Work-92 and Work-72 source pins are exact",
          ac_atlas.work92_source_sha256 == acs.FROZEN_WORK92_SOURCE_SHA256
          and ac_atlas.work72_source_sha256 == acs.FROZEN_WORK72_SOURCE_SHA256)
    check("A4 Work-85, boundary-fibration, and computad pins are exact",
          geo.work85_source_sha256 == gis.FROZEN_WORK85_SOURCE_SHA256
          and geo.boundary_fibration_sha256 == gis.FROZEN_BOUNDARY_FIBRATION_SHA256
          and geo.geometric_polygraph_sha256 == gis.FROZEN_GEOMETRIC_POLYGRAPH_SHA256)
    check("A5 no AC endpoint boundary is silently a filler",
          all(row.filler is None for row in (
              ac_atlas.strict + ac_atlas.mixed + ac_atlas.internal_e
              + ac_atlas.peiffer
          ))
          and all(row.filler is None for row in ac_atlas.peiffer_residuals))
    check("A6 the only supplied AC filler is explicitly bounded",
          len(ac_atlas.bounded_fillers) == 1
          and ac_atlas.bounded_fillers[0].family is acs.BoundaryFamily.WORK72
          and "three-vertex" in ac_atlas.bounded_fillers[0].scope)
    check("A7 no geometric equal-endpoint boundary is a filler",
          all(row.filler is None for row in geo.vv_peiffer + geo.equation_boundaries))
    check("A8 neither atlas claims coherence or FDT",
          not ac_atlas.coherence_claim and not ac_atlas.fdt_claim
          and not geo.coherence_claim and not geo.fdt_claim)
    check("A9 aggregate digests are deterministic and distinct",
          acs.build_ac_square_atlas() is ac_atlas
          and gis.build_geometric_square_atlas() is geo
          and ac_atlas.atlas_digest != geo.atlas_digest)
    check("A10 all production exports are unique and resolve",
          len(acs.__all__) == len(set(acs.__all__))
          and len(gis.__all__) == len(set(gis.__all__))
          and all(hasattr(acs, name) for name in acs.__all__)
          and all(hasattr(gis, name) for name in gis.__all__))


def ac_boundary_panel(atlas: acs.ACSquareAtlas) -> None:
    section("B. Strict, mixed, internal-E, and Peiffer boundaries")
    check("B1 strict and mixed cuts retain exact 5/22 counts",
          len(atlas.strict) == 5 and len(atlas.mixed) == 22)
    check("B2 every strict boundary is a checked closed two-route boundary",
          all(row.verifies() and row.family is acs.BoundaryFamily.STRICT_S
                  and row.left_completion.normal_form == row.target
                  and row.right_completion.normal_form == row.target
              for row in atlas.strict))
    check("B3 every mixed boundary retains distinct S and forward-E first sides",
          all(row.verifies() and row.family is acs.BoundaryFamily.MIXED_S_E
                  and (row.left_initial_kind, row.right_initial_kind)
                  == ("S", "E-forward")
              for row in atlas.mixed))
    check("B4 all prequotient strict/mixed orbits store members and stabilizers",
          all(row.orbit.raw_members == (row.branching_digest,)
                  and row.orbit.stabilizer_words == ("identity",)
                  and not row.orbit.quotient_taken
              for row in atlas.strict + atlas.mixed))
    check("B5 all strict/mixed boundary digests are pairwise distinct",
          len({row.boundary_digest for row in atlas.strict + atlas.mixed}) == 27)
    local_e = independent_e_overlap_keys()
    production_e = production_e_overlap_keys(atlas.internal_e)
    check("B6 independent raw traversal/unification reconstructs the E/E set",
          local_e == production_e)
    check("B7 the literal forward-E generator cut has exactly 12 overlaps",
          len(local_e) == len(atlas.internal_e) == 12)
    check("B8 all internal-E routes end at one groupoidal AC representative",
          all(row.verifies()
                  and row.outer_completion.target == row.target
                  and row.inner_completion.target == row.target
              for row in atlas.internal_e))
    check("B9 E/E orbit data precede quotient and retain identity stabilizers",
          all(not row.orbit.quotient_taken
                  and row.orbit.stabilizer_words == ("identity",)
              for row in atlas.internal_e))
    expected_peiffer = {
        (constructor, left.value, right.value)
        for constructor in ("ADD", "MUL")
        for left in pac.PrimaryRule for right in pac.PrimaryRule
    }
    production_peiffer = {
        (row.constructor.value, row.left_rule.value, row.right_rule.value)
        for row in atlas.peiffer
    }
    check("B10 the independent 2x4x4 ADD/MUL sibling key set is exact",
          len(atlas.peiffer) == len(expected_peiffer) == 32
          and production_peiffer == expected_peiffer)
    check("B11 both constructor buckets contain all 16 ordered primary pairs",
          all(sum(row.constructor.value == constructor for row in atlas.peiffer) == 16
              for constructor in ("ADD", "MUL")))
    check("B12 every Peiffer side has two nontrivially contextual S steps",
          all(len(row.left_then_right.steps) == len(row.right_then_left.steps) == 2
                  and all(step.primary.address != pac.ROOT_ADDRESS
                          for step in row.left_then_right.steps + row.right_then_left.steps)
              for row in atlas.peiffer))
    check("B13 constructor roots and left/right frame orders replay literally",
          all(
              type(row.source) is (raw.Add if row.constructor.value == "ADD" else raw.Mul)
              and tuple(
                  step.primary.context.frames[0].kind.value
                  for step in row.left_then_right.steps
              ) == (("add-left", "add-right") if row.constructor.value == "ADD"
                    else ("mul-left", "mul-right"))
              and tuple(
                  step.primary.context.frames[0].kind.value
                  for step in row.right_then_left.steps
              ) == (("add-right", "add-left") if row.constructor.value == "ADD"
                    else ("mul-right", "mul-left"))
              and all(len(step.primary.context.frames) == 1
                      for step in row.left_then_right.steps
                      + row.right_then_left.steps)
              for row in atlas.peiffer
          ))
    check("B14 Peiffer paths literally commute before any quotient",
          all(row.left_then_right.source == row.right_then_left.source == row.source
                  and row.left_then_right.target == row.right_then_left.target == row.target
              for row in atlas.peiffer))
    check("B15 all 32 constructor-indexed Peiffer boundary digests are distinct",
          len({row.boundary_digest for row in atlas.peiffer}) == 32)
    check("B16 all three Peiffer residual families are typed and fail closed",
          {row.kind for row in atlas.peiffer_residuals}
          == set(acs.PeifferResidualKind)
          and len(atlas.peiffer_residuals) == 3
          and all(row.verifies()
                  and row.constructed_boundary_digests == ()
                  and row.completeness is acs.CompletenessDisposition.NOT_ESTABLISHED
                  and not row.occurrence_complete and row.filler is None
                  for row in atlas.peiffer_residuals))
    check("B17 finite-cut scope is exact and never promoted to arbitrary ERE prefixes",
          all(row.completeness is acs.CompletenessDisposition.EXACT_LITERAL_GENERATOR_CUT
              for row in atlas.census[:3])
          and all("arbitrary" in row.residual or "fillers" in row.residual
                  for row in atlas.census[:3]))


def prerequisite_panel(atlas: acs.ACSquareAtlas) -> None:
    section("C. Equation action and failed theorem prerequisites")
    check("C1 the equation-action dependency table has exact 5x4 size",
          len(atlas.equation_action) == 20)
    check("C2 every equation-action shell names all three required face kinds",
          all(row.required_faces == (
              "source-whiskered-Gamma", "target-whiskered-Gamma",
              "Peiffer-face-for-each-boundary-edge",
          ) for row in atlas.equation_action))
    check("C3 no action shell pretends to be closed without Gamma fillers",
          all(not row.gamma_filler_available and not row.shell_closed
                  and row.filler is None for row in atlas.equation_action))
    statuses = {row.identifier: row.status for row in atlas.prerequisites}
    check("C4 oriented-E termination and convergence are failed, not merely unknown",
          statuses["oriented-E-termination"] is pac.HypothesisStatus.FAILED
          and statuses["oriented-E-convergence"] is pac.HypothesisStatus.FAILED)
    check("C5 E-normalization and diconvergence remain not established",
          statuses["E-normalizing-P_AC"] is pac.HypothesisStatus.NOT_ESTABLISHED
          and statuses["diconvergence"] is pac.HypothesisStatus.NOT_ESTABLISHED)
    check("C6 coherent extension S(E) remains not constructed",
          statuses["coherent-extension-S(E)"] is pac.HypothesisStatus.NOT_CONSTRUCTED)
    cycle = pac.oriented_e_two_cycle()
    check("C7 the exact forward commutativity two-cycle still replays",
          cycle.verifies() and cycle.source == cycle.cycle_path.target
          and all(step.direction is pac.EquationDirection.FORWARD
                  for step in cycle.cycle_path.steps))
    check("C8 groupoidal Etop compilation is not relabelled oriented normalization",
          pac.equation_presentation_certificate().groupoidal_closure_exact
          and not pac.equation_presentation_certificate().oriented_convergence_claim)
    census = {row.family: row for row in atlas.census}
    check("C9 every required AC family has one exact census row",
          set(census) == set(acs.BoundaryFamily) and len(census) == 6)
    check("C10 action and bounded Work72 dispositions remain different",
          census[acs.BoundaryFamily.EQUATION_ACTION].fill_disposition
          is acs.FillDisposition.PREREQUISITE_UNAVAILABLE
          and census[acs.BoundaryFamily.WORK72].fill_disposition
          is acs.FillDisposition.ADJOINED_BOUNDED)


def work72_panel(atlas: acs.ACSquareAtlas) -> None:
    section("D. Work-72 inclusion/collapse and integral regression")
    row = atlas.work72_comparison
    d1 = sp.Matrix(((-1, -1, 0), (1, 0, 1), (0, 1, -1)))
    z = sp.Matrix((1, -1, -1))
    check("D1 experiment-local d1 kills the selected primitive cycle", d1 * z == sp.zeros(3, 1))
    check("D2 production retains the literal integral d1",
          row.d1 == tuple(tuple(int(x) for x in values) for values in d1.tolist()))
    check("D3 the old zero-cell inventory has an empty d2",
          row.d2_before == ((), (), ()))
    check("D4 the repaired d2 is exactly the primitive column z",
          row.d2_after == ((1,), (-1,), (-1,))
          and row.primitive_class == tuple(int(x) for x in z))
    check("D5 z is primitive over ZZ rather than only nonzero over QQ",
          row.primitive and math.gcd(*map(abs, row.primitive_class)) == 1)
    check("D6 the inclusion is literal identity on all vertices and edges",
          all(left == right for left, right in row.vertex_inclusion + row.edge_inclusion)
          and not row.cell_inclusion)
    check("D7 the four-sided raw square explicitly collapses only its identity side",
          row.collapse.verifies()
          and row.collapse.chain_images[1] == ()
          and row.collapse.target_boundary == row.primitive_class)
    check("D8 the old primitive class maps to the new d2 image and does not survive",
          not row.survives_inclusion and row.repaired_h1 == (0, ()))
    check("D9 integral H1 changes from Z to zero and selected pi1 from Z to one",
          row.current_h1 == (1, ()) and row.repaired_h1 == (0, ())
          and row.current_pi1 == "infinite cyclic group Z"
          and row.repaired_pi1 == "trivial group")
    doubled_fixture = independent_doubled_work72_fixture()
    doubled_homology = old.integral_homology(doubled_fixture)
    local_h1, local_snf, local_minor = independent_work72_h1((2, -2, -2))
    check("D10 a rebuilt doubled complex has H1=Z/2 by exact integral homology",
          (doubled_homology.h1_rank, doubled_homology.h1_torsion)
          == row.doubled_control_h1 == (0, (2,)))
    check("D11 independent cycle coordinates, SNF, and maximal minor detect 2z",
          local_h1 == (0, (2,)) and local_snf == (2,) and local_minor == 2)
    check("D12 the bounded filler witness names its literal integral column",
          "(1,-1,-1)" in atlas.bounded_fillers[0].witness.replace(" ", ""))
    check("D13 the atlas does not classify the historical loop intrinsically unfillable",
          all("unfillable" not in item.residual.lower() for item in atlas.census))


def geometric_panel(atlas: gis.GeometricSquareAtlas) -> None:
    section("E. Frozen G_total families and raw geometric paths")
    total = gadgets.build_total_move_presentation()
    check("E1 the atlas binds the final Work-85 M_total digest",
          atlas.total_presentation_digest == total.total_digest
          == "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8")
    check("E2 Mv has four schemas while Mh is literally empty",
          atlas.mv_schema_count == 4 and atlas.mh_schema_count == 0
          and atlas.mv_digest == bf.M_V_DIGEST)
    census = {row.family: row for row in atlas.census}
    check("E3 all six required geometric families have separate census rows",
          set(census) == set(gis.GeometricFamily) and len(census) == 6)
    check("E4 horizontal/horizontal is explicitly and exactly vacuous",
          census[gis.GeometricFamily.HORIZONTAL_HORIZONTAL].vacuous
          and census[gis.GeometricFamily.HORIZONTAL_HORIZONTAL].schema_pair_count == 0)
    check("E5 Mv/Mh is explicitly and exactly vacuous",
          census[gis.GeometricFamily.VERTICAL_HORIZONTAL].vacuous
          and census[gis.GeometricFamily.VERTICAL_HORIZONTAL].schema_pair_count == 0)
    square = atlas.vv_peiffer[0]
    check("E6 the nonvacuous VV/Peiffer square replays", square.verifies())
    check("E7 all four square edges are genuine guarded 2-to-3 occurrences",
          all(row.kind is bf.VerticalMoveKind.TWO_THREE and row.verifies()
              for row in (square.left_route.first, square.left_route.second,
                          square.right_route.first, square.right_route.second)))
    check("E8 the two first occurrence sites are distinct and explicitly stored",
          square.left_route.first.site != square.right_route.first.site
          and len(square.occurrence_contexts) == 4
          and square.occurrence_contexts[0][1] == square.left_route.first.site)
    check("E9 both routes start at one certified source and end literally together",
          square.left_route.first.source == square.right_route.first.source
          == square.source.current
          and square.left_route.second.target == square.right_route.second.target
          == square.target)
    check("E10 all four corner carrier certificates replay",
          len(square.carrier_certificates) == 4
          and all(row.verifies() for row in square.carrier_certificates))
    check("E11 both forward vertical path certificates replay",
          square.left_route.forward.verifies() and square.right_route.forward.verifies())
    check("E12 both two-edge reverse paths literally return to the source",
          all(route.reverse[0].source == square.target
                  and route.reverse[0].target == route.reverse[1].source
                  and route.reverse[1].target == square.source.current
              for route in (square.left_route, square.right_route)))
    check("E13 every vertical edge preserves the exact boundary and semantic Phi",
          all(row.boundary_before == row.boundary_after
                  and row.decoration_transport.semantic_phi_before
                  == row.decoration_transport.semantic_phi_after
              for row in (square.left_route.first, square.left_route.second,
                          square.right_route.first, square.right_route.second)))
    check("E14 Mv carries no label substitutions and the square stores that absence",
          square.substitutions == ())
    check("E15 the VV witness is bounded and not occurrence-complete",
          not square.occurrence_complete
          and census[gis.GeometricFamily.VERTICAL_VERTICAL].completeness
          is gis.GeometricCompleteness.BOUNDED_WITNESS_ONLY)
    check("E16 structural/move retains all 4x2 obligations as unconstructed",
          census[gis.GeometricFamily.STRUCTURAL_MOVE].schema_pair_count == 8
          and census[gis.GeometricFamily.STRUCTURAL_MOVE].constructed_boundary_count == 0
          and census[gis.GeometricFamily.STRUCTURAL_MOVE].completeness
          is gis.GeometricCompleteness.NOT_ESTABLISHED)
    check("E17 both exact Egeom inverse roundtrip boundaries are retained",
          len(atlas.equation_boundaries) == 2
          and all(row.verifies() for row in atlas.equation_boundaries))
    check("E18 each Egeom roundtrip competes with an explicit identity path",
          all(len(row.round_trip.steps) == 2 and len(row.identity.steps) == 0
                  and row.round_trip.source == row.identity.source
                  and row.round_trip.target == row.identity.target
              for row in atlas.equation_boundaries))
    check("E19 Egeom boundary paths remain distinct despite equal endpoints",
          all(row.round_trip.steps != row.identity.steps
              for row in atlas.equation_boundaries))
    check("E20 equation-coherence is complete only for the exact ground registry",
          census[gis.GeometricFamily.EQUATION_COHERENCE].completeness
          is gis.GeometricCompleteness.EXACT_GROUND_REGISTRY
          and "ground" in census[gis.GeometricFamily.EQUATION_COHERENCE].exact_scope)
    comparison = atlas.pac_comparison
    check("E21 P_AC to G_total has no fabricated typed map",
          comparison.verifies() and comparison.object_map == ()
          and comparison.generator_map == () and comparison.naturality_squares == ())
    check("E22 no coherence property transfers through the unavailable comparison",
          not comparison.complete and not comparison.transfer_claim)


def attack_panel(ac_atlas: acs.ACSquareAtlas, geo: gis.GeometricSquareAtlas) -> None:
    section("F. Fail-closed adversarial controls")
    strict = ac_atlas.strict[0]
    reversed_edge = reseal(replace(
        strict, left_initial_digest=ac_atlas.strict[1].right_initial_digest
    ), "boundary_digest")
    check("F1 a square with the first edge silently reversed/reassigned is rejected",
          not reversed_edge.verifies())
    promoted = reseal(replace(strict, filler="endpoint join"), "boundary_digest")
    check("F2 an endpoint join promoted to a filler is rejected", not promoted.verifies())
    wrong_corner = reseal(replace(strict, left_corner=strict.source), "boundary_digest")
    check("F3 corner equality cannot be changed under a fresh seal", not wrong_corner.verifies())
    orbit = replace(strict.orbit, quotient_taken=True)
    forged_orbit = reseal(replace(strict, orbit=orbit), "boundary_digest")
    check("F4 quotienting before storing the raw orbit is rejected", not forged_orbit.verifies())
    stabilizer = replace(strict.orbit, stabilizer_words=("identity", "invented-symmetry"))
    forged_stabilizer = reseal(replace(strict, orbit=stabilizer), "boundary_digest")
    check("F5 an unproved orbit stabilizer is rejected", not forged_stabilizer.verifies())
    equation = ac_atlas.internal_e[0]
    wrong_address = reseal(replace(
        equation, address=pac.ROOT_ADDRESS
        if equation.address != pac.ROOT_ADDRESS
        else pac.OccurrenceAddress((pac.AddressSlot.LEFT,))
    ), "boundary_digest")
    check("F6 an internal-E occurrence address cannot drift", not wrong_address.verifies())
    peiffer = ac_atlas.peiffer[0]
    swapped_path = reseal(replace(
        peiffer, left_then_right=peiffer.right_then_left
    ), "boundary_digest")
    check("F7 path-order data cannot be silently deduplicated", not swapped_path.verifies())
    shell = ac_atlas.equation_action[0]
    closed_shell = reseal(replace(
        shell, gamma_filler_available=True, shell_closed=True
    ), "shell_digest")
    check("F8 an E-semidirect-Gamma shell cannot close without Gamma cells",
          not closed_shell.verifies())
    missing_action = reseal(replace(
        ac_atlas, equation_action=ac_atlas.equation_action[1:]
    ), "atlas_digest")
    check("F9 omission of one equation-action row is aggregate-visible",
          not missing_action.verifies())
    without_mul = reseal(replace(
        ac_atlas,
        peiffer=tuple(row for row in ac_atlas.peiffer
                       if row.constructor.value == "ADD"),
    ), "atlas_digest")
    check("F10 deletion of the complete MUL sibling bucket is aggregate-visible",
          not without_mul.verifies())
    for suffix, index in zip(("a", "b", "c"), range(3)):
        residuals = (ac_atlas.peiffer_residuals[:index]
                     + ac_atlas.peiffer_residuals[index + 1:])
        omitted = reseal(replace(
            ac_atlas, peiffer_residuals=residuals
        ), "atlas_digest")
        check(
            f"F11{suffix} omission of residual {index} is aggregate-visible",
            not omitted.verifies(),
        )
    forged_residual_atlases = []
    for index, residual in enumerate(ac_atlas.peiffer_residuals):
        promoted_residual = reseal(replace(
            residual, occurrence_complete=True
        ), "residual_digest")
        residuals = list(ac_atlas.peiffer_residuals)
        residuals[index] = promoted_residual
        forged_residual_atlases.append(reseal(replace(
            ac_atlas, peiffer_residuals=tuple(residuals)
        ), "atlas_digest"))
    check("F12 none of the three residuals can be promoted to complete",
          all(not atlas.verifies() for atlas in forged_residual_atlases))
    primitive_h1, primitive_snf, primitive_minor = independent_work72_h1(
        (1, -1, -1)
    )
    doubled_h1, doubled_snf, doubled_minor = independent_work72_h1(
        (2, -2, -2)
    )
    check("F13 exact SNF/minors detect mutation from primitive z to doubled 2z",
          primitive_h1 == (0, ()) and primitive_snf == (1,)
          and primitive_minor == 1 and doubled_h1 == (0, (2,))
          and doubled_snf == (2,) and doubled_minor == 2)
    doubled = replace(
        ac_atlas.work72_comparison.collapse, target_boundary=(2, -2, -2)
    )
    forged_work72 = reseal(replace(
        ac_atlas.work72_comparison, collapse=doubled,
        primitive_class=(2, -2, -2), primitive=False
    ), "comparison_digest")
    check("F14 a doubled primitive boundary is rejected integrally",
          not forged_work72.verifies())
    survival = reseal(replace(
        ac_atlas.work72_comparison, survives_inclusion=True
    ), "comparison_digest")
    check("F15 Work-72 class survival cannot be assumed after inclusion",
          not survival.verifies())
    fake_scalar = reseal(replace(
        ac_atlas.bounded_fillers[0], witness="scalar defect telescope"
    ), "filler_digest")
    forged_fillers = reseal(replace(
        ac_atlas, bounded_fillers=(fake_scalar,)
    ), "atlas_digest")
    check("F16 a scalar defect telescope cannot replace the literal cellular filler",
          fake_scalar.verifies() and not forged_fillers.verifies())
    square = geo.vv_peiffer[0]
    context_mutation = list(square.occurrence_contexts)
    first = context_mutation[0]
    context_mutation[0] = (first[0], first[1] + (999,), first[2], first[3])
    forged_context = reseal(replace(
        square, occurrence_contexts=tuple(context_mutation)
    ), "square_digest")
    check("F17 a geometric occurrence context cannot be altered", not forged_context.verifies())
    complete_vv = reseal(replace(
        square, occurrence_complete=True
    ), "square_digest")
    check("F18 one VV representative cannot stand for all occurrences",
          not complete_vv.verifies())
    geometric_filler = reseal(replace(square, filler="Peiffer filler"), "square_digest")
    check("F19 a commuting carrier endpoint cannot be promoted to a filler",
          not geometric_filler.verifies())
    hh_index, hh = next((i, row) for i, row in enumerate(geo.census)
                        if row.family is gis.GeometricFamily.HORIZONTAL_HORIZONTAL)
    fake_hh = replace(hh, schema_pair_count=1, vacuous=False,
                      completeness=gis.GeometricCompleteness.NOT_ESTABLISHED)
    census = list(geo.census)
    census[hh_index] = fake_hh
    forged_hh = reseal(replace(geo, census=tuple(census)), "atlas_digest")
    check("F20 the exact empty horizontal family cannot gain a fake pair",
          fake_hh.verifies() and not forged_hh.verifies())
    omitted_family = reseal(replace(geo, census=geo.census[:-1]), "atlas_digest")
    check("F21 omission of equation coherence is aggregate-visible",
          not omitted_family.verifies())
    comparison = geo.pac_comparison
    maps_only = reseal(replace(
        comparison, generator_map=(("R.AZ", "Mv.1-4"),)
    ), "comparison_digest")
    check("F22 maps without typed objects and naturality do not create a comparison",
          not maps_only.verifies())
    transferred = reseal(replace(
        comparison, complete=True, transfer_claim=True
    ), "comparison_digest")
    check("F23 an unavailable comparison cannot transfer coherence", not transferred.verifies())
    stale = reseal(replace(
        geo, total_presentation_digest=geo.mh_digest
    ), "atlas_digest")
    check("F24 the candidate/horizontal digest cannot replace frozen M_total",
          not stale.verifies())


def repository_panel(ac_atlas: acs.ACSquareAtlas, geo: gis.GeometricSquareAtlas) -> None:
    section("G. Lean, artifacts, and phase-aware records")
    required = (
        "apoly/ac_modulo_squares.py", "apoly/geometric_interchange.py",
        "env-lean/EnvLean/ACModuloSquares.lean",
        "env-lean/EnvLean/GeometricInterchange.lean",
        "experiments/exp108_ac_modulo_squares.py", "work-93.md",
    )
    check("G1 all six primary Work-93 artifacts exist",
          all((ROOT / path).is_file() for path in required))
    root_lean = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
    check("G2 aggregate Lean imports both Work-93 modules exactly once",
          root_lean.count("import EnvLean.ACModuloSquares\n") == 1
          and root_lean.count("import EnvLean.GeometricInterchange\n") == 1)
    lean_sources = tuple((ROOT / path).read_text(encoding="utf-8") for path in required[2:4])
    check("G3 Lean sources contain no sorry, custom axiom, or admit command",
          all(not re.search(r"\b(sorry|axiom|admit)\b", source)
              for source in lean_sources))
    check("G4 Lean keeps boundary and filler types separate",
          "structure SquareBoundary" in lean_sources[0]
          and "structure Filler" in lean_sources[0]
          and "def mulPeifferBoundary" in lean_sources[0]
          and "structure PeifferResidual" in lean_sources[0]
          and "structure VerticalSquare" in lean_sources[1]
          and "structure VerticalSquareFiller" in lean_sources[1])
    env = {**os.environ, "PATH": f"{Path.home() / '.elan/bin'}:{os.environ.get('PATH', '')}"}
    lean_runs = tuple(subprocess.run(
        ["lake", "env", "lean", path.split("env-lean/")[1]],
        cwd=ROOT / "env-lean", text=True, capture_output=True, env=env, check=False,
    ) for path in required[2:4])
    check("G5 both focused Lean artifacts recompile",
          all(run.returncode == 0 for run in lean_runs),
          "Lean PASS" if all(run.returncode == 0 for run in lean_runs)
          else tuple(run.stderr[-300:] for run in lean_runs))
    production = "\n".join((ROOT / path).read_text(encoding="utf-8") for path in required[:2])
    check("G6 production uses no random, float, numerical, or timeout fallback",
          all(token not in production for token in (
              "import random", "from random", "numpy", "float(", "time.time", "timeout=",
          )))
    work = " ".join((ROOT / "work-93.md").read_text(encoding="utf-8").split()).replace("`", "")
    check("G7 Work log records every exact AC family count",
          all(token in work for token in ("5", "22", "12", "32", "20", "S(E)")))
    check("G8 Work log records empty Mh and the nonvacuous VV control",
          all(token in work for token in ("M_h = empty", "2 -> 3", "vacuous", "structural/move")))
    check("G9 Work log retains all global nonclaims",
          all(token in work for token in (
              "not establish coherence", "not establish finite derivation type",
              "not occurrence-complete", "no typed generator map",
              "arbitrary outer contexts", "resource naturality",
          )))
    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    records = {row["id"]: row for row in ledger["records"]}
    required_records = (
        "rewrite.ac-mixed-completion", "rewrite.geometric-mixed-completion",
    )
    planned = (
        ledger["updated_after_work"] < 93
        and all(records[key]["status"] == "open" for key in required_records)
    )
    promoted = (
        ledger["updated_after_work"] >= 93
        and all(records[key]["status"] in ("computed", "presentation_only", "open")
                for key in required_records)
        and all(set(required) <= set(records[key]["evidence"])
                and set(required) <= set(ledger["artifact_index"][key])
                for key in required_records)
    )
    check("G10 ledger permits only the planned or evidence-bound Work-93 phase",
          planned or promoted)
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage_rows = tuple(line for line in coverage.splitlines()
                       if line.startswith("| 93 | `exp108` |"))
    check("G11 cumulative coverage has at most one phase-aware Work-93 row",
          len(stage_rows) <= 1
          and (not stage_rows or any(word in stage_rows[0]
                                     for word in ("planned", "live", "complete"))))
    hashes = {path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
              for path in required}
    check("G12 all primary artifact hashes are exact and pairwise distinct",
          all(re.fullmatch(r"[0-9a-f]{64}", value) for value in hashes.values())
          and len(set(hashes.values())) == len(hashes))
    print("\nArtifact SHA-256", flush=True)
    for path, value in hashes.items():
        print(f"  {path}: {value}", flush=True)
    print(f"  AC atlas: {ac_atlas.atlas_digest}", flush=True)
    print(f"  geometric atlas: {geo.atlas_digest}", flush=True)


print("Experiment 108 -- AC-modulo and geometric square atlases", flush=True)
_ac = acs.build_ac_square_atlas()
_geo = gis.build_geometric_square_atlas()
aggregate_panel(_ac, _geo)
ac_boundary_panel(_ac)
prerequisite_panel(_ac)
work72_panel(_ac)
geometric_panel(_geo)
attack_panel(_ac, _geo)
repository_panel(_ac, _geo)

EXPECTED_CHECKS = 110
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
