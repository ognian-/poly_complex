#!/usr/bin/env python3
"""Work-122 release gate for the exact Z22 interaction atlas."""

from __future__ import annotations

import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 1:
    raise SystemExit("exp137 accepts no arguments")

try:
    import sympy as sp  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP137_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP137_REEXEC"] = "1"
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

from apoly import collared_zero_pachner as cz  # noqa: E402
from apoly import contextual_coherence as cc  # noqa: E402
from apoly import registered_reverse_localization as rr  # noqa: E402
from apoly import z22_interaction_atlas as z22  # noqa: E402


WORK122_SOURCE_SHA256 = (
    "1056b5966628ce827518aeee333404284ddc1a709c86419b6413e00dd72f1bff"
)
WORK121_SOURCE_SHA256 = (
    "70e0d26f83eb057c73d64c6a373efa6d7857daab479b627143b8fdef508c2483"
)
WORK122_LEAN_SHA256 = (
    "90669e55f1c646bc7367bf5fc66530428964a8318e4d5186b88af3ff4cb79425"
)
WORK122_REPORT_SHA256 = (
    "0d294a03546779972c80312ac37f90263552d35e738f14c088799b01000e3936"
)
WORK122_SUITE_SHA256 = (
    "7e20e904dadef996553e2606ed25516ef0379fea5abe7de413294a0a0a2bf774"
)
WORK122_PENTAGON_PANEL_SHA256 = (
    "a86a01fc9729bdd56363c80ac95f1f5cd6e5682714ba8d7d47a7ecf058dd39ac"
)
WORK122_ATLAS_SEAM_SHA256 = (
    "b5b8a8fbb71b0a738f26c3476da99869c7e81c10f5c05d393500170662256ecb"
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


def reseal(value, digest_field: str):
    provisional = replace(value, **{digest_field: ""})
    return replace(
        provisional,
        **{digest_field: z22._sha256(provisional.canonical_payload)},
    )


def verify_surface(name: str, value, context: dict[str, object]) -> bool:
    if name == "accepted" or name == "rejected":
        return value.verifies(context["enumeration_source"])
    if name == "arm" or name == "search":
        return value.verifies(context["left"], context["right"])
    if name == "witness":
        return value.verifies(context["atlas"])
    return value.verifies()


def make_rejected_candidate(source):
    diagonal = (0, 0)
    try:
        cz.instantiate_z22(source.rebuild(), diagonal, reverse_schema=False)
    except (
        ArithmeticError, AssertionError, IndexError, KeyError, TypeError,
        ValueError,
    ) as exc:
        provisional = z22.Z22RejectedCandidate(
            diagonal, False, type(exc).__name__, str(exc), ""
        )
        return reseal(provisional, "row_digest")
    raise AssertionError("the deliberately malformed Z22 candidate was admitted")


print("Experiment 137 -- Work-122 exact Z22 interaction atlas", flush=True)

production_source = ROOT / "apoly/z22_interaction_atlas.py"
work121_source = ROOT / "apoly/registered_reverse_localization.py"
work122_lean_source = ROOT / "env-lean/EnvLean/Z22InteractionAtlas.lean"

if hashlib.sha256(production_source.read_bytes()).hexdigest() != (
    WORK122_SOURCE_SHA256
):
    raise AssertionError("the Work122 production candidate changed before replay")

report = z22.build_z22_interaction_report()
suite = report.counterexamples
same_branch = suite.same_branch
disjoint = suite.disjoint_competing
blocked = suite.shared_triangle_blocked
panel = report.fixed_pentagons
seam = report.fixed_atlas
atlas = seam.atlas
witnesses = panel.witnesses
searches = tuple(row.pair_certificate.five_cycle_search for row in witnesses)


section("A. Exact report, pins, integration, and scope")

check("A1 the full Work122 report replays", report.verifies())
check("A2 the release identifier is explicit",
      report.identifier == z22.Z22_INTERACTION_ATLAS_IDENTIFIER)
check("A3 the exact frozen report digest replays",
      report.report_digest == WORK122_REPORT_SHA256)
check("A4 the three exact subordinate report digests replay",
      (suite.suite_digest, panel.panel_digest, seam.seam_digest) == (
          WORK122_SUITE_SHA256,
          WORK122_PENTAGON_PANEL_SHA256,
          WORK122_ATLAS_SEAM_SHA256,
      ))
check("A5 all ten direct source pins replay",
      len(report.source_pins) == 10 and z22._pins_verify())
check("A6 Work121's direct, transitive, and predecessor pins replay",
      rr._pins_verify(rr.FROZEN_SOURCE_PINS)
      and rr._transitive_pins_verify(rr.TRANSITIVE_SOURCE_PIN_SETS)
      and rr._predecessor_pins_replay())
check("A7 the Phase2 Work121 production dependency is exact",
      report.work121_phase2_path == z22.WORK121_PHASE2_INTEGRATION_PATH
      and report.work121_phase2_sha256 == WORK121_SOURCE_SHA256
      and (report.work121_phase2_path, report.work121_phase2_sha256)
          in report.source_pins)
check("A8 the Work122 Lean source is directly pinned",
      (z22.WORK122_LEAN_SOURCE_PATH, WORK122_LEAN_SHA256)
          in report.source_pins)
check("A9 all public finite constructions are explicitly present",
      report.public_occurrence_enumerator_constructed is True
      and report.exact_pair_classifier_constructed is True
      and report.bounded_five_cycle_search_constructed is True
      and report.fixed_work115_pentagons_detected is True
      and report.fixed_atlas_complete is True)
check("A10 Phase2 integration and the concrete Lean adapter are explicit",
      report.work121_phase2_integrated is True
      and report.concrete_lean_atlas_adapter_constructed is True)
check("A11 overlap cardinality alone does not determine an interaction",
      report.coarse_intersection_partition_exhaustive is True
      and report.overlap_cardinality_determines_interaction is False)
check("A12 every finite and arbitrary universality promotion remains false",
      report.finite_panels_are_universal is False
      and report.arbitrary_carriers_covered is False
      and report.global_square_pentagon_schemas_constructed is False
      and panel.finite_panel_is_universal is False
      and panel.occurrence_complete_for_arbitrary_sources is False
      and seam.finite_panel_is_universal is False
      and seam.occurrence_complete_for_arbitrary_sources is False
      and seam.arbitrary_carrier_complete is False)
check("A13 every report digest is a strict SHA-256",
      all(z22._is_sha256(value) for value in (
          suite.suite_digest, panel.panel_digest, seam.seam_digest,
          report.report_digest,
      )))
check("A14 the report digest binds its canonical payload",
      report.report_digest == z22._sha256(report.canonical_payload))


section("B. Public enumeration, taxonomy, and bounded counterexamples")

expected_taxonomy = (
    z22.Z22PairClass.EXACT_IDENTICAL,
    z22.Z22PairClass.SAME_BRANCH_EQUAL_TARGET,
    z22.Z22PairClass.SAME_BRANCH_DISTINCT_TARGET,
    z22.Z22PairClass.DISJOINT_PEIFFER_SQUARE,
    z22.Z22PairClass.DISJOINT_COMPETING,
    z22.Z22PairClass.DISJOINT_BLOCKED,
    z22.Z22PairClass.DISJOINT_NONCONFLUENT,
    z22.Z22PairClass.SHARED_TRIANGLE_UNIQUE_FIVE_CYCLE,
    z22.Z22PairClass.SHARED_TRIANGLE_MULTIPLE_FIVE_CYCLES,
    z22.Z22PairClass.SHARED_TRIANGLE_NO_FIVE_CYCLE,
    z22.Z22PairClass.UNEXPECTED,
)
check("B1 the exact eleven-case taxonomy is frozen",
      len(report.taxonomy) == 11
      and report.taxonomy == tuple(z22.Z22PairClass) == expected_taxonomy)
check("B2 the occurrence enumerator is public",
      "enumerate_z22_occurrences" in z22.__all__
      and callable(z22.enumerate_z22_occurrences))

enumerations = (
    suite.bipyramid_enumeration,
    suite.blocked_pentagon_enumeration,
)
public_replays = tuple(
    z22.enumerate_z22_occurrences(row.source) for row in enumerations
)
check("B3 both retained occurrence enumerations replay publicly",
      all(z22._exact(actual, expected)
          for actual, expected in zip(public_replays, enumerations)))
check("B4 each bounded source has twelve edges and forty-eight candidates",
      all(
          len(row.undirected_edges) == 12
          and row.candidate_count == 48
          and row.accepted_count == 48
          and row.rejected_count == 0
          for row in enumerations
      ))
check("B5 accepted occurrence order is the exact public candidate order",
      all(
          tuple((accepted.diagonal, accepted.reverse_schema)
                for accepted in row.accepted)
          == tuple(
              (diagonal, reverse_schema)
              for edge in row.undirected_edges
              for diagonal in (edge, tuple(reversed(edge)))
              for reverse_schema in (False, True)
          )
          for row in enumerations
      ))
check("B6 exact accepted payloads and finite scope are retained",
      all(
          row.verifies()
          and row.exact_occurrences_retained is True
          and row.finite_source_only is True
          and all(type(accepted) is z22.Z22AcceptedOccurrence
                  and accepted.verifies(row.source)
                  for accepted in row.accepted)
          for row in enumerations
      ))

check("B7 the counterexample suite replays", suite.verifies())
check("B8 one branch retains four proof payloads but only two targets",
      same_branch.verifies()
      and len(same_branch.occurrences) == same_branch.occurrence_count == 4
      and same_branch.target_class_count == 2
      and same_branch.reversed_order_occurrences_distinct is True
      and same_branch.reversed_order_targets_equal is True
      and same_branch.schema_targets_distinct is True)
check("B9 reversed order is payload-distinct within each schema",
      not z22._exact(same_branch.occurrences[0], same_branch.occurrences[1])
      and not z22._exact(same_branch.occurrences[2], same_branch.occurrences[3])
      and z22._exact(same_branch.occurrences[0].target,
                     same_branch.occurrences[1].target)
      and z22._exact(same_branch.occurrences[2].target,
                     same_branch.occurrences[3].target)
      and not z22._exact(same_branch.occurrences[0].target,
                         same_branch.occurrences[2].target))
check("B10 the disjoint competing-created-diagonal counterexample is exact",
      disjoint.verifies()
      and disjoint.classification is z22.Z22PairClass.DISJOINT_COMPETING
      and disjoint.shared_source_face_ids == ()
      and disjoint.left_created_diagonal
          == disjoint.right_created_diagonal == (0, 1)
      and disjoint.disjoint_left_then_right is None
      and disjoint.disjoint_right_then_left is None
      and disjoint.disjoint_terminal_equality is None
      and "opposite Z22 diagonal is already present"
          in disjoint.disjoint_left_status
      and "opposite Z22 diagonal is already present"
          in disjoint.disjoint_right_status)
blocked_search = blocked.five_cycle_search
check("B11 the shared-triangle counterexample has no bounded five-cycle",
      blocked.verifies()
      and blocked.classification
          is z22.Z22PairClass.SHARED_TRIANGLE_NO_FIVE_CYCLE
      and blocked.shared_source_face_ids == (1,)
      and blocked_search is not None
      and blocked_search.verifies(blocked.left, blocked.right)
      and blocked_search.local_vertices == (1, 2, 3, 4, 5)
      and blocked_search.arms == ()
      and blocked_search.exact_arm_count == 0
      and blocked_search.exact_target_sequences == ()
      and blocked_search.exact_cycle_count == 0
      and blocked_search.multiplicity is z22.Z22FiveCycleMultiplicity.ZERO)
check("B12 every counterexample rejects an arbitrary-carrier promotion",
      suite.coarse_intersection_partition_exhaustive is True
      and suite.overlap_cardinality_determines_filler is False
      and suite.arbitrary_carrier_representations_admitted is False
      and blocked_search.arbitrary_source_completeness_claimed is False)


section("C. Exact length-three five-cycle search and fixed pentagons")

check("C1 the fixed pentagon panel replays", panel.verifies())
check("C2 the exact six facet indices are frozen",
      panel.facet_indices == (0, 2, 3, 5, 6, 8))
check("C3 the exact proof-relevant arm counts are frozen",
      panel.exact_arm_counts == (8, 16, 8, 8, 8, 16))
check("C4 the exact state-cycle counts are frozen",
      panel.exact_cycle_counts == (1, 2, 1, 1, 1, 2))
check("C5 unique and multiple state-cycle facets are separated",
      panel.unique_cycle_facet_indices == (0, 3, 5, 6)
      and panel.multiple_cycle_facet_indices == (2, 8))
check("C6 all six expected atlas arms occur and arm multiplicity is visible",
      panel.all_six_expected_atlas_arms_found is True
      and panel.all_six_have_multiple_exact_arms is True)

expected_classes = (
    z22.Z22PairClass.SHARED_TRIANGLE_UNIQUE_FIVE_CYCLE,
    z22.Z22PairClass.SHARED_TRIANGLE_MULTIPLE_FIVE_CYCLES,
    z22.Z22PairClass.SHARED_TRIANGLE_UNIQUE_FIVE_CYCLE,
    z22.Z22PairClass.SHARED_TRIANGLE_UNIQUE_FIVE_CYCLE,
    z22.Z22PairClass.SHARED_TRIANGLE_UNIQUE_FIVE_CYCLE,
    z22.Z22PairClass.SHARED_TRIANGLE_MULTIPLE_FIVE_CYCLES,
)
check("C7 all six pair classifications match exact state-cycle multiplicity",
      tuple(row.pair_certificate.classification for row in witnesses)
          == expected_classes)
check("C8 all searches are exact bounded simple length-three searches",
      all(
          search is not None
          and search.verifies(row.left_branch, row.right_branch)
          and search.searched_arm_length == 3
          and search.simple_cycles_required is True
          and search.arbitrary_source_completeness_claimed is False
          and search.exact_arm_count == len(search.arms)
          and search.exact_cycle_count == len(search.exact_target_sequences)
          and search.exact_target_sequences
              == z22._target_sequence_digests(search.arms)
          for row, search in zip(witnesses, searches)
      ))
check("C9 every retained arm has five distinct states and three exact steps",
      all(
          type(arm) is z22.Z22FiveCycleArm
          and arm.verifies(row.left_branch, row.right_branch)
          and len(arm.local_vertices) == 5
          and len(arm.steps) == len(arm.target_snapshots) == 3
          and all(step.verifies() for step in arm.steps)
          and z22._snapshots_pairwise_distinct((
              row.left_branch.source,
              row.left_branch.target,
              arm.steps[0].target,
              arm.steps[1].target,
              row.right_branch.target,
          ))
          for row, search in zip(witnesses, searches)
          for arm in search.arms
      ))
check("C10 proof arms and target-state cycles remain separately counted",
      all(
          len({arm.arm_digest for arm in search.arms})
              == search.exact_arm_count
          and len(set(search.exact_target_sequences))
              == search.exact_cycle_count
          for search in searches
      ))
check("C11 each literal atlas arm is retained exactly once",
      all(
          sum(z22._exact(row.expected_atlas_arm, arm)
              for arm in search.arms) == 1
          for row, search in zip(witnesses, searches)
      ))
check("C12 every witness replays against the literal atlas",
      all(type(row) is z22.FixedWork115PentagonWitness
          and row.verifies(atlas) for row in witnesses))


section("D. Exact fixed Work115 atlas seam")

check("D1 the fixed atlas seam replays", seam.verifies())
check("D2 the atlas has exactly fourteen objects", seam.object_count == 14)
check("D3 the atlas has exactly twenty-one undirected edges",
      len(seam.undirected_edges) == 21)
check("D4 the atlas has exactly forty-two directed arrows",
      seam.directed_arrow_count == len(atlas.arrows) == 42)
check("D5 the atlas has exactly three squares and six pentagons",
      seam.square_count == len(seam.squares) == 3
      and seam.pentagon_count == len(seam.pentagons) == 6)
check("D6 all nine facet lengths are the exact square/pentagon table",
      seam.facet_lengths == (5, 4, 5, 5, 4, 5, 5, 4, 5))
check("D7 the seam is complete only for the fixed reverse-collared hexagon",
      seam.complete_for_fixed_reverse_collared_hexagon is True
      and seam.occurrence_complete_for_arbitrary_sources is False
      and seam.arbitrary_carrier_complete is False
      and seam.finite_panel_is_universal is False)
check("D8 every one of the forty-two literal arrows replays",
      all(row.step.verifies() for row in atlas.arrows))


section("E. Adversarial mutation, cache, pin, and exact-type rejection")

accepted = enumerations[0].accepted[0]
rejected = make_rejected_candidate(enumerations[0].source)
first_witness = witnesses[0]
first_search = searches[0]
first_arm = first_witness.expected_atlas_arm
first_pair = first_witness.pair_certificate
context = {
    "enumeration_source": enumerations[0].source,
    "left": first_witness.left_branch,
    "right": first_witness.right_branch,
    "atlas": atlas,
}
check("E1 a genuine failed constructor replay verifies as rejected data",
      rejected.verifies(enumerations[0].source))

mutations = (
    ("accepted diagonal", "accepted",
     reseal(replace(accepted, diagonal=(0, 0)), "row_digest")),
    ("rejected message", "rejected",
     reseal(replace(rejected, exception_message="wrong"), "row_digest")),
    ("enumeration count", "enumeration",
     reseal(replace(enumerations[0], candidate_count=49),
            "enumeration_digest")),
    ("arm path", "arm",
     reseal(replace(first_arm, steps=tuple(reversed(first_arm.steps))),
            "arm_digest")),
    ("search arm count", "search",
     reseal(replace(first_search,
                    exact_arm_count=first_search.exact_arm_count + 1),
            "search_digest")),
    ("search target sequences", "search",
     reseal(replace(first_search, exact_target_sequences=()),
            "search_digest")),
    ("search length", "search",
     reseal(replace(first_search, searched_arm_length=4), "search_digest")),
    ("pair classification", "pair",
     reseal(replace(first_pair,
                    classification=z22.Z22PairClass.UNEXPECTED),
            "certificate_digest")),
    ("disjoint residual status", "pair",
     reseal(replace(disjoint, disjoint_left_status="admitted"),
            "certificate_digest")),
    ("disjoint residual payload", "pair",
     reseal(replace(disjoint, disjoint_left_then_right=disjoint.left),
            "certificate_digest")),
    ("same-branch target count", "same_branch",
     reseal(replace(same_branch, target_class_count=3),
            "certificate_digest")),
    ("counterexample scope", "suite",
     reseal(replace(suite, arbitrary_carrier_representations_admitted=True),
            "suite_digest")),
    ("witness arm count", "witness",
     reseal(replace(first_witness,
                    exact_arm_count=first_witness.exact_arm_count + 1),
            "witness_digest")),
    ("pentagon panel counts", "panel",
     reseal(replace(panel, exact_arm_counts=(8, 8, 8, 8, 8, 8)),
            "panel_digest")),
    ("pentagon panel scope", "panel",
     reseal(replace(panel, finite_panel_is_universal=True), "panel_digest")),
    ("atlas object count", "seam",
     reseal(replace(seam, object_count=15), "seam_digest")),
    ("atlas scope", "seam",
     reseal(replace(seam, arbitrary_carrier_complete=True), "seam_digest")),
    ("report integration", "report",
     reseal(replace(report, work121_phase2_integrated=False),
            "report_digest")),
    ("report scope", "report",
     reseal(replace(report, global_square_pentagon_schemas_constructed=True),
            "report_digest")),
)
for index, (label, name, mutant) in enumerate(mutations, start=2):
    check(f"E{index} a re-signed wrong {label} is rejected",
          not verify_surface(name, mutant, context))

surfaces = (
    ("accepted", accepted),
    ("rejected", rejected),
    ("enumeration", enumerations[0]),
    ("arm", first_arm),
    ("search", first_search),
    ("pair", first_pair),
    ("same_branch", same_branch),
    ("suite", suite),
    ("witness", first_witness),
    ("panel", panel),
    ("seam", seam),
    ("report", report),
)
digest_fields = {
    "accepted": "row_digest",
    "rejected": "row_digest",
    "enumeration": "enumeration_digest",
    "arm": "arm_digest",
    "search": "search_digest",
    "pair": "certificate_digest",
    "same_branch": "certificate_digest",
    "suite": "suite_digest",
    "witness": "witness_digest",
    "panel": "panel_digest",
    "seam": "seam_digest",
    "report": "report_digest",
}
base_index = 2 + len(mutations)
for offset, (name, value) in enumerate(surfaces):
    mutant = replace(value, **{digest_fields[name]: "0" * 64})
    check(f"E{base_index + offset} a wrong {name} digest is rejected",
          not verify_surface(name, mutant, context))

base_index += len(surfaces)
for offset, (name, value) in enumerate(surfaces):
    subclass = type(
        f"Work122{type(value).__name__}Subclass", (type(value),), {}
    )
    mutant = subclass(*(getattr(value, field.name) for field in fields(value)))
    check(f"E{base_index + offset} a {name} subclass is rejected exactly",
          not verify_surface(name, mutant, context))

base_index += len(surfaces)
cached_mutations = (
    ("enumeration", replace(enumerations[0], candidate_count=49)),
    ("search", replace(first_search, searched_arm_length=4)),
    ("pair", replace(first_pair,
                     classification=z22.Z22PairClass.UNEXPECTED)),
    ("suite", replace(suite, overlap_cardinality_determines_filler=True)),
    ("panel", replace(panel, finite_panel_is_universal=True)),
    ("seam", replace(seam, object_count=15)),
    ("report", replace(report, arbitrary_carriers_covered=True)),
)
for offset, (name, mutant) in enumerate(cached_mutations):
    check(f"E{base_index + offset} the warm {name} cache rejects wrong data",
          not verify_surface(name, mutant, context))

base_index += len(cached_mutations)
bad_pins = ((report.source_pins[0][0], "0" * 64), *report.source_pins[1:])
with patch.object(z22, "FROZEN_SOURCE_PINS", bad_pins):
    bad_pin_report = reseal(
        replace(report, source_pins=bad_pins), "report_digest"
    )
    check(f"E{base_index} a re-signed wrong source pin is rejected",
          not bad_pin_report.verifies())

real_read_bytes = Path.read_bytes


def corrupted_read_bytes(path: Path) -> bytes:
    payload = real_read_bytes(path)
    if path.resolve() == work122_lean_source.resolve():
        return payload + b"\n"
    return payload


with patch.object(Path, "read_bytes", corrupted_read_bytes):
    check(f"E{base_index + 1} warm report cache still replays live pins",
          not report.verifies())

invalid_left = replace(
    blocked.left, occurrence=blocked.right.occurrence
)
check(
    f"E{base_index + 2} a warm same-digest invalid branch is rejected",
    invalid_left.step_digest == blocked.left.step_digest
    and invalid_left.verifies() is False
    and blocked_search.verifies(invalid_left, blocked.right) is False,
)
cold_invalid_rejected = False
with patch.dict(z22._FIVE_CYCLE_SEARCH_CACHE, {}, clear=True):
    try:
        z22._build_five_cycle_search(invalid_left, blocked.right)
    except (TypeError, ValueError):
        cold_invalid_rejected = True
check(
    f"E{base_index + 3} a cold invalid zero-arm input fails before caching",
    cold_invalid_rejected,
)
bool_count_enumeration = reseal(
    replace(enumerations[0], rejected_count=False),
    "enumeration_digest",
)
check(
    f"E{base_index + 4} a re-signed bool enumeration count is rejected",
    enumerations[0].rejected_count == 0
    and bool_count_enumeration.verifies() is False,
)
bool_count_witness = reseal(
    replace(first_witness, exact_cycle_count=True),
    "witness_digest",
)
check(
    f"E{base_index + 5} a re-signed bool witness count is rejected",
    first_witness.exact_cycle_count == 1
    and bool_count_witness.verifies(atlas) is False,
)
bool_index_panel = reseal(
    replace(panel, facet_indices=(False, *panel.facet_indices[1:])),
    "panel_digest",
)
check(
    f"E{base_index + 6} a re-signed bool panel index is rejected",
    panel.facet_indices[0] == 0
    and bool_index_panel.verifies() is False,
)


section("F. Formal adapter, quotient descent, and isolated rebuild")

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
)
lean_text = work122_lean_source.read_text()
typed_two_text = work120_lean_source.read_text()
generic_marker = (
    "/-! ## Adjoining explicitly supplied faces to the symmetric localization -/"
)
bounded_text, generic_and_audit_text = lean_text.split(generic_marker, 1)
generic_text = generic_and_audit_text.split(
    "end EnvLean.Z22InteractionAtlas", 1
)[0]

check("F1 the literal finite adapter has exact 14/21/42 types",
      "abbrev Work115AtlasVertex := Fin 14" in bounded_text
      and "abbrev Work115AtlasUndirectedEdge := Fin 21" in bounded_text
      and "abbrev Work115AtlasDirectedArrow := Work115AtlasUndirectedEdge × Bool"
          in bounded_text)
check("F2 the literal adapter supplies nine closed face words and cells",
      "def work115AtlasFaceCycle : Fin 9" in bounded_text
      and "def work115AtlasFacePresentation" in bounded_text
      and "FiniteFacePresentation work115AtlasGraph where" in bounded_text
      and "abbrev Work115AtlasPathQuotient" in bounded_text)
check("F3 the literal adapter proves exact edge and face counts",
      all(name in bounded_text for name in (
          "work115Atlas_typed_directed_arrow_count",
          "work115Atlas_face_count",
          "work115Atlas_presentation_square_count",
          "work115Atlas_presentation_pentagon_count",
      )))
check("F4 the generic construction adjoins only inverse bigons and supplied cells",
      "abbrev ExplicitSymmetricFacePresentation" in generic_text
      and "def faceAugmentedSymmetricPresentation" in generic_text
      and "(symmetricInverseBigonPresentation presentation).Cell source target ⊕"
          in generic_text
      and "faces.Cell source target" in generic_text)
check("F5 supplied-face soundness requires an actual typed cell",
      "theorem faceAugmentedSuppliedFace_sound" in generic_text
      and "(face : faces.Cell source target)" in generic_text
      and "(Sum.inr face)" in generic_text)
check("F6 endpoints never manufacture primitive cells",
      "∃ cell : presentation.Cell X Y" in typed_two_text
      and "def emptyTypedTwoPresentation" in typed_two_text
      and "theorem emptyTypedTwoPresentation_noCell" in typed_two_text
      and "RespectsCells.of_map_parallel" in typed_two_text)
check("F7 the actual quotient and its canonical functor are constructed",
      "abbrev FaceAugmentedSymmetricQuotient" in generic_text
      and "TwoQuotient (faceAugmentedSymmetricPresentation" in generic_text
      and "def faceAugmentedSymmetricQuotientFunctor" in generic_text)
check("F8 both inverse bigons survive and reversal becomes formal inverse",
      all(name in generic_text for name in (
          "faceAugmentedSymmetricInverseBigon_sound",
          "faceAugmentedSymmetricInverseBigonReverse_sound",
          "faceAugmented_mapped_registeredReverse_eq_formalInverse",
      )))
check("F9 all three Work119 functor families respect supplied cells",
      all(name in generic_text for name in (
          "faceAugmentedLiteralCoefficientRespects",
          "faceAugmentedNormalCoordinateRespects",
          "faceAugmentedSelectedLocalizationRespects",
      )))
check("F10 all three quotient functors descend",
      all(name in generic_text for name in (
          "faceAugmentedLiteralCoefficientFunctor",
          "faceAugmentedNormalCoordinateFunctor",
          "faceAugmentedSelectedLocalizationFunctor",
      )))
check("F11 restriction, uniqueness, and factorization are explicit",
      all(name in generic_text for name in (
          "faceAugmentedLiteralCoefficientFunctor_restrict",
          "faceAugmentedNormalCoordinateFunctor_restrict",
          "faceAugmentedSelectedLocalizationFunctor_restrict",
          "faceAugmentedLiteralCoefficientFunctor_unique",
          "faceAugmentedNormalCoordinateFunctor_unique",
          "faceAugmentedSelectedLocalizationFunctor_unique",
          "faceAugmentedNormalCoordinateFunctor_eq_factorization",
      )))
check("F12 both natural-isomorphism families descend",
      "faceAugmentedChoiceChangeNatIso" in generic_text
      and "faceAugmentedNormalCoordinateNatIso" in generic_text)
check("F13 the choice diagram has a constant trivialization",
      all(name in generic_text for name in (
          "faceAugmentedChoiceLocalizationDiagram",
          "faceAugmentedNormalCoordinateConstantDiagram",
          "faceAugmentedChoiceLocalizationTrivialization",
      )))
check("F14 categorical components and the normal pi0 map are constructed",
      all(name in generic_text for name in (
          "faceAugmentedSymmetricCategoricalComponentEquiv",
          "faceAugmentedNormalCoordinateFunctorPi0",
          "faceAugmentedNormalCoordinateFunctorPi0_eq_work119",
          "faceAugmentedNormalCoordinateFunctorPi0_eq_c",
      )))
check("F15 selected pi0 equals c and is choice-independent",
      all(name in generic_text for name in (
          "faceAugmentedSelectedLocalizationFunctorPi0",
          "faceAugmentedSelectedLocalizationFunctorPi0_eq_c",
          "faceAugmentedSelectedLocalizationFunctorPi0_choice_independent",
          "faceAugmentedSelectedLocalizationFunctorPi0_eq_normal",
      )))
check("F16 the finite table is not used as a semantic arbitrary-carrier bridge",
      "work115Atlas" not in generic_text
      and "not claimed to be semantic Z22 occurrences on arbitrary carriers"
          in lean_text
      and "No semantic Z22 interpretation is asserted." in lean_text)
check("F17 Work122 imports the exact Work121 formal predecessor",
      lean_text.startswith("import EnvLean.RegisteredReverseLocalization\n"))
check("F18 no proof escape occurs anywhere in the seven-module lineage",
      all(
          re.search(
              r"(^|\s)(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
              source.read_text(),
          ) is None
          for source in lineage_sources
      ))
check("F19 production matches its external source commitment",
      hashlib.sha256(production_source.read_bytes()).hexdigest()
          == WORK122_SOURCE_SHA256)
check("F20 the Phase2 Work121 dependency matches its source commitment",
      hashlib.sha256(work121_source.read_bytes()).hexdigest()
          == WORK121_SOURCE_SHA256)
check("F21 Lean matches its external source commitment",
      hashlib.sha256(work122_lean_source.read_bytes()).hexdigest()
          == WORK122_LEAN_SHA256)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted(
    (ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean")
)

with tempfile.TemporaryDirectory(prefix="work122-lean-") as temporary:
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
    check("F22 all seven isolated lineage targets begin absent",
          targets_initially_absent)
    for index, (source, output, result) in enumerate(
        zip(lineage_sources, outputs, completed), start=23
    ):
        check(
            f"F{index} {source.stem} rebuilds in strict lineage order",
            result.returncode == 0 and output.is_file(),
            result.stdout + result.stderr,
        )
    final_output = completed[-1].stdout + completed[-1].stderr
    check("F30 the Work122 build output contains no sorryAx or native_decide",
          "sorryAx" not in final_output and "native_decide" not in final_output,
          final_output)
    printed_axiom_sets = tuple(
        tuple(item.strip() for item in block.split(","))
        for block in re.findall(
            r"depends on axioms:\s*\[([^]]*)\]", final_output
        )
    )
    standard_axioms = ("propext", "Classical.choice", "Quot.sound")
    check("F31 all eleven Work122 audit declarations print exact axiom sets",
          len(printed_axiom_sets) == 11
          and printed_axiom_sets[1] == ("propext",)
          and all(
              axioms == standard_axioms
              for index, axioms in enumerate(printed_axiom_sets)
              if index != 1
          ),
          final_output)


print(
    "\nDigests: "
    f"suite={suite.suite_digest} "
    f"pentagons={panel.panel_digest} "
    f"atlas={seam.seam_digest} "
    f"report={report.report_digest}",
    flush=True,
)
print(f"Experiment 137 complete: {PASS} PASS, 0 FAIL", flush=True)
