#!/usr/bin/env python3
"""Experiment 153: Work-138 integral occurrence/partition-fiber gate."""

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
    raise SystemExit("exp153 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP153_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP153_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python), str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import occurrence_context_work132 as context132  # noqa: E402
from apoly import occurrence_context_work44 as context44  # noqa: E402
from apoly import occurrence_fiber as occurrence  # noqa: E402
from apoly import occurrence_fiber_review as review  # noqa: E402
from apoly import occurrence_fiber_work138 as work  # noqa: E402
from apoly import occurrence_partition_adapter as adapter  # noqa: E402
from apoly import operation_fold as core  # noqa: E402
from apoly import partition_forest as partition  # noqa: E402


EXPECTED_HASHES = {
    "apoly/integral_chain.py": "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780",
    "apoly/occurrence_fiber.py": "ec09a34cfa58d3cd6f57bf2a03f74c37731153be9034af368db116cbcde560b8",
    "apoly/partition_forest.py": "858622165ca4d7e3a3873f90f322b20aa7213e85fbeffdc6fca9ac11c589345e",
    "apoly/occurrence_partition_adapter.py": "16b5192dd20c495534979785d1cd7a53cf10b0fe70959a7f2b2afd7916063cd5",
    "apoly/occurrence_context_work132.py": "4661c3a016bfd0a673f65b78719b9a2f81795554ab1c32fc0cdbcb3e789cf4a2",
    "apoly/occurrence_context_work44.py": "5c127ce762543595ec79081a3ea0b8125896ba2409913efbc6cb6e2554472c82",
    "apoly/occurrence_fiber_work138.py": "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c",
    "apoly/occurrence_fiber_review.py": "5e48143d780253991f2aa5a5e6171049ca885e7ec8ca86348724c7004a62824a",
    "env-lean/EnvLean/OccurrencePartitionAdapter.lean": "cd018aa024527912f2ee17ba41e947fdaf2efbaa812a1c065645e5582d83f757",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}", flush=True)
    else:
        FAIL += 1
        suffix = f" -- {detail}" if detail != "" else ""
        print(f"  [FAIL] {label}{suffix}", flush=True)


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def file_sha(pathname: str) -> str:
    return hashlib.sha256((ROOT / pathname).read_bytes()).hexdigest()


section("A. Frozen Work-138 cut")

for pathname, expected in EXPECTED_HASHES.items():
    check(f"A hash {pathname}", bool(expected) and file_sha(pathname) == expected,
          file_sha(pathname))

report = work.build_work138_occurrence_fiber_report()
check("A release report validates",
      work.verify_work138_occurrence_fiber_report(report, replay_sources=False))
check("A direct relevant source pins replay",
      work.verify_work138_occurrence_fiber_report(report, replay_sources=True))
check("A exact production digest is pinned",
      bool(work.EXPECTED_REPORT_DIGEST)
      and report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A report retains scoped claims and nonclaims",
      len(report.promoted_claims) == 5 and len(report.retained_nonclaims) == 6)


section("B. Two independent low-arity constructions")

expected_ranks = ((1,), (2, 1), (5, 6, 3), (15, 31, 33, 16))
expected_counts = ((1, 1, 1), (2, 3, 3), (5, 15, 14), (15, 127, 95))
expected_boundary_ranks = ((), (1,), (4, 2), (14, 17, 16))
expected_nonzeros = ((), (2,), (12, 12), (62, 132, 96))
for index, m in enumerate(range(1, 5)):
    operational = occurrence.occurrence_fold_complex(m)
    reference = partition.partition_forest_complex(m)
    comparison = adapter.occurrence_partition_adapter(m)
    check(f"B P{m} operational complex validates",
          occurrence.occurrence_fold_complex_valid(operational))
    check(f"B P{m} partition-forest reference validates",
          partition.partition_forest_complex_valid(reference))
    check(f"B P{m} exact census",
          operational.chain_ranks == reference.chain_ranks == expected_ranks[index]
          and (operational.reachable_state_count,
               operational.candidate_family_count,
               operational.admitted_cell_count) == expected_counts[index])
    check(f"B P{m} exact integral boundaries",
          operational.chain_certificate.square_zero
          and operational.chain_certificate.boundary_ranks
              == expected_boundary_ranks[index]
          and tuple(sum(value != 0 for row in boundary for value in row)
                    for boundary in operational.boundaries)
              == expected_nonzeros[index])
    check(f"B P{m} signed comparison is a natural chain isomorphism",
          adapter.occurrence_partition_adapter_valid(comparison)
          and comparison.chain_intertwining_checked
          and comparison.symmetric_equivariance_checked
          and comparison.singleton_naturality_checked
          and all(row.signed_bijection_checked for row in comparison.degrees))

check("B exhaustive Boolean iff forest census",
      tuple((row.states, row.candidate_families, row.admitted_cells)
            for row in report.censuses) == expected_counts
      and all(row.independent_builders_match for row in report.censuses))
check("B homology detects exactly P3 free top and P4 order two",
      tuple(row.homology for row in report.censuses) == (
          ((1, ()),),
          ((1, ()), (0, ())),
          ((1, ()), (0, ()), (1, ())),
          ((1, ()), (0, ()), (0, (2,)), (0, ())),
      ))
check("B copy4 is one coordinate at four distinct typed use ports",
      report.neutral_copy4.typed_obligation_checked
      and report.neutral_copy4.coordinate_count == 1
      and report.neutral_copy4.use_multiplicity == 4
      and not report.neutral_copy4.parentage_retained
      and report.neutral_copy4.fanout_preserves_use_ports)


section("C. Explicit P4 torsion and orientation")

torsion = report.torsion
check("C compact cycle is closed",
      torsion.cycle_entries == ((12, 1), (13, -1), (14, 1))
      and torsion.cycle_closed)
check("C literal filler has d3 y = 2z",
      len(torsion.filler_entries) == 13 and torsion.double_is_boundary)
check("C injectivity and odd filler prove z is not a boundary",
      torsion.d3_injective and torsion.filler_not_even
      and torsion.cycle_not_boundary and torsion.exact_order_two)
check("C class is relabelled singleton stabilization of P3 top class",
      torsion.p3_cycle_closed and torsion.p3_cycle_generates_h2
      and torsion.singleton_inserted_p3_generator)
check("C mod-two filler is twelve paths and excludes four stars",
      (torsion.mod_two_path_tree_count, torsion.mod_two_star_tree_count) == (12, 4))
check("C witness transports through the occurrence adapter",
      torsion.occurrence_transport_checked)
check("C Smith factor two is retained over integers",
      report.censuses[3].boundary_smith[2] == (1,) * 15 + (2,))
check("C missing transport is first caught at m4",
      partition.naive_square_nonzero_entries(3) == 0
      and partition.naive_square_nonzero_entries(4) == 26)


section("D. Sharp negative controls")

controls = report.controls
check("D cyclic triangle has five rather than eight outcomes",
      controls.triangle_subset_count == 8
      and controls.triangle_distinct_outcomes == 5
      and not controls.triangle_is_cell)
check("D duplicate lineage axes have two rather than four outcomes",
      controls.duplicate_subset_count == 4
      and controls.duplicate_distinct_outcomes == 2
      and not controls.duplicate_is_cell)
check("D a four-edge square without its filler creates H1",
      (controls.missing_square_vertices, controls.missing_square_edges)
          == (4, 4)
      and controls.missing_square_boundary_closed
      and controls.missing_square_h1_free_rank == 1
      and controls.missing_square_same_boundary_filler_count == 1
      and not controls.missing_square_native_filler_present)
check("D forgetting port labels collapses fifteen states to five",
      (controls.labelled_p4_state_count, controls.unlabelled_p4_state_count)
          == (15, 5))
check("D current core boundary appears already at P2",
      report.core_boundary.first_missing_arity == 2
      and report.core_boundary.core_represents_one_static_quotient
      and not report.core_boundary.core_pending_axes_present
      and not report.core_boundary.merge_decision_reused_as_pending_axis)


section("E. Typed Work-132 context")

work132 = report.work132_context
check("E Work132 bounded context validates",
      context132.verify_work132_occurrence_context_report(work132))
check("E separate and add-only endpoints retain all thirteen incidences",
      (work132.separate_endpoint.quotient_class_count,
       work132.separate_endpoint.quotient_incidence_count) == (9, 13)
      and (work132.merged_endpoint.quotient_class_count,
           work132.merged_endpoint.quotient_incidence_count) == (8, 13)
      and work132.separate_endpoint.source_lift_checked
      and work132.merged_endpoint.source_lift_checked)
check("E execute/skip history is exactly merged minus separate",
      work132.history.boundary == (
          (work132.merged_endpoint.identifier, 1),
          (work132.separate_endpoint.identifier, -1),
      ) and work132.history.boolean_outcome_count == 2)
check("E source and quotient S2 contexts are preserved",
      work132.swap.involution_checked and work132.swap.source_context_preserved
      and work132.swap.separate_endpoint_preserved
      and work132.swap.merged_endpoint_preserved
      and work132.swap.p2_history_preserved)
check("E sixteen colored states remain only a product candidate",
      len(work132.colored_candidate.states) == 16
      and work132.colored_candidate.multiplicity_profile == (2, 2, 2, 2, 1)
      and work132.colored_candidate.all_sixteen_statewise_quotients_valid
      and not work132.colored_candidate.p4_same_coordinate_obligation_passes
      and not work132.colored_candidate.interchange_theorem_claimed)


section("F. Work-44 carrier comparison")

work44 = report.work44_context
check("F pinned Work44 context validates",
      context44.work44_occurrence_context_valid(work44))
check("F Work44 has no pure four-x term",
      work44.x_leaf_count_profile == ((1, 38), (2, 10), (3, 2))
      and work44.four_x_term_count == 0)
check("F full Work44 topology remains free in degree two",
      work44.full_chain_ranks == (50, 111, 83)
      and work44.full_boundary_ranks == (49, 62)
      and work44.full_homology == ((1, ()), (0, ()), (21, ())))
check("F additive-zero and multiplicative-one towers are cellularly isomorphic",
      work44.tower_isomorphism.cellular_isomorphism_checked
      and work44.tower_isomorphism.comparison_layer
          == "underlying-undecorated-cellular-complex"
      and not work44.tower_isomorphism.decorations_preserved
      and work44.additive_tower.chain_ranks == (4, 6, 4)
      and work44.additive_tower.chain_certificate.boundary_ranks == (3, 3))
check("F equal tower/P3 homology does not identify carriers",
      work44.tower_isomorphism.same_homology_as_p3
      and not work44.tower_isomorphism.same_carrier_as_p3
      and work44.p3_chain_ranks == (5, 6, 3))
check("F no P4/Work44 chain equivalence is claimed",
      not work44.integral_chain_equivalence_with_p4
      and work44.p4_h2_torsion == (2,))
check("F only the topology-forgetting augmentation cospan is present",
      work44.cospan.left_map.chain_intertwining_checked
      and work44.cospan.right_map.chain_intertwining_checked
      and work44.cospan.positive_degree_information_forgotten
      and work44.cospan.direct_cross_carrier_map is None)


section("G. Independent reconstruction")

clean = review.build_occurrence_fiber_review()
check("G independent review validates", review.verify_occurrence_fiber_review(clean))
check("G exact reviewer digest", clean.digest == review.EXPECTED_REVIEW_DIGEST,
      clean.digest)
check("G clean-room builder imported no production module",
      clean.clean_room.forbidden_modules_imported == ())
check("G all public artifacts match independently",
      clean.public_comparison.all_public_artifacts_match
      and len(clean.public_comparison.arities) == 4)
check("G both torsion implementations validate",
      clean.public_comparison.p4_partition_torsion_witness_valid
      and clean.public_comparison.p4_occurrence_torsion_witness_valid_after_adapter
      and clean.public_comparison.p4_partition_torsion_witness_matches)
check("G reviewer reproduces the orientation defect",
      clean.public_comparison.naive_transport_control_exact
      and clean.clean_room.controls.naive_p4_square_nonzero_entries == 26)
review_attacks = review.focused_attack_check()
check("G three independent review mutations reject",
      len(review_attacks) == 3 and all(passed for _label, passed in review_attacks))


section("H. Fail-closed mutations")

for index, passed in enumerate(work.focused_attacks(report), start=1):
    attack(f"H central mutation {index} rejected", passed)

bad_occurrence = core._seal(replace(
    occurrence.occurrence_fold_complex(4),
    proposal_family_enumeration_exhaustive=False, digest="",
))
attack("H incomplete proposal enumeration rejected",
       not occurrence.occurrence_fold_complex_valid(bad_occurrence))

bad_adapter = core._seal(replace(
    adapter.occurrence_partition_adapter(4),
    chain_intertwining_checked=False, digest="",
))
attack("H broken chain intertwining rejected",
       not adapter.occurrence_partition_adapter_valid(bad_adapter))

bad_work132 = core._seal(replace(
    work132, positive_contextual_p4_adapters=1, digest="",
))
attack("H Work132 P4 promotion rejected",
       not context132.verify_work132_occurrence_context_report(bad_work132))

bad_work44 = core._seal(replace(
    work44.cospan, direct_cross_carrier_map=work44.cospan.left_map, digest="",
))
bad_work44_report = core._seal(replace(work44, cospan=bad_work44, digest=""))
attack("H fabricated Work44 cross arrow rejected",
       not context44.work44_occurrence_context_valid(bad_work44_report))

for label, passed in review_attacks:
    attack(f"H reviewer: {label}", passed)


section("I. Formal generic promotions")

lean_path = ROOT / "env-lean/EnvLean/OccurrencePartitionAdapter.lean"
lean_text = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("I Lean source contains no proof escape", not escape.search(lean_text))
check("I three generic promotion families are named",
      all(name in lean_text for name in (
          "signed_degreewise_bijections_give_chainIso",
          "orderTwo_maps_zero",
          "relabel_laws_transport",
      )))
axiom_queries = re.findall(
    r"^#print axioms ([A-Za-z0-9_.]+)$", lean_text, re.MULTILINE,
)
check("I six axiom queries are retained", len(axiom_queries) == 6, axiom_queries)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work138-lean-") as temporary:
    isolated_root = Path(temporary)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            isolated_root, lean_root / "lib/lean", *package_paths,
        )),
    }
    command = [
        str(loader), "--library-path",
        ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"), "-DwarningAsError=true", str(lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
check("I isolated Lean compilation succeeds", compiled.returncode == 0,
      compiled.stdout[-2000:])
check("I formal footprint has no custom proof axiom",
      "sorryAx" not in compiled.stdout and "declaration uses 'sorry'" not in compiled.stdout,
      compiled.stdout[-1500:])


section("J. Gate")

check("J exact negative outcomes count as discoveries",
      not controls.triangle_is_cell and not controls.duplicate_is_cell
      and not controls.missing_square_native_filler_present
      and not work132.colored_candidate.p4_same_coordinate_obligation_passes
      and work44.four_x_term_count == 0)
check("J ontology remains open past the frozen evidence",
      any("not a proof for all arities" in item for item in report.retained_nonclaims)
      and any("forget type" in item for item in report.retained_nonclaims)
      and any("not identified" in item for item in report.retained_nonclaims))
check("J all adversarial mutations rejected", ATTACK_PASS == 13, ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
