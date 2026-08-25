#!/usr/bin/env python3
"""Work-121 release gate for typed registered-reverse localization."""

from __future__ import annotations

import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp136 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP136_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP136_REEXEC"] = "1"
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

from collections import Counter  # noqa: E402
from dataclasses import fields, replace  # noqa: E402
import hashlib  # noqa: E402
import re  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402

from apoly import choice_free_localization as cf  # noqa: E402
from apoly import contextual_coherence as cc  # noqa: E402
from apoly import literal_fibred_disposition as lf  # noqa: E402
from apoly import proof_relevant_choice_coherence as pc  # noqa: E402
from apoly import proof_relevant_localization as pr  # noqa: E402
from apoly import registered_reverse_localization as rr  # noqa: E402
from apoly import typed_two_quotient as tq  # noqa: E402


WORK121_SOURCE_SHA256 = (
    "70e0d26f83eb057c73d64c6a373efa6d7857daab479b627143b8fdef508c2483"
)
WORK121_LEAN_SHA256 = (
    "14287da7a4f0fb914d12d619bfe16eaa297978b5b3e8c891286b810ca3d48986"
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
    return replace(value, **{digest_field: rr._sha256(value.canonical_payload)})


print("Experiment 136 -- Work-121 registered-reverse localization", flush=True)

report = rr.build_registered_reverse_localization_report()
panel = report.generator_panel
obstruction = panel.vertical_history_obstruction
nonrepresentative = panel.nonrepresentative_seed
cells = report.inverse_bigon_cells
quotient_rows = report.quotient_certificates
descent_rows = report.descent_certificates
descended_cells = report.descended_bigon_certificates
seam = report.work119_descent_seam


section("A. Exact report, pins, and scope boundary")

check("A1 the full Work121 report replays", report.verifies())
check("A2 the release identifier is explicit",
      report.identifier == rr.REGISTERED_REVERSE_LOCALIZATION_IDENTIFIER)
check("A3 all ten direct source pins replay",
      len(report.source_pins) == 10 and rr._pins_verify(report.source_pins))
check("A4 all five transitive pin sets replay",
      len(report.transitive_source_pin_sets) == 5
      and rr._transitive_pins_verify(report.transitive_source_pin_sets))
check("A5 every predecessor helper replays live",
      rr._predecessor_pins_replay()
      and pr._pins_verify(pr.FROZEN_SOURCE_PINS)
      and pc._pins_verify(pc.FROZEN_SOURCE_PINS)
      and cf._pins_verify(cf.FROZEN_SOURCE_PINS)
      and tq._pins_verify(tq.FROZEN_SOURCE_PINS)
      and tq._predecessor_pins_verify())
check("A6 the Work121 Lean source is directly pinned",
      ("env-lean/EnvLean/RegisteredReverseLocalization.lean",
       WORK121_LEAN_SHA256) in report.source_pins)
check("A7 all finite panel cardinalities are exact",
      (report.seed_count, report.token_count,
       report.primitive_cell_kind_count, report.primitive_cell_count,
       report.quotient_certificate_count, report.descent_certificate_count,
       report.descended_bigon_certificate_count)
      == (21, 42, 2, 42, 21, 42, 42))
check("A8 Lean owns the universal completion and descent",
      report.lean_owns_universal_descent is True)
check("A9 finite generator and descent panels remain nonuniversal",
      report.finite_panel_proves_universal_completion is False
      and report.finite_descent_panel_is_universal is False)
check("A10 no all-parallel quotient or thinness is claimed",
      report.all_parallel_paths_quotiented is False
      and report.quotient_is_thin is False)
check("A11 no geometric interaction cells are attached",
      report.quotient_adds_geometric_face_cells is False
      and report.geometric_interactions_attached is False
      and report.square_cells_attached is False
      and report.pentagon_cells_attached is False)
check("A12 no occurrence or higher-cell completeness is claimed",
      report.occurrence_completeness_claimed is False
      and report.higher_cells_attached is False)
check("A13 no cross-family, faithfulness, or equivalence promotion occurs",
      report.cross_choice_family_comparison_claimed is False
      and report.descended_functor_faithfulness_claimed is False
      and report.quotient_equivalence_claimed is False)
check("A14 global coherence, convergence, and FDT remain false",
      report.global_coherence_claimed is False
      and report.convergence_claimed is False
      and report.finite_derivation_type_claimed is False)
check("A15 every top-level digest is a strict SHA-256",
      all(rr._is_sha256(value) for value in (
          report.generator_panel_digest,
          report.inverse_bigon_panel_digest,
          report.quotient_panel_digest,
          report.descent_panel_digest,
          report.descended_cell_panel_digest,
          report.work119_diagram_seam_digest,
          report.report_digest,
      )))
check("A16 the report digest binds its canonical payload",
      report.report_digest == rr._sha256(report.canonical_payload))


section("B. Universal interface nonvacuity and the history obstruction")

check("B1 the exact 21-seed generator panel replays", panel.verifies())
check("B2 all 42 tokens have exact runtime type",
      len(panel.tokens) == 42
      and all(type(row) is rr.RegisteredReverseGenerator and row.verifies()
              for row in panel.tokens))
check("B3 every seed occurs in adjacent F/R order",
      all(
          panel.tokens[2 * index].orientation
              is rr.GeneratorOrientation.FORWARD
          and panel.tokens[2 * index + 1].orientation
              is rr.GeneratorOrientation.REGISTERED_REVERSE
          and rr._exact(panel.tokens[2 * index].seed, seed)
          and rr._exact(panel.tokens[2 * index + 1].seed, seed)
          for index, seed in enumerate(panel.seeds)
      ))
check("B4 reversal swaps exact endpoints",
      all(
          rr._exact(rr.registered_reverse(row).source, row.target)
          and rr._exact(rr.registered_reverse(row).target, row.source)
          for row in panel.tokens
      ))
check("B5 registered reversal is involutive on all 42 tokens",
      all(rr._exact(rr.registered_reverse(rr.registered_reverse(row)), row)
          for row in panel.tokens))
check("B6 all six v3.1 generator kinds remain represented",
      panel.kind_counts == (
          (lf.V31StepKind.VERTICAL.value, 4),
          (lf.V31StepKind.V2_HORIZONTAL.value, 4),
          (lf.V31StepKind.WORK85_STRUCTURAL.value, 2),
          (lf.V31StepKind.ZERO_PACHNER.value, 4),
          (lf.V31StepKind.TETRA_REINDEX.value, 1),
          (lf.V31StepKind.WALLET_COMPOUND.value, 6),
      ))
check("B7 the vertical history obstruction replays", obstruction.verifies())
check("B8 raw forward/inverse histories have lengths zero, one, two",
      obstruction.history_lengths == (0, 1, 2))
check("B9 current fibre state and legacy object digest are restored",
      obstruction.current_fibre_state_restored is True
      and obstruction.object_digest_restored is True)
check("B10 the exact certificate histories and objects remain distinct",
      obstruction.exact_certified_history_distinct is True
      and obstruction.exact_object_distinct is True)
check("B11 the raw inverse misses the original exact endpoint",
      obstruction.raw_inverse_misses_original_exact_endpoint is True)
check("B12 the registered reverse hits the original exact endpoint",
      obstruction.registered_reverse_hits_original_exact_endpoint is True)
check("B13 R(g) is neither a raw step nor an old inverse payload",
      obstruction.registered_reverse_is_raw_v31_step is False
      and obstruction.registered_reverse_equals_preexisting_inverse_payload
          is False)
check("B14 a genuinely nonrepresentative verified seed is accepted",
      nonrepresentative.verifies()
      and nonrepresentative.absent_from_finite_panel is True
      and nonrepresentative.accepted_by_universal_validator is True
      and rr._valid_seed(nonrepresentative.seed))
check("B15 the typed seed token separates a legacy digest collision",
      nonrepresentative.legacy_admission_digest_collides is True
      and nonrepresentative.exact_seed_history_distinct is True
      and nonrepresentative.typed_seed_token_distinguishes_history is True)
check("B16 the nonrepresentative witness does not universalize the panel",
      nonrepresentative.finite_panel_proves_universality is False
      and panel.panel_proves_universal_occurrence_coverage is False)


section("C. Typed paths, two primitive bigons, and quotient equality")

first_forward = panel.tokens[0]
first_reverse = panel.tokens[1]
forward_path = rr.path_generator(first_forward)
reverse_path = rr.path_generator(first_reverse)
formal_inverse = rr.path_inverse(forward_path)

check("C1 positive F and R paths replay",
      forward_path.verifies() and reverse_path.verifies())
check("C2 positive R is freely distinct from formal inverse F",
      reverse_path.reduced_length == formal_inverse.reduced_length == 1
      and not rr._exact(reverse_path.reduced_letters,
                        formal_inverse.reduced_letters))
check("C3 positive R and formal inverse F have exact common endpoints",
      rr._exact(reverse_path.source, formal_inverse.source)
      and rr._exact(reverse_path.target, formal_inverse.target))
check("C4 formal inversion is involutive on the sampled path",
      rr._exact(rr.path_inverse(formal_inverse), forward_path))
check("C5 F followed by formal inverse freely cancels",
      rr.path_compose(forward_path, formal_inverse).reduced_letters == ())
check("C6 F followed by positive R does not freely cancel",
      rr.path_compose(forward_path, reverse_path).reduced_length == 2)
check("C7 quotient compilation identifies R with inverse F",
      rr.quotient_word(reverse_path) == rr.quotient_word(formal_inverse)
      and rr.quotient_paths_equal(reverse_path, formal_inverse))
check("C8 exactly two inverse-bigon kinds exist",
      tuple(rr.InverseBigonKind) == (
          rr.InverseBigonKind.FORWARD_THEN_REVERSE,
          rr.InverseBigonKind.REVERSE_THEN_FORWARD,
      ))
check("C9 all 42 primitive bigon cells replay",
      len(cells) == 42
      and all(type(row) is rr.InverseBigonCellCertificate and row.verifies()
              for row in cells))
check("C10 cell kinds occur in exact adjacent order",
      tuple(row.kind for row in cells)
      == tuple(kind for _ in panel.seeds for kind in rr.InverseBigonKind))
check("C11 every bigon has a length-two positive left boundary",
      all(row.left_boundary.length == row.left_boundary.reduced_length == 2
          for row in cells))
check("C12 every bigon has a typed identity right boundary",
      all(row.right_boundary.length == row.right_boundary.reduced_length == 0
          for row in cells))
check("C13 all bigon boundary pairs are exactly parallel",
      all(row.boundaries_parallel is True
          and rr._exact(row.left_boundary.source, row.right_boundary.source)
          and rr._exact(row.left_boundary.target, row.right_boundary.target)
          for row in cells))
check("C14 both sides of every bigon have empty quotient word",
      all(rr.quotient_word(row.left_boundary) == ()
          == rr.quotient_word(row.right_boundary) for row in cells))
check("C15 all 21 quotient certificates replay",
      len(quotient_rows) == 21
      and all(type(row) is rr.RegisteredReverseQuotientCertificate
              and row.verifies() for row in quotient_rows))
check("C16 every quotient row retains distinct source syntax",
      all(row.distinct_free_words is True for row in quotient_rows))
check("C17 every quotient row proves exactly R(g)=F(g)^-1",
      all(row.quotient_words_equal is True
          and row.registered_reverse_quotient_word
              == row.formal_inverse_quotient_word
          and row.both_bigons_reduce_to_identity is True
          for row in quotient_rows))


section("D. Complete finite Work119 descent panel")

check("D1 all 42 descent rows replay with exact types",
      len(descent_rows) == 42
      and all(type(row) is rr.RegisteredReverseDescentCertificate
              and row.verifies() for row in descent_rows))
check("D2 descent rules alternate forward and inverse",
      tuple(row.image_rule for row in descent_rows)
      == tuple(
          rule for _ in panel.seeds for rule in (
              rr.DescentImageRule.FORWARD_WORK119,
              rr.DescentImageRule.REGISTERED_REVERSE_FORMAL_INVERSE,
          )
      ))
check("D3 every descent row retains one normal and three theta bases",
      all(type(row.work119_normal_basis)
              is cf.NormalCoordinateGeneratorCertificate
          and len(row.work119_theta_basis) == 3
          and tuple(theta.section for theta in row.work119_theta_basis)
              == pc.CHOICE_SECTIONS
          for row in descent_rows))
check("D4 all 42 normal images and 126 selected images replay",
      all(row.normal_coordinate_image.verifies()
          and len(row.selected_functor_images) == 3
          and all(image.verifies() for image in row.selected_functor_images)
          for row in descent_rows))
check("D5 every F image is the positive Work119 basis",
      all(
          row.normal_coordinate_image.formal_inverse is False
          and all(image.formal_inverse is False
                  for image in row.selected_functor_images)
          for row in descent_rows[::2]
      ))
check("D6 every R image is the formal inverse of the same Work119 basis",
      all(
          reverse.normal_coordinate_image.formal_inverse is True
          and rr._exact(
              reverse.normal_coordinate_image.work119_forward_basis,
              forward.normal_coordinate_image.work119_forward_basis,
          )
          and all(
              actual.formal_inverse is True
              and rr._exact(actual.work119_forward_basis,
                            expected.work119_forward_basis)
              for actual, expected in zip(
                  reverse.selected_functor_images,
                  forward.selected_functor_images,
              )
          )
          for forward, reverse in zip(descent_rows[::2], descent_rows[1::2])
      ))
check("D7 F/R normal endpoints are swapped exactly",
      all(
          rr._exact(reverse.normal_coordinate_image.source,
                    forward.normal_coordinate_image.target)
          and rr._exact(reverse.normal_coordinate_image.target,
                        forward.normal_coordinate_image.source)
          for forward, reverse in zip(descent_rows[::2], descent_rows[1::2])
      ))
check("D8 every descent row stores exact rule booleans",
      all(row.exact_work119_basis_recovered is True
          and row.normal_rule_holds is True
          and row.selected_rules_hold == (True, True, True)
          and row.finite_row_is_universal is False
          for row in descent_rows))
check("D9 all 42 descended bigon certificates replay",
      len(descended_cells) == 42
      and all(type(row) is rr.DescentBigonRespectCertificate
              and row.verifies() for row in descended_cells))
check("D10 all normal bigon images reduce to identity",
      all(row.normal_left_reduced_word == row.normal_right_reduced_word == ()
          and row.normal_cell_respected is True
          for row in descended_cells))
check("D11 all 126 selected bigon images reduce to identity",
      all(row.selected_left_reduced_words
              == row.selected_right_reduced_words == ((), (), ())
          and row.selected_cells_respected == (True, True, True)
          for row in descended_cells))
check("D12 descended bigon rows remain finite nonvacuity only",
      all(row.finite_row_is_universal is False for row in descended_cells))


section("E. Full choice diagram and pi0 seam")

check("E1 the Work119 descent seam replays", seam.verifies())
check("E2 exact Work119 normal and theta counts are retained",
      (seam.normal_row_count, seam.theta_factorization_row_count) == (21, 63))
check("E3 exact finite eta/identity/cocycle/trivialization counts remain",
      (seam.eta_factorization_count, seam.diagram_identity_count,
       seam.diagram_cocycle_count, seam.trivialization_naturality_count)
      == (9, 3, 27, 9))
check("E4 normal coordinates and their discrete factorization descend",
      seam.normal_coordinate_functor is True
      and seam.discrete_factorization is True)
check("E5 every selected functor and theta natural isomorphism descend",
      seam.selected_natural_isomorphism is True)
check("E6 eta retains its factorization through the normal functor",
      seam.eta_factorization is True)
check("E7 the Codiscrete three-section diagram descends",
      seam.codiscrete_three_section_diagram is True)
check("E8 the constant diagram trivialization descends without a base",
      seam.constant_trivialization is True
      and seam.work119_report.finite_diagram
          .constant_diagram_uses_base_section is False)
check("E9 the transported categorical pi0 map remains c",
      seam.pi0_equals_c is True)
check("E10 pi0 remains surjective", seam.pi0_surjective is True)
check("E11 noninjectivity keeps both named hypotheses",
      seam.pi0_noninjectivity_premise
      == "UniformResidualStabilization plus one supplied SemanticPhiImage"
      and seam.pi0_noninjective_under_named_premise is True)
check("E12 conditional nonbijectivity is retained",
      seam.pi0_nonbijective_under_named_premise is True)
check("E13 the finite diagram is not promoted to universality",
      seam.finite_diagram_is_universal is False)
check("E14 different choice families remain uncompared",
      seam.cross_choice_family_comparison_claimed is False)


section("F. Adversarial type, digest, cache, pin, and scope mutations")

check("F1 a string orientation alias is rejected",
      not replace(first_forward, orientation=first_forward.orientation.value)
          .verifies())
check("F2 swapping one generator endpoint is rejected",
      not replace(first_forward, source=first_forward.target).verifies())
check("F3 substituting a different exact seed is rejected",
      not replace(first_forward, seed=panel.seeds[1]).verifies())
check("F4 an untyped traversal alias is rejected",
      not replace(forward_path.letters[0],
                  traversal=forward_path.letters[0].traversal.value).verifies())
check("F5 a list alias for an immutable path word is rejected",
      not replace(forward_path, letters=list(forward_path.letters)).verifies())
check("F6 a wrong exact path target is rejected",
      not replace(forward_path, target=forward_path.source).verifies())
check("F7 deleting the exact-history obstruction is rejected",
      not reseal(replace(obstruction, exact_object_distinct=False),
                 "obstruction_digest").verifies())
check("F8 promoting the registered reverse to a raw step is rejected",
      not reseal(replace(obstruction, registered_reverse_is_raw_v31_step=True),
                 "obstruction_digest").verifies())
check("F9 substituting the representative for the nonrepresentative seed fails",
      not replace(nonrepresentative,
                  seed=nonrepresentative.representative_seed).verifies())
check("F10 deleting the typed-history distinction is rejected",
      not reseal(replace(
          nonrepresentative, typed_seed_token_distinguishes_history=False
      ), "certificate_digest").verifies())

cell = cells[0]
check("F11 swapping a bigon constructor kind is rejected",
      not replace(cell, kind=rr.InverseBigonKind.REVERSE_THEN_FORWARD)
          .verifies())
check("F12 swapping the two stored bigon boundaries is rejected",
      not replace(cell, left_boundary=cell.right_boundary,
                  right_boundary=cell.left_boundary).verifies())
check("F13 deleting primitive-cell status is rejected",
      not reseal(replace(cell, primitive_cell=False), "cell_digest").verifies())

quotient = quotient_rows[0]
check("F14 substituting a different quotient slot is rejected",
      not replace(quotient, slot_id=quotient_rows[1].slot_id).verifies())
check("F15 substituting F for R in the quotient row is rejected",
      not replace(quotient, reverse_token=quotient.forward_token).verifies())
check("F16 deleting distinct free syntax is rejected",
      not reseal(replace(quotient, distinct_free_words=False),
                 "certificate_digest").verifies())
check("F17 deleting quotient equality is rejected",
      not reseal(replace(quotient, quotient_words_equal=False),
                 "certificate_digest").verifies())

forward_descent, reverse_descent = descent_rows[:2]
check("F18 assigning the forward rule to R is rejected",
      not replace(
          reverse_descent, image_rule=rr.DescentImageRule.FORWARD_WORK119
      ).verifies())
check("F19 substituting the F token into the R row is rejected",
      not replace(reverse_descent, token=forward_descent.token).verifies())
check("F20 deleting inverse polarity from the R normal image is rejected",
      not replace(reverse_descent.normal_coordinate_image,
                  formal_inverse=False).verifies())
wrong_image_endpoint = next(
    row.normal_coordinate_image.source
    for row in descent_rows
    if row.normal_coordinate_image.source.object_digest
        != reverse_descent.normal_coordinate_image.source.object_digest
)
check("F21 changing an inverse-image endpoint is rejected",
      not replace(reverse_descent.normal_coordinate_image,
                  source=wrong_image_endpoint)
          .verifies())
check("F22 deleting one selected descent law is rejected",
      not reseal(replace(reverse_descent,
                         selected_rules_hold=(False, True, True)),
                 "certificate_digest").verifies())
check("F23 promoting a descent row to universal is rejected",
      not reseal(replace(reverse_descent, finite_row_is_universal=True),
                 "certificate_digest").verifies())

descended = descended_cells[0]
check("F24 deleting one selected bigon respect law is rejected",
      not replace(descended,
                  selected_cells_respected=(False, True, True)).verifies())
check("F25 changing one reduced quotient image is rejected",
      not replace(descended, normal_left_reduced_word=(("0" * 64, 1),))
          .verifies())
check("F26 promoting one descended cell row to universal is rejected",
      not reseal(replace(descended, finite_row_is_universal=True),
                 "certificate_digest").verifies())

check("F27 weakening the pi0 noninjectivity premise is rejected",
      not replace(seam, pi0_noninjectivity_premise="unconditional").verifies())
check("F28 universalizing the finite diagram is rejected",
      not reseal(replace(seam, finite_diagram_is_universal=True),
                 "seam_digest").verifies())
check("F29 claiming a cross-family comparison is rejected",
      not reseal(replace(seam, cross_choice_family_comparison_claimed=True),
                 "seam_digest").verifies())

check("F30 truncating the descent panel is rejected",
      not reseal(replace(report, descent_certificates=descent_rows[:-1]),
                 "report_digest").verifies())
check("F31 reordering descended bigons is rejected",
      not replace(
          report,
          descended_bigon_certificates=(
              descended_cells[1], descended_cells[0], *descended_cells[2:]
          ),
      ).verifies())
check("F32 promoting all parallel paths to quotient equality is rejected",
      not reseal(replace(report, all_parallel_paths_quotiented=True),
                 "report_digest").verifies())
check("F33 adding undeclared square cells is rejected",
      not reseal(replace(report, square_cells_attached=True),
                 "report_digest").verifies())
check("F34 adding undeclared pentagon cells is rejected",
      not reseal(replace(report, pentagon_cells_attached=True),
                 "report_digest").verifies())
check("F35 claiming descended faithfulness is rejected",
      not reseal(replace(report, descended_functor_faithfulness_claimed=True),
                 "report_digest").verifies())
check("F36 claiming quotient equivalence is rejected",
      not reseal(replace(report, quotient_equivalence_claimed=True),
                 "report_digest").verifies())
check("F37 claiming global coherence is rejected",
      not reseal(replace(report, global_coherence_claimed=True),
                 "report_digest").verifies())
check("F38 claiming convergence is rejected",
      not reseal(replace(report, convergence_claimed=True),
                 "report_digest").verifies())
check("F39 claiming finite derivation type is rejected",
      not reseal(replace(report, finite_derivation_type_claimed=True),
                 "report_digest").verifies())

bad_pins = list(report.source_pins)
bad_pins[-1] = (bad_pins[-1][0], "0" * 64)
check("F40 a re-signed false direct source pin is rejected",
      not reseal(replace(report, source_pins=tuple(bad_pins)),
                 "report_digest").verifies())
check("F41 deleting transitive pin sets is rejected",
      not reseal(replace(report, transitive_source_pin_sets=()),
                 "report_digest").verifies())

original_pins_verify = rr._pins_verify
try:
    rr._pins_verify = lambda _pins=None: False
    warm_direct_pin_drift_rejected = not report.verifies()
finally:
    rr._pins_verify = original_pins_verify
check("F42 a warm report still rechecks direct pins",
      warm_direct_pin_drift_rejected and report.verifies())

original_transitive_verify = rr._transitive_pins_verify
try:
    rr._transitive_pins_verify = lambda _pins=None: False
    warm_transitive_drift_rejected = not report.verifies()
finally:
    rr._transitive_pins_verify = original_transitive_verify
check("F43 a warm report still rechecks transitive pins",
      warm_transitive_drift_rejected and report.verifies())

original_read_bytes = Path.read_bytes
try:
    def fail_work121_pin(path: Path) -> bytes:
        if path.name == "RegisteredReverseLocalization.lean":
            raise OSError("injected Work121 source-pin read failure")
        return original_read_bytes(path)

    Path.read_bytes = fail_work121_pin
    direct_io_failure_rejected = not report.verifies()
finally:
    Path.read_bytes = original_read_bytes
check("F44 direct source-pin I/O failure fails closed",
      direct_io_failure_rejected and report.verifies())

original_pin_files_verify = rr._pin_files_verify
try:
    rr._pin_files_verify = lambda _pins: False
    transitive_io_failure_rejected = not report.verifies()
finally:
    rr._pin_files_verify = original_pin_files_verify
check("F45 transitive pin read failure fails closed",
      transitive_io_failure_rejected and report.verifies())


class StringAlias(str):
    pass


token_alias = replace(
    first_forward, token_digest=StringAlias(first_forward.token_digest)
)
check("F46 a cold-cache token SHA subclass is rejected exactly",
      not token_alias.verifies())

image = reverse_descent.normal_coordinate_image
image_alias = replace(image, image_digest=StringAlias(image.image_digest))
saved_image = rr._MORSE_IMAGE_VALID_CACHE.pop(image.image_digest)
try:
    cold_image_alias_rejected = not image_alias.verifies()
finally:
    rr._MORSE_IMAGE_VALID_CACHE[image.image_digest] = saved_image
check("F47 a cold-cache image SHA subclass is rejected exactly",
      cold_image_alias_rejected)

report_alias = replace(report, report_digest=StringAlias(report.report_digest))
saved_report = rr._REPORT_VALID_CACHE.pop(report.report_digest)
try:
    cold_report_alias_rejected = not report_alias.verifies()
finally:
    rr._REPORT_VALID_CACHE[report.report_digest] = saved_report
check("F48 a cold-cache report SHA subclass is rejected exactly",
      cold_report_alias_rejected)
check("F49 an unhashable report digest fails closed",
      not replace(report, report_digest=[]).verifies())


class DescentRowImpostor:
    def __init__(self, row):
        self.certificate_digest = hashlib.sha256(
            b"work121-descent-row-impostor"
        ).hexdigest()

    def verifies(self) -> bool:
        return True


impostor_report = reseal(
    replace(
        report,
        descent_certificates=(
            DescentRowImpostor(descent_rows[0]), *descent_rows[1:]
        ),
    ),
    "report_digest",
)
check("F50 a re-signed non-certificate descent row is rejected",
      not impostor_report.verifies())
check("F51 a letter SHA subclass is rejected exactly",
      not replace(
          forward_path.letters[0],
          letter_digest=StringAlias(forward_path.letters[0].letter_digest),
      ).verifies())
check("F52 a path SHA subclass is rejected exactly",
      not replace(
          forward_path, path_digest=StringAlias(forward_path.path_digest)
      ).verifies())
check("F53 an unhashable generator digest fails closed",
      not replace(first_forward, token_digest=[]).verifies())
bad_nested_digest = reseal(
    replace(
        report,
        generator_panel_digest=StringAlias(report.generator_panel_digest),
    ),
    "report_digest",
)
check("F54 a re-signed nested digest subclass is rejected",
      not bad_nested_digest.verifies())
bad_count_type = reseal(replace(report, seed_count=21.0), "report_digest")
check("F55 a re-signed float count alias is rejected",
      not bad_count_type.verifies())

self_typed_surfaces = (
    ("generator", panel.tokens[0]),
    ("letter", forward_path.letters[0]),
    ("path", forward_path),
    ("history obstruction", obstruction),
    ("nonrepresentative seed", nonrepresentative),
    ("generator panel", panel),
    ("inverse-bigon cell", cells[0]),
    ("quotient certificate", quotient_rows[0]),
    ("Morse image", reverse_descent.normal_coordinate_image),
    ("descent certificate", reverse_descent),
    ("descended-bigon certificate", descended_cells[0]),
    ("Work119 seam", seam),
    ("top report", report),
)
for mutation_index, (surface_name, value) in enumerate(
    self_typed_surfaces, start=56
):
    subclass = type(
        f"Work121{type(value).__name__}Subclass",
        (type(value),),
        {},
    )
    mutant = subclass(*(getattr(value, field.name) for field in fields(value)))
    check(
        f"F{mutation_index} a {surface_name} subclass is rejected exactly",
        not mutant.verifies(),
    )


section("G. Formal promotion and strict isolated lineage rebuild")

work115_source = ROOT / "env-lean/EnvLean/ContextualCoherence.lean"
work117_source = ROOT / "env-lean/EnvLean/ProofRelevantLocalizationFunctor.lean"
work118_source = ROOT / "env-lean/EnvLean/ProofRelevantChoiceCoherence.lean"
work119_source = ROOT / "env-lean/EnvLean/ChoiceFreeLocalization.lean"
work120_source = ROOT / "env-lean/EnvLean/TypedTwoQuotient.lean"
work121_source = ROOT / "env-lean/EnvLean/RegisteredReverseLocalization.lean"
production_source = ROOT / "apoly/registered_reverse_localization.py"
lean_text = work121_source.read_text()
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)

with tempfile.TemporaryDirectory(prefix="work121-lean-") as temporary:
    isolated_root = Path(temporary)
    isolated_module = isolated_root / "EnvLean"
    shutil.copytree(
        ROOT / "env-lean/.lake/build/lib/lean/EnvLean",
        isolated_module,
    )
    sources = (
        work115_source,
        work117_source,
        work118_source,
        work119_source,
        work120_source,
        work121_source,
    )
    outputs = tuple(
        isolated_module / f"{source.stem}.olean" for source in sources
    )
    interfaces = tuple(
        isolated_module / f"{source.stem}.ilean" for source in sources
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
        for source, output in zip(sources, outputs)
    )
    check("G1 all six isolated lineage targets begin absent",
          targets_initially_absent)
    for index, (source, output, result) in enumerate(
        zip(sources, outputs, completed), start=2
    ):
        check(
            f"G{index} {source.stem} rebuilds in strict lineage order",
            result.returncode == 0 and output.is_file(),
            result.stdout + result.stderr,
        )
    final_output = completed[-1].stdout + completed[-1].stderr
    check("G8 the Work121 build output contains no sorryAx",
          "sorryAx" not in final_output)
    printed_axiom_sets = tuple(
        tuple(item.strip() for item in block.split(","))
        for block in re.findall(
            r"depends on axioms:\s*\[([^]]*)\]", final_output
        )
    )
    check("G9 all nine printed major declarations have standard axioms only",
          len(printed_axiom_sets) == 9
          and all(
              axioms == ("propext", "Classical.choice", "Quot.sound")
              for axioms in printed_axiom_sets
          ),
          final_output)

check("G10 the symmetric completion has distinct positive F/R constructors",
      "inductive SymmetricLiteralGenerator" in lean_text
      and "| forward" in lean_text and "| reverse" in lean_text)
check("G11 registered reversal is endpoint-typed and involutive",
      "class HasRegisteredReverse" in lean_text
      and "theorem registeredReverse_reverse" in lean_text
      and "LiteralGeneratorOccurrence.reverse_reverse" in lean_text)
check("G12 the inverse-bigon presentation has exactly two constructors",
      "inductive LiteralInverseBigonCell" in lean_text
      and "| inverseBigon" in lean_text
      and "| inverseBigonReverse" in lean_text)
check("G13 R equals formal inverse only after the declared quotient",
      "theorem mapped_registeredReverse_eq_formalInverse" in lean_text
      and "theorem symmetric_mapped_registeredReverse_eq_formalInverse"
          in lean_text)
check("G14 adding converse semantic edges preserves components",
      "theorem original_eqvGen_iff_symmetric" in lean_text
      and "def symmetricLiteralComponentEquiv" in lean_text)
check("G15 all three functor families descend",
      "quotientLiteralCoefficientFunctor" in lean_text
      and "quotientNormalCoordinateFunctor" in lean_text
      and "quotientSelectedLocalizationFunctor" in lean_text)
check("G16 restriction and uniqueness theorems are present",
      "quotientLiteralCoefficientFunctor_restrict" in lean_text
      and "quotientNormalCoordinateFunctor_unique" in lean_text
      and "quotientSelectedLocalizationFunctor_unique" in lean_text)
check("G17 both natural-isomorphism families descend",
      "quotientChoiceChangeNatIso" in lean_text
      and "quotientNormalCoordinateNatIso" in lean_text)
check("G18 the choice diagram and constant trivialization descend",
      "quotientChoiceLocalizationDiagram" in lean_text
      and "quotientNormalCoordinateConstantDiagram" in lean_text
      and "quotientChoiceLocalizationTrivialization" in lean_text)
check("G19 the quotient has an honest categorical component equivalence",
      "twoQuotientConnectedComponentsEquiv" in lean_text
      and "symmetricInverseBigonCategoricalComponentEquiv" in lean_text)
check("G20 the transported pi0 map is Work119 and c",
      "symmetricQuotientNormalCoordinateFunctorPi0_eq_work119" in lean_text
      and "symmetricQuotientNormalCoordinateFunctorPi0_eq_c" in lean_text)
check("G21 pi0 consequences retain their exact conditional surface",
      "symmetricQuotientNormalCoordinateFunctorPi0_surjective" in lean_text
      and "symmetricQuotientNormalCoordinateFunctorPi0_not_injective"
          in lean_text
      and "UniformResidualStabilization" in lean_text
      and "SemanticPhiImage" in lean_text)
check("G22 no sorry or admit declaration remains",
      "\nsorry" not in lean_text and "\nadmit" not in lean_text)
check("G23 no unsafe, opaque, partial, or custom axiom is introduced",
      "unsafe " not in lean_text
      and "\nopaque " not in lean_text
      and "\npartial " not in lean_text
      and "\naxiom " not in lean_text)
check("G24 production matches its external source commitment",
      hashlib.sha256(production_source.read_bytes()).hexdigest()
      == WORK121_SOURCE_SHA256)
check("G25 Lean matches its external source commitment",
      hashlib.sha256(work121_source.read_bytes()).hexdigest()
      == WORK121_LEAN_SHA256)


kind_counter = Counter(row.token.orientation for row in descent_rows)
print(
    "\nDigests: "
    f"generator={report.generator_panel_digest} "
    f"cells={report.inverse_bigon_panel_digest} "
    f"quotient={report.quotient_panel_digest} "
    f"descent={report.descent_panel_digest} "
    f"descended_cells={report.descended_cell_panel_digest} "
    f"diagram={report.work119_diagram_seam_digest} "
    f"report={report.report_digest} "
    f"orientations={dict(kind_counter)}",
    flush=True,
)
print(f"Experiment 136 complete: {PASS} PASS, 0 FAIL", flush=True)
