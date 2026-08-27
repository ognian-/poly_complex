#!/usr/bin/env python3
"""Experiment 160: Work-145 frozen/current guarded-history adapter gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp160 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP160_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP160_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(scientific_root / "lib"),
        )), str(python), str(Path(__file__).resolve())),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import guarded_history_adapter as work  # noqa: E402
from apoly import guarded_history_adapter_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/guarded_history_adapter.py":
        "d11dba9fa28e29103126caa44d44c06e5db04949c4cb7483b9a7fca37e9a703c",
    "apoly/guarded_history_adapter_review.py":
        "d444e5c929d53ad6ea9917781068ab52ac64d3b5882970d7eeb90d1e013925ef",
    "env-lean/EnvLean/GuardedHistoryAdapter.lean":
        "0159b00e54e1b4280f54078f33653cc87dcfe4bb8fb61f75e4ebdd5aefedba81",
}


PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


section("A. Frozen Work-145 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=False)
check("A production verifies without frozen-source reads",
      work.verify_work145_guarded_history_adapter_report(report))
check("A report digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST
      == "3e4628e8cb47c85386a00143ae0ef921c1baa0785ac771771c98d1be1bc57817",
      report.digest)
check("A explicit inert provenance replay also verifies",
      work.self_check(replay_sources=True).digest == report.digest)
check("A twenty-four production attacks are declared",
      report.focused_attack_count == 24)


section("B. Frozen lineage and evidence boundary")

ancestry = report.ancestry
check("B exact frozen and current anchors are retained",
      ancestry.frozen_commit
          == "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
      and ancestry.current_audit_anchor
          == "ec8e8447f47e54efe0d000b2a81c4a746bb88e71")
check("B common ancestor and lineage depths are exact",
      ancestry.common_ancestor
          == "49d0fb7b9d5bbc2ebd1d881386c6fbb46560f143"
      and (ancestry.frozen_commits_after_ancestor,
           ancestry.current_commits_after_ancestor) == (50, 49))
check("B ten Git blobs are pinned without checkout",
      len(report.frozen_blob_pins) == 10
      and ancestry.frozen_blob_count == 10
      and not ancestry.frozen_checkout_performed)
check("B no frozen Python module is imported",
      not ancestry.frozen_modules_imported
      and not report.policy.work2_reexecuted)
check("B three canonical ledger claims are parsed as evidence",
      tuple(row.claim_identifier for row in report.ledger_claims) == (
          "homology.graded-residual-orbit-completion",
          "topology.graded-inverse-law-simple-connectivity",
          "coherence.graded-endpoint-gap-completion",
      ))
check("B Work2 coefficients remain F2^4/XOR",
      all(row.coefficient_tag is work.CoefficientTag.WORK2_XOR
          for row in report.ledger_claims))
check("B aggregate rows remain unmaterialized",
      not report.residual_joins.bulk_rows_serialized
      and not report.guarded_inverse.bulk_rows_serialized
      and not report.compatible_choice.bulk_rows_serialized
      and not report.policy.work2_bulk_rows_serialized)


section("C. Existing-skeleton residual joins")

residual = report.residual_joins
check("C 267 of 315 basis cycles have joins",
      (residual.basis_cycle_count, residual.directed_join_count,
       residual.unresolved_cycle_count) == (315, 267, 48))
check("C accepted joins are exactly length-four depth (3,1)",
      residual.accepted_cycle_length_profile == ((4, 267),)
      and residual.branch_depth_profile == (((3, 1), 267),))
check("C peak profile is exact",
      residual.peak_profile
          == (("1-3/2-2", 256), ("2-2/2-2", 11)))
check("C post-240 residual is only partly resolved",
      (residual.post240_rank, residual.post240_resolved_rank,
       residual.post240_unresolved_rank) == (75, 42, 33)
      and (residual.root_signature_orbit_count, residual.covered_orbit_count,
           residual.uncovered_orbit_count) == (44, 25, 19))
check("C one-skeleton cost stays zero",
      (residual.new_vertex_count, residual.new_edge_count) == (0, 0)
      and (residual.old_vertex_count, residual.old_edge_count)
          == (61786, 143982))
check("C boundary rank increases by 267",
      (residual.boundary_rank_before, residual.boundary_rank_after)
          == (81882, 82149))
check("C finite H1 falls from 315 to 48 but is not killed",
      (residual.h1_rank_before, residual.h1_rank_after) == (315, 48)
      and not residual.finite_h1_killed)
check("C higher accounting stays exact",
      (residual.c2_before, residual.c2_after,
       residual.boundary_kernel_rank, residual.retained_c3_count,
       residual.h2_rank, residual.h3_rank)
          == (199413, 199680, 117531, 117531, 0, 0))


section("D. Guarded inverse projection")

inverse = report.guarded_inverse
check("D selected inverse presentation sizes are exact",
      (inverse.generator_count, inverse.old_polygon_count,
       inverse.inverse_bigon_count, inverse.total_relator_count)
          == (81882, 90846, 315, 91161))
check("D inverse words have only lengths one and two",
      inverse.inverse_word_length_profile == ((1, 279), (2, 36))
      and inverse.evaluation_support_size_profile == ((1, 279), (3, 36)))
check("D every selected pair passes all four guards",
      (inverse.selected_composable_count,
       inverse.selected_exact_reverse_count,
       inverse.selected_equal_defect_count,
       inverse.selected_zero_total_defect_count) == (315, 315, 315, 315))
check("D exact Tietze pivot census is retained",
      (inverse.singleton_pivot_count, inverse.two_generator_pivot_count,
       inverse.old_pivot_count, inverse.inverse_pivot_count)
          == (49212, 32670, 81567, 315))
check("D selected finite presentation reduces to empty",
      inverse.surviving_generator_count == 0
      and inverse.surviving_relator_count == 0
      and inverse.finite_named_torus_pi1_trivial)
check("D full inverse registry retains its fine taxonomy",
      (inverse.inverse_pair_count, inverse.exact_local_star_type_count,
       inverse.selected_local_star_type_count) == (16956, 16119, 284)
      and inverse.type_multiplicity_profile == ((1, 16092), (32, 27)))
check("D no arbitrary-descendant theorem is imported",
      not inverse.arbitrary_descendant_simple_connectivity
      and not inverse.global_theorem)


section("E. Bounded compatible choices")

choice = report.compatible_choice
check("E all seven selected slide misses close",
      (choice.selected_slide_miss_count,
       choice.alternate_nonunit_slide_count, choice.unit_slide_count,
       choice.bounded_slide_miss_count) == (7, 6, 1, 0))
check("E all 59 child descriptors obtain transport",
      choice.transported_child_descriptor_count == 59
      and choice.move_slide_saturation)
check("E selected sinks are never carrier-equal",
      choice.open_frame_count == 436
      and choice.selected_carrier_equal_count == 0
      and choice.selected_phi_equal_count == choice.selected_defect_equal_count
          == 426)
check("E all 436 gaps close on exact support",
      choice.common_extension_count == choice.exact_support_extension_count
          == 436
      and choice.endpoint_gap_saturation)
check("E connector-depth profile is exact",
      choice.connector_depth_profile
          == (((0, 1), 393), ((1, 1), 26), ((1, 2), 16), ((2, 0), 1)))
check("E endpoint maps retain identity and permutation cases",
      (choice.endpoint_map_count, choice.identity_endpoint_map_count,
       choice.nonidentity_endpoint_map_count) == (436, 148, 288))
check("E four-path replay count is exact",
      choice.complete_paths_per_frame == 4
      and choice.complete_path_count == 1744)
check("E boundary taxonomy totals 436",
      choice.critical_shape_profile == (
          ("square", 70), ("mixed", 15), ("long", 346),
          ("same-face-stellar-prism", 5), ("six-square-cube", 0),
      ) and choice.critical_boundaries_closed)
check("E sixteen buckets still have no coherent three-cell",
      choice.productive_bucket_count == 16
      and choice.coherent_three_cell_count == choice.coherent_cube_count == 0
      and not choice.critical_triple_coherence)
check("E relative graph improves but leaves 157 obligations",
      (choice.graph_vertex_count, choice.old_disjoint_edge_count,
       choice.new_history_edge_count, choice.graph_component_count,
       choice.generation_two_vertex_count, choice.generation_two_reaching_count,
       choice.generation_two_remaining_count)
          == (900, 72, 436, 392, 656, 499, 157))
check("E finite success is not a global choice theorem",
      not choice.compatible_choice_lemma
      and not choice.arbitrary_descendant_locality
      and not choice.finite_descendant_reduction
      and not choice.global_theorem)


section("F. Exact integral v4 histories")

left, right = report.v4_histories
steps = left.steps + right.steps
check("F both exact length-two state paths are retained",
      left.state_bits == ((0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1))
      and right.state_bits
          == ((0, 0, 0, 0), (0, 0, 1, 0), (0, 0, 1, 1)))
check("F the two paths use identical A/B column words",
      tuple(row.face_word_column for row in steps)
          == ((-3, 3, 0), (-1, -1, 2),
              (-3, 3, 0), (-1, -1, 2)))
check("F path sums agree with the target",
      left.total_face_word == right.total_face_word
          == left.target_face_word == right.target_face_word == (-4, 2, 2))
check("F centers and shield variants retain occurrence placement",
      tuple(row.center for row in steps) == (3, 2, 2, 3)
      and tuple(row.variant for row in steps) == (
          "A/link-000", "B/link-010", "A/link-000", "B/link-001",
      ))
check("F all four occurrence lineages remain distinct",
      len({row.composed_occurrence_digest for row in steps}) == 4)
check("F exact collars and complements are retained",
      all(len(row.collar_edges) == 3 and len(row.incident_face_ids) == 3
              and len(row.complement_face_ids) == 1 for row in steps)
      and len({row.complement_digest for row in steps}) == 4)
check("F carrier and semantic guards replay on every step",
      all(row.carrier_equal and row.oriented_tetrahedra_equal
              and row.boundary_chain_equal and row.exact_inverse_replay
              and row.source_phi_srepr == row.target_phi_srepr == "Integer(0)"
              and not row.uses_requested_target and not row.uses_phi_oracle
          for row in steps))
check("F name-forgetting and literal lineage equality remain distinct",
      tuple(row.literal_occurrence_equal_to_fresh for row in steps)
          == (True, False, True, False)
      and all(row.structural_occurrence_equal_to_fresh for row in steps))
check("F paths literally share only source and sink",
      left.source == right.source and left.sink == right.sink
      and left.intermediate != right.intermediate)
check("F coefficient systems are explicitly different",
      all(row.coefficient_tag is work.CoefficientTag.V4_FACE_WORD
          for row in steps)
      and report.residual_joins.coefficient_tag
          is work.CoefficientTag.WORK2_XOR)


section("G. Carrier/operation separation")

diamond = report.operation_diamond
check("G four states and four forward edges form the diamond",
      len(diamond.state_bits) == len(diamond.forward_edges) == 4
      and diamond.length_two_path_count == 2)
check("G typed reverses are available without edge identification",
      diamond.typed_reverse_edge_count == 4)
check("G operation metric has distance and diameter two",
      diamond.operation_distance_source_to_sink == 2
      and diamond.undirected_operation_diameter == 2)
check("G constant carrier collapses all state geometry",
      diamond.constant_carrier_object_count == 1
      and diamond.identified_unordered_state_pair_count == 6
      and diamond.maximum_state_fiber_diameter == 2
      and diamond.contracted_forward_edge_count == 4
      and diamond.carrier_distance_source_to_sink == 0)
check("G collapsed projection has no inverse distortion",
      not diamond.inverse_metric_section_exists
      and not diamond.positive_colipschitz_lower_bound_exists)
check("G operation sharing is stricter than carrier sharing",
      diamond.safe_shared_endpoint_state_count == 2
      and diamond.safe_shared_operation_occurrence_count == 0)
check("G canonical target agrees structurally but not literally",
      not diamond.canonical_target_literal_equal_to_composed_sink
      and diamond.canonical_target_structural_equal_to_composed_sink)
check("G common endpoints do not manufacture a filler",
      diamond.declared_two_cell_count == 0
      and diamond.open_parallel_boundary_candidate_count == 1)
check("G policy retains all ten precise absent arrows",
      len(report.policy.precise_absent_arrows) == 10
      and not report.policy.coefficient_tags_merged
      and not report.policy.carrier_ontologies_merged)


section("H. Independent reconstruction and attacks")

# Reviewer API and frozen seals are patched after the independent implementation
# is complete.  Keeping the names explicit makes the unfinished integration fail
# closed rather than silently weakening this gate.
clean = review.build_clean_room_review()
combined = review.review_public_artifacts()
check("H clean reconstruction verifies", review.verify_clean_room_review(clean))
check("H clean digest is frozen",
      clean.digest == review.EXPECTED_CLEAN_DIGEST
          == "38e9618e97a0b90ae91104f43bcbe180b5d2235c6e5849046824eaba6bdaac77")
check("H lazy public comparison verifies",
      review.verify_guarded_history_adapter_review(combined))
check("H all public artifacts match",
      combined.public_comparison.all_public_artifacts_match)
check("H public comparison digest is frozen",
      combined.public_comparison.digest
          == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
          == "a147e03b524ae3c5c36a0b33e61b5755f54179adb76b37238c422639d3290be5")
check("H combined reviewer digest is frozen",
      combined.digest == review.EXPECTED_COMBINED_DIGEST
          == "5be7fde9f99e56896f2f1eb697ee0978175b0ea359a699c38d0fdd1379a4f9fb")
check("H independent full self-check succeeds", review.self_check())

production_attacks = work.focused_attacks(report)
for label, result in production_attacks:
    attack(f"H production rejects: {label}", result)
review_attacks = review.focused_attack_check()
for label, result in review_attacks:
    attack(f"H reviewer rejects: {label}", result)

bad_policy = work._seal(replace(
    report.policy, coefficient_tags_merged=True, digest="",
))
bad_report = work._seal(replace(report, policy=bad_policy, digest=""))
attack("H coefficient tags cannot be merged by resealing",
       not work.verify_work145_guarded_history_adapter_report(
           bad_report, enforce_release_digest=False,
       ))


section("I. Focused formal compilation")

formal_rows = (
    ("FaceWordGeneratorScreen",
     ROOT / "env-lean/EnvLean/FaceWordGeneratorScreen.lean"),
    ("ShieldedDegreeThreeRelabel",
     ROOT / "env-lean/EnvLean/ShieldedDegreeThreeRelabel.lean"),
    ("CarrierMetricControls",
     ROOT / "env-lean/EnvLean/CarrierMetricControls.lean"),
    ("RepresentationDistortion",
     ROOT / "env-lean/EnvLean/RepresentationDistortion.lean"),
    ("GuardedHistoryAdapter",
     ROOT / "env-lean/EnvLean/GuardedHistoryAdapter.lean"),
)
lean_source = formal_rows[-1][1].read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("I Lean source contains no proof escape", not escape.search(lean_source))
check("I guarded-history theorem surface is present",
      all(name in lean_source for name in (
          "walkWeight_append", "CommonSink.whisker_left_length",
          "GuardedInversePair.roundTrip_weight_zero",
          "leftPath_weight", "rightPath_weight", "leftPath_ne_rightPath",
          "carrierProjection_noLeftInverse",
          "carrierProjection_noPositiveCoLipschitz",
          "parallelHistories_doNotManufactureFiller",
      )))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work145-lean-") as temporary:
    temporary_path = Path(temporary)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    outputs = []
    logs = []
    for name, source in formal_rows:
        output = temporary_path / "EnvLean" / f"{name}.olean"
        output.parent.mkdir(parents=True, exist_ok=True)
        command = [
            str(loader), "--library-path", ":".join((
                str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
                str(lean_root / "lib/lean"),
            )), str(lean_bin / "lean"), "-DwarningAsError=true",
            "-o", str(output), str(source),
        ]
        compiled = subprocess.run(
            command, cwd=ROOT, env=environment, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
        )
        outputs.append(compiled.returncode == 0 and output.is_file())
        logs.append(compiled.stdout)
compile_log = "\n".join(logs)
check("I focused formal changed cone compiles",
      all(outputs), compile_log[-3000:])
check("I formal footprint has no custom proof axiom",
      "sorryAx" not in compile_log
      and "declaration uses 'sorry'" not in compile_log,
      compile_log[-1500:])


section("J. Gate")

check("J common substrate stays a typed interface",
      report.policy.relation_valued_work2
      and not report.policy.function_valued_work2
      and not report.policy.carrier_ontologies_merged)
check("J higher boundaries stay candidates",
      report.policy.declared_native_two_cells == 0
      and report.policy.declared_native_three_cells == 0)
check("J exact negative outcomes survive release",
      not choice.compatible_choice_lemma
      and diamond.open_parallel_boundary_candidate_count == 1)
check("J all named attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 1,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
