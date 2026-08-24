#!/usr/bin/env python3
"""Work-111 gate for occurrence-wallet lifts and their locality boundary."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(sys.argv[0]).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import audit4_contracts as a4  # noqa: E402
from apoly import geometric_normalization as gn  # noqa: E402
from apoly import occurrence_wallet_obstruction as ow  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp126 accepts no arguments")


# Filled after the reviewed production sources are byte-stable.  The gate is
# outside both hashed files, so these commitments are not self-certifying.
WORK111_SOURCE_SHA256 = (
    "9adcda559740342d14f092a510608afb675b05874d1f25c491adda6cf25e085d"
)
WORK111_LEAN_SHA256 = (
    "8ae2137aac6e873a60250aeb3b86c8f0da3fee4dd0b8413feb6222b24aeb01e0"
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


def rejects(callable_) -> bool:
    try:
        callable_()
    except (TypeError, ValueError):
        return True
    return False


def reseal(value, field: str):
    return replace(value, **{field: ow._sha256(value.canonical_payload)})


def canonical_erasure_without_phi(word: gn.OccurrenceWord) -> ow.CanonicalSectionWord:
    original = am.phi_semantic
    am.phi_semantic = lambda *_args, **_kwargs: (_ for _ in ()).throw(
        AssertionError("Phi was called")
    )
    try:
        return ow.canonical_section_word(word)
    finally:
        am.phi_semantic = original


print("Experiment 126 -- Work-111 occurrence-wallet obstruction", flush=True)

report = ow.build_work111_report()
split = report.representation_split
budget = report.no_go.current_budget
challenge = report.no_go.current_challenge
gap = report.no_go.work79_incidence_gap
factor_identity, occurrence_identity = report.swap_identities


section("A. Provenance and exact disposition")

check("A1 the Work-111 report replays", report.verifies())
check("A2 the report identifier is the exact disposition artifact",
      report.identifier == ow.WORK111_DISPOSITION_IDENTIFIER)
check("A3 the predecessor is the exact Work-110 presentation",
      report.predecessor_presentation_digest
      == "9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de")
check("A4 the frozen Work-80 Python source is exact",
      report.work80_python_sha256 == ow.WORK80_PYTHON_SHA256
      == hashlib.sha256((ROOT / "apoly/arithmetic_macroball.py").read_bytes()).hexdigest())
check("A5 the frozen Work-80 Lean source is exact",
      report.work80_lean_sha256 == ow.WORK80_LEAN_SHA256
      == hashlib.sha256((ROOT / "env-lean/EnvLean/ArithmeticMacroball.lean").read_bytes()).hexdigest())
check("A6 the frozen Work-86 Python source is exact",
      report.work86_python_sha256 == ow.WORK86_PYTHON_SHA256
      == hashlib.sha256((ROOT / "apoly/geometric_normalization.py").read_bytes()).hexdigest())
check("A7 the frozen Work-86 Lean source is exact",
      report.work86_lean_sha256 == ow.WORK86_LEAN_SHA256
      == hashlib.sha256((ROOT / "env-lean/EnvLean/GeometricKernelReduction.lean").read_bytes()).hexdigest())
check("A8 the disposition is conditional and keeps the concrete lift open",
      report.disposition
      == "conditional-face-persistence-obstruction; concrete-work79-occurrence-lift-open")
check("A9 the extra premise and non-instantiation are explicit",
      "additional BoundedFacePersistence premise" in report.scope
      and "not instantiated" in report.scope)
check("A10 no v3.2 occurrence extension was promoted",
      report.no_go.unpromoted_extension_identifier.endswith("/not-promoted")
      and report.predecessor_presentation_digest
      != report.no_go.unpromoted_extension_identifier)
check("A11 the report retains eight explicit nonclaims",
      len(report.nonclaims) == 8)
check("A12 the generic adapter remains conditional",
      "conditional on actual geometric lifts" in report.nonclaims[6])
check("A13 geometric-kernel completeness is not imported",
      "no geometric-kernel completeness theorem" in report.nonclaims[7])
check("A14 the three load-bearing Python foundations are source-pinned",
      len(report.foundation_source_pins) == 3
      and all(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest
              for path, digest in report.foundation_source_pins))


section("B. Python/Lean section split and swap identities")

check("B1 the representation-split certificate replays", split.verifies())
check("B2 Python sorts factor atoms", split.python_sorts_factors is True)
check("B3 Python sorts occurrence bags", split.python_sorts_occurrences is True)
check("B4 the Lean raw section decodes exact lists",
      split.lean_raw_section_decodes_exact_list is True)
check("B5 Lean raw-section coverage remains conditional",
      split.lean_section_coverage_conditional is True)
check("B6 no common faithful section claim is available",
      split.common_faithful_section_claim_available is False)
check("B7 the factor-swap quotient identity replays", factor_identity.verifies())
check("B8 the occurrence-swap quotient identity replays",
      occurrence_identity.verifies())
check("B9 both swap endpoints are distinct ordered words",
      all(row.step.source != row.step.target for row in report.swap_identities))
check("B10 both canonical words agree exactly",
      all(row.source_canonical == row.target_canonical
          for row in report.swap_identities))
check("B11 both executable macroballs agree literally",
      all(row.source_macroball_digest == row.target_macroball_digest
          for row in report.swap_identities))
check("B12 both quotient paths have identity length zero",
      all(row.lift_length == 0 for row in report.swap_identities))
check("B13 neither identity is advertised as a faithful cell",
      all(row.status is ow.RejectedLiftStatus.CANONICAL_QUOTIENT_IDENTITY
          for row in report.swap_identities))
check("B14 factor erasure sorts every atom list",
      factor_identity.source_canonical.entries
      == tuple(sorted((sign, tuple(sorted(atoms)))
                      for sign, atoms in ow._word_payload(factor_identity.step.source))))
check("B15 occurrence erasure sorts the signed entries",
      occurrence_identity.source_canonical.entries
      == tuple(sorted(occurrence_identity.source_canonical.entries)))
check("B16 multiplicity survives canonical erasure",
      ow.canonical_section_word(gn.OccurrenceWord((
          gn.OrderedSignedOccurrence(1, (2, 1)),
          gn.OrderedSignedOccurrence(1, (1, 2)),
      ))).entries == ((1, (1, 2)), (1, (1, 2))))
check("B17 opposite signs survive canonical erasure",
      ow.canonical_section_word(gn.OccurrenceWord((
          gn.OrderedSignedOccurrence(1, (0,)),
          gn.OrderedSignedOccurrence(-1, (0,)),
      ))).entries == ((-1, (0,)), (1, (0,))))
check("B18 canonical erasure runs without the Phi evaluator",
      canonical_erasure_without_phi(factor_identity.step.source)
      == factor_identity.source_canonical)


section("C. Additional locality premise, exact Work-79 gap, and budget")

locality = report.no_go.locality
check("C1 the additional closed-face locality contract replays", locality.verifies())
check("C2 only per-schema uniform finite bounds are admitted",
      locality.bound_policy is a4.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE)
check("C3 a changed face carries complete incidence",
      "complete finite vertex/edge incidence" in locality.face_selection)
check("C4 interface labels remain literal", "agree literally" in locality.shared_label_rule)
check("C5 the unchanged complement is literal",
      "no cell or label" in locality.unchanged_context_rule)
check("C6 atom-list changed-patch metavariables are forbidden",
      "atom-list" in locality.forbidden_shortcuts[0])
check("C7 whole-occurrence deletion through a port is forbidden",
      "whole occurrence" in locality.forbidden_shortcuts[1])
check("C8 target and evaluator oracles are forbidden",
      "requested target" in locality.forbidden_shortcuts[2]
      and "Phi oracle" in locality.forbidden_shortcuts[2])
check("C9 the current contextual schema budget replays", budget.verifies())
check("C10 exactly ten new contextual directed schemas are counted",
      budget.contextual_schema_count == len(budget.rows) == 10)
check("C11 all schema identifiers are unique",
      len({row.identifier for row in budget.rows}) == len(budget.rows))
check("C12 every row carries a uniform positive bound",
      all(row.verifies() and row.changed_incidence_bound > 0
          for row in budget.rows))
check("C13 the exact ten-row contextual maximum is 124",
      budget.contextual_changed_incidence_max == 124)
check("C14 four retained v2 cells are ground-only",
      budget.retained_ground_v2_count == 4)
check("C15 two retained structural equations are accounted",
      budget.retained_structural_equation_count == 2)
check("C16 four retained vertical schemas are accounted",
      budget.retained_vertical_schema_count == 4)
check("C17 one tetrahedral structural family is accounted",
      budget.tetrahedral_reindex_family_count == 1)
check("C18 the numerical scope names only ten contextual rows",
      budget.scope
      == "the four Work-109 and six Work-110 contextual LocalSchema rows only")
check("C19 no whole-presentation maximum is certified",
      budget.whole_presentation_bound_certified is False)
check("C20 inherited vertical face persistence is not smuggled in",
      "not certified here" in budget.vertical_boundary_effect)
check("C21 the closed-face contract declares itself stronger than Work-79",
      "strict additional premise" in locality.relation_to_executable_work79)
check("C22 the Work-79 incidence-gap witness replays", gap.verifies())
check("C23 Work-79 accepts the adversarial schema",
      gap.accepted_by_work79_syntax is True
      and gap.changed_incidence_bound == 2)
check("C24 the accepted schema deletes one opaque face",
      gap.before_face_count == 1
      and gap.before_recorded_face_incidence_count == 0
      and gap.after_face_count == 0)
check("C25 neither complete incidence nor persistence is derived",
      gap.complete_face_incidence_derived is False
      and gap.bounded_face_persistence_derived is False)
check("C26 the gap is pinned to the exact Work-79 source",
      gap.work79_source_sha256 == ow.AUDIT4_CONTRACTS_SHA256
      == hashlib.sha256((ROOT / "apoly/audit4_contracts.py").read_bytes()).hexdigest())


section("D. Opposite-pair first-touch obstruction")

check("D1 the current-bound challenge replays", challenge.verifies())
check("D2 the adversarial degree is B+1",
      challenge.degree == challenge.schema_bound + 1 == 125)
check("D3 the source has two active faces of valence B+5",
      challenge.source_active_face_valences == (129, 129))
check("D4 either active face alone exceeds the schema bound",
      challenge.required_face_incidence_lower_bound == 129
      > challenge.schema_bound == 124)
check("D5 the target has no active face", challenge.target_active_face_count == 0)
check("D6 the source and target are geometrically distinct",
      challenge.source_semantic_digest != challenge.target_semantic_digest)
check("D7 both endpoints have exact Phi zero",
      challenge.source_phi_srepr == challenge.target_phi_srepr)
check("D8 the source coefficient collection is exactly zero",
      challenge.source_collection_zero is True
      and challenge.source_word.coefficient_table.entries == ())
check("D9 the terminal occurrence word is literally empty",
      challenge.target_literal_empty is True
      and challenge.target_word.occurrences == ())
check("D10 the Work-86 cancellation step is exact",
      challenge.cancellation_step.verifies()
      and challenge.cancellation_step.kind
      is gn.OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION)
check("D11 the no-go certificate replays", report.no_go.verifies())
check("D12 the symbolic challenge formula is all-B",
      report.no_go.symbolic_degree_formula == "challenge_degree(B)=B+1")
check("D13 the symbolic face formula is exact",
      report.no_go.symbolic_active_face_valence_formula
      == "valence(base(challenge_degree(B)))=B+5>B")
check("D14 the argument is explicitly conditional and uses a first changed face",
      "under BoundedFacePersistence" in report.no_go.first_touch_argument[0]
      and
      "must first change" in report.no_go.first_touch_argument[1])
check("D15 structural and vertical escapes are closed",
      "structural reindexing" in report.no_go.first_touch_argument[4]
      and "vertical moves" in report.no_go.first_touch_argument[4])
check("D16 universal collection-zero discharge is not promoted",
      report.no_go.promoted_universal_collection_zero_discharge is False)
status_map = dict(report.no_go.statuses)
check("D17 faithful factor swap remains open",
      status_map[gn.OccurrenceRuleKind.ADJACENT_FACTOR_SWAP.value]
      is ow.RejectedLiftStatus.FAITHFUL_GEOMETRIC_LIFT_OPEN)
check("D18 faithful occurrence swap remains a separate open port problem",
      status_map[gn.OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP.value]
      is ow.RejectedLiftStatus.FAITHFUL_ORDERED_PORT_LIFT_OPEN)
check("D19 faithful cancellation has the conditional no-go",
      status_map[gn.OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION.value]
      is ow.RejectedLiftStatus.CONDITIONAL_FACE_PERSISTENCE_NO_GO)
check("D20 faithful birth remains open without inverse closure",
      status_map[gn.OccurrenceRuleKind.OPPOSITE_PAIR_BIRTH.value]
      is ow.RejectedLiftStatus.FAITHFUL_GEOMETRIC_LIFT_OPEN)
check("D21 the concrete Work-79 discharge remains unproved",
      report.no_go.work79_incidence_gap.bounded_face_persistence_derived is False)


section("E. All-bound panel and minimal enrichment route")

check("E1 the challenge panel uses independent increasing bounds",
      tuple(row.schema_bound for row in report.challenge_panel) == (1, 4, 16, 124))
check("E2 every panel row replays", all(row.verifies() for row in report.challenge_panel))
check("E3 every degree is exactly bound plus one",
      all(row.degree == row.schema_bound + 1 for row in report.challenge_panel))
check("E4 every active valence is exactly degree plus four",
      all(row.source_active_face_valences == (row.degree + 4, row.degree + 4)
          for row in report.challenge_panel))
check("E5 every lower bound exceeds its schema budget",
      all(row.required_face_incidence_lower_bound > row.schema_bound
          for row in report.challenge_panel))
check("E6 every source is collection-zero but nonempty",
      all(row.source_collection_zero and row.source_word.occurrences
          for row in report.challenge_panel))
check("E7 every target is literal empty", all(
      row.target_literal_empty and not row.target_word.occurrences
      for row in report.challenge_panel))
route = report.enrichment_route
check("E8 the minimal enrichment route replays", route.verifies())
check("E9 the route factorizes the active face into bounded tiles",
      "bounded sign, factor, seam, and port tiles" in route.construction[0])
check("E10 the route uses a degree-linear zipper",
      "degree-linear zipper" in route.construction[1])
check("E11 literal terminal pruning is separately required",
      "leaf-pruning rule" in route.construction[2])
check("E12 the Morse route is explicitly localized",
      "Work-113 localization" in route.construction[3])
check("E13 the first literal bridge remains unproved",
      "first" not in route.first_unproved_bridge
      and "literal bounded-cell comparison" in route.first_unproved_bridge)
check("E14 reflection remains a separate theorem",
      "reflection" in route.required_scope_changes[2])
check("E15 an enriched theorem cannot be called an original-category path",
      "cannot be reported" in route.forbidden_claim)


section("F. Adversarial mutations")

check("F1 an unsorted canonical factor tuple is rejected", rejects(lambda:
      ow.CanonicalSectionWord(((1, (2, 1)),))))
check("F2 an unsorted canonical occurrence tuple is rejected", rejects(lambda:
      ow.CanonicalSectionWord(((1, (0,)), (-1, (0,))))))
check("F3 a mixed non-Work86 word is rejected", rejects(lambda:
      ow.canonical_section_word((gn.OrderedSignedOccurrence(1, (0,)),))))
bad_factor_target = replace(
    factor_identity.step.target,
    occurrences=(gn.OrderedSignedOccurrence(1, (3, 1, 2)),
                 gn.OrderedSignedOccurrence(-1, (7,))),
)
check("F4 a forged factor target does not verify",
      not replace(factor_identity.step, target=bad_factor_target).verifies())
bad_cancel = gn.OccurrenceStep(
    gn.OccurrenceRuleKind.OPPOSITE_PAIR_CANCELLATION,
    gn.OccurrenceWord((gn.OrderedSignedOccurrence(1, (0, 1)),
                       gn.OrderedSignedOccurrence(-1, (0, 2)))),
    gn.OccurrenceWord(()),
    0,
)
check("F5 unequal atom words cannot cancel", not bad_cancel.verifies())
check("F6 a negative schema bound is rejected",
      rejects(lambda: ow.build_opposite_pair_challenge(-1)))
forged_challenge = reseal(replace(challenge, degree=challenge.degree + 1),
                          "challenge_digest")
check("F7 a self-resealed wrong challenge degree fails",
      not forged_challenge.verifies())
forged_valence = reseal(replace(
    challenge,
    source_active_face_valences=(128, 129),
), "challenge_digest")
check("F8 a self-resealed face-valence mutation fails",
      not forged_valence.verifies())
forged_empty = reseal(replace(challenge, target_literal_empty=False),
                      "challenge_digest")
check("F9 a nonliteral terminal-empty claim fails",
      not forged_empty.verifies())
forged_collection = reseal(replace(challenge, source_collection_zero=False),
                           "challenge_digest")
check("F10 a removed collection certificate fails",
      not forged_collection.verifies())
forged_locality = reseal(replace(
    locality,
    face_selection="a changed face may be opaque",
), "contract_digest")
check("F11 an opaque changed face fails the locality contract",
      not forged_locality.verifies())
forged_shortcuts = reseal(replace(
    locality,
    forbidden_shortcuts=locality.forbidden_shortcuts[:2],
), "contract_digest")
check("F12 deleting the no-oracle premise fails",
      not forged_shortcuts.verifies())
forged_budget = reseal(replace(budget, contextual_changed_incidence_max=123),
                       "budget_digest")
check("F13 a self-resealed stale maximum fails", not forged_budget.verifies())
forged_identity = reseal(replace(
    factor_identity,
    status=ow.RejectedLiftStatus.CONDITIONAL_FACE_PERSISTENCE_NO_GO,
), "certificate_digest")
check("F14 a quotient identity promoted to faithful status fails",
      not forged_identity.verifies())
forged_no_go = reseal(replace(
    report.no_go,
    promoted_universal_collection_zero_discharge=True,
), "no_go_digest")
check("F15 a self-resealed positive discharge claim fails",
      not forged_no_go.verifies())
forged_occurrence_statuses = tuple(
    (name, ow.RejectedLiftStatus.CANONICAL_QUOTIENT_IDENTITY
     if name == gn.OccurrenceRuleKind.ADJACENT_OCCURRENCE_SWAP.value else status)
    for name, status in report.no_go.statuses
)
forged_status_no_go = reseal(replace(
    report.no_go,
    statuses=forged_occurrence_statuses,
), "no_go_digest")
check("F16 an open faithful occurrence swap promoted from quotient fails",
      not forged_status_no_go.verifies())
forged_gap = reseal(replace(
    gap,
    bounded_face_persistence_derived=True,
), "gap_digest")
check("F17 a self-resealed Work-79 persistence promotion fails",
      not forged_gap.verifies())
forged_gap_no_go = reseal(replace(
    report.no_go,
    work79_incidence_gap=forged_gap,
), "no_go_digest")
check("F18 the no-go rejects a forged Work-79 instantiation",
      not forged_gap_no_go.verifies())
forged_route = reseal(replace(
    route,
    forbidden_claim="the enrichment is literal geometry",
), "route_digest")
check("F19 an enrichment promoted to original geometry fails",
      not forged_route.verifies())
check("F20 the report digest is content-bound",
      report.report_digest == ow._sha256(report.canonical_payload))


section("G. Focused Lean and source commitments")

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_command = [
    str(lean_bin / "lake"),
    "env",
    "lean",
    "EnvLean/OccurrenceWalletObstruction.lean",
]
lean = subprocess.run(
    lean_command,
    cwd=ROOT / "env-lean",
    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
         "PATH": f"{lean_bin}:{os.environ.get('PATH', '')}"},
    text=True,
    capture_output=True,
    check=False,
)
check("G1 the focused Lean module compiles", lean.returncode == 0,
      lean.stdout + lean.stderr)
check("G2 the generic collection-zero adapter is source-bound",
      "theorem collectionZero_wallet_reduces_canonicalEmpty" in
      (ROOT / "env-lean/EnvLean/OccurrenceWalletObstruction.lean").read_text())
check("G3 the all-bound no-go theorem is source-bound",
      "theorem no_uniform_bounded_oppositePair_discharge" in
      (ROOT / "env-lean/EnvLean/OccurrenceWalletObstruction.lean").read_text())
check("G4 the production source matches its external commitment",
      bool(WORK111_SOURCE_SHA256)
      and hashlib.sha256((ROOT / "apoly/occurrence_wallet_obstruction.py").read_bytes()).hexdigest()
      == WORK111_SOURCE_SHA256)
check("G5 the Lean source matches its external commitment",
      bool(WORK111_LEAN_SHA256)
      and hashlib.sha256((ROOT / "env-lean/EnvLean/OccurrenceWalletObstruction.lean").read_bytes()).hexdigest()
      == WORK111_LEAN_SHA256)


print(f"\nExperiment 126 complete: {PASS} PASS, 0 FAIL", flush=True)
