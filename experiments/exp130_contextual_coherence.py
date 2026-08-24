#!/usr/bin/env python3
"""Work-115 gate for contextual Z22 coherence and residual higher debt."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(sys.argv[0]).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp130 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
    from sage.all import ZZ  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP130_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP130_REEXEC"] = "1"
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
from math import gcd  # noqa: E402

from apoly import associahedral_gap as ag  # noqa: E402
from apoly import collared_zero_pachner as cz  # noqa: E402
from apoly import contextual_coherence as cc  # noqa: E402
from apoly import literal_fibred_disposition as lf  # noqa: E402
from apoly import morse_localization as ml  # noqa: E402


# Filled only after both independently reviewed sources are stable.  These
# commitments are external to the files they hash and therefore non-circular.
WORK115_SOURCE_SHA256 = (
    "e573c714f3fdf3ed369eaf9a1a08896a2a13dd8b18e3e7d63722d0a7bc66362b"
)
WORK115_LEAN_SHA256 = (
    "fa222e0bb6b8d7c9c3661e1dab941761b7ec2975288879aa985637a1f725149d"
)
WORK114_LEAN_SHA256 = (
    "bdfce6d8cd239ef478bc9b8d5a71191e0a3d7cc752bc764c40e30d3198211dba"
)

EXPECTED_FORMAL_DECLARATIONS = (
    "choiceFamilyComponentEquiv",
    "choiceFamilyComponentEquiv_toPhi",
    "choiceFamilyComponentEquiv_unique",
    "choiceFamilyComponentEquiv_self",
    "choiceFamilyComponentEquiv_symm",
    "choiceFamilyComponentEquiv_trans",
    "choiceFamilyComponentEquiv_original",
    "literalToMorseComponent_changeChoice_commutes",
    "FiniteReversibleGraph",
    "FiniteFacePresentation",
    "PathDerivation",
    "BoundedTietzeEliminationCertificate",
    "BoundedTietzeEliminationCertificate.normalize_cost_le",
    "BoundedTietzeEliminationCertificate.compare_cost_le",
    "filledPathClass_subsingleton",
    "PrimitiveTwoShellBoundary",
)

EXPECTED_RESIDUAL_OBLIGATIONS = (
    "classify every Z13/Z31 and remaining all-zero contextual overlap",
    "construct zero/wallet and wallet/wallet overlap fillers",
    "prove vertical transport through arbitrary contextual carriers",
    "compare retained v2 ground cells with contextual cells",
    "construct the full structural action on all move families",
    "fill the three equation-coherence obligations",
    "upgrade Work-113 component choice independence to coherent path-level comparisons",
)

EXPECTED_NONCLAIMS = (
    "the nine attached fillers classify only this fixed contextual Z22 atlas",
    "literal closure is replayed from Work-109 snapshots, never inferred from equal endpoints",
    "path-groupoid thinness is bounded and does not classify arbitrary occurrences or whiskerings",
    "the primitive H2 generator is unfilled; no three-cell or globular coherence is supplied",
    "Work-113 choice independence is asserted only after object-component truncation",
    "no coherent path-level comparison between arbitrary Morse choices is constructed",
    "the seven-row matrix totals 649 tagged schema-pair obligations, not a disjoint union or realized-overlap census; it has zero occurrence-complete admitted fillers",
    "no global convergence, double coherence, finite derivation type, or global theory follows",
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
    return replace(value, **{digest_field: cc._sha256(value.canonical_payload)})


def connected(nodes: set[int], edges: tuple[tuple[int, int], ...]) -> bool:
    if not nodes:
        return False
    adjacency = {node: set() for node in nodes}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    seen = {min(nodes)}
    queue = [min(nodes)]
    for node in queue:
        for neighbor in sorted(adjacency[node]):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return seen == nodes


class ExactDigestDuck:
    """Adversarial dependency that carries one real digest and always agrees."""

    def __init__(self, digest_field: str, digest: str) -> None:
        setattr(self, digest_field, digest)

    def verifies(self, *_args, **_kwargs) -> bool:
        return True


print("Experiment 130 -- Work-115 contextual coherence", flush=True)

report = cc.build_contextual_coherence_report()
atlas = report.atlas
boundaries = report.facet_boundaries
thinness = report.thinness
shell = report.primitive_two_shell
pi0 = report.pi0_choice_inputs
seam = report.formal_seam
debt = report.global_debt
cellular = ag.build_cellular_data()


section("A. Exact bounded report and source boundary")

check("A1 the Work115 aggregate report replays", report.verifies())
check("A2 the higher presentation identifier is fresh and exact",
      report.identifier == cc.CONTEXTUAL_COHERENCE_IDENTIFIER)
check("A3 the scope is one fixed reverse-collar hexagon",
      report.scope
      == "the exact 14-object hexagonal Z22 atlas in one fixed all-zero reverse collar")
check("A4 four predecessor sources are pinned", len(report.source_pins) == 4)
check("A5 all predecessor source pins replay", cc._pins_replay())
check("A6 Work69 is pinned by its exact source hash",
      report.source_pins[0]
      == ("apoly/associahedral_gap.py",
          "68e63e98dbacbf6e4f1e77232ddfad95fa366fcd269f9c15b5577a7cd5d33a3b"))
check("A7 Work109 is pinned by its exact source hash",
      report.source_pins[1]
      == ("apoly/collared_zero_pachner.py",
          "6d974e733d098ec38581544130e269a022e3ba67a2cfc1260ea2eb4350245a50"))
check("A8 Work113 is pinned by its exact source hash",
      report.source_pins[2]
      == ("apoly/morse_localization.py",
          "8bfb97916d7d8481cfcf794f25cebbe5df8f427a8358efafe577bb78818a43a3"))
check("A9 Work112 is pinned by its exact source hash",
      report.source_pins[3]
      == ("apoly/literal_fibred_disposition.py",
          "ea5679c40307c7d8282fc9f41a56b33c617f814fdf67218446bdadab4c70aab5"))
check("A10 bounded path-class thinness is admitted",
      report.bounded_path_groupoid_thin is True)
check("A11 bounded H2 is exactly Z", report.bounded_h2_is_z is True)
check("A12 globular completion remains false",
      report.bounded_globular_coherence is False)
check("A13 global coherence remains false",
      report.global_coherence_complete is False)
check("A14 all eight exact nonclaims are retained",
      report.nonclaims == EXPECTED_NONCLAIMS)


section("B. Literal 14/21/42 Work109 atlas")

check("B1 the atlas independently replays", atlas.verifies())
check("B2 the associahedral object count is fourteen",
      atlas.object_count == len(atlas.objects) == 14)
check("B3 the undirected flip count is twenty-one",
      atlas.undirected_edge_count == len(cellular.edges) == 21)
check("B4 the directed arrow count is forty-two",
      atlas.directed_arrow_count == len(atlas.arrows) == 42)
check("B5 all twenty triangle types receive exact colours",
      len(atlas.coloring.assignments) == 20
      and atlas.coloring.verifies(cellular))
check("B6 every cluster uses face IDs zero through three exactly once",
      all(tuple(sorted(row)) == (0, 1, 2, 3)
          for row in atlas.coloring.cluster_color_rows))
check("B7 every object is exact canonical Work80 geometry",
      all(row.verifies(cellular, atlas.coloring) for row in atlas.objects))
check("B8 every object has seven zero-labelled vertices",
      all(len(row.snapshot.semantic_vertices) == 7
          and all(kind == "zero" and atom is None
                  for _, kind, atom in row.snapshot.semantic_vertices)
          for row in atlas.objects))
check("B9 every object has four selected and six collar faces",
      all(len(row.selected_face_records) == 4
          and len(row.reverse_collar_records) == 6
          and len(row.snapshot.semantic_faces) == 10
          for row in atlas.objects))
check("B10 the reverse collar is literally fixed across all objects",
      len({row.reverse_collar_records for row in atlas.objects}) == 1)
check("B11 all arrows are exact ContextualZ22Arrow values",
      all(type(row) is cc.ContextualZ22Arrow for row in atlas.arrows))
check("B12 every arrow recursively reconstructs its Work109 step",
      all(row.verifies(cellular, atlas.objects) for row in atlas.arrows))
check("B13 every arrow is a certified Z22 occurrence",
      all(row.step.verifies()
          and row.step.occurrence.kind in (
              cz.ZeroPachnerKind.Z22_FORWARD,
              cz.ZeroPachnerKind.Z22_REVERSE,
          ) for row in atlas.arrows))
check("B14 every arrow has exact source and target snapshots",
      all(row.step.source == atlas.objects[row.source_vertex].snapshot
          and row.step.target == atlas.objects[row.target_vertex].snapshot
          for row in atlas.arrows))
check("B15 every changed disk leaves six collar faces literal",
      all(set(range(100, 106)).issubset(row.step.occurrence.unchanged_face_ids)
          for row in atlas.arrows))
check("B16 every edge has one forward and one reverse arrow",
      tuple((row.edge_index, row.direction) for row in atlas.arrows)
      == tuple((edge, direction) for edge in range(21)
               for direction in (1, -1)))
check("B17 every inverse pointer is involutive",
      all(atlas.arrow(edge, 1).inverse_identifier
          == atlas.arrow(edge, -1).identifier
          and atlas.arrow(edge, -1).inverse_identifier
          == atlas.arrow(edge, 1).identifier
          for edge in range(21)))
check("B18 every forward declaration constructs its stored inverse step",
      all(cc._declared_inverse_step_digest(atlas.arrow(edge, 1).step)
          == atlas.arrow(edge, -1).step.step_digest
          for edge in range(21)))
check("B19 no arrow uses endpoint equality as a cell",
      all(row.endpoint_equality_used is False
          and row.filler_identifier is None for row in atlas.arrows))
check("B20 the atlas digest is nonempty and stable within the report",
      len(atlas.atlas_digest) == 64
      and atlas.atlas_digest in report.canonical_payload)


section("C. Three square and six pentagon cells")

check("C1 all nine literal facet boundaries replay",
      len(boundaries) == 9
      and all(row.verifies(cellular, atlas) for row in boundaries))
check("C2 boundaries occur in canonical facet order",
      tuple(row.facet_index for row in boundaries) == tuple(range(9)))
check("C3 the facet census is six pentagons and three squares",
      tuple(row.length for row in boundaries).count(5) == 6
      and tuple(row.length for row in boundaries).count(4) == 3)
check("C4 every boundary is literal directed composition",
      all(row.closed_by_literal_composition is True for row in boundaries))
check("C5 each boundary arrow list has its declared length",
      all(len(row.directed_arrow_ids) == row.length for row in boundaries))
check("C6 each signed boundary is the exact Work69 cellular column",
      all(tuple(
          sum((1 if signed > 0 else -1)
              for signed in row.signed_edges if abs(signed) - 1 == edge)
          for edge in range(21)
      ) == tuple(int(cellular.facet_boundaries[edge, row.facet_index])
                  for edge in range(21)) for row in boundaries))
check("C7 exactly three separately typed square fillers exist",
      len(report.square_fillers) == 3
      and all(type(row) is cc.ContextualSquareFiller
              for row in report.square_fillers))
check("C8 exactly six separately typed pentagon fillers exist",
      len(report.pentagon_fillers) == 6
      and all(type(row) is cc.ContextualPentagonFiller
              for row in report.pentagon_fillers))
boundary_map = {row.facet_index: row for row in boundaries}
check("C9 every square filler replays against its boundary",
      all(row.verifies(boundary_map[row.facet_index])
          for row in report.square_fillers))
check("C10 every pentagon filler replays against its boundary",
      all(row.verifies(boundary_map[row.facet_index])
          for row in report.pentagon_fillers))
check("C11 every filler has an explicit identity right boundary",
      all(row.right_boundary_is_identity_path is True
          and row.right_boundary_vertex
          == boundary_map[row.facet_index].vertices[0]
          for row in report.fillers))
check("C12 fillers are attached rather than inferred from endpoints",
      all(row.attached_cell is True
          and row.inferred_from_endpoint_equality is False
          for row in report.fillers))
check("C13 each of the nine facets receives exactly one filler",
      {row.facet_index for row in report.fillers} == set(range(9)))
check("C14 all filler identifiers and digests are unique",
      len({row.identifier for row in report.fillers}) == 9
      and len({row.filler_digest for row in report.fillers}) == 9)


section("D. Nonabelian primal/dual Tietze replay")

check("D1 the path-groupoid thinness certificate replays",
      thinness.verifies(atlas, boundaries))
check("D2 the primal tree has thirteen edges",
      len(thinness.primal_tree_edges) == 13)
check("D3 exactly eight chord generators remain",
      len(thinness.chord_generator_edges) == 8)
check("D4 tree and chord edges partition all twenty-one flips",
      set(thinness.primal_tree_edges).isdisjoint(thinness.chord_generator_edges)
      and set(thinness.primal_tree_edges) | set(thinness.chord_generator_edges)
      == set(range(21)))
primal_pairs = tuple(cellular.edges[index]
                     for index in thinness.primal_tree_edges)
check("D5 the declared primal edges connect all fourteen objects",
      connected(set(range(14)), primal_pairs))
check("D6 the complementary dual graph has eight edges",
      len(thinness.dual_tree_edges) == 8)
dual_pairs = tuple((left, right) for _, left, right in thinness.dual_tree_edges)
check("D7 the complementary dual edges connect all nine facets",
      connected(set(range(9)), dual_pairs))
check("D8 every chord labels exactly one dual-tree edge",
      tuple(edge for edge, _, _ in thinness.dual_tree_edges)
      == thinness.chord_generator_edges)
check("D9 exactly eight nonabelian eliminations are stored",
      len(thinness.eliminations) == 8)
check("D10 elimination order is literal zero through seven",
      tuple(row.order for row in thinness.eliminations) == tuple(range(8)))
check("D11 every elimination replays its actual facet word",
      all(row.verifies(boundaries[row.facet_index],
                       thinness.primal_tree_edges,
                       thinness.chord_generator_edges)
          for row in thinness.eliminations))
check("D12 every remaining Tietze word is one unit generator",
      all(row.remaining_word
          == ((row.eliminated_edge_index, row.unit_exponent),)
          and row.unit_exponent in (-1, 1)
          for row in thinness.eliminations))
check("D13 all eight chord generators are eliminated once",
      {row.eliminated_edge_index for row in thinness.eliminations}
      == set(thinness.chord_generator_edges))
check("D14 the proof stores words rather than exponent vectors",
      all(row.uses_exponent_vector_only is False
          and len(row.raw_nonabelian_relator) in (4, 5)
          for row in thinness.eliminations))
check("D15 the root relator is redundant after elimination",
      thinness.root_relator_after_elimination == ())
check("D16 all twenty-one inverse bigons are bound",
      len(thinness.inverse_arrow_pairs) == 21
      and thinness.inverse_bigon_cells_declared is True)
check("D17 category-law cells are explicitly declared",
      thinness.category_law_cells_declared is True)
check("D18 abelianization was not used to infer thinness",
      thinness.nonabelian_replay is True
      and thinness.abelianization_used_to_infer_thinness is False)
check("D19 the simplified fundamental group is trivial",
      thinness.simplified_fundamental_group == "trivial group")
check("D20 every ordered endpoint pair has one filled path class",
      thinness.path_groupoid_thin is True
      and "one filled path class" in thinness.path_groupoid_conclusion)
check("D21 the conclusion remains bounded to this atlas",
      thinness.bounded_scope_only is True)


section("E. Primitive unfilled nine-face two-shell")

check("E1 the primitive shell replays against exact boundaries",
      shell.verifies(cellular, boundaries))
check("E2 the shell uses exactly all nine facet boundaries",
      len(shell.facet_boundary_digests) == 9
      and shell.facet_boundary_digests
      == tuple(row.boundary_digest for row in boundaries))
check("E3 the primitive coefficient vector is exact",
      shell.facet_coefficients == (1, -1, 1, -1, 1, -1, 1, 1, -1))
check("E4 its coefficient gcd is one",
      shell.coefficient_gcd == gcd(*shell.facet_coefficients) == 1)
check("E5 the exact cellular boundary is zero",
      shell.cellular_boundary_zero is True
      and cellular.facet_boundaries * cellular.top_boundary == 0)
check("E6 the nine-face boundary matrix has rank eight",
      shell.facet_boundary_rank == cellular.facet_boundaries.rank() == 8)
check("E7 its two-cycle kernel has rank one",
      shell.two_cycle_kernel_rank
      == cellular.smith_facets.profile.kernel_rank == 1)
check("E8 the shell explicitly records H2 equal to Z",
      shell.h2_description == "H2(contextual associahedral 2-complex; Z) = Z")
check("E9 the generator is primitive", shell.primitive is True)
check("E10 no three-cell fills the shell",
      shell.filled_by_three_cell is False
      and shell.three_cell_identifier is None)
check("E11 no globular coherence is inferred",
      shell.globular_coherence_claimed is False)
check("E12 thin path classes and nontrivial H2 remain distinct conclusions",
      thinness.path_groupoid_thin is True
      and shell.two_cycle_kernel_rank == 1
      and shell.filled_by_three_cell is False)


section("F. Work113 choice independence only at pi0")

check("F1 the pi0 choice-independence inputs replay", pi0.verifies(atlas))
check("F2 the exact Work113 localization is named",
      pi0.work113_identifier == ml.MORSE_LOCALIZATION_IDENTIFIER)
check("F3 two genuinely distinct tree-cotree choices are supplied",
      pi0.left_choice_digest != pi0.right_choice_digest)
check("F4 both exact SDR certificates replay",
      pi0.comparison_roof.left.verifies()
      and pi0.comparison_roof.right.verifies())
check("F5 both choices have one exact common normal",
      pi0.common_normal_digest
      == pi0.comparison_roof.left.target.object_digest
      == pi0.comparison_roof.right.target.object_digest)
check("F6 the Work113 comparison roof replays",
      pi0.comparison_roof.verifies())
check("F7 the classifier target is im(Phi)",
      pi0.classification_target == "im(Phi)")
check("F8 comparison factors exactly through the two equivalences",
      pi0.comparison_term == "E_left.trans(E_right.symm)")
check("F9 the comparison triangle commutes at component level",
      pi0.comparison_triangle_commutes is True)
check("F10 identity inverse and cocycle laws hold at pi0",
      pi0.identity_law is True
      and pi0.inverse_law is True
      and pi0.cocycle_law is True)
check("F11 choice is independent after component truncation",
      pi0.choice_independent_on_pi0 is True)
check("F12 no literal path map is manufactured",
      pi0.literal_path_map_constructed is False)
check("F13 path terms are not identified",
      pi0.path_terms_identified is False)
check("F14 path-level comparison coherence remains open",
      pi0.path_level_comparison_coherence is False
      and pi0.comparison_roof.coherence_is_claimed is False)


section("G. Exact selected-v3.1 global debt matrix")

inventory = lf.build_generator_inventory()
check("G1 the Work112 recursive inventory replays", inventory.verifies())
check("G2 the Work112 inventory digest is exact",
      debt.work112_inventory_digest == inventory.inventory_digest
      == "700585696372cdab0413aa4fcd33e7f5ec53532cc14d114d294da861eeecf5ec")
check("G3 the selected v3.1 identifier and digest are exact",
      debt.presentation_identifier == lf.V31_PRESENTATION_IDENTIFIER
      and debt.presentation_digest == lf.V31_PRESENTATION_DIGEST)
check("G4 the complete debt matrix replays", debt.verifies())
check("G5 exactly four vertical slots are retained",
      len(debt.vertical_slots) == 4)
check("G6 horizontal slots decompose exactly as four plus four plus six",
      (len(debt.retained_v2_horizontal_slots),
       len(debt.zero_pachner_horizontal_slots),
       len(debt.wallet_horizontal_slots)) == (4, 4, 6))
check("G7 exactly three structural slots are retained",
      len(debt.structural_slots) == 3)
all_slots = (debt.vertical_slots + debt.retained_v2_horizontal_slots
             + debt.zero_pachner_horizontal_slots
             + debt.wallet_horizontal_slots + debt.structural_slots)
check("G8 all twenty-one registered slot identifiers are unique",
      debt.total_registered_slots == len(set(all_slots)) == 21)
check("G9 horizontal and move counts are exact",
      debt.horizontal_slot_count == 14 and debt.move_slot_count == 18)
check("G10 the seven debt families are exact",
      tuple(row.family for row in debt.rows) == tuple(cc.DebtFamily))
check("G11 all seven Cartesian debt formulas are exact",
      tuple((row.left_slot_count, row.right_slot_count, row.formal_pairs)
            for row in debt.rows)
      == ((4, 4, 16), (14, 14, 196), (4, 14, 56), (3, 4, 12),
          (3, 14, 42), (18, 18, 324), (3, 1, 3)))
check("G12 the tagged schema-pair sum is 649",
      debt.total_formal_pairs == sum(row.formal_pairs for row in debt.rows) == 649)
check("G13 the 649 sum is not promoted to a disjoint occurrence count",
      debt.pair_sum_is_disjoint_occurrence_count is False)
check("G14 no realized-overlap classification is claimed",
      debt.realized_overlaps_classified is False)
check("G15 zero global fillers are admitted",
      debt.total_globally_admitted_fillers == 0
      and all(row.globally_admitted_fillers == 0 for row in debt.rows))
check("G16 exactly nine bounded contextual witnesses remain separate",
      debt.bounded_contextual_filler_count == 9
      and tuple(row.bounded_contextual_fillers for row in debt.rows)
      == (0, 9, 0, 0, 0, 0, 0))
check("G17 every global family remains occurrence-incomplete and open",
      all(row.occurrence_complete is False and row.disposition == "OPEN"
          for row in debt.rows))
check("G18 all seven residual obligations are exact",
      len(debt.residual_obligations) == 7
      and debt.residual_obligations == EXPECTED_RESIDUAL_OBLIGATIONS)
check("G19 double globular and FDT conclusions all remain false",
      debt.global_double_coherence is False
      and debt.globular_coherence is False
      and debt.finite_derivation_type is False)


section("H. Fail-closed canonical-boundary and mutation attacks")

bad_boundary_sets = (
    (),
    boundaries[:-1],
    (boundaries[1], boundaries[0], *boundaries[2:]),
)
check("H1 thinness rejects empty truncated and permuted boundaries",
      all(not thinness.verifies(atlas, rows) for rows in bad_boundary_sets))
check("H2 shell rejects empty truncated and permuted boundaries",
      all(not shell.verifies(cellular, rows) for rows in bad_boundary_sets))
check("H3 thinness builder rejects empty truncated and permuted boundaries",
      all(rejects(lambda rows=rows:
                  cc.build_path_groupoid_thinness_certificate(atlas, rows))
          for rows in bad_boundary_sets))
check("H4 shell builder rejects empty truncated and permuted boundaries",
      all(rejects(lambda rows=rows: cc.build_primitive_two_shell(rows))
          for rows in bad_boundary_sets))
bad_boundary = reseal(replace(
    boundaries[0], closed_by_literal_composition=False
), "boundary_digest")
bad_closure_boundaries = (bad_boundary, *boundaries[1:])
check("H5 thinness rejects a resealed false-closure boundary",
      not thinness.verifies(atlas, bad_closure_boundaries)
      and rejects(lambda: cc.build_path_groupoid_thinness_certificate(
          atlas, bad_closure_boundaries)))
check("H6 shell rejects a resealed false-closure boundary",
      not shell.verifies(cellular, bad_closure_boundaries)
      and rejects(lambda: cc.build_primitive_two_shell(bad_closure_boundaries)))
bad_signed = reseal(replace(
    boundaries[0],
    signed_edges=(-boundaries[0].signed_edges[0],
                  *boundaries[0].signed_edges[1:]),
), "boundary_digest")
check("H7 a resealed signed-orientation mutation fails",
      not bad_signed.verifies(cellular, atlas))
bad_arrow_ids = reseal(replace(
    boundaries[0],
    directed_arrow_ids=("forged-arrow", *boundaries[0].directed_arrow_ids[1:]),
), "boundary_digest")
check("H8 a resealed boundary-arrow mutation fails",
      not bad_arrow_ids.verifies(cellular, atlas))
bad_facet_boundary = reseal(replace(
    boundaries[0], facet_index=1
), "boundary_digest")
check("H9 a resealed boundary facet-index mutation fails",
      not bad_facet_boundary.verifies(cellular, atlas))

good_arrow = next(
    row for row in atlas.arrows
    if any(
        type(value) is int and value == 1
        for value in row.step.occurrence.guard.local_choice
    )
)
assert good_arrow.step.verifies() and good_arrow.verifies(cellular, atlas.objects)
alias_lift = replace(
    good_arrow.step.lift, source_sector_is_certified_ball=1
)
alias_step = replace(good_arrow.step, lift=alias_lift)
alias_arrow = replace(good_arrow, step=alias_step)
check("H10 the nested True/one lift mutation aliases ordinary equality",
      alias_lift == good_arrow.step.lift
      and alias_step == good_arrow.step
      and alias_arrow == good_arrow)
check("H11 recursive arrow reconstruction rejects the warm-cache lift alias",
      not alias_arrow.verifies(cellular, atlas.objects))
bad_arrows = tuple(alias_arrow if row is good_arrow else row
                   for row in atlas.arrows)
bad_atlas = reseal(replace(atlas, arrows=bad_arrows), "atlas_digest")
check("H12 the atlas rejects a nested malformed Work109 step",
      not bad_atlas.verifies())

# Warm the inverse helper, clear the predecessor value-keyed verifier caches,
# then attack it with an unsealed bool/int-equal malformed guard.  If the
# helper itself is ever value-key cached again, this call returns the warmed
# digest without inspecting the bad step.
good_inverse_digest = cc._declared_inverse_step_digest(good_arrow.step)
choice = list(good_arrow.step.occurrence.guard.local_choice)
choice_index = next(index for index, value in enumerate(choice)
                    if type(value) is int and value == 1)
choice[choice_index] = True
alias_guard = replace(
    good_arrow.step.occurrence.guard, local_choice=tuple(choice)
)
alias_occurrence = replace(good_arrow.step.occurrence, guard=alias_guard)
alias_guard_step = replace(good_arrow.step, occurrence=alias_occurrence)
cz.CertifiedZeroPachnerStep.verifies.cache_clear()
cz.GroundZeroPachnerOccurrence.verifies.cache_clear()
cz.SourceStructuralGuard.verifies.cache_clear()
check("H13 the malformed guard step is an ordinary equality/hash alias",
      alias_guard_step == good_arrow.step
      and hash(alias_guard_step) == hash(good_arrow.step))
check("H14 the inverse helper rejects the warm-cache malformed-step alias",
      len(good_inverse_digest) == 64
      and rejects(lambda: cc._declared_inverse_step_digest(alias_guard_step)))
cz.CertifiedZeroPachnerStep.verifies.cache_clear()
cz.GroundZeroPachnerOccurrence.verifies.cache_clear()
cz.SourceStructuralGuard.verifies.cache_clear()
cz.CanonicalConeSectorLift.verifies.cache_clear()
check("H14b the canonical atlas replays after isolating the cache attack",
      good_arrow.step.verifies() and atlas.verifies())

bad_direction = reseal(replace(good_arrow, direction=True), "arrow_digest")
check("H15 a resealed direction one/True alias fails exact validation",
      not bad_direction.verifies(cellular, atlas.objects))
bad_endpoint = reseal(replace(
    good_arrow, endpoint_equality_used=True
), "arrow_digest")
check("H16 endpoint equality cannot be promoted to a filler",
      not bad_endpoint.verifies(cellular, atlas.objects))
good_filler = report.square_fillers[0]
bad_filler = reseal(replace(
    good_filler, inferred_from_endpoint_equality=True
), "filler_digest")
check("H17 a resealed endpoint-inferred square fails",
      not bad_filler.verifies(boundary_map[good_filler.facet_index]))
bad_filler_endpoint = reseal(replace(
    good_filler, right_boundary_vertex=good_filler.right_boundary_vertex + 1
), "filler_digest")
check("H18 a resealed filler right-endpoint mutation fails",
      not bad_filler_endpoint.verifies(
          boundary_map[good_filler.facet_index]))
bad_filler_family = reseal(replace(
    good_filler,
    local_cell_family="contextual-Z22/Z22-overlap-pentagon",
), "filler_digest")
check("H19 a square cannot borrow the pentagon family tag",
      not bad_filler_family.verifies(boundary_map[good_filler.facet_index]))
bad_filler_facet = reseal(replace(
    good_filler, facet_index=(good_filler.facet_index + 1) % 9
), "filler_digest")
check("H20 a resealed filler facet-index mutation fails",
      not bad_filler_facet.verifies(boundary_map[good_filler.facet_index]))
cross_type = cc.ContextualPentagonFiller(
    good_filler.identifier,
    good_filler.facet_index,
    good_filler.boundary_digest,
    good_filler.boundary_arrow_ids,
    good_filler.right_boundary_vertex,
    good_filler.right_boundary_is_identity_path,
    "contextual-Z22/Z22-overlap-pentagon",
    True,
    True,
    False,
    "",
)
cross_type = reseal(cross_type, "filler_digest")
check("H21 a pentagon-typed cell cannot fill a square boundary",
      not cross_type.verifies(boundary_map[good_filler.facet_index]))
good_elimination = thinness.eliminations[0]
bad_elimination = reseal(replace(
    good_elimination, uses_exponent_vector_only=True
), "step_digest")
check("H22 abelianizing a Tietze step fails after resealing",
      not bad_elimination.verifies(
          boundaries[good_elimination.facet_index],
          thinness.primal_tree_edges,
          thinness.chord_generator_edges))
bad_order_elimination = reseal(replace(
    good_elimination, order=good_elimination.order + 1
), "step_digest")
bad_order_thinness = reseal(replace(
    thinness,
    eliminations=(bad_order_elimination, *thinness.eliminations[1:]),
), "certificate_digest")
check("H23 the aggregate rejects a resealed elimination-order mutation",
      not bad_order_elimination.verifies(
          boundaries[good_elimination.facet_index],
          thinness.primal_tree_edges,
          thinness.chord_generator_edges)
      and not bad_order_thinness.verifies(atlas, boundaries))
bad_relator = reseal(replace(
    good_elimination,
    raw_nonabelian_relator=(
        (good_elimination.raw_nonabelian_relator[0][0],
         -good_elimination.raw_nonabelian_relator[0][1]),
        *good_elimination.raw_nonabelian_relator[1:],
    ),
), "step_digest")
check("H24 a resealed raw nonabelian-word mutation fails",
      not bad_relator.verifies(
          boundaries[good_elimination.facet_index],
          thinness.primal_tree_edges,
          thinness.chord_generator_edges))
bad_unit = reseal(replace(
    good_elimination, unit_exponent=-good_elimination.unit_exponent
), "step_digest")
check("H25 a resealed unit-sign mutation fails",
      not bad_unit.verifies(
          boundaries[good_elimination.facet_index],
          thinness.primal_tree_edges,
          thinness.chord_generator_edges))
alternate_edge = next(edge for edge in thinness.chord_generator_edges
                      if edge != good_elimination.eliminated_edge_index)
bad_eliminated_edge = reseal(replace(
    good_elimination, eliminated_edge_index=alternate_edge
), "step_digest")
check("H26 a resealed eliminated-generator mutation fails",
      not bad_eliminated_edge.verifies(
          boundaries[good_elimination.facet_index],
          thinness.primal_tree_edges,
          thinness.chord_generator_edges))
bad_shell_rank = reseal(replace(
    shell, two_cycle_kernel_rank=True
), "shell_digest")
check("H27 a resealed H2-rank one/True alias fails",
      not bad_shell_rank.verifies(cellular, boundaries))
bad_shell_fill = reseal(replace(
    shell, filled_by_three_cell=True
), "shell_digest")
check("H28 a fabricated three-cell filling fails",
      not bad_shell_fill.verifies(cellular, boundaries))
forged_cellular = replace(
    cellular, facet_names=("forged-facet", *cellular.facet_names[1:])
)
check("H29 the shell rejects a forged cellular-data input",
      not shell.verifies(forged_cellular, boundaries))
forged_atlas = reseal(replace(atlas, object_count=13), "atlas_digest")
check("H30 pi0 choice inputs reject a forged atlas",
      not forged_atlas.verifies() and not pi0.verifies(forged_atlas))
bad_pi0_path = reseal(replace(
    pi0, path_level_comparison_coherence=True
), "inputs_digest")
check("H31 a path-level choice-coherence promotion fails",
      not bad_pi0_path.verifies(atlas))

forged_slots = (*debt.vertical_slots[:-1], "forged/self-confirming-slot")
forged_manifest = (
    forged_slots,
    debt.retained_v2_horizontal_slots,
    debt.zero_pachner_horizontal_slots,
    debt.wallet_horizontal_slots,
    debt.structural_slots,
)
forged_debt = replace(
    debt,
    work112_inventory_digest=cc._sha256(forged_manifest),
    vertical_slots=forged_slots,
)
forged_debt = reseal(forged_debt, "matrix_digest")
check("H32 a self-confirming forged Work112 inventory fails",
      not forged_debt.verifies())
bad_overlap_count = reseal(replace(
    debt,
    pair_sum_is_disjoint_occurrence_count=True,
    realized_overlaps_classified=True,
), "matrix_digest")
check("H33 the 649 tagged sum cannot be promoted to classified overlaps",
      not bad_overlap_count.verifies())
bad_global_fillers = reseal(replace(
    debt, total_globally_admitted_fillers=False
), "matrix_digest")
check("H34 a zero/False global-filler count alias fails",
      not bad_global_fillers.verifies())
bad_debt_container = reseal(replace(
    debt, vertical_slots=list(debt.vertical_slots)
), "matrix_digest")
check("H35 a resealed mutable slot container fails",
      not bad_debt_container.verifies())
duplicate_slots = (*debt.vertical_slots[:-1], debt.vertical_slots[0])
bad_duplicate_slot = reseal(replace(
    debt, vertical_slots=duplicate_slots
), "matrix_digest")
check("H36 a resealed duplicate registered slot fails",
      not bad_duplicate_slot.verifies())
bad_slot_count = reseal(replace(
    debt, total_registered_slots=20
), "matrix_digest")
check("H37 a resealed registered-slot count mutation fails",
      not bad_slot_count.verifies())
bad_residual = reseal(replace(
    debt, residual_obligations=debt.residual_obligations[:-1]
), "matrix_digest")
check("H38 deleting an exact residual obligation fails",
      not bad_residual.verifies())
bad_nonclaims = reseal(replace(
    report, nonclaims=report.nonclaims[:-1]
), "report_digest")
check("H39 deleting an exact report nonclaim fails",
      not bad_nonclaims.verifies())

check("H40 low-level verifiers return false on wrong dependency objects",
      atlas.coloring.verifies(object()) is False
      and atlas.objects[0].verifies(object(), atlas.coloring) is False
      and atlas.objects[0].verifies(cellular, object()) is False
      and good_arrow.verifies(object(), atlas.objects) is False
      and good_arrow.verifies(cellular, object()) is False
      and boundaries[0].verifies(object(), atlas) is False
      and boundaries[0].verifies(cellular, object()) is False)
check("H41 an arrow rejects a list-valued object dependency",
      good_arrow.verifies(cellular, list(atlas.objects)) is False)
check("H42 a Tietze step rejects list-valued edge dependencies",
      good_elimination.verifies(
          boundaries[good_elimination.facet_index],
          list(thinness.primal_tree_edges),
          thinness.chord_generator_edges) is False
      and good_elimination.verifies(
          boundaries[good_elimination.facet_index],
          thinness.primal_tree_edges,
          list(thinness.chord_generator_edges)) is False)
empty_square_boundary = replace(
    boundary_map[good_filler.facet_index], vertices=()
)
good_pentagon = report.pentagon_fillers[0]
empty_pentagon_boundary = replace(
    boundary_map[good_pentagon.facet_index], vertices=()
)
check("H43 fillers return false on empty boundary vertices",
      good_filler.verifies(empty_square_boundary) is False
      and good_pentagon.verifies(empty_pentagon_boundary) is False)

good_debt_row = debt.rows[0]
bad_product_row = reseal(replace(
    good_debt_row, formal_pairs=good_debt_row.formal_pairs + 1
), "row_digest")
bad_product_spec = (
    bad_product_row.family,
    bad_product_row.left_slot_count,
    bad_product_row.right_slot_count,
    bad_product_row.formal_pairs,
    bad_product_row.globally_admitted_fillers,
    bad_product_row.bounded_contextual_fillers,
    bad_product_row.occurrence_complete,
    bad_product_row.disposition,
    bad_product_row.residual_scope,
)
check("H44 a debt row derives formal pairs as left times right",
      not bad_product_row.verifies(bad_product_spec))

wrong_lean_source = ROOT / "env-lean/EnvLean/ComponentModuliComparison.lean"
bad_path_seam = reseal(replace(
    seam,
    lean_path="env-lean/EnvLean/ComponentModuliComparison.lean",
    lean_sha256=hashlib.sha256(wrong_lean_source.read_bytes()).hexdigest(),
), "seam_digest")
check("H45 a self-confirming formal seam with the wrong path fails",
      not bad_path_seam.verifies())

duck_reports = (
    replace(report, thinness=ExactDigestDuck(
        "certificate_digest", thinness.certificate_digest)),
    replace(report, primitive_two_shell=ExactDigestDuck(
        "shell_digest", shell.shell_digest)),
    replace(report, pi0_choice_inputs=ExactDigestDuck(
        "inputs_digest", pi0.inputs_digest)),
    replace(report, global_debt=ExactDigestDuck(
        "matrix_digest", debt.matrix_digest)),
)
check("H46 the report rejects exact-digest duck-typed dependencies",
      all(row.report_digest == report.report_digest
          and not row.verifies() for row in duck_reports))
duck_atlas = replace(
    atlas,
    coloring=ExactDigestDuck(
        "coloring_digest", atlas.coloring.coloring_digest),
)
duck_atlas_report = replace(report, atlas=duck_atlas)
check("H47 atlas and report reject an exact-digest duck coloring",
      duck_atlas.atlas_digest == atlas.atlas_digest
      and duck_atlas_report.report_digest == report.report_digest
      and not duck_atlas.verifies()
      and not duck_atlas_report.verifies())
check("H48 a boundary rejects a same-type invalid atlas dependency",
      forged_atlas.atlas_digest == cc._sha256(forged_atlas.canonical_payload)
      and not boundaries[0].verifies(cellular, forged_atlas))

stale_square_boundary = replace(
    boundary_map[good_filler.facet_index],
    closed_by_literal_composition=False,
)
stale_pentagon_boundary = replace(
    boundary_map[good_pentagon.facet_index],
    closed_by_literal_composition=False,
)
bad_square_boundary_digest = replace(
    boundary_map[good_filler.facet_index], boundary_digest="0" * 64
)
bad_pentagon_boundary_digest = replace(
    boundary_map[good_pentagon.facet_index], boundary_digest="0" * 64
)
check("H49 both filler types reject malformed or unsealed boundaries",
      not good_filler.verifies(stale_square_boundary)
      and not good_pentagon.verifies(stale_pentagon_boundary)
      and not good_filler.verifies(bad_square_boundary_digest)
      and not good_pentagon.verifies(bad_pentagon_boundary_digest))

paired_arrow = atlas.arrow(good_arrow.edge_index, -good_arrow.direction)
bad_inverse_pointer = reseal(replace(
    good_arrow, inverse_identifier=good_arrow.identifier
), "arrow_digest")
bad_pointer_arrows = tuple(
    bad_inverse_pointer if row is good_arrow else row for row in atlas.arrows
)
bad_pointer_atlas = reseal(replace(
    atlas, arrows=bad_pointer_arrows
), "atlas_digest")
bad_paired_step = reseal(replace(
    paired_arrow, step=good_arrow.step
), "arrow_digest")
bad_step_arrows = tuple(
    bad_paired_step if row is paired_arrow else row for row in atlas.arrows
)
bad_step_pair_atlas = reseal(replace(
    atlas, arrows=bad_step_arrows
), "atlas_digest")
check("H50 inverse pointers and paired stored steps fail after resealing",
      not bad_inverse_pointer.verifies(cellular, atlas.objects)
      and not bad_pointer_atlas.verifies()
      and not bad_paired_step.verifies(cellular, atlas.objects)
      and not bad_step_pair_atlas.verifies())

bad_work114_path_seam = reseal(replace(
    seam,
    work114_lean_path=seam.lean_path,
    work114_lean_sha256=seam.lean_sha256,
), "seam_digest")
bad_work114_hash_seam = reseal(replace(
    seam, work114_lean_sha256="0" * 64
), "seam_digest")
bad_theorem_names = reseal(replace(
    seam,
    theorem_names=(seam.theorem_names[1], seam.theorem_names[0],
                   *seam.theorem_names[2:]),
), "seam_digest")
check("H51 the Work114 pin and theorem inventory fail closed",
      not bad_work114_path_seam.verifies()
      and not bad_work114_hash_seam.verifies()
      and not bad_theorem_names.verifies())


section("I. Formal component laws, path bounds, and source commitments")

check("I1 the formal Python/Lean seam replays", seam.verifies())
check("I2 the seam names exactly sixteen formal declarations",
      seam.theorem_names == EXPECTED_FORMAL_DECLARATIONS)
check("I3 the seam binds Work114 and Work115 Lean source hashes",
      seam.work114_lean_path
      == "env-lean/EnvLean/ComponentModuliComparison.lean"
      and seam.work114_lean_sha256 == WORK114_LEAN_SHA256
      and seam.work114_lean_sha256
      == hashlib.sha256((ROOT / seam.work114_lean_path).read_bytes()).hexdigest()
      and seam.lean_sha256
      == hashlib.sha256((ROOT / seam.lean_path).read_bytes()).hexdigest())
check("I4 no concrete Python atlas is claimed definitionally formal",
      seam.concrete_atlas_is_formal_graph is False)
check("I5 no concrete elimination is claimed as a Lean term",
      seam.concrete_elimination_is_formal_certificate is False)
check("I6 no cellular shell is claimed as a formal shell term",
      seam.primitive_shell_is_formal_term is False)
bad_seam = reseal(replace(
    seam,
    concrete_atlas_is_formal_graph=True,
    concrete_elimination_is_formal_certificate=True,
    primitive_shell_is_formal_term=True,
), "seam_digest")
check("I7 a resealed cross-language definitional promotion fails",
      not bad_seam.verifies())

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
dynamic_loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
lean_paths = [
    lean_root / "lib/lean",
    ROOT / "env-lean/.lake/build/lib/lean",
    *sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")),
]
work114_lean_source = ROOT / seam.work114_lean_path
lean_source = ROOT / "env-lean/EnvLean/ContextualCoherence.lean"
lean_prefix = [
    str(dynamic_loader),
    "--library-path",
    ":".join((
        str(glibc_root / "lib64"),
        str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"),
    )),
    str(lean_bin / "lean"),
    "-R",
    str(ROOT / "env-lean"),
]
with tempfile.TemporaryDirectory(prefix="work115-lean-") as temporary_name:
    fresh_lean_root = Path(temporary_name)
    built_envlean_root = ROOT / "env-lean/.lake/build/lib/lean/EnvLean"
    fresh_envlean_root = fresh_lean_root / "EnvLean"
    shutil.copytree(built_envlean_root, fresh_envlean_root)
    fresh_work114_olean = (
        fresh_lean_root / "EnvLean/ComponentModuliComparison.olean"
    )
    copied_work114_mtime_ns = fresh_work114_olean.stat().st_mtime_ns
    work114_lean = subprocess.run(
        [*lean_prefix, "-o", str(fresh_work114_olean),
         str(work114_lean_source)],
        cwd=ROOT,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
             "LEAN_PATH": ":".join(str(path) for path in lean_paths)},
        text=True,
        capture_output=True,
        check=False,
    )
    fresh_work114_olean_created = (
        fresh_work114_olean.is_file()
        and fresh_work114_olean.stat().st_size > 0
        and fresh_work114_olean.stat().st_mtime_ns > copied_work114_mtime_ns
    )
    lean = subprocess.run(
        [*lean_prefix, str(lean_source)],
        cwd=ROOT,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
             "LEAN_PATH": ":".join(
                 str(path) for path in (fresh_lean_root, *lean_paths)
             )},
        text=True,
        capture_output=True,
        check=False,
    )
check("I8 Work115 compiles against a fresh Work114 dependency olean",
      work114_lean.returncode == 0
      and fresh_work114_olean_created
      and lean.returncode == 0,
      work114_lean.stdout + work114_lean.stderr + lean.stdout + lean.stderr)
lean_text = lean_source.read_text()
check("I9 choice-family transport factors through the common Phi image",
      "noncomputable def choiceFamilyComponentEquiv" in lean_text
      and "choiceFamilyComponentEquiv_toPhi" in lean_text
      and "choiceFamilyComponentEquiv_original" in lean_text
      and "semanticSphereComponentEquivPhiImage" in lean_text)
check("I10 identity inverse and composition choice laws are formal",
      all(name in lean_text for name in (
          "choiceFamilyComponentEquiv_self",
          "choiceFamilyComponentEquiv_symm",
          "choiceFamilyComponentEquiv_trans",
      )))
check("I11 Work114 comparison commutes with choice change",
      "literalToMorseComponent_changeChoice_commutes" in lean_text)
check("I12 free typed paths and declared faces are separate",
      "inductive FilledPath" in lean_text
      and "structure FiniteFacePresentation" in lean_text)
check("I13 derivations use explicit inverse bigons and face cells",
      "| inverseBigon" in lean_text and "| face" in lean_text)
check("I14 the bounded Tietze certificate is supplied data",
      "structure BoundedTietzeEliminationCertificate" in lean_text
      and "localBound : Nat" in lean_text)
check("I15 arbitrary path normalization is formal",
      "def BoundedTietzeEliminationCertificate.normalize" in lean_text)
check("I16 normalization has the exact linear quantitative bound",
      "theorem BoundedTietzeEliminationCertificate.normalize_cost_le" in lean_text
      and "(certificate.localBound + 2) * path.nodeCount" in lean_text)
check("I17 parallel path comparison has the exact quantitative bound",
      "theorem BoundedTietzeEliminationCertificate.compare_cost_le" in lean_text
      and "left.nodeCount + right.nodeCount" in lean_text)
check("I18 the filled path-class quotient is formally subsingleton",
      "theorem filledPathClass_subsingleton" in lean_text
      and "Subsingleton (FilledPathClass" in lean_text)
check("I19 primitive two-shells have boundary data but no filler field",
      "structure PrimitiveTwoShellBoundary" in lean_text
      and "upper : PathDerivation" in lean_text
      and "lower : PathDerivation" in lean_text
      and "threeCell" not in lean_text)
check("I20 no formal admission remains",
      not any(token in lean_text for token in ("sorry", "admit", "axiom "))
      and "sorryAx" not in lean.stdout + lean.stderr)
check("I21 production matches its external commitment",
      hashlib.sha256((ROOT / "apoly/contextual_coherence.py").read_bytes())
      .hexdigest() == WORK115_SOURCE_SHA256)
check("I22 Lean matches its external commitment",
      hashlib.sha256(lean_source.read_bytes()).hexdigest()
      == WORK115_LEAN_SHA256)

sage_root = Path.home() / ".local/sage-10.9"
fresh_code = (
    "from apoly import contextual_coherence as cc; "
    "report = cc.build_contextual_coherence_report(); "
    "assert report.verifies(); "
    "print(report.report_digest)"
)
fresh = subprocess.run(
    [
        str(dynamic_loader),
        "--library-path",
        ":".join((
            str(glibc_root / "lib64"),
            str(glibc_root / "usr/lib64"),
            str(sage_root / "lib"),
        )),
        str(sage_root / "bin/python3.12"),
        "-c",
        fresh_code,
    ],
    cwd=ROOT,
    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
         "PYTHONPATH": str(ROOT)},
    text=True,
    capture_output=True,
    check=False,
)
check("I23 a fresh-cache Sage process rebuilds and verifies the report",
      fresh.returncode == 0, fresh.stdout + fresh.stderr)
check("I24 the fresh-cache rebuild has the same report digest",
      fresh.stdout.strip().splitlines()[-1:] == [report.report_digest],
      fresh.stdout + fresh.stderr)


EXPECTED = 190
if PASS != EXPECTED:
    raise AssertionError(f"FAIL: expected exactly {EXPECTED} checks, observed {PASS}")

print(
    "\nDigests: "
    f"atlas={atlas.atlas_digest} "
    f"thinness={thinness.certificate_digest} "
    f"shell={shell.shell_digest} "
    f"pi0={pi0.inputs_digest} "
    f"seam={seam.seam_digest} "
    f"debt={debt.matrix_digest} "
    f"report={report.report_digest}",
    flush=True,
)
print(f"Experiment 130 complete: {PASS} PASS, 0 FAIL", flush=True)
