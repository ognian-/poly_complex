#!/usr/bin/env python3
"""Experiment 205: Work-190 symbolic Map_N lift release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp205 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import symbolic_map_n_lift as work  # noqa: E402


ROOT_COMMIT = "0fc78fc"
EXPECTED_SOURCE_HASH = "21933231968aad9a45bceb782f1a4d21d6ee6857cc6f09f5c848722b4fad546c"
EXPECTED_SCOPE = {
    "apoly/symbolic_map_n_lift.py",
    "experiments/exp205_symbolic_map_n_lift.py",
    "work-190.md",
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


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS, FAIL
    if condition is True:
        ATTACK_PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def git(*args: str) -> str:
    return subprocess.run(("git", *args), cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout.strip()


report = work.build_work190_symbolic_map_n_lift_report()

section("A. Frozen Map_N surface")
source_hash = hashlib.sha256(
    (ROOT / "apoly/symbolic_map_n_lift.py").read_bytes()
).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A report verifies", work.verify_work190_symbolic_map_n_lift_report(report))
check("A identifier exact", report.identifier == work.WORK190_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A four narrow pins", len(report.source_pins) == 4)

section("B. Three symbolic schemas")
factor_schema, eml_schema, triangle_schema = work.map_n_schemas()
check("B schemas reconstruct literally", (factor_schema, eml_schema,
      triangle_schema) == report.schemas)
check("B sectors exact", tuple(row.sector for row in report.schemas) == (
    "factor-normalization", "guarded-safe-real-eml",
    "nonboolean-integral-comparison",
))
check("B factor has one local event", factor_schema.local_event_tokens == ("normalize",))
check("B EML dependencies retained", eml_schema.local_dependencies == (
    ("uL", "z"), ("uR", "z"),
))
check("B EML guards retained", len(eml_schema.local_guard_tokens) == 3)
check("B triangle dependency retained", triangle_schema.local_dependencies
      == (("e27", "e45"),))
check("B triangle native ranks", triangle_schema.local_native_chain_ranks == (3, 3, 1))
check("B triangle subdivided ranks", triangle_schema.local_subdivided_chain_ranks
      == (4, 6, 3))
check("B every schema states exclusions", all(row.excluded_global_claims
                                               for row in report.schemas))

section("C. Finite observation and laziness")
check("C twelve observations", len(report.observations) == 12)
check("C common request sizes", tuple(row.ambient_size
      for row in report.observations[:4]) == (0, 1, 7, 10 ** 12))
check("C common observed counts", tuple(row.observed_count
      for row in report.observations[:4]) == (0, 1, 3, 3))
check("C trillion-index family remains virtual",
      report.maximum_virtual_ambient_size == 10 ** 12)
check("C only 21 index occurrences observed", report.observed_index_occurrences == 21)
check("C only 49 indexed events materialized", report.materialized_event_token_count == 49)
check("C zero ambient enumeration", report.ambient_positions_enumerated == 0)
check("C no global family materialized", not any(row.global_family_materialized
                                                   for row in report.observations))
check("C no unobserved dependence", not any(row.result_depends_on_unobserved_indices
                                              for row in report.observations))
check("C lazy counts exact", report.lazy_materialization_exact)
check("C triangle observation ranks scale", report.observations[-1].observed_native_chain_ranks
      == (9, 9, 3) and report.observations[-1].observed_subdivided_chain_ranks
      == (12, 18, 9))

section("D. Factor Map_N")
factor = report.factor
check("D exhaustive through N=4", factor.exhaustive_max_n == 4)
check("D 2128 schedule checks", factor.schedule_checks == 2128)
check("D schedule independent", factor.schedule_failures == 0)
check("D 2128 reindex checks", factor.reindex_checks == 2128)
check("D reindex natural", factor.reindex_failures == 0)
check("D 820 translated-section checks", factor.translated_section_checks == 820)
check("D translated sections natural", factor.translated_section_failures == 0)
check("D fixed-zero control detected", factor.fixed_zero_wrong_control_detections == 780)
check("D finite observations exact", factor.finite_observation_checks == 547
      and factor.finite_observation_failures == 0)
check("D no arbitrary factor bases", not factor.factor_base_geometry_lifted)
check("D no arbitrary polynomial release", not factor.polynomial_release_lifted)

section("E. Guarded EML Map_N")
eml = report.eml
check("E schedule enumeration through N=2", eml.exhaustive_schedule_max_n == 2)
check("E 83 legal schedule shapes", eml.expanded_legal_schedule_count == 83)
check("E 727 guarded schedule checks", eml.expanded_schedule_checks == 727)
check("E schedule endpoints exact", eml.expanded_schedule_failures == 0)
check("E 4338 guard checks", eml.guard_checks == 4338)
check("E no guard failure", eml.guard_failures == 0)
check("E 40 sharing comparisons", eml.sharing_terminal_checks == 40)
check("E sharing terminals agree", eml.sharing_terminal_failures == 0)
check("E 184 reindex checks", eml.reindex_checks == 184)
check("E EML reindex natural", eml.reindex_failures == 0)
check("E unsafe right controls rejected", (eml.unsafe_right_controls,
      eml.unsafe_right_rejections) == (2, 2))
check("E sharing reduces 3 events to 2", (eml.expanded_events_per_index,
      eml.shared_events_per_index) == (3, 2))
check("E fold surjective noninjective", eml.sharing_pointwise_surjective
      and not eml.sharing_pointwise_injective)
check("E not a geometric isomorphism", not eml.sharing_geometric_isomorphism)
check("E no branch semantics invented", not eml.branch_semantics_lifted)

section("F. Non-Boolean triangle Map_N")
triangle = report.triangle
check("F schedule enumeration through N=4", triangle.exhaustive_schedule_max_n == 4)
check("F 2618 legal two-step schedules", triangle.left_legal_schedule_count == 2618)
check("F 34 direct-route schedules", triangle.right_legal_schedule_count == 34)
check("F 2652 route endpoint checks", triangle.route_endpoint_checks == 2652)
check("F no route endpoint failure", triangle.route_endpoint_failures == 0)
check("F 154 reindex checks", triangle.reindex_checks == 154)
check("F triangle reindex natural", triangle.reindex_failures == 0)
check("F 75 integral block checks", triangle.integral_block_checks == 75)
check("F direct-sum boundaries exact", triangle.integral_block_failures == 0)
check("F no cross-index incidence", triangle.cross_index_incidence_count == 0)
check("F radial cancellation pointwise", triangle.radial_cancellation_failures == 0)
check("F no interactions invented", not triangle.interacting_family_claimed)
check("F not cubical within index", not triangle.cubical_within_index_claimed)
check("F no metric lifted", not triangle.metric_lifted)

section("G. Schedule and promotion boundary")
schedules = report.schedules
check("G factor has no illegal order", schedules.factor_illegal_schedule_count == 0)
check("G EML dependency violation rejected", schedules.eml_dependency_violation_rejected)
check("G triangle dependency violation rejected",
      schedules.triangle_dependency_violation_rejected)
check("G no arbitrary schedule claim", not schedules.arbitrary_permutation_claimed)
check("G schedule tokens survive semantics",
      not schedules.equal_semantics_erases_schedule_tokens)
check("G six candidate shared laws", len(report.surviving_shared_laws) == 6)
check("G eight nonclaims", len(report.nonclaims) == 8)

section("H. Focused mutation rejection")
for label, rejected in work.focused_attacks(report):
    attack(f"H rejects {label}", rejected)
attack("H corrupt seal rejected", not work.verify_work190_symbolic_map_n_lift_report(
    replace(report, digest="0" * 64), check_files=False,
))

section("I. Lineage and scope")
check("I rooted at Work 189", subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("I exact Work-190 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("I Work report present", (ROOT / "work-190.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
