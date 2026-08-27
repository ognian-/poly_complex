#!/usr/bin/env python3
"""Experiment 190: Work-175 route/cell naturality release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp190 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import operation_fold as of  # noqa: E402
from apoly import route_cell_naturality as work  # noqa: E402
from apoly import route_cell_naturality_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/route_cell_naturality.py":
        "cc16ba2015cd446526d3ba3d56c3d257d84dc34fec002e99bab5c7eef1d010ca",
    "apoly/route_cell_naturality_review.py":
        "feb10516a3f78392f864139cc3f7689a4e7469c7796f2ba3fbc10c65d689b23c",
}

PASS = FAIL = ATTACK_PASS = 0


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


def attack(label: str, condition: object) -> None:
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def git(*arguments: str) -> int:
    return subprocess.run(
        ("git", *arguments), cwd=ROOT, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL, check=False,
    ).returncode


section("A. Frozen Work-175 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work175_route_cell_naturality_report(report))
check("A identifier exact", report.identifier == work.WORK175_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A report exists", (ROOT / "work-175.md").is_file())
check("A HEAD descends from Work 174", git(
    "merge-base", "--is-ancestor",
    "62098a0b12495e1dc93c5c2851dfc7819d07f423", "HEAD",
) == 0)


section("B. Occurrence/partition adapter")
adapter = report.adapter
check("B ten signed degree bijections", adapter.signed_degree_bijection_checks == 10)
check("B six chain squares", adapter.chain_square_checks == 6)
check("B adapter chain squares commute", adapter.chain_square_failures == 0)
check("B 119 relabelling squares", adapter.relabelling_square_checks == 119)
check("B relabelling squares commute", adapter.relabelling_square_failures == 0)
check("B six singleton squares", adapter.singleton_square_checks == 6)
check("B singleton squares commute", adapter.singleton_square_failures == 0)
check("B 229 route endpoints compared", adapter.route_endpoint_partition_checks == 229)
check("B terminal partitions agree", adapter.route_endpoint_partition_failures == 0)
check("B 229 source witnesses transported", adapter.route_source_witness_checks == 229)
check("B source witnesses agree with adapter columns",
      adapter.route_source_witness_failures == 0)
check("B partition route complex not invented",
      not adapter.direct_partition_route_complex_constructed)


section("C. Occurrence symmetry")
symmetry = report.symmetry
check("C 33 permutations", symmetry.permutation_count == 33)
check("C signed native squares exact", (
    symmetry.native_chain_square_checks, symmetry.native_chain_square_failures,
) == (86, 0))
check("C 5101 route occurrences", symmetry.route_checks == 5101)
check("C route endpoints natural", symmetry.route_endpoint_failures == 0)
check("C source witnesses natural", symmetry.route_source_witness_failures == 0)
check("C determinant orientations natural", symmetry.route_orientation_failures == 0)
check("C route actions bijective", symmetry.route_bijection_failures == 0)
check("C simplicial squares exact", (
    symmetry.simplicial_chain_square_checks,
    symmetry.simplicial_chain_square_failures,
) == (86, 0))
check("C subdivision is natural", (
    symmetry.subdivision_naturality_checks,
    symmetry.subdivision_naturality_failures,
) == (119, 0))
check("C Cech partitions are natural", (
    symmetry.cech_partition_naturality_checks,
    symmetry.cech_partition_naturality_failures,
) == (66, 0))
check("C selected retraction is not equivariant", (
    symmetry.retraction_naturality_checks,
    symmetry.retraction_naturality_failures,
    symmetry.retraction_residual_rank_sum,
    symmetry.retraction_residual_nonzeros,
) == (119, 79, 1253, 8177))
check("C erasing signs fails", (
    symmetry.unsigned_chain_square_checks,
    symmetry.unsigned_chain_square_failures,
) == (86, 51))


section("D. Singleton insertion")
singleton = report.singleton
check("D arity arrows exact", singleton.arity_arrows == ((1, 2), (2, 3), (3, 4)))
check("D eighteen cells inserted", singleton.native_cell_checks == 18)
check("D native insertion is a chain map", (
    singleton.native_chain_square_checks, singleton.native_chain_square_failures,
) == (3, 0))
check("D routes and witnesses insert", (
    singleton.route_checks, singleton.route_failures,
    singleton.route_source_witness_failures,
) == (21, 0, 0))
check("D simplicial insertion is a chain map", (
    singleton.simplicial_chain_square_checks,
    singleton.simplicial_chain_square_failures,
) == (3, 0))
check("D subdivision natural under insertion", (
    singleton.subdivision_naturality_checks,
    singleton.subdivision_naturality_failures,
) == (6, 0))
check("D selected retraction happens to be insertion-natural", (
    singleton.retraction_naturality_checks,
    singleton.retraction_naturality_failures,
    singleton.retraction_residual_rank_sum,
    singleton.retraction_residual_nonzeros,
) == (6, 0, 0, 0))


section("E. Factor reindexing and translation")
factor = report.factor
check("E 24 coordinate permutations", factor.coordinate_permutations == 24)
check("E native reindexing chain squares", (
    factor.native_chain_square_checks, factor.native_chain_square_failures,
) == (96, 0))
check("E routes, states, releases, and witnesses reindex", (
    factor.route_reindex_checks, factor.route_reindex_failures,
    factor.route_source_witness_failures,
) == (576, 0, 0))
check("E simplicial reindexing chain squares", (
    factor.simplicial_chain_square_checks,
    factor.simplicial_chain_square_failures,
) == (96, 0))
check("E subdivision reindexing natural", (
    factor.subdivision_naturality_checks,
    factor.subdivision_naturality_failures,
) == (120, 0))
check("E selected retraction is not coordinate-natural", (
    factor.retraction_naturality_checks,
    factor.retraction_naturality_failures,
    factor.retraction_residual_rank_sum,
    factor.retraction_residual_nonzeros,
) == (120, 92, 850, 6238))
check("E 81 translations", factor.translation_vectors == 81)
check("E translated corners exact", (
    factor.translated_corner_checks, factor.translated_corner_failures,
) == (1296, 0))
check("E translated routes exact", (
    factor.translated_route_checks, factor.translated_route_failures,
) == (1944, 0))
check("E releases invariant", (
    factor.translated_release_checks, factor.translated_release_failures,
) == (1296, 0))
check("E fixed zero anchor rejects every nonzero translation",
      factor.fixed_zero_anchor_nonzero_translation_failures == 80)
check("E nonbijective reindex not admitted", not factor.nonbijective_reindex_admitted)


section("F. Neighboring colored maps")
neighbor = report.neighboring
check("F native triangle composes", (
    neighbor.native_composition_checks, neighbor.native_composition_failures,
) == (4, 0))
check("F transported triangle composes", (
    neighbor.transported_composition_checks,
    neighbor.transported_composition_failures,
) == (4, 0))
check("F subdivision squares commute", (
    neighbor.subdivision_square_checks, neighbor.subdivision_square_failures,
) == (4, 0))
check("F connecting representative natural", neighbor.connecting_representative_natural)
check("F fine-coarse has chain section", neighbor.fine_to_coarse_chain_section_exists)
check("F colored-neutral have no chain section",
      neighbor.colored_to_neutral_chain_section_count == 0)
check("F unsigned colored control fails twice",
      neighbor.unsigned_native_square_failures == 2)
check("F wrong-axis control is ill-typed", neighbor.wrong_axis_map_ill_typed)
check("F transported maps are not direct basis maps",
      neighbor.direct_simplicial_basis_map_count == 0)


section("G. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean verifies", review.verify_clean_room_review(clean))
check("G clean did not import production", not clean.production_imported)
check("G clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("G combined verifies", review.verify_work175_naturality_review(combined))
check("G nineteen comparisons agree", combined.comparison_count == 19
      and combined.comparison_failures == 0)
check("G production attacks replay", combined.production_attack_count == 15
      and combined.production_attack_failures == 0)
check("G public digest frozen", combined.public_digest == review.EXPECTED_PUBLIC_DIGEST)
check("G combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("H. Scope boundary")
production_source = (ROOT / "apoly/route_cell_naturality.py").read_text()
review_source = (ROOT / "apoly/route_cell_naturality_review.py").read_text()
document = (ROOT / "work-175.md").read_text()
check("H production imports no experiment", "experiments" not in production_source)
check("H production executes no subprocess", "subprocess" not in production_source)
check("H clean phase precedes production import",
      "from . import route_cell_naturality as public"
      not in review_source.split("def review_public_artifacts", 1)[0])
check("H document names choice dependence", "choice-dependent" in document)
check("H document names translated anchor", "translated anchor" in document)
check("H document points to Work 176", "Work 176" in document)
check("H no predecessor experiment replay",
      report.predecessor_experiment_replay_count == 0)


section("I. Focused mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), start=1):
    attack(f"I production rejects attack {index}", rejected)
for index, rejected in enumerate(review.focused_attacks(combined), start=1):
    attack(f"I review rejects attack {index}", rejected)
attack("I rejects corrupted report seal",
       not work.verify_work175_route_cell_naturality_report(
           of._seal(replace(report, positive_naturality_family_count=4))))


section("J. Release summary")
check("J all focused attacks rejected", ATTACK_PASS == 23, ATTACK_PASS)
check("J no check failed before summary", FAIL == 0, FAIL)
print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
raise SystemExit(1 if FAIL else 0)
