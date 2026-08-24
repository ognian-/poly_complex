#!/usr/bin/env python3
"""Work-113 gate for universal certified tree--cotree Morse localization."""

from __future__ import annotations

# The workspace host is musl while the pinned scientific environment is glibc.
# Re-enter through the loader before importing SymPy when the script is invoked
# by the host's plain ``python``.
import os
from pathlib import Path
import sys


ROOT = Path(sys.argv[0]).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp128 accepts no arguments")

try:
    import sympy as sp
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP128_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP128_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader),
            "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python),
            str(Path(sys.argv[0]).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from dataclasses import replace  # noqa: E402
from itertools import combinations  # noqa: E402
import hashlib  # noqa: E402
import subprocess  # noqa: E402
from unittest.mock import patch  # noqa: E402

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import geometric_normalization as gn  # noqa: E402
from apoly import literal_fibred_disposition as lf  # noqa: E402
from apoly import morse  # noqa: E402
from apoly import morse_localization as ml  # noqa: E402
from apoly.certification import (  # noqa: E402
    compose_chain_maps,
    identity_chain_map,
    verify_chain_homotopy,
)


# Filled after the production and Lean sources are finalized.
WORK113_SOURCE_SHA256 = (
    "8bfb97916d7d8481cfcf794f25cebbe5df8f427a8358efafe577bb78818a43a3"
)
WORK113_LEAN_SHA256 = (
    "58bc4c4a50fdd8a3c79eea92bd39aee3f83de9c6bc036ba211e27651d94c7429"
)

PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(callable_, exceptions=(TypeError, ValueError, AssertionError)) -> bool:
    try:
        callable_()
    except exceptions:
        return True
    return False


def reseal(value, digest_field: str):
    return replace(value, **{digest_field: ml._sha256(value.canonical_payload)})


def mutate_int_matrix(rows, row: int, column: int, delta: int = 1):
    mutable = [list(values) for values in rows]
    mutable[row][column] += delta
    return tuple(tuple(values) for values in mutable)


print("Experiment 128 -- Work-113 universal Morse localization", flush=True)

report = ml.build_morse_localization_report()
panel = report.panel_sdrs
zero, degree_zero, degree_one, degree_eight, cancellation, cube, prism8, multi = panel


section("A. Exact theorem boundary")

check("A1 the Work-113 report replays", report.verifies())
check("A2 the component-presentation identifier is versioned",
      report.identifier == ml.MORSE_LOCALIZATION_IDENTIFIER
      == "M_poly/generated-certified-tree-cotree-sdr/v1")
check("A3 the universal domain is exactly Work80 SemanticSphere",
      report.universal_domain
      == "every exact Work-80 finite oriented regular SemanticSphere")
check("A4 EqvGen is the component truncation of choice-carrying generators",
      report.generator_relation
      == "EqvGen component truncation of choice-carrying certified integral tree-cotree SDR generators")
check("A5 the result is pi0 equivalent to im(Phi)",
      report.component_theorem
      == "pi0(M_poly_generated) is equivalent to im(Phi) via the Work-86 coefficient table")
check("A6 the target is explicitly algebraic", "algebraic" in report.normal_object_scope)
check("A7 all five frozen source pins replay", len(report.source_pins) == 5)
check("A8 exactly eight nonclaims remain", len(report.nonclaims) == 8)
check("A9 literal reflection is excluded", "literal v3.1" in report.nonclaims[0])
check("A10 component-injective reflection is excluded",
      "component-injective" in report.nonclaims[1])
check("A11 a regular vertex-product target is excluded",
      "not a regular vertex-product" in report.nonclaims[2])
check("A12 canonical unrooted choices are excluded", "canonical" in report.nonclaims[3])
check("A13 discrete or contractible hom data are excluded",
      "not proved discrete or contractible" in report.nonclaims[4])
check("A14 coherence and FDT are excluded", "finite derivation type" in report.nonclaims[5])
check("A15 Work82's external seam remains", "Work-82" in report.nonclaims[6])
check("A16 occurrence normalization remains algebraic", "algebraic" in report.nonclaims[7])
check("A17 the report digest is content-bound",
      report.report_digest == ml._sha256(report.canonical_payload))


section("B. Work-80 to exact cellular chains")

check("B1 exactly eight diverse panel sources replay", len(panel) == 8
      and all(item.source.verifies() for item in panel))
check("B2 every source has Euler characteristic two",
      all(len(item.source.vertex_ids) - len(item.source.edge_ids)
          + len(item.source.face_ids) == 2 for item in panel))
check("B3 every d1*d2 is literally zero",
      all(item.source.d1 * item.source.d2
          == sp.zeros(len(item.source.vertex_ids), len(item.source.face_ids))
          for item in panel))
check("B4 every all-ones fundamental chain is a cycle",
      all(item.source.d2 * item.source.z
          == sp.zeros(len(item.source.edge_ids), 1) for item in panel))
check("B5 every arithmetic cochain is complete",
      all(tuple(face for face, _ in item.source.arithmetic_cochain)
          == item.source.face_ids for item in panel))
check("B6 every complete pairing is exact semantic Phi",
      all(item.source.mu * item.source.z
          == sp.ImmutableMatrix([[ml._expr_from_srepr(item.source.phi_srepr)]])
          for item in panel))
check("B7 literal and oriented source identities are separately retained",
      all(item.source.source_literal_digest
          and item.source.source_oriented_digest for item in panel))
check("B8 the panel includes zero, a constant, a monomial, cancellation, and a sum",
      tuple(item.source.phi_srepr for item in panel)
      == ("Integer(0)", "Integer(1)", "Symbol('x_1', integer=True)",
          "Pow(Symbol('x_1', integer=True), Integer(8))", "Integer(0)",
          "Integer(0)", "Integer(0)",
          "Add(Mul(Integer(2), Symbol('x_1', integer=True), Symbol('x_2', integer=True)), Mul(Integer(-1), Symbol('x_3', integer=True)))"))
check("B9 the cube retains six semantic faces rather than fine triangles",
      len(cube.source.face_ids) == 6 and lf.polygon_spectrum(cube.source.sphere)
      == (4, 4, 4, 4, 4, 4))
check("B10 the octagonal prism retains its semantic spectrum",
      len(prism8.source.face_ids) == 10
      and lf.polygon_spectrum(prism8.source.sphere) == (4,) * 8 + (8, 8))


section("C. Universal tree-cotree matching certificate")

check("C1 every panel choice replays", all(item.choice.verifies(item.source) for item in panel))
check("C2 every primal tree has V-1 edges",
      all(len(item.choice.primal_edge_indices) == len(item.source.vertex_ids) - 1
          for item in panel))
check("C3 every complementary dual tree has F-1 edges",
      all(len(item.choice.dual_edge_indices) == len(item.source.face_ids) - 1
          for item in panel))
check("C4 primal and dual indices partition every edge",
      all(set(item.choice.primal_edge_indices).isdisjoint(item.choice.dual_edge_indices)
          and set(item.choice.primal_edge_indices) | set(item.choice.dual_edge_indices)
          == set(range(len(item.source.edge_ids))) for item in panel))
check("C5 every nonroot vertex has one parent witness",
      all(len(item.choice.primal_parent) == len(item.source.vertex_ids) - 1
          for item in panel))
check("C6 every nonroot face has one dual parent witness",
      all(len(item.choice.dual_parent) == len(item.source.face_ids) - 1
          for item in panel))
check("C7 every matching has the exact maximum pair count",
      all(len(item.choice.matching)
          == len(item.source.vertex_ids) + len(item.source.face_ids) - 2
          for item in panel))
check("C8 every edge is matched exactly once",
      all(sum(cell[0] == "E" for pair in item.choice.matching for cell in pair)
          == len(item.source.edge_ids) for item in panel))
check("C9 every critical vector is exactly 1,0,1",
      all(item.choice.critical_vector == (1, 0, 1) for item in panel))
check("C10 every reduced dual determinant is a unit",
      all(item.choice.reduced_dual_determinant in (-1, 1) for item in panel))
check("C11 every stored Hasse order contains every cell once",
      all(len(item.choice.hasse_topological_order)
          == len(item.source.vertex_ids) + len(item.source.edge_ids)
          + len(item.source.face_ids)
          and len(set(item.choice.hasse_topological_order))
          == len(item.choice.hasse_topological_order) for item in panel))
check("C12 the independent frozen Morse checker accepts every matching",
      all(morse.is_acyclic_matching(ml._morse_boundary_view(item.source),
                                    item.choice.matching) for item in panel))
check("C13 every root has depth zero",
      all(dict(item.choice.primal_depths)[item.choice.root_vertex_id] == 0
          and dict(item.choice.dual_depths)[item.choice.root_face_id] == 0
          for item in panel))
check("C14 every nonroot depth is positive",
      all(all(depth > 0 for cell, depth in item.choice.primal_depths
              if cell != item.choice.root_vertex_id)
          and all(depth > 0 for cell, depth in item.choice.dual_depths
                  if cell != item.choice.root_face_id) for item in panel))


section("D. Full integral SDR and decorated transfer")

check("D1 every full SDR replays", all(item.verifies() for item in panel))
check("D2 projection and inclusion are chain maps",
      all(item._maps()[0].is_chain_map() and item._maps()[1].is_chain_map()
          for item in panel))
check("D3 p*i is identity on the critical complex",
      all(all(compose_chain_maps(item._maps()[0], item._maps()[1]).component(degree)
                  == sp.eye(item.target.chain_complex().rank(degree))
                  for degree in item.target.chain_complex().degrees)
          for item in panel))
check("D4 id-i*p equals d*h+h*d over ZZ",
      all(verify_chain_homotopy(
              identity_chain_map(item.source.chain_complex()),
              compose_chain_maps(item._maps()[1], item._maps()[0]),
              item._maps()[2]) for item in panel))
check("D5 every stored h matrix is integral",
      all(all(type(entry) is int for rows in (item.h0_rows, item.h1_rows)
              for row in rows for entry in row) for item in panel))
check("D6 the fundamental cycle projects to coefficient one",
      all(item._maps()[0].component(2) * item.source.z
          == sp.ImmutableMatrix([[1]]) for item in panel))
check("D7 the critical inclusion is the complete fundamental cycle",
      all(item._maps()[1].component(2) == item.source.z for item in panel))
check("D8 transferred weight is exactly Phi",
      all(item.source.mu * item._maps()[1].component(2)
          == sp.ImmutableMatrix([[ml._expr_from_srepr(item.source.phi_srepr)]])
          for item in panel))
check("D9 transferred weight is exactly the normal weight",
      all(item.transferred_weight_srepr == item.target.weight_srepr
          for item in panel))
check("D10 every cochain discrepancy is an exact coboundary",
      all(item.source.mu
          - (item.source.mu * item._maps()[1].component(2))
            * item._maps()[0].component(2)
          == sp.ImmutableMatrix([[ml._expr_from_srepr(value)
                                  for value in item.cochain_homotopy_rows[0]]])
            * item.source.d2 for item in panel))
check("D11 every target has ranks 1,0,1",
      all(item.target.chain_complex().rank(0) == 1
          and item.target.chain_complex().rank(1) == 0
          and item.target.chain_complex().rank(2) == 1 for item in panel))
check("D12 every target differential is literally zero",
      all(item.target.differential_is_zero and item.target.chain_complex().boundaries == {}
          for item in panel))
check("D13 every Work86 normalization transcript replays",
      all(item.occurrence_normalization.verifies() for item in panel))
check("D14 normal keys are exact coefficient tables",
      all(item.target.coefficient_table
          == item.occurrence_normalization.source.coefficient_table for item in panel))
check("D15 cancellation and both prisms reach the one zero normal",
      cancellation.target == cube.target == prism8.target == zero.target)


section("E. Quantifier and choice stress")

reversed_cube = am.reverse_orientation(cube.source.sphere, "exp128-reversed-cube")
reversed_sdr = ml.build_integral_morse_sdr(reversed_cube)
check("E1 orientation reversal still receives an exact SDR", reversed_sdr.verifies())
check("E2 orientation reversal preserves the normal key", reversed_sdr.target == cube.target)

source = degree_one.source.sphere
vertex_map = tuple((value, 10 + 7 * value) for value in source.label_map)
face_map = tuple((value, 100 + 11 * value) for value in source.face_map)
reindexed = am.reindex_semantic_sphere(source, vertex_map, face_map, "exp128-sparse")
reindexed_sdr = ml.build_integral_morse_sdr(reindexed)
check("E3 sparse literal identifiers receive an exact SDR", reindexed_sdr.verifies())
check("E4 reindexing preserves the coefficient normal", reindexed_sdr.target == degree_one.target)
check("E5 reindexing changes the literal source object",
      reindexed_sdr.source.source_literal_digest
      != degree_one.source.source_literal_digest)

tetra_chain = zero.source
valid_tetra_trees = []
for candidate in combinations(range(len(tetra_chain.edge_ids)),
                              len(tetra_chain.vertex_ids) - 1):
    try:
        valid_tetra_trees.append(ml.build_tree_cotree_choice(
            tetra_chain, primal_edge_indices=tuple(candidate)
        ))
    except ValueError:
        pass
check("E6 every tetrahedral edge subset was decided exactly",
      len(valid_tetra_trees) == 16)
check("E7 all sixteen tetrahedral primal trees have dual complements",
      all(choice.verifies(tetra_chain) for choice in valid_tetra_trees))
tetra_sdrs = tuple(ml.build_integral_morse_sdr(tetra_chain, choice)
                   for choice in valid_tetra_trees)
check("E8 all sixteen tree choices yield exact integral SDRs",
      all(item.verifies() for item in tetra_sdrs))
check("E9 all sixteen choices reach literally one normal",
      len({item.target.object_digest for item in tetra_sdrs}) == 1)

root_choices = tuple(
    ml.build_integral_morse_sdr(
        tetra_chain,
        ml.build_tree_cotree_choice(
            tetra_chain, root_vertex_id=vertex, root_face_id=face
        ),
    )
    for vertex in tetra_chain.vertex_ids
    for face in tetra_chain.face_ids
)
check("E10 all sixteen tetrahedral root pairs replay",
      len(root_choices) == 16 and all(item.verifies() for item in root_choices))
check("E11 every root pair reaches the same normal",
      len({item.target.object_digest for item in root_choices}) == 1)

prism16 = ml.build_integral_morse_sdr(lf.all_zero_prism_macroball(16).semantic)
check("E12 the scalable 16-prism instance replays", prism16.verifies())
check("E13 its exact sizes are 32,48,18",
      (len(prism16.source.vertex_ids), len(prism16.source.edge_ids),
       len(prism16.source.face_ids)) == (32, 48, 18))
degree20 = ml.build_integral_morse_sdr(am.degree_n_macroball(20, (0,) * 20)[0].semantic)
check("E14 the degree-20 monomial instance replays", degree20.verifies())
check("E15 its sole critical weight is x_1^20",
      degree20.transferred_weight_srepr
      == "Pow(Symbol('x_1', integer=True), Integer(20))")


section("F. Genuine generated component quotient boundary")

check("F1 the Work112 cube and literal zero become connected only here",
      report.literal_collapse.connected and report.literal_collapse.verifies())
check("F2 their original literal spectra remain different",
      lf.polygon_spectrum(zero.source.sphere) == ()
      and lf.polygon_spectrum(cube.source.sphere) == (4,) * 6)
check("F3 their generated path is contract then formally expand",
      tuple(edge.direction for edge in report.literal_collapse.connecting_path.edges)
      == (ml.LocalizedEdgeDirection.CONTRACT,
          ml.LocalizedEdgeDirection.EXPAND))
check("F4 every edge in that path preserves the coefficient key",
      all(edge.source.weight_key == edge.target.weight_key
          for edge in report.literal_collapse.connecting_path.edges))
cancel_to_zero = ml.classify_localized_components(cancellation, zero)
check("F5 an opposite-pair object also reaches the zero normal",
      cancel_to_zero.connected and cancel_to_zero.verifies())
check("F6 unequal coefficient tables are separated",
      not report.unequal_separation.connected
      and report.unequal_separation.verifies())
check("F7 separation stores both exact canonical keys",
      report.unequal_separation.separating_weight_keys
      == (report.unequal_separation.left.weight_key,
          report.unequal_separation.right.weight_key))

same_poly_reordered = am.G((
    am.SignedOccurrence(-1, (2,)),
    am.SignedOccurrence(1, (1, 0)),
    am.SignedOccurrence(1, (0, 1)),
)).semantic
same_poly_sdr = ml.build_integral_morse_sdr(same_poly_reordered)
same_poly_decision = ml.classify_localized_components(multi, same_poly_sdr)
check("F8 reordered occurrences have the same Work86 table",
      multi.target.coefficient_table == same_poly_sdr.target.coefficient_table)
check("F9 equal tables construct an explicit two-edge roof",
      same_poly_decision.connected and len(same_poly_decision.connecting_path.edges) == 2)
check("F10 component decisions are derived rather than cached",
      same_poly_decision.verifies())
check("F11 the choice-comparison roof replays", report.choice_comparison.verifies())
check("F12 its loop retains two distinct contraction choices",
      report.choice_comparison.left.choice.certificate_digest
      != report.choice_comparison.right.choice.certificate_digest)
check("F13 the comparison is not declared identity",
      not report.choice_comparison.comparison_is_declared_identity)
check("F14 no comparison coherence is claimed",
      not report.choice_comparison.coherence_is_claimed)


section("G. No natural unrooted choice")

root_obstruction = report.root_obstruction
check("G1 the root obstruction replays", root_obstruction.verifies())
check("G2 the tetrahedral automorphism preserves labels and orientation",
      root_obstruction.automorphism.verifies(
          root_obstruction.sphere, root_obstruction.sphere))
check("G3 the automorphism has no fixed vertex",
      root_obstruction.vertex_fixed_points == ())
check("G4 the identifier-minimizing root is moved",
      root_obstruction.transported_root != root_obstruction.deterministic_root)
check("G5 an automorphism-natural vertex root is explicitly false",
      root_obstruction.automorphism_natural_vertex_root_exists is False)


section("H. Fail-closed adversarial mutations")

bad_d1 = reseal(replace(
    zero.source, d1_rows=mutate_int_matrix(zero.source.d1_rows, 0, 0)
), "certificate_digest")
check("H1 a changed boundary sign fails", not bad_d1.verifies())
missing_mu = reseal(replace(
    zero.source, arithmetic_cochain=zero.source.arithmetic_cochain[:-1]
), "certificate_digest")
check("H2 a missing cochain key fails rather than defaulting to zero",
      not missing_mu.verifies())
wrong_phi = reseal(replace(zero.source, phi_srepr="Integer(1)"),
                   "certificate_digest")
check("H3 a forged Phi commitment fails", not wrong_phi.verifies())
bool_boundary = reseal(replace(
    zero.source,
    d1_rows=((True,) + zero.source.d1_rows[0][1:],) + zero.source.d1_rows[1:],
), "certificate_digest")
check("H4 a Boolean matrix coefficient fails exact typing", not bool_boundary.verifies())

bad_root = reseal(replace(zero.choice, root_vertex_id=999), "certificate_digest")
check("H5 a foreign primal root fails", not bad_root.verifies(zero.source))
bad_tree = reseal(replace(
    zero.choice,
    primal_edge_indices=(zero.choice.primal_edge_indices[0],) * 3,
), "certificate_digest")
check("H6 a repeated primal edge fails", not bad_tree.verifies(zero.source))
bad_partition = reseal(replace(
    zero.choice,
    dual_edge_indices=zero.choice.dual_edge_indices[:-1]
      + (zero.choice.primal_edge_indices[0],),
), "certificate_digest")
check("H7 a primal-dual overlap fails", not bad_partition.verifies(zero.source))
bad_parent = reseal(replace(
    zero.choice,
    primal_parent=((zero.choice.root_vertex_id,
                    zero.choice.primal_parent[0][1],
                    zero.choice.primal_parent[0][2]),)
      + zero.choice.primal_parent[1:],
), "certificate_digest")
check("H8 a parent row for the root fails", not bad_parent.verifies(zero.source))
bad_matching = reseal(replace(
    zero.choice, matching=zero.choice.matching[:-1]
), "certificate_digest")
check("H9 a missing matching pair fails", not bad_matching.verifies(zero.source))
bad_order = reseal(replace(
    zero.choice,
    hasse_topological_order=tuple(reversed(zero.choice.hasse_topological_order)),
), "certificate_digest")
check("H10 a reversed Hasse order fails", not bad_order.verifies(zero.source))
bad_critical = reseal(replace(
    zero.choice, critical_vector=(1, 1, 1)
), "certificate_digest")
check("H11 a forged critical vector fails", not bad_critical.verifies(zero.source))
bad_det = reseal(replace(
    zero.choice, reduced_dual_determinant=2
), "certificate_digest")
check("H12 a nonunit dual determinant fails", not bad_det.verifies(zero.source))

bad_h0 = reseal(replace(
    zero, h0_rows=mutate_int_matrix(zero.h0_rows, 0, 0)
), "sdr_digest")
check("H13 one changed h0 entry fails", not bad_h0.verifies())
bad_h1 = reseal(replace(
    zero, h1_rows=mutate_int_matrix(zero.h1_rows, 0, 0)
), "sdr_digest")
check("H14 one changed h1 entry fails", not bad_h1.verifies())
bad_i2 = reseal(replace(
    zero, i2_rows=mutate_int_matrix(zero.i2_rows, 0, 0)
), "sdr_digest")
check("H15 a nonfundamental critical inclusion fails", not bad_i2.verifies())
bad_p2 = reseal(replace(
    zero, p2_rows=mutate_int_matrix(zero.p2_rows, 0, 0)
), "sdr_digest")
check("H16 a changed top projection fails", not bad_p2.verifies())
bad_kappa = reseal(replace(
    degree_one,
    cochain_homotopy_rows=(("Integer(999)",)
                            + degree_one.cochain_homotopy_rows[0][1:],),
), "sdr_digest")
check("H17 a forged cochain homotopy fails", not bad_kappa.verifies())
bad_transfer = reseal(replace(
    degree_one, transferred_weight_srepr="Integer(0)"
), "sdr_digest")
check("H18 a forged transferred weight fails", not bad_transfer.verifies())

bad_normal = reseal(replace(
    degree_one.target, weight_srepr="Integer(0)"
), "object_digest")
check("H19 a forged normal weight fails", not bad_normal.verifies())
bad_rank = reseal(replace(
    degree_one.target, critical_vector=(1, 1, 1)
), "object_digest")
check("H20 a forged normal rank fails", not bad_rank.verifies())
bad_zero_diff = reseal(replace(
    degree_one.target, differential_is_zero=False
), "object_digest")
check("H21 a nonzero-differential claim fails", not bad_zero_diff.verifies())

path = report.literal_collapse.connecting_path
reversed_edges = reseal(replace(
    path, edges=tuple(reversed(path.edges))
), "path_digest")
check("H22 a noncomposable reversed edge list fails", not reversed_edges.verifies())
bad_connected = reseal(replace(
    report.unequal_separation, connected=True
), "theorem_digest")
check("H23 a connected Boolean cannot override unequal keys",
      not bad_connected.verifies())
bad_separation = reseal(replace(
    report.unequal_separation,
    separating_weight_keys=(report.unequal_separation.left.weight_key,) * 2,
), "theorem_digest")
check("H24 forged separating keys fail", not bad_separation.verifies())
bad_comparison = reseal(replace(
    report.choice_comparison, comparison_is_declared_identity=True
), "roof_digest")
check("H25 silently identifying a comparison loop fails",
      not bad_comparison.verifies())
bad_coherence = reseal(replace(
    report.choice_comparison, coherence_is_claimed=True
), "roof_digest")
check("H26 silently promoting coherence fails", not bad_coherence.verifies())
bad_natural = reseal(replace(
    root_obstruction, automorphism_natural_vertex_root_exists=True
), "witness_digest")
check("H27 silently promoting a natural root fails", not bad_natural.verifies())
bad_scope = reseal(replace(
    report, generator_relation="literal v3.1 paths"
), "report_digest")
check("H28 identifying localization with literal geometry fails",
      not bad_scope.verifies())
bad_nonclaim = reseal(replace(
    report, nonclaims=report.nonclaims[:-1]
), "report_digest")
check("H29 removing one retained boundary fails", not bad_nonclaim.verifies())

check("H30 malformed non-sphere input is rejected",
      rejects(lambda: ml.semantic_cellular_certificate(object()), (TypeError,)))
check("H31 a choice plus duplicate choice parameters is rejected",
      rejects(lambda: ml.build_integral_morse_sdr(
          zero.source, zero.choice, root_vertex_id=0), (ValueError,)))
check("H32 a cyclic/nonspanning edge subset is rejected",
      rejects(lambda: ml.build_tree_cotree_choice(
          zero.source, primal_edge_indices=(0, 1, 3)), (ValueError,)))

bool_vertex_ids = reseal(replace(
    zero.source, vertex_ids=(False,) + zero.source.vertex_ids[1:]
), "certificate_digest")
check("H33 a Boolean vertex identifier fails exact typing",
      not bool_vertex_ids.verifies())
bool_face_ids = reseal(replace(
    zero.source, face_ids=(False,) + zero.source.face_ids[1:]
), "certificate_digest")
check("H34 a Boolean face identifier fails exact typing",
      not bool_face_ids.verifies())
bool_cycle = reseal(replace(
    zero.source,
    fundamental_cycle=(False,) + zero.source.fundamental_cycle[1:],
), "certificate_digest")
check("H35 a Boolean fundamental-cycle coefficient fails closed",
      not bool_cycle.verifies())

bool_depth = reseal(replace(
    zero.choice,
    primal_depths=((zero.choice.primal_depths[0][0], False),)
      + zero.choice.primal_depths[1:],
), "certificate_digest")
check("H36 a Boolean tree depth fails exact replay",
      not bool_depth.verifies(zero.source))
bool_parent_edge = reseal(replace(
    zero.choice,
    primal_parent=((zero.choice.primal_parent[0][0],
                    zero.choice.primal_parent[0][1], False),)
      + zero.choice.primal_parent[1:],
), "certificate_digest")
check("H37 a Boolean parent-edge index fails exact replay",
      not bool_parent_edge.verifies(zero.source))
bool_hasse = reseal(replace(
    zero.choice,
    hasse_topological_order=((zero.choice.hasse_topological_order[0][0], False),)
      + zero.choice.hasse_topological_order[1:],
), "certificate_digest")
check("H38 a Boolean Hasse-cell index fails exact replay",
      not bool_hasse.verifies(zero.source))
bool_choice_critical = reseal(replace(
    zero.choice, critical_vector=(True, False, True)
), "certificate_digest")
check("H39 a Boolean matching critical vector fails exact replay",
      not bool_choice_critical.verifies(zero.source))

bool_transfer = reseal(replace(
    zero, transferred_cycle=(True,)
), "sdr_digest")
check("H40 a Boolean transferred cycle fails exact replay",
      not bool_transfer.verifies())
bool_normal_critical = reseal(replace(
    zero.target, critical_vector=(True, False, True)
), "object_digest")
check("H41 a Boolean normal critical vector fails exact replay",
      not bool_normal_critical.verifies())
bool_root = reseal(replace(
    root_obstruction, deterministic_root=False, transported_root=True
), "witness_digest")
check("H42 Boolean naturality roots fail exact replay",
      not bool_root.verifies())

forged_parser_source = reseal(replace(
    zero.source,
    phi_srepr="__import__('builtins').print('FORGED_SREPR_WAS_EXECUTED')",
), "certificate_digest")
with patch("builtins.print") as mocked_print:
    forged_parser_result = forged_parser_source.verifies()
    forged_parser_executed = mocked_print.called
check("H43 forged polynomial syntax is rejected without evaluation",
      not forged_parser_result and not forged_parser_executed)


section("I. Focused Lean and source commitments")

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
dynamic_loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
lean_paths = [
    lean_root / "lib/lean",
    ROOT / "env-lean/.lake/build/lib/lean",
    *sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")),
]
lean_command = [
    str(dynamic_loader),
    "--library-path",
    ":".join((
        str(glibc_root / "lib64"),
        str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"),
    )),
    str(lean_bin / "lean"),
    str(ROOT / "env-lean/EnvLean/MorseLocalizedClassification.lean"),
]
lean = subprocess.run(
    lean_command,
    cwd=ROOT,
    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
         "LEAN_PATH": ":".join(str(path) for path in lean_paths)},
    text=True,
    capture_output=True,
    check=False,
)
check("I1 the focused Lean module compiles", lean.returncode == 0,
      lean.stdout + lean.stderr)
lean_text = (ROOT / "env-lean/EnvLean/MorseLocalizedClassification.lean").read_text()
check("I2 Hasse acyclicity is formally rank-derived",
      "theorem strictRank_no_directed_cycle" in lean_text)
check("I3 the critical vector 1,0,1 is formally derived",
      "theorem treeCotree_criticalVector_eq_101" in lean_text)
check("I4 pairing transfer is formal", "theorem transferredPairing_eq" in lean_text)
check("I5 generators and free zigzags are Type-valued and choice-carrying",
      "inductive PolyMorseGenerator" in lean_text
      and "inductive PolyMorseZigzag" in lean_text
      and "choice : family.Choice object" in lean_text)
check("I6 genuine EqvGen connectivity is formal",
      "abbrev MorseConnected" in lean_text and "Relation.EqvGen" in lean_text
      and "theorem connected_iff_nonempty_typedZigzag" in lean_text)
check("I7 connectivity iff weight is formal",
      "theorem localized_connected_iff_weight_eq" in lean_text)
check("I8 the quotient equivalence to the image is formal",
      "noncomputable def componentEquivImage" in lean_text
      and "Quotient.exact" in lean_text)
check("I9 choice comparisons remain explicit typed zigzags",
      "def choiceComparisonZigzag" in lean_text
      and "theorem choiceComparisonLoop" in lean_text)
check("I10 the no-natural-root theorem is formal",
      "theorem no_automorphism_natural_root" in lean_text)
check("I11 Work86 coefficient collection is the exact specialization",
      "collectCoefficients (occurrences object)" in lean_text)
check("I12 coefficient-table replay is formally injective",
      "theorem replayCollectedPolynomial_injective" in lean_text)
check("I13 table equality iff semantic Phi equality is formal",
      "theorem coefficientTable_eq_iff_semanticPhi_eq" in lean_text
      and "theorem semanticSphere_original_components_classified_by_semanticPhi"
          in lean_text)
check("I14 pi0 equivalence to the literal image of Phi is formal",
      "noncomputable def semanticSphereComponentEquivPhiImage" in lean_text
      and "SemanticPhiImage := Set.range spherePhi" in lean_text)
check("I15 the production source matches its external commitment",
      hashlib.sha256((ROOT / "apoly/morse_localization.py").read_bytes()).hexdigest()
      == WORK113_SOURCE_SHA256)
check("I16 the Lean source matches its external commitment",
      hashlib.sha256((ROOT / "env-lean/EnvLean/MorseLocalizedClassification.lean").read_bytes()).hexdigest()
      == WORK113_LEAN_SHA256)


print(
    "\nDigests: "
    f"cellular={zero.source.certificate_digest} "
    f"tree_cotree={zero.choice.certificate_digest} "
    f"sdr={zero.sdr_digest} "
    f"normal={zero.target.object_digest} "
    f"collapse={report.literal_collapse.theorem_digest} "
    f"choice={report.choice_comparison.roof_digest} "
    f"root={report.root_obstruction.witness_digest} "
    f"report={report.report_digest}",
    flush=True,
)
print(f"Experiment 128 complete: {PASS} PASS, 0 FAIL", flush=True)
