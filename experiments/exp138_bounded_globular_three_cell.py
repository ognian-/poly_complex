#!/usr/bin/env python3
"""Work-123 release gate for the bounded globular three-cell."""

from __future__ import annotations

import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp138 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP138_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP138_REEXEC"] = "1"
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
            str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from dataclasses import fields, replace  # noqa: E402
import hashlib  # noqa: E402
import re  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402
from unittest.mock import patch  # noqa: E402

from apoly import bounded_globular_three_cell as bg  # noqa: E402
from apoly import z22_interaction_atlas as z22  # noqa: E402


WORK123_SOURCE_SHA256 = (
    "1db5412b880eecfdd55a010acf17cb5535c411bd8f3b7dce8571e34c0d4d261f"
)
WORK123_LEAN_SHA256 = (
    "2ff7b565c87518ac3b20f7a3b69cb17d432093c1d1ce33eba5f81303f7085dcf"
)
WORK123_REPORT_SHA256 = (
    "e27ac8fe0cd7584fef0fe55cea003d17cba4620af76e6c1e3b1010dbb89b729d"
)
WORK122_SOURCE_SHA256 = (
    "1056b5966628ce827518aeee333404284ddc1a709c86419b6413e00dd72f1bff"
)
WORK122_LEAN_SHA256 = (
    "90669e55f1c646bc7367bf5fc66530428964a8318e4d5186b88af3ff4cb79425"
)
WORK122_SEAM_SHA256 = (
    "b5b8a8fbb71b0a738f26c3476da99869c7e81c10f5c05d393500170662256ecb"
)

EXPECTED_EQUATOR = (0, 1, 4, 13, 12, 11, 9, 7, 5, 0)
EXPECTED_IDENTITY = (0,)
EXPECTED_UPPER_ORDER = (0, 7, 6, 4, 2)
EXPECTED_LOWER_ORDER = (8, 5, 3, 1)
EXPECTED_UPPER_PATHS = (
    (0, 2, 3, 4, 13, 12, 11, 9, 7, 5, 0),
    (0, 2, 3, 12, 11, 9, 7, 5, 0),
    (0, 2, 8, 11, 9, 7, 5, 0),
    (0, 2, 8, 7, 5, 0),
    EXPECTED_IDENTITY,
)
EXPECTED_LOWER_PATHS = (
    (0, 1, 6, 10, 13, 12, 11, 9, 7, 5, 0),
    (0, 1, 6, 10, 9, 7, 5, 0),
    (0, 1, 6, 5, 0),
    EXPECTED_IDENTITY,
)
EXPECTED_TRANSITION_ROWS = (
    (0, bg.FaceTransitionLaw.COMPLEMENTARY_ARCS,
     (0, 1, 4), (0, 2, 3, 4), (0,),
     (4, 13, 12, 11, 9, 7, 5, 0),
     EXPECTED_EQUATOR, EXPECTED_UPPER_PATHS[0]),
    (7, bg.FaceTransitionLaw.COMPLEMENTARY_ARCS,
     (3, 4, 13, 12), (3, 12), (0, 2, 3),
     (12, 11, 9, 7, 5, 0),
     EXPECTED_UPPER_PATHS[0], EXPECTED_UPPER_PATHS[1]),
    (6, bg.FaceTransitionLaw.COMPLEMENTARY_ARCS,
     (2, 3, 12, 11), (2, 8, 11), (0, 2),
     (11, 9, 7, 5, 0),
     EXPECTED_UPPER_PATHS[1], EXPECTED_UPPER_PATHS[2]),
    (4, bg.FaceTransitionLaw.TAIL_TO_REGISTERED_REVERSE,
     (8, 11, 9, 7), (8, 7), (0, 2, 8), (7, 5, 0),
     EXPECTED_UPPER_PATHS[2], EXPECTED_UPPER_PATHS[3]),
    (2, bg.FaceTransitionLaw.FULL_FACE_COLLAPSE,
     (0, 2, 8, 7, 5, 0), EXPECTED_IDENTITY, (0,), (0,),
     EXPECTED_UPPER_PATHS[3], EXPECTED_UPPER_PATHS[4]),
    (8, bg.FaceTransitionLaw.COMPLEMENTARY_ARCS,
     (1, 4, 13), (1, 6, 10, 13), (0, 1),
     (13, 12, 11, 9, 7, 5, 0),
     EXPECTED_EQUATOR, EXPECTED_LOWER_PATHS[0]),
    (5, bg.FaceTransitionLaw.TAIL_TO_REGISTERED_REVERSE,
     (10, 13, 12, 11, 9), (10, 9), (0, 1, 6, 10),
     (9, 7, 5, 0), EXPECTED_LOWER_PATHS[0], EXPECTED_LOWER_PATHS[1]),
    (3, bg.FaceTransitionLaw.TAIL_TO_REGISTERED_REVERSE,
     (6, 10, 9, 7, 5), (6, 5), (0, 1, 6), (5, 0),
     EXPECTED_LOWER_PATHS[1], EXPECTED_LOWER_PATHS[2]),
    (1, bg.FaceTransitionLaw.FULL_FACE_COLLAPSE,
     (0, 1, 6, 5, 0), EXPECTED_IDENTITY, (0,), (0,),
     EXPECTED_LOWER_PATHS[2], EXPECTED_LOWER_PATHS[3]),
)
EXPECTED_D3 = (1, -1, 1, -1, 1, -1, 1, 1, -1)
EXPECTED_D2 = (
    (1, 1, 0, 0, 0, 0, 0, 0, 0),
    (-1, 0, 1, 0, 0, 0, 0, 0, 0),
    (0, -1, -1, 0, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, 0, 0, 0, 0, 1),
    (0, 1, 0, 0, 0, 0, 0, 0, -1),
    (-1, 0, 0, 0, 0, 0, 1, 0, 0),
    (0, 0, 1, 0, 0, 0, -1, 0, 0),
    (-1, 0, 0, 0, 0, 0, 0, 1, 0),
    (0, 0, 0, 0, 0, 0, 1, -1, 0),
    (0, 0, 0, 0, 0, 0, 0, 1, 1),
    (0, -1, 0, 1, 0, 0, 0, 0, 0),
    (0, 0, -1, -1, 0, 0, 0, 0, 0),
    (0, 0, 0, 1, 0, 0, 0, 0, -1),
    (0, 0, -1, 0, 1, 0, 0, 0, 0),
    (0, 0, 0, -1, -1, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 0, -1, 0, 0),
    (0, 0, 0, -1, 0, 1, 0, 0, 0),
    (0, 0, 0, 0, -1, -1, 0, 0, 0),
    (0, 0, 0, 0, 0, 1, 0, 0, -1),
    (0, 0, 0, 0, 0, -1, -1, 0, 0),
    (0, 0, 0, 0, 0, -1, 0, -1, 0),
)

PASS = 0
MUTATION_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def mutation_check(label: str, condition: bool) -> None:
    global MUTATION_PASS
    MUTATION_PASS += 1
    check(f"E{MUTATION_PASS} {label}", condition)


def rejects(callable_, exceptions=(TypeError, ValueError, AssertionError)) -> bool:
    try:
        callable_()
    except exceptions:
        return True
    return False


def reseal(value, digest_field: str):
    provisional = replace(value, **{digest_field: ""})
    return replace(
        provisional,
        **{digest_field: bg._sha256(provisional.canonical_payload)},
    )


def verifies(name: str, value, seam) -> bool:
    if name == "report":
        return value.verifies()
    return value.verifies(seam)


def replace_first_integer(value: tuple[object, ...]):
    answer = list(value)
    for index, item in enumerate(answer):
        if type(item) is int:
            answer[index] = True
            return tuple(answer), True
        if type(item) is tuple:
            nested, changed = replace_first_integer(item)
            if changed:
                answer[index] = nested
                return tuple(answer), True
    return value, False


print("Experiment 138 -- Work-123 bounded globular three-cell", flush=True)

production_source = ROOT / "apoly/bounded_globular_three_cell.py"
work122_source = ROOT / "apoly/z22_interaction_atlas.py"
work122_lean_source = ROOT / "env-lean/EnvLean/Z22InteractionAtlas.lean"
work123_lean_source = ROOT / "env-lean/EnvLean/BoundedGlobularThreeCell.lean"

if hashlib.sha256(production_source.read_bytes()).hexdigest() != (
    WORK123_SOURCE_SHA256
):
    raise AssertionError("the Work123 production candidate changed before replay")
if hashlib.sha256(work123_lean_source.read_bytes()).hexdigest() != (
    WORK123_LEAN_SHA256
):
    raise AssertionError("the Work123 Lean candidate changed before replay")

report = bg.build_bounded_globular_three_cell_report()
seam = report.fixed_atlas
transitions = report.transitions
upper = report.upper_composite
lower = report.lower_composite
interchange = report.local_interchange
cell = report.bounded_three_cell
shadow = report.cellular_shadow


section("A. Exact report, source pins, Phase2 integration, and scope")

check("A1 the full Work123 report replays", report.verifies())
check("A2 the release identifier is explicit",
      report.identifier == bg.BOUNDED_GLOBULAR_THREE_CELL_IDENTIFIER)
check("A3 the exact frozen report digest replays",
      report.report_digest == WORK123_REPORT_SHA256
      and report.report_digest == bg._sha256(report.canonical_payload))
check("A4 all three direct source pins replay",
      len(report.source_pins) == 3
      and report.source_pins == bg.FROZEN_SOURCE_PINS
      and bg._pins_verify(report.source_pins))
check("A5 the exact Work122 Python and Lean predecessors are pinned",
      report.work122_python_source_path == bg.WORK122_PYTHON_SOURCE_PATH
      and report.work122_python_source_sha256 == WORK122_SOURCE_SHA256
      and report.work122_lean_source_path == bg.WORK122_LEAN_SOURCE_PATH
      and report.work122_lean_source_sha256 == WORK122_LEAN_SHA256
      and (report.work122_python_source_path,
           report.work122_python_source_sha256) in report.source_pins
      and (report.work122_lean_source_path,
           report.work122_lean_source_sha256) in report.source_pins)
check("A6 the exact Work123 Lean source is directly pinned",
      ("env-lean/EnvLean/BoundedGlobularThreeCell.lean",
       WORK123_LEAN_SHA256) in report.source_pins)
check("A7 Phase2 integration is exact and live",
      bg._phase2_configuration_verify()
      and report.phase2_integration_enabled is True
      and report.phase2_integration_path == bg.WORK122_PYTHON_SOURCE_PATH
      and report.phase2_integration_sha256 == WORK122_SOURCE_SHA256
      and report.work122_sources_pinned is True)
check("A8 the exact fixed Work122 atlas seam replays",
      z22._pins_verify()
      and bg._seam_replay(seam)
      and seam.seam_digest == WORK122_SEAM_SHA256
      and seam.object_count == 14
      and len(seam.undirected_edges) == 21
      and len(seam.facets) == 9)
check("A9 every bounded construction and consequence is explicit",
      report.exact_common_equator_constructed is True
      and report.all_nine_face_transitions_constructed is True
      and report.both_composites_quotient_sound is True
      and report.one_bounded_three_cell_declared is True
      and report.fixed_local_interchange_tested is True
      and report.cellular_chain_complex_verified is True
      and report.bounded_h2_killed is True
      and report.bounded_h3_zero is True)
check("A10 the construction remains fixed-atlas and nonuniversal",
      report.fixed_work115_atlas_only is True
      and report.arbitrary_parallel_derivations_covered is False
      and report.derivation_term_equality_claimed is False
      and report.arbitrary_context_interchange_claimed is False
      and report.global_coherence_claimed is False
      and report.finite_panel_is_universal is False)
check("A11 all six outer digests are strict SHA-256 values",
      all(bg._is_sha256(value) for value in (
          transitions[0].transition_digest,
          upper.composite_digest,
          interchange.interchange_digest,
          cell.cell_digest,
          shadow.shadow_digest,
          report.report_digest,
      )))


section("B. Exact equator, intermediates, and nine face transitions")

check("B1 the common equator and identity paths are exact",
      bg.COMMON_EQUATOR == EXPECTED_EQUATOR
      and bg.IDENTITY_PATH == EXPECTED_IDENTITY)
check("B2 every upper intermediate is exact",
      bg.UPPER_INTERMEDIATE_PATHS == EXPECTED_UPPER_PATHS)
check("B3 every lower intermediate is exact",
      bg.LOWER_INTERMEDIATE_PATHS == EXPECTED_LOWER_PATHS)
check("B4 both face orders are exact and jointly use all nine faces",
      bg.UPPER_FACE_ORDER == EXPECTED_UPPER_ORDER
      and bg.LOWER_FACE_ORDER == EXPECTED_LOWER_ORDER
      and bg.UPPER_FACE_ORDER + bg.LOWER_FACE_ORDER
          == (0, 7, 6, 4, 2, 8, 5, 3, 1)
      and set(bg.UPPER_FACE_ORDER + bg.LOWER_FACE_ORDER) == set(range(9)))
check("B5 exactly nine ordered transition certificates replay",
      type(transitions) is tuple
      and len(transitions) == 9
      and tuple(row.face_index for row in transitions)
          == EXPECTED_UPPER_ORDER + EXPECTED_LOWER_ORDER
      and all(type(row) is bg.BoundedFaceTransition
              and row.verifies(seam) for row in transitions))
check("B6 every law, local arc, context, and endpoint path is exact",
      tuple((
          row.face_index, row.law, row.local_source, row.local_target,
          row.left_context, row.right_context, row.source_path,
          row.target_path,
      ) for row in transitions) == EXPECTED_TRANSITION_ROWS)
check("B7 the exact law sequence distinguishes all three constructions",
      tuple(row.law for row in transitions) == (
          bg.FaceTransitionLaw.COMPLEMENTARY_ARCS,
          bg.FaceTransitionLaw.COMPLEMENTARY_ARCS,
          bg.FaceTransitionLaw.COMPLEMENTARY_ARCS,
          bg.FaceTransitionLaw.TAIL_TO_REGISTERED_REVERSE,
          bg.FaceTransitionLaw.FULL_FACE_COLLAPSE,
          bg.FaceTransitionLaw.COMPLEMENTARY_ARCS,
          bg.FaceTransitionLaw.TAIL_TO_REGISTERED_REVERSE,
          bg.FaceTransitionLaw.TAIL_TO_REGISTERED_REVERSE,
          bg.FaceTransitionLaw.FULL_FACE_COLLAPSE,
      ))
check("B8 every context reconstructs its exact global source and target",
      all(
          bg._concat_paths(row.left_context, row.local_source,
                           row.right_context) == row.source_path
          and bg._concat_paths(row.left_context, row.local_target,
                               row.right_context) == row.target_path
          for row in transitions
      ))
check("B9 the ordered endpoints chain from the equator to identity",
      tuple(row.source_path for row in transitions[:5])
          == (EXPECTED_EQUATOR,) + EXPECTED_UPPER_PATHS[:-1]
      and tuple(row.target_path for row in transitions[:5])
          == EXPECTED_UPPER_PATHS
      and tuple(row.source_path for row in transitions[5:])
          == (EXPECTED_EQUATOR,) + EXPECTED_LOWER_PATHS[:-1]
      and tuple(row.target_path for row in transitions[5:])
          == EXPECTED_LOWER_PATHS)
check("B10 all nine transitions use their primitive face and are quotient-sound",
      all(row.primitive_face_cell_used is True
          and row.quotient_sound is True for row in transitions))
check("B11 derived category laws occur exactly off the two full collapses",
      all(
          (
              row.associators_and_unitors_used,
              row.inverse_bigons_used,
              row.horizontal_whiskering_used,
              row.vertical_composition_used,
          ) == ((False,) * 4 if row.law is bg.FaceTransitionLaw.FULL_FACE_COLLAPSE
                else (True,) * 4)
          for row in transitions
      ))
check("B12 every local and global path uses an actual fixed-atlas edge",
      all(
          bg._path_in_graph(path, seam.undirected_edges)
          for row in transitions
          for path in (
              row.local_source, row.local_target, row.left_context,
              row.right_context, row.source_path, row.target_path,
          )
      ))


section("C. Parallel composites, one three-cell, and local interchange")

check("C1 both fixed composites replay",
      upper.verifies(seam) and lower.verifies(seam))
check("C2 the two composites are parallel from the exact equator to identity",
      upper.side is bg.CompositeSide.UPPER
      and lower.side is bg.CompositeSide.LOWER
      and upper.common_equator == lower.common_equator == EXPECTED_EQUATOR
      and upper.identity_path == lower.identity_path == EXPECTED_IDENTITY)
check("C3 the upper composite retains all five ordered intermediates",
      upper.face_order == EXPECTED_UPPER_ORDER
      and upper.intermediate_paths == EXPECTED_UPPER_PATHS
      and upper.transitions == transitions[:5])
check("C4 the lower composite retains all four ordered intermediates",
      lower.face_order == EXPECTED_LOWER_ORDER
      and lower.intermediate_paths == EXPECTED_LOWER_PATHS
      and lower.transitions == transitions[5:])
check("C5 both composites are quotient-sound but remain bounded",
      upper.every_transition_quotient_sound is True
      and lower.every_transition_quotient_sound is True
      and upper.arbitrary_contexts_covered is False
      and lower.arbitrary_contexts_covered is False
      and upper.global_composite_schema_constructed is False
      and lower.global_composite_schema_constructed is False)
check("C6 exactly one indexed bounded three-cell replays",
      cell.verifies(seam)
      and cell.constructor_name == "boundedAssociahedron"
      and cell.upper == upper
      and cell.lower == lower
      and cell.declared_cell_count == 1)
check("C7 every face occurs exactly once in its exact side order",
      cell.upper_face_order == EXPECTED_UPPER_ORDER
      and cell.lower_face_order == EXPECTED_LOWER_ORDER
      and cell.face_multiplicities == (1,) * 9
      and cell.each_face_used_once is True
      and cell.face_orders_nodup_and_disjoint is True)
check("C8 the three-cell is attached only to this bounded parallel pair",
      cell.bounded_parallel_pair_only is True
      and cell.arbitrary_parallel_family_constructed is False
      and cell.global_three_cell_schema_constructed is False)
check("C9 the fixed face-0/face-1 local interchange replays",
      interchange.verifies(seam)
      and interchange.face_pair == (0, 1)
      and interchange.face0_loop == bg._closed_facet(seam.facets[0])
      and interchange.face1_loop == bg._closed_facet(seam.facets[1]))
check("C10 its source and target are the exact two-loop and identity paths",
      interchange.source_path == bg._concat_paths(
          interchange.face0_loop, interchange.face1_loop
      )
      and interchange.target_components
          == (EXPECTED_IDENTITY, EXPECTED_IDENTITY)
      and interchange.target_path == EXPECTED_IDENTITY)
check("C11 both collapse orders are separately quotient-sound",
      interchange.first_collapse_order == (0, 1)
      and interchange.second_collapse_order == (1, 0)
      and interchange.first_route_quotient_sound is True
      and interchange.second_route_quotient_sound is True
      and interchange.proof_relevant_routes_separately_typed is True)
check("C12 local interchange claims neither derivation equality nor a schema",
      interchange.derivation_terms_equal_claimed is False
      and interchange.arbitrary_interchange_claimed is False
      and interchange.global_interchange_coherence_claimed is False)


section("D. Exact integral cellular shadow and bounded homology")

check("D1 the complete cellular shadow replays", shadow.verifies(seam))
check("D2 d2 is the exact literal 21-by-9 boundary matrix",
      shadow.d2_matrix == bg.D2_MATRIX == EXPECTED_D2
      and len(shadow.d2_matrix) == 21
      and all(type(row) is tuple and len(row) == 9
              for row in shadow.d2_matrix)
      and shadow.d2_matrix
          == bg._boundary_matrix(seam.undirected_edges, seam.facets))
check("D3 d3 is the exact signed boundary of the one cell",
      shadow.d3_generator == bg.D3_GENERATOR == EXPECTED_D3
      and tuple(abs(value) for value in shadow.d3_generator) == (1,) * 9
      and shadow.d3_generator == tuple(
          1 if face in EXPECTED_UPPER_ORDER else -1
          for face in range(9)
      ))
check("D4 the chain-complex equation d2 d3 = 0 is exact",
      bg._matrix_vector(shadow.d2_matrix, shadow.d3_generator) == (0,) * 21
      and shadow.d2_d3_zero is True
      and all(
          bg._matrix_vector(shadow.d2_matrix, bg.d3_boundary(coefficient))
              == (0,) * 21
          for coefficient in (-3, -2, -1, 0, 1, 2, 3)
      ))
check("D5 d2 has rank eight and one primitive integral kernel generator",
      shadow.rank_d2 == 8
      and shadow.kernel_basis == (EXPECTED_D3,)
      and bg._integer_nullspace_basis(shadow.d2_matrix) == (EXPECTED_D3,))
check("D6 the eight pinned rows determine the same exact kernel",
      shadow.pinned_kernel_rows == bg.PINNED_KERNEL_ROWS
          == (0, 1, 3, 5, 7, 10, 13, 16)
      and bg._integer_nullspace_basis(tuple(
          shadow.d2_matrix[row] for row in shadow.pinned_kernel_rows
      )) == (EXPECTED_D3,)
      and shadow.kernel_determined_by_pinned_rows is True)
minor = tuple(
    tuple(shadow.d2_matrix[row][column]
          for column in shadow.unit_minor_columns)
    for row in shadow.pinned_kernel_rows
)
check("D7 the pinned eight-by-eight minor is a unit of determinant minus one",
      shadow.unit_minor_columns == bg.UNIT_MINOR_COLUMNS
          == (1, 2, 3, 4, 5, 6, 7, 8)
      and shadow.unit_minor_determinant == bg._determinant_bareiss(minor) == -1
      and shadow.unit_minor_is_unimodular is True)
check("D8 every d2 column has the exact face-boundary support size",
      shadow.column_support_sizes == seam.facet_lengths
          == (5, 4, 5, 5, 4, 5, 5, 4, 5))
check("D9 coordinate zero splits d3 on exact integer samples",
      shadow.d3_retraction_coordinate == 0
      and shadow.d3_primitive_value == 1
      and all(
          bg.d3_retraction(bg.d3_boundary(coefficient)) == coefficient
          for coefficient in (-3, -2, -1, 0, 1, 2, 3)
      )
      and shadow.d3_split_injective is True
      and shadow.d3_image_equivalent_to_integers is True)
check("D10 every sampled two-cycle recovers its unique d3 coefficient",
      all(
          bg.recover_two_cycle_coefficient(bg.d3_boundary(coefficient))
              == coefficient
          for coefficient in (-3, -2, -1, 0, 1, 2, 3)
      )
      and shadow.two_cycles_exactly_d3_image is True)
check("D11 the bounded H2 class is killed and bounded H3 is zero",
      shadow.bounded_h2_killed is True
      and shadow.bounded_h3_zero is True)
check("D12 public chain helpers reject bool and inexact containers",
      rejects(lambda: bg.d3_boundary(True))
      and rejects(lambda: bg.d3_retraction(list(EXPECTED_D3)))
      and rejects(lambda: bg.recover_two_cycle_coefficient(list(EXPECTED_D3))))


section("E. Adversarial semantics, type, digest, cache, pin, and scope attacks")

surface_rows = (
    ("transition", transitions[0], "transition_digest",
     bg._TRANSITION_VALID_CACHE),
    ("composite", upper, "composite_digest", bg._COMPOSITE_VALID_CACHE),
    ("interchange", interchange, "interchange_digest",
     bg._INTERCHANGE_VALID_CACHE),
    ("three-cell", cell, "cell_digest", bg._CELL_VALID_CACHE),
    ("shadow", shadow, "shadow_digest", bg._SHADOW_VALID_CACHE),
    ("report", report, "report_digest", bg._REPORT_VALID_CACHE),
)

semantic_mutations = (
    ("a re-signed wrong transition law is rejected", "transition",
     reseal(replace(transitions[0],
                    law=bg.FaceTransitionLaw.FULL_FACE_COLLAPSE),
            "transition_digest")),
    ("a re-signed wrong transition context is rejected", "transition",
     reseal(replace(transitions[0], left_context=(1,)),
            "transition_digest")),
    ("a re-signed wrong transition endpoint is rejected", "transition",
     reseal(replace(transitions[0], target_path=EXPECTED_IDENTITY),
            "transition_digest")),
    ("a re-signed wrong composite side is rejected", "composite",
     reseal(replace(upper, side=bg.CompositeSide.LOWER), "composite_digest")),
    ("a re-signed wrong composite order is rejected", "composite",
     reseal(replace(upper, face_order=tuple(reversed(upper.face_order))),
            "composite_digest")),
    ("a re-signed wrong composite path is rejected", "composite",
     reseal(replace(upper, intermediate_paths=lower.intermediate_paths),
            "composite_digest")),
    ("a re-signed wrong interchange route is rejected", "interchange",
     reseal(replace(interchange, second_collapse_order=(0, 1)),
            "interchange_digest")),
    ("a re-signed wrong interchange source is rejected", "interchange",
     reseal(replace(interchange, source_path=EXPECTED_IDENTITY),
            "interchange_digest")),
    ("a re-signed wrong declared cell count is rejected", "three-cell",
     reseal(replace(cell, declared_cell_count=2), "cell_digest")),
    ("a re-signed repeated face multiplicity is rejected", "three-cell",
     reseal(replace(cell, face_multiplicities=(2,) + (1,) * 8),
            "cell_digest")),
    ("a re-signed wrong d2 entry is rejected", "shadow",
     reseal(replace(shadow,
                    d2_matrix=((0,) + shadow.d2_matrix[0][1:],)
                        + shadow.d2_matrix[1:]), "shadow_digest")),
    ("a re-signed wrong d3 sign is rejected", "shadow",
     reseal(replace(shadow,
                    d3_generator=(-1,) + shadow.d3_generator[1:]),
            "shadow_digest")),
    ("a re-signed wrong kernel rank is rejected", "shadow",
     reseal(replace(shadow, rank_d2=7), "shadow_digest")),
    ("a re-signed wrong unit minor is rejected", "shadow",
     reseal(replace(shadow, unit_minor_determinant=1), "shadow_digest")),
    ("a re-signed false Phase2 integration report is rejected", "report",
     reseal(replace(report, phase2_integration_enabled=False),
            "report_digest")),
    ("a re-signed derivation-equality promotion is rejected", "report",
     reseal(replace(report, derivation_term_equality_claimed=True),
            "report_digest")),
    ("a re-signed global coherence promotion is rejected", "report",
     reseal(replace(report, global_coherence_claimed=True), "report_digest")),
    ("a re-signed universal finite-panel promotion is rejected", "report",
     reseal(replace(report, finite_panel_is_universal=True), "report_digest")),
)
for label, name, mutant in semantic_mutations:
    mutation_check(label, not verifies(name, mutant, seam))

# Every boolean field is exact: Python's integer alias must not pass.
for name, value, digest_field, _cache in surface_rows:
    for field in fields(value):
        if type(getattr(value, field.name)) is bool:
            mutant = reseal(replace(value, **{field.name: 1}), digest_field)
            mutation_check(
                f"the {name} boolean `{field.name}` rejects integer one",
                not verifies(name, mutant, seam),
            )

# Every scalar integer rejects both Python's bool alias and float equality.
for name, value, digest_field, _cache in surface_rows:
    for field in fields(value):
        actual = getattr(value, field.name)
        if type(actual) is int:
            bool_mutant = reseal(
                replace(value, **{field.name: True}), digest_field
            )
            mutation_check(
                f"the {name} integer `{field.name}` rejects bool aliasing",
                not verifies(name, bool_mutant, seam),
            )
            mutation_check(
                f"the {name} integer `{field.name}` rejects float aliasing",
                rejects(lambda: reseal(
                    replace(value, **{field.name: float(actual)}),
                    digest_field,
                )),
            )

# Every direct tuple field rejects a list with equal elements.
for name, value, digest_field, _cache in surface_rows:
    for field in fields(value):
        actual = getattr(value, field.name)
        if type(actual) is tuple:
            mutant = reseal(
                replace(value, **{field.name: list(actual)}), digest_field
            )
            mutation_check(
                f"the {name} tuple `{field.name}` rejects list aliasing",
                not verifies(name, mutant, seam),
            )

# Every integer-bearing tuple rejects a nested bool alias.
for name, value, digest_field, _cache in surface_rows:
    for field in fields(value):
        actual = getattr(value, field.name)
        if type(actual) is not tuple:
            continue
        changed_value, changed = replace_first_integer(actual)
        if not changed:
            continue
        mutant = reseal(
            replace(value, **{field.name: changed_value}), digest_field
        )
        mutation_check(
            f"the {name} tuple `{field.name}` rejects a nested bool",
            not verifies(name, mutant, seam),
        )

matrix_row_list = (list(shadow.d2_matrix[0]),) + shadow.d2_matrix[1:]
mutation_check(
    "the d2 matrix rejects a list row with equal entries",
    not reseal(replace(shadow, d2_matrix=matrix_row_list),
               "shadow_digest").verifies(seam),
)
kernel_row_list = (list(shadow.kernel_basis[0]),)
mutation_check(
    "the kernel matrix rejects a list row with equal entries",
    not reseal(replace(shadow, kernel_basis=kernel_row_list),
               "shadow_digest").verifies(seam),
)

# A wrong object under the correct warm cache key must never be accepted.
warm_mutations = (
    ("transition", replace(transitions[0], quotient_sound=False)),
    ("composite", replace(upper, arbitrary_contexts_covered=True)),
    ("interchange", replace(interchange,
                            derivation_terms_equal_claimed=True)),
    ("three-cell", replace(cell, declared_cell_count=2)),
    ("shadow", replace(shadow, rank_d2=7)),
    ("report", replace(report, global_coherence_claimed=True)),
)
for name, mutant in warm_mutations:
    mutation_check(
        f"the warm {name} cache rejects wrong data under a valid digest",
        not verifies(name, mutant, seam),
    )

class SHA256Subclass(str):
    pass


# Cold caches must reject all six outer dataclass subclasses, SHA subclasses,
# unhashable digest values, and valid-looking wrong SHA strings.
for name, value, digest_field, cache in surface_rows:
    saved = dict(cache)
    cache.clear()
    try:
        subclass = type(
            f"Work123{type(value).__name__}Subclass",
            (type(value),),
            {"__slots__": ()},
        )
        subclass_value = subclass(
            *(getattr(value, field.name) for field in fields(value))
        )
        mutation_check(
            f"a cold {name} dataclass subclass is rejected exactly",
            not verifies(name, subclass_value, seam),
        )
        sha_subclass_value = replace(
            value,
            **{digest_field: SHA256Subclass(getattr(value, digest_field))},
        )
        mutation_check(
            f"a cold {name} SHA string subclass is rejected exactly",
            not verifies(name, sha_subclass_value, seam),
        )
        unhashable_value = replace(
            value, **{digest_field: [getattr(value, digest_field)]}
        )
        mutation_check(
            f"a cold {name} unhashable digest fails closed",
            not verifies(name, unhashable_value, seam),
        )
        wrong_digest_value = replace(value, **{digest_field: "0" * 64})
        mutation_check(
            f"a cold {name} valid-looking wrong digest is rejected",
            not verifies(name, wrong_digest_value, seam),
        )
    finally:
        cache.clear()
        cache.update(saved)

bad_pins = ((report.source_pins[0][0], "0" * 64), *report.source_pins[1:])
bad_pin_report = reseal(
    replace(report, source_pins=bad_pins), "report_digest"
)
mutation_check("a re-signed wrong source pin is rejected",
               not bad_pin_report.verifies())
list_pin_report = reseal(
    replace(report, source_pins=list(report.source_pins)), "report_digest"
)
mutation_check("an equal source-pin list is rejected exactly",
               not list_pin_report.verifies())

with patch.object(bg, "WORK123_PHASE2_INTEGRATION_ENABLED", 1):
    mutation_check("integer-valued Phase2 configuration is rejected",
                   not report.verifies())
with patch.object(bg, "WORK123_PHASE2_INTEGRATION_PATH", "wrong.py"):
    mutation_check("wrong Phase2 integration path is rejected",
                   not report.verifies())
with patch.object(bg, "WORK123_PHASE2_INTEGRATION_SHA256", "0" * 64):
    mutation_check("wrong Phase2 integration SHA is rejected",
                   not report.verifies())

real_read_bytes = Path.read_bytes


def corrupt_work123_lean(path: Path) -> bytes:
    payload = real_read_bytes(path)
    if path.resolve() == work123_lean_source.resolve():
        return payload + b"\n"
    return payload


with patch.object(Path, "read_bytes", corrupt_work123_lean):
    mutation_check("warm report cache still checks live source bytes",
                   not report.verifies())


def fail_work123_read(path: Path) -> bytes:
    if path.resolve() == work123_lean_source.resolve():
        raise OSError("deliberate Work123 pin I/O failure")
    return real_read_bytes(path)


with patch.object(Path, "read_bytes", fail_work123_read):
    mutation_check("source-pin I/O failure is closed",
                   not report.verifies())


section("F. Static source audit and strict isolated formal rebuild")

python_text = production_source.read_text()
lean_text = work123_lean_source.read_text()

check("F1 production imports only the current Work122 atlas dependency",
      "from . import z22_interaction_atlas as z22" in python_text
      and "associahedral_gap" not in python_text)
check("F2 production has exactly six frozen outer verifier dataclasses",
      python_text.count("@dataclass(frozen=True, slots=True)") == 6
      and python_text.count("type(self) is not ") >= 6)
check("F3 production guards pins, Phase2 configuration, and seam before caches",
      all(token in python_text for token in (
          "not _pins_verify()",
          "not _phase2_configuration_verify()",
          "not _seam_replay(seam)",
          "Pins/configuration and exact self-type guard precede the cache path",
      )))
check("F4 formal Work123 imports only the current Work122 formal predecessor",
      lean_text.startswith("import EnvLean.Z22InteractionAtlas\n")
      and "import EnvLean.AssociahedralGap" not in lean_text
      and "open EnvLean.AssociahedralGap" not in lean_text)
check("F5 all exact equator and intermediate paths are materialized",
      all(name in lean_text for name in (
          "work123CommonEquator",
          "work123UpperIntermediateOne",
          "work123UpperIntermediateTwo",
          "work123UpperIntermediateThree",
          "work123UpperIntermediateFour",
          "work123LowerIntermediateOne",
          "work123LowerIntermediateTwo",
          "work123LowerIntermediateThree",
          "work123IdentityPath",
      )))
check("F6 the nine actual face derivations are present",
      all(name in lean_text for name in (
          "work123Face0Local", "work123Face7Local", "work123Face6Local",
          "work123Face4Local", "face2Loop", "work123Face8Local",
          "work123Face5Local", "work123Face3Local", "face1Loop",
      )))
check("F7 both exact composites and quotient-soundness theorems are present",
      all(name in lean_text for name in (
          "work123UpperComposite",
          "work123LowerComposite",
          "work123UpperComposite_quotient_sound",
          "work123LowerComposite_quotient_sound",
      )))
check("F8 the fixed two-route local interchange is separately sound",
      all(name in lean_text for name in (
          "work123LocalInterchangeFace0ThenFace1",
          "work123LocalInterchangeFace1ThenFace0",
          "work123_fixed_local_interchange_quotient_sound",
      )))
check("F9 exactly one bounded indexed three-cell constructor is declared",
      "inductive DeclaredGlobularThreeCell" in lean_text
      and lean_text.count("| boundedAssociahedron") == 1
      and "work123_declared_three_cell_count" in lean_text
      and "Fintype.card Work123BoundedThreeCell = 1" in lean_text)
check("F10 exact face use and nonoverlap are formally checked",
      all(name in lean_text for name in (
          "work123_each_face_used_once",
          "work123_face_use_total",
          "work123_face_orders_nodup_and_disjoint",
      )))
check("F11 the literal 21-by-9 d2 and signed d3 are present",
      "def work123D2Matrix : Fin 21 → Fin 9 → ℤ" in lean_text
      and "def work123D3Generator : Work123TwoChains" in lean_text
      and "![1, -1, 1, -1, 1, -1, 1, 1, -1]" in lean_text)
check("F12 the chain equation and exact rank-one kernel theorem are present",
      "theorem work123_d2_d3_zero" in lean_text
      and "theorem work123_d2_eq_zero_iff_d3_multiple" in lean_text)
check("F13 d3 is split and its image is integrally equivalent to integers",
      all(name in lean_text for name in (
          "work123D3Retraction",
          "work123_d3_retraction",
          "work123_d3_split_injective",
          "work123D3ImageEquivInt",
          "work123_two_cycles_exactly_d3_image",
      )))
check("F14 the bounded H2 and H3 consequences are explicit",
      "work123_boundedH2_killed" in lean_text
      and "work123_boundedH3_zero" in lean_text)
check("F15 no arbitrary derivation or global three-cell schema is declared",
      "There is deliberately no constructor for arbitrary parallel derivations."
          in lean_text
      and lean_text.count("inductive DeclaredGlobularThreeCell") == 1
      and report.arbitrary_parallel_derivations_covered is False
      and report.global_coherence_claimed is False)
check("F16 Python matches its external source commitment",
      hashlib.sha256(production_source.read_bytes()).hexdigest()
          == WORK123_SOURCE_SHA256)
check("F17 Work122 Python matches its exact predecessor commitment",
      hashlib.sha256(work122_source.read_bytes()).hexdigest()
          == WORK122_SOURCE_SHA256)
check("F18 Work122 Lean matches its exact predecessor commitment",
      hashlib.sha256(work122_lean_source.read_bytes()).hexdigest()
          == WORK122_LEAN_SHA256)
check("F19 Work123 Lean matches its external source commitment",
      hashlib.sha256(work123_lean_source.read_bytes()).hexdigest()
          == WORK123_LEAN_SHA256)

work115_lean_source = ROOT / "env-lean/EnvLean/ContextualCoherence.lean"
work117_lean_source = (
    ROOT / "env-lean/EnvLean/ProofRelevantLocalizationFunctor.lean"
)
work118_lean_source = (
    ROOT / "env-lean/EnvLean/ProofRelevantChoiceCoherence.lean"
)
work119_lean_source = ROOT / "env-lean/EnvLean/ChoiceFreeLocalization.lean"
work120_lean_source = ROOT / "env-lean/EnvLean/TypedTwoQuotient.lean"
work121_lean_source = (
    ROOT / "env-lean/EnvLean/RegisteredReverseLocalization.lean"
)
lineage_sources = (
    work115_lean_source,
    work117_lean_source,
    work118_lean_source,
    work119_lean_source,
    work120_lean_source,
    work121_lean_source,
    work122_lean_source,
    work123_lean_source,
)
check("F20 no proof escape occurs anywhere in the eight-module lineage",
      all(
          re.search(
              r"(^|\s)(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
              source.read_text(),
          ) is None
          for source in lineage_sources
      ))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)

with tempfile.TemporaryDirectory(prefix="work123-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    shutil.copytree(
        ROOT / "env-lean/.lake/build/lib/lean/EnvLean", isolated_module
    )
    outputs = tuple(
        isolated_module / f"{source.stem}.olean" for source in lineage_sources
    )
    interfaces = tuple(
        isolated_module / f"{source.stem}.ilean" for source in lineage_sources
    )
    for target in (*outputs, *interfaces):
        target.unlink(missing_ok=True)
    targets_initially_absent = all(
        not target.exists() for target in (*outputs, *interfaces)
    )
    lean_paths = [isolated_root, lean_root / "lib/lean", *package_paths]
    common = [
        str(loader),
        "--library-path",
        ":".join((
            str(glibc_root / "lib64"),
            str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"),
        "-DwarningAsError=true",
    ]
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(path) for path in lean_paths),
    }
    completed = tuple(
        subprocess.run(
            [*common, "-o", str(output), str(source)],
            cwd=ROOT,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )
        for source, output in zip(lineage_sources, outputs)
    )
    check("F21 all eight isolated lineage targets begin absent",
          targets_initially_absent)
    for index, (source, output, result) in enumerate(
        zip(lineage_sources, outputs, completed), start=22
    ):
        check(
            f"F{index} {source.stem} rebuilds in strict lineage order",
            result.returncode == 0 and output.is_file(),
            result.stdout + result.stderr,
        )
    final_output = completed[-1].stdout + completed[-1].stderr
    check("F30 the Work123 build output contains no proof escape",
          "sorryAx" not in final_output
          and "native_decide" not in final_output,
          final_output)
    printed_axiom_sets = tuple(
        tuple(item.strip() for item in block.split(","))
        for block in re.findall(
            r"depends on axioms:\s*\[([^]]*)\]", final_output
        )
    )
    standard = ("propext", "Classical.choice", "Quot.sound")
    expected_axiom_sets = (
        standard,
        standard,
        standard,
        standard,
        ("propext",),
        standard,
        standard,
        ("propext",),
        standard,
        ("propext", "Quot.sound"),
    )
    check("F31 all ten declarations print their exact frozen axiom sets",
          printed_axiom_sets == expected_axiom_sets,
          final_output)


print(
    "\nDigests: "
    f"transitions={[row.transition_digest for row in transitions]} "
    f"upper={upper.composite_digest} "
    f"lower={lower.composite_digest} "
    f"interchange={interchange.interchange_digest} "
    f"cell={cell.cell_digest} "
    f"shadow={shadow.shadow_digest} "
    f"report={report.report_digest}",
    flush=True,
)
print(
    f"Experiment 138 complete: {PASS} PASS, 0 FAIL "
    f"({MUTATION_PASS} adversarial checks)",
    flush=True,
)
