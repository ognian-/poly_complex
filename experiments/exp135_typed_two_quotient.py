#!/usr/bin/env python3
"""Work-120 release gate for typed two-presentations and quotient descent."""

from __future__ import annotations

import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp135 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP135_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP135_REEXEC"] = "1"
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

from dataclasses import replace  # noqa: E402
import hashlib  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402

from apoly import choice_free_localization as cf  # noqa: E402
from apoly import contextual_coherence as cc  # noqa: E402
from apoly import proof_relevant_choice_coherence as pc  # noqa: E402
from apoly import proof_relevant_localization as pr  # noqa: E402
from apoly import typed_two_quotient as ttq  # noqa: E402


WORK120_SOURCE_SHA256 = (
    "c0abbc8a5a2fcd0a21f739c86c2785cd0fc329dac1c129e4a8c94381bc704134"
)
WORK120_LEAN_SHA256 = (
    "17c73c6f79875c0c2f807b11a38617f902b4c8beb634536869b42f440f5d5b60"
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
    return replace(value, **{digest_field: ttq._sha256(value.canonical_payload)})


print("Experiment 135 -- Work-120 typed two-quotient descent", flush=True)

report = ttq.build_typed_two_quotient_report()
generators = report.generators
compilation = report.path_compilation_panel
raw_cells = report.raw_cells
closure = report.generated_closure
generated = closure.generated_cells
derivations = report.derivation_panel
descent = report.descent_map
natural_iso = report.natural_iso_components
seam = report.work115_seam


section("A. Exact report and scope boundary")

check("A1 the Work120 report replays", report.verifies())
check("A2 the release identifier is explicit",
      report.identifier == ttq.TYPED_TWO_QUOTIENT_IDENTIFIER)
check("A3 Work115 and Work119 are the exact two predecessors",
      report.work115_predecessor_identifier
      == cc.CONTEXTUAL_COHERENCE_IDENTIFIER
      and report.work119_predecessor_identifier
      == cf.CHOICE_FREE_LOCALIZATION_IDENTIFIER)
check("A4 all five direct live source pins replay",
      len(report.source_pins) == 5 and ttq._pins_verify(report.source_pins))
check("A5 both predecessor and transitive pin chains replay",
      ttq._predecessor_pins_verify()
      and cc._pins_replay()
      and cf._pins_verify(cf.FROZEN_SOURCE_PINS)
      and pc._pins_verify(pc.FROZEN_SOURCE_PINS)
      and pr._pins_verify(pr.FROZEN_SOURCE_PINS))
check("A6 the fixture panel cardinalities are exact",
      (len(report.objects), len(generators), len(compilation), len(raw_cells),
       len(generated), len(derivations)) == (3, 6, 3, 3, 9, 10))
check("A7 every generic formal endpoint is recorded",
      all(value is True for value in (
          report.formal_typed_two_presentation,
          report.formal_separate_cell_boundaries,
          report.formal_generated_category_quotient,
          report.formal_empty_parallel_arrows_have_no_cell,
          report.formal_cell_respecting_descent,
          report.formal_factorization_uniqueness,
          report.formal_natural_isomorphism_lift,
          report.formal_work115_path_compiler,
          report.formal_work115_derivation_soundness,
          report.formal_filled_path_class_map,
      )))
check("A8 every forbidden promotion remains false",
      all(value is False for value in (
          report.endpoint_equality_creates_raw_cell,
          report.registered_reverse_equal_to_formal_inverse_in_source,
          report.finite_fixture_is_universal,
          report.work115_atlas_compiled_to_lean_terms,
          report.work115_atlas_promoted_to_global_relation,
          report.occurrence_complete_relation_claimed,
          report.source_cells_inferred_from_equal_target_images,
          report.global_or_higher_coherence_claimed,
      )))
check("A9 the report digest is exact and canonical",
      ttq._is_sha256(report.report_digest)
      and report.report_digest == ttq._sha256(report.canonical_payload))


section("B. Typed free paths and the FilledPath compiler")

check("B1 all six generator rows replay in frozen order",
      tuple(row.identifier for row in generators)
      == ("f", "f_rev", "g", "g_rev", "h", "h_rev")
      and all(type(row) is ttq.TypedGenerator and row.verifies()
              for row in generators))
generator_by_id = {row.identifier: row for row in generators}
check("B2 registered-reverse metadata is exact and involutive",
      all(
          generator_by_id[row.registered_reverse_identifier]
              .registered_reverse_identifier == row.identifier
          and generator_by_id[row.registered_reverse_identifier].source
              == row.target
          and generator_by_id[row.registered_reverse_identifier].target
              == row.source
          for row in generators
      ))
positive_reverse = ttq.path_generator("f_rev")
formal_inverse = ttq.path_inverse(ttq.path_generator("f"))
check("B3 a registered reverse is its own positive token",
      positive_reverse.source == formal_inverse.source == "B"
      and positive_reverse.target == formal_inverse.target == "A"
      and not ttq._paths_equal(positive_reverse, formal_inverse))
check("B4 a formal inverse freely cancels",
      ttq.path_compose(ttq.path_generator("f"), formal_inverse)
      .reduced_letters == ())
check("B5 a registered reverse does not freely cancel",
      len(ttq.path_compose(
          ttq.path_generator("f"), positive_reverse
      ).reduced_letters) == 2)
check("B6 nil, single, and append compilation occur in exact order",
      tuple(row.constructor for row in compilation) == (
          ttq.PathConstructor.NIL,
          ttq.PathConstructor.SINGLE,
          ttq.PathConstructor.APPEND,
      ) and all(row.verifies() for row in compilation))
check("B7 nil compiles to the typed identity",
      ttq._paths_equal(
          ttq.compile_filled_path(compilation[0]), ttq.path_identity("A")
      ))
check("B8 single compiles to the positive generator",
      ttq._paths_equal(
          ttq.compile_filled_path(compilation[1]), ttq.path_generator("f")
      ))
check("B9 append preserves literal left-to-right order",
      tuple(row.generator.identifier
            for row in ttq.compile_filled_path(compilation[2]).letters)
      == ("f", "g"))


section("C. Raw cells and exact generated closure")

check("C1 the three raw cells replay in exact constructor order",
      tuple(row.kind for row in raw_cells) == (
          ttq.RawTwoCellKind.INVERSE_BIGON,
          ttq.RawTwoCellKind.INVERSE_BIGON_REVERSE,
          ttq.RawTwoCellKind.FACE,
      ) and all(type(row) is ttq.RawTwoCell and row.verifies()
                for row in raw_cells))
check("C2 every raw cell stores genuinely parallel boundaries",
      all(row.left_boundary.source == row.right_boundary.source == row.source
          and row.left_boundary.target == row.right_boundary.target == row.target
          for row in raw_cells))
check("C3 the forward inverse bigon has its exact stored boundary",
      tuple(row.generator.identifier for row in raw_cells[0].left_boundary.letters)
      == ("f", "f_rev")
      and raw_cells[0].right_boundary.letters == ())
check("C4 the reverse inverse bigon has its exact stored boundary",
      tuple(row.generator.identifier for row in raw_cells[1].left_boundary.letters)
      == ("f_rev", "f")
      and raw_cells[1].right_boundary.letters == ())
check("C5 the declared face is exactly f;g => h",
      tuple(row.generator.identifier for row in raw_cells[2].left_boundary.letters)
      == ("f", "g")
      and tuple(row.generator.identifier
                for row in raw_cells[2].right_boundary.letters) == ("h",))
check("C6 no raw cell is inferred from endpoints",
      all(row.inferred_from_endpoint_equality is False for row in raw_cells))
check("C7 same endpoints alone leave the named pair unrelated",
      closure.same_endpoints_without_raw_cell is True
      and closure.endpoint_only_pair_generated_equal is False
      and closure.endpoint_only_left.source
          == closure.endpoint_only_right.source == "A"
      and closure.endpoint_only_left.target
          == closure.endpoint_only_right.target == "C")
check("C8 the finite generated-closure certificate replays",
      closure.verifies())
check("C9 the nine generated rows use exact closure constructors",
      tuple(row.constructor for row in generated) == (
          ttq.GeneratedCellConstructor.DECLARED,
          ttq.GeneratedCellConstructor.DECLARED,
          ttq.GeneratedCellConstructor.DECLARED,
          ttq.GeneratedCellConstructor.REFL,
          ttq.GeneratedCellConstructor.REVERSE,
          ttq.GeneratedCellConstructor.VERTICAL,
          ttq.GeneratedCellConstructor.RIGHT_CONTEXT,
          ttq.GeneratedCellConstructor.LEFT_CONTEXT,
          ttq.GeneratedCellConstructor.VERTICAL,
      ) and all(row.verifies() for row in generated))
check("C10 right context keeps one exact suffix path fixed",
      generated[6].context_path is not None
      and generated[6].constructor is ttq.GeneratedCellConstructor.RIGHT_CONTEXT
      and generated[6].first is generated[0])
check("C11 left context keeps one exact prefix path fixed",
      generated[7].context_path is not None
      and generated[7].constructor is ttq.GeneratedCellConstructor.LEFT_CONTEXT
      and generated[7].first is generated[2])
check("C12 horizontal congruence is the vertical composite of contexts",
      generated[8].constructor is ttq.GeneratedCellConstructor.VERTICAL
      and generated[8].first is generated[6]
      and generated[8].second is generated[7])
check("C13 closure records only declared-cell generation",
      closure.closure_uses_only_declared_cells is True
      and closure.registered_reverse_is_distinct_positive_token is True)


section("D. Constructor-complete Work115 derivation soundness")

expected_derivations = tuple(ttq.DerivationConstructor)
check("D1 all ten derivation certificates replay",
      len(derivations) == 10
      and all(type(row) is ttq.PathDerivationCertificate and row.verifies()
              for row in derivations))
check("D2 the constructor order is exact and complete",
      tuple(row.constructor for row in derivations) == expected_derivations
      and tuple(row.constructor_index for row in derivations)
      == tuple(range(10)))
check("D3 every stored compilation is recursively exact",
      all(ttq._exact(row.compiled_left,
                     ttq.compile_filled_path(row.left_term))
          and ttq._exact(row.compiled_right,
                         ttq.compile_filled_path(row.right_term))
          for row in derivations))
check("D4 every derivation is sound in generated closure",
      all(row.sound_in_generated_closure is True for row in derivations))
check("D5 category-law versus cell-supported cases remain distinguished",
      tuple(row.freely_equal_before_cells for row in derivations) == (
          True, False, True, False, True, True, True, False, False, False,
      ))
check("D6 exactly the two bigons and face bind raw-cell digests",
      tuple(row.supporting_raw_cell_digest for row in derivations[7:])
      == tuple(row.cell_digest for row in raw_cells)
      and all(row.supporting_raw_cell_digest is None
              for row in derivations[:7]))
check("D7 reverse, vertical, and horizontal store exact premises",
      derivations[1].premise_constructors
          == (ttq.DerivationConstructor.FACE,)
      and derivations[2].premise_constructors == (
          ttq.DerivationConstructor.FACE,
          ttq.DerivationConstructor.REVERSE,
      )
      and derivations[3].premise_constructors == (
          ttq.DerivationConstructor.INVERSE_BIGON,
          ttq.DerivationConstructor.FACE,
      ))


section("E. Descent, uniqueness, and natural-isomorphism data")

check("E1 the finite descent certificate replays", descent.verifies())
check("E2 object images have exact order",
      descent.object_images == (("A", 0), ("B", 1), ("C", 2)))
check("E3 every declared cell is respected",
      len(descent.raw_cell_respected) == 3
      and all(value is True for value in descent.raw_cell_respected))
check("E4 composition, factorization, and uniqueness rows all hold",
      all(value is True for value in (
          *descent.composition_holds,
          *descent.factorization_rows,
          *descent.uniqueness_rows,
      )))
check("E5 the target map is endpoint-determined only on this fixture",
      descent.target_arrow_is_endpoint_determined is True
      and descent.respects_all_declared_cells is True
      and descent.factorization_holds is True
      and descent.uniqueness_holds is True)
check("E6 every quotient class image retains one typed endpoint pair",
      all(len(group) >= 1 and arrow == f"indiscrete/{source}->{target}"
          for _, group, source, target, arrow
          in descent.quotient_class_images))
check("E7 the natural-isomorphism component certificate replays",
      natural_iso.verifies())
check("E8 hom and inverse components survive quotient lifting",
      len(natural_iso.source_components)
          == len(natural_iso.quotient_components) == 3
      and natural_iso.hom_components_preserved is True
      and natural_iso.inverse_components_preserved is True
      and natural_iso.lifted_after_precomposition is True)
check("E9 all finite naturality rows hold",
      all(value is True for value in natural_iso.naturality_holds))
check("E10 no uniqueness of all natural isomorphisms is promoted",
      natural_iso.unique_on_finite_fixture is True
      and natural_iso.all_natural_isomorphisms_unique is False)


section("F. Exact Work115 predecessor seam")

check("F1 the Work115 seam replays with live pins", seam.verifies())
check("F2 the exact predecessor identifier and source digest are stored",
      seam.predecessor_identifier == cc.CONTEXTUAL_COHERENCE_IDENTIFIER
      and seam.predecessor_source_digest == ttq.FROZEN_SOURCE_PINS[0][1])
check("F3 the exact 14/42/21/3/6 census is retained",
      (seam.object_count, seam.directed_arrow_count,
       seam.registered_reverse_pair_count, seam.square_count,
       seam.pentagon_count) == (14, 42, 21, 3, 6))
check("F4 every predecessor order has its exact cardinality",
      tuple(map(len, (
          seam.object_order,
          seam.directed_arrow_order,
          seam.registered_reverse_pairs,
          seam.square_filler_order,
          seam.pentagon_filler_order,
      ))) == (14, 42, 21, 3, 6))
check("F5 all 21 reverse pairs are oriented and unique",
      len(set(seam.registered_reverse_pairs)) == 21
      and all(forward != reverse
              for forward, reverse in seam.registered_reverse_pairs))
check("F6 the three square and six pentagon digests are distinct",
      len(set(seam.square_filler_order)) == 3
      and len(set(seam.pentagon_filler_order)) == 6
      and set(seam.square_filler_order).isdisjoint(seam.pentagon_filler_order))
check("F7 the predecessor remains a finite seam only",
      seam.predecessor_seam_only is True
      and seam.atlas_to_lean_terms_constructed is False
      and seam.global_relation_claimed is False
      and seam.occurrence_complete is False)


section("G. Exact-type, cache, pin, and scope mutations")


class StringAlias(str):
    pass


check("G1 an untyped generator identifier alias fails",
      not replace(generators[0], identifier=object()).verifies())
check("G2 altered registered-reverse metadata fails",
      not replace(generators[0],
                  registered_reverse_identifier="g_rev").verifies())
letter = ttq.path_generator("f").letters[0]
check("G3 an enum/string traversal alias fails",
      not replace(letter, traversal=letter.traversal.value).verifies())
check("G4 noncomposable path data fails closed",
      rejects(lambda: ttq.path_compose(
          ttq.path_generator("f"), ttq.path_generator("h")
      )))
bad_reduction = reseal(
    replace(ttq.path_generator("f"), reduced_letters=()), "path_digest"
)
check("G5 a re-signed false reduction fails", not bad_reduction.verifies())
bad_term = replace(compilation[1], compiled_path=ttq.path_generator("g"))
check("G6 a wrong compiled single path fails", not bad_term.verifies())
check("G7 a raw-cell endpoint mutation fails",
      not replace(raw_cells[0], source="B").verifies())
swapped_raw = reseal(replace(
    raw_cells[2],
    left_boundary=raw_cells[2].right_boundary,
    right_boundary=raw_cells[2].left_boundary,
), "cell_digest")
check("G8 re-signed swapped raw boundaries fail", not swapped_raw.verifies())
inferred_raw = reseal(replace(
    raw_cells[2], inferred_from_endpoint_equality=True
), "cell_digest")
check("G9 endpoint-inferred raw cells fail", not inferred_raw.verifies())
check("G10 a forged face identifier fails",
      not replace(raw_cells[2], declared_face_identifier="parallel").verifies())
bad_context = reseal(replace(generated[6], context_path=None), "cell_digest")
check("G11 deleting an exact context path fails", not bad_context.verifies())
wrong_context_kind = reseal(replace(
    generated[6], constructor=ttq.GeneratedCellConstructor.LEFT_CONTEXT
), "cell_digest")
check("G12 swapping right context to left context fails",
      not wrong_context_kind.verifies())
bad_horizontal = reseal(replace(
    generated[8], second=generated[4]
), "cell_digest")
check("G13 replacing one horizontal premise fails",
      not bad_horizontal.verifies())
bad_closure_equality = reseal(replace(
    closure, endpoint_only_pair_generated_equal=True
), "certificate_digest")
check("G14 promoting endpoint-only equality fails",
      not bad_closure_equality.verifies())
bad_reverse_scope = reseal(replace(
    closure, registered_reverse_is_distinct_positive_token=False
), "certificate_digest")
check("G15 deleting positive-token separation fails",
      not bad_reverse_scope.verifies())
check("G16 a Boolean constructor-index alias fails",
      not replace(derivations[0], constructor_index=True).verifies())
wrong_raw_digest = reseal(replace(
    derivations[7], supporting_raw_cell_digest=raw_cells[1].cell_digest
), "certificate_digest")
check("G17 binding the wrong primitive cell fails",
      not wrong_raw_digest.verifies())
unsound_derivation = reseal(replace(
    derivations[9], sound_in_generated_closure=False
), "certificate_digest")
check("G18 deleting derivation soundness fails",
      not unsound_derivation.verifies())
bad_respected = reseal(replace(
    descent, raw_cell_respected=(False, *descent.raw_cell_respected[1:])
), "certificate_digest")
check("G19 deleting one respected-cell row fails", not bad_respected.verifies())
bad_class_order = reseal(replace(
    descent,
    quotient_class_images=(descent.quotient_class_images[1],
                           descent.quotient_class_images[0],
                           *descent.quotient_class_images[2:]),
), "certificate_digest")
check("G20 reordering quotient classes fails", not bad_class_order.verifies())
bad_iso_scope = reseal(replace(
    natural_iso, all_natural_isomorphisms_unique=True
), "certificate_digest")
check("G21 promoting global natural-isomorphism uniqueness fails",
      not bad_iso_scope.verifies())
check("G22 an altered predecessor census fails",
      not replace(seam, object_count=15).verifies())
bad_seam_term = reseal(replace(
    seam, atlas_to_lean_terms_constructed=True
), "certificate_digest")
check("G23 promoting the Python atlas to Lean terms fails",
      not bad_seam_term.verifies())
bad_formal_flag = reseal(replace(
    report, formal_generated_category_quotient=False
), "report_digest")
check("G24 deleting one formal theorem flag fails",
      not bad_formal_flag.verifies())
bad_endpoint_scope = reseal(replace(
    report, endpoint_equality_creates_raw_cell=True
), "report_digest")
check("G25 endpoint equality cannot be promoted to a cell",
      not bad_endpoint_scope.verifies())
bad_occurrence_scope = reseal(replace(
    report, occurrence_complete_relation_claimed=True
), "report_digest")
check("G26 finite seam evidence cannot be promoted to occurrence completeness",
      not bad_occurrence_scope.verifies())
truncated_report = reseal(replace(
    report, derivation_panel=derivations[:-1]
), "report_digest")
check("G27 truncating the constructor-complete panel fails",
      not truncated_report.verifies())
bad_pins = list(report.source_pins)
bad_pins[-1] = (bad_pins[-1][0], "0" * 64)
bad_pin_report = reseal(replace(
    report, source_pins=tuple(bad_pins)
), "report_digest")
check("G28 a re-signed false formal-source pin fails",
      not bad_pin_report.verifies())
report_alias = replace(report, report_digest=StringAlias(report.report_digest))
saved_report = ttq._REPORT_VALID_CACHE.pop(report.report_digest)
try:
    cold_report_alias_rejected = not report_alias.verifies()
finally:
    ttq._REPORT_VALID_CACHE[report.report_digest] = saved_report
check("G29 a cold-cache SHA subclass fails exact typing",
      cold_report_alias_rejected)
check("G30 an unhashable report digest fails closed",
      not replace(report, report_digest=[]).verifies())


class ReportRowImpostor:
    pass


impostor_report = replace(
    report,
    generators=(ReportRowImpostor(), *generators[1:]),
)
check("G31 a non-certificate report row fails before cache acceptance",
      not impostor_report.verifies())
original_pins_verify = ttq._pins_verify
try:
    ttq._pins_verify = lambda _pins: False
    warm_report_rechecks_pins = not report.verifies()
finally:
    ttq._pins_verify = original_pins_verify
check("G32 a warm report cache still rechecks live pins",
      warm_report_rechecks_pins and report.verifies())
original_read_bytes = Path.read_bytes
try:
    def fail_work120_pin_read(path: Path) -> bytes:
        if path.name == "TypedTwoQuotient.lean":
            raise OSError("injected Work120 source-pin read failure")
        return original_read_bytes(path)

    Path.read_bytes = fail_work120_pin_read
    pin_io_failure_rejected = not report.verifies()
finally:
    Path.read_bytes = original_read_bytes
check("G33 a source-pin I/O failure fails closed",
      pin_io_failure_rejected and report.verifies())

original_contextual_pins = cc._pins_replay
try:
    cc._pins_replay = lambda: False
    warm_contextual_drift_rejected = (
        not report.verifies() and not seam.verifies()
    )
finally:
    cc._pins_replay = original_contextual_pins
check("G34 a warm report rejects Work115 predecessor drift",
      warm_contextual_drift_rejected and report.verifies())

original_choice_free_pins = cf._pins_verify
try:
    cf._pins_verify = lambda _pins: False
    warm_work119_drift_rejected = not report.verifies()
finally:
    cf._pins_verify = original_choice_free_pins
check("G35 a warm report rejects Work119 predecessor drift",
      warm_work119_drift_rejected and report.verifies())

original_choice_coherence_pins = pc._pins_verify
try:
    pc._pins_verify = lambda _pins: False
    warm_work118_drift_rejected = not report.verifies()
finally:
    pc._pins_verify = original_choice_coherence_pins
check("G36 a warm report rejects transitive Work118 drift",
      warm_work118_drift_rejected and report.verifies())

original_localization_pins = pr._pins_verify
saved_report = ttq._REPORT_VALID_CACHE.pop(report.report_digest)
try:
    pr._pins_verify = lambda _pins: False
    cold_work117_drift_rejected = not report.verifies()
finally:
    pr._pins_verify = original_localization_pins
    ttq._REPORT_VALID_CACHE[report.report_digest] = saved_report
check("G37 a cold report rejects transitive Work117 drift",
      cold_work117_drift_rejected and report.verifies())

original_read_bytes = Path.read_bytes
try:
    def fail_transitive_pin_read(path: Path) -> bytes:
        if path.name == "ProofRelevantChoiceCoherence.lean":
            raise OSError("injected transitive predecessor-pin read failure")
        return original_read_bytes(path)

    Path.read_bytes = fail_transitive_pin_read
    transitive_io_failure_rejected = not report.verifies()
finally:
    Path.read_bytes = original_read_bytes
check("G38 a transitive source-pin I/O failure fails closed",
      transitive_io_failure_rejected and report.verifies())

original_work114_sha = cc._WORK114_LEAN_SHA256
saved_seam = ttq._SEAM_VALID_CACHE.pop(seam.certificate_digest)
try:
    cc._WORK114_LEAN_SHA256 = "0" * 64
    cold_work114_drift_rejected = (
        not seam.verifies() and not report.verifies()
    )
finally:
    cc._WORK114_LEAN_SHA256 = original_work114_sha
    ttq._SEAM_VALID_CACHE[seam.certificate_digest] = saved_seam
check("G39 a cold public seam rejects Work114 formal drift",
      cold_work114_drift_rejected and seam.verifies() and report.verifies())

original_read_bytes = Path.read_bytes
try:
    def fail_work114_pin_read(path: Path) -> bytes:
        if path.name == "ComponentModuliComparison.lean":
            raise OSError("injected Work114 formal-seam read failure")
        return original_read_bytes(path)

    Path.read_bytes = fail_work114_pin_read
    work114_io_failure_rejected = (
        not seam.verifies() and not report.verifies()
    )
finally:
    Path.read_bytes = original_read_bytes
check("G40 a Work114 formal-seam I/O failure fails closed",
      work114_io_failure_rejected and seam.verifies() and report.verifies())


section("H. Formal promotion and absent-target lineage rebuild")

work115_source = ROOT / "env-lean/EnvLean/ContextualCoherence.lean"
work117_source = ROOT / "env-lean/EnvLean/ProofRelevantLocalizationFunctor.lean"
work118_source = ROOT / "env-lean/EnvLean/ProofRelevantChoiceCoherence.lean"
work119_source = ROOT / "env-lean/EnvLean/ChoiceFreeLocalization.lean"
work120_source = ROOT / "env-lean/EnvLean/TypedTwoQuotient.lean"
production_source = ROOT / "apoly/typed_two_quotient.py"
lean_text = work120_source.read_text()
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)

with tempfile.TemporaryDirectory(prefix="work120-lean-") as temporary:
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
    )
    outputs = tuple(isolated_module / f"{source.stem}.olean" for source in sources)
    for output in outputs:
        output.unlink(missing_ok=True)
    targets_initially_absent = all(not output.exists() for output in outputs)
    lean_paths = [
        isolated_root,
        lean_root / "lib/lean",
        ROOT / "env-lean/.lake/build/lib/lean",
        *package_paths,
    ]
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
    check("H1 all five isolated targets begin absent", targets_initially_absent)
    check("H2 Work115 rebuilds into its fresh target",
          completed[0].returncode == 0 and outputs[0].is_file(),
          completed[0].stdout + completed[0].stderr)
    check("H3 Work117 rebuilds into its fresh target",
          completed[1].returncode == 0 and outputs[1].is_file(),
          completed[1].stdout + completed[1].stderr)
    check("H4 Work118 rebuilds against fresh Work117",
          completed[2].returncode == 0 and outputs[2].is_file(),
          completed[2].stdout + completed[2].stderr)
    check("H5 Work119 rebuilds against fresh Works117 and 118",
          completed[3].returncode == 0 and outputs[3].is_file(),
          completed[3].stdout + completed[3].stderr)
    check("H6 Work120 rebuilds against fresh Work115 and Work119",
          completed[4].returncode == 0 and outputs[4].is_file(),
          completed[4].stdout + completed[4].stderr)
    check("H7 the compiled Work120 endpoint contains no sorryAx",
          "sorryAx" not in completed[4].stdout
          and "sorryAx" not in completed[4].stderr)

check("H8 the generic presentation stores Type-valued cells and two boundaries",
      "structure TypedTwoPresentation" in lean_text
      and "Cell : C → C → Type" in lean_text
      and "leftBoundary" in lean_text and "rightBoundary" in lean_text)
check("H9 the raw relation requires an actual cell witness",
      "∃ cell : presentation.Cell X Y" in lean_text
      and "presentation.leftBoundary cell = left" in lean_text
      and "presentation.rightBoundary cell = right" in lean_text)
check("H10 the actual quotient and inherited groupoid are used",
      "CategoryTheory.Quotient presentation.homRel" in lean_text
      and "CategoryTheory.Quotient.groupoid presentation.homRel" in lean_text)
check("H11 declared-cell soundness and exact generated closure are formal",
      "theorem declaredCell_sound" in lean_text
      and "theorem quotient_map_eq_iff_generated" in lean_text
      and "functor_homRel_eq_compClosure_eqvGen" in lean_text)
check("H12 the empty presentation proves endpoints do not create cells",
      "def emptyTypedTwoPresentation" in lean_text
      and "theorem emptyTypedTwoPresentation_noCell" in lean_text)
check("H13 descent, factorization, and uniqueness use quotient APIs",
      "def descend" in lean_text
      and "theorem descend_spec" in lean_text
      and "theorem descend_unique" in lean_text
      and "CategoryTheory.Quotient.lift_unique'" in lean_text)
check("H14 natural transformations and isomorphisms lift",
      "theorem quotientNatTrans_ext" in lean_text
      and "def quotientNatIsoLift" in lean_text
      and "noncomputable def descendNatIso" in lean_text)
compile_start = lean_text.index("def compileFilledPath")
compile_end = lean_text.index("@[simp] theorem compileFilledPath_nil", compile_start)
compile_definition = lean_text[compile_start:compile_end]
check("H15 every graph edge compiles as a positive free-groupoid generator",
      "Quiver.FreeGroupoid.of" in compile_definition
      and ".map edge" in compile_definition
      and "Groupoid.inv" not in compile_definition)
check("H16 the derived presentation has only the three primitive families",
      "inductive Work115PrimitiveCell" in lean_text
      and "| inverseBigon" in lean_text
      and "| inverseBigonReverse" in lean_text
      and "| face" in lean_text)
derivation_start = lean_text.index("theorem compilePathDerivation_sound")
derivation_end = lean_text.index("theorem pathEquivalent_sound", derivation_start)
derivation_proof = lean_text[derivation_start:derivation_end]
check("H17 all ten PathDerivation cases occur in the induction",
      all(f"| {name}" in derivation_proof for name in (
          "refl", "reverse", "vertical", "horizontal", "nilLeft",
          "nilRight", "associator", "inverseBigon",
          "inverseBigonReverse", "face",
      )))
check("H18 the old hom quotient receives a sound one-way map",
      "def filledPathClassToQuotientHom" in lean_text
      and "_root_.Quotient.lift" in lean_text
      and "theorem filledPathClassToQuotientHom_mk" in lean_text)
check("H19 no sorry or admit remains",
      "sorry" not in lean_text and "admit" not in lean_text)
check("H20 no unsafe, opaque, or partial declaration is introduced",
      "unsafe " not in lean_text
      and "\nopaque " not in lean_text
      and "\npartial " not in lean_text)
check("H21 no custom axiom is introduced", "\naxiom " not in lean_text)
check("H22 production matches its external source commitment",
      hashlib.sha256(production_source.read_bytes()).hexdigest()
      == WORK120_SOURCE_SHA256)
check("H23 Lean matches its external source commitment",
      hashlib.sha256(work120_source.read_bytes()).hexdigest()
      == WORK120_LEAN_SHA256)
lineage_texts = tuple(source.read_text() for source in sources)
check("H24 the hash-pinned formal lineage has no escape declaration",
      all(
          "sorry" not in source_text
          and "admit" not in source_text
          and "\naxiom " not in source_text
          and "unsafe " not in source_text
          and "\nopaque " not in source_text
          and "\npartial " not in source_text
          for source_text in lineage_texts
      ))


print(
    "\nDigests: "
    f"closure={closure.certificate_digest} "
    f"derivation={derivations[0].certificate_digest} "
    f"descent={descent.certificate_digest} "
    f"natIso={natural_iso.certificate_digest} "
    f"seam={seam.certificate_digest} "
    f"report={report.report_digest}",
    flush=True,
)
print(f"Experiment 135 complete: {PASS} PASS, 0 FAIL", flush=True)
