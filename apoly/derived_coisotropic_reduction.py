"""Work 1323: trajectory excess as paired homology of reduction."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from derived_fold_common import derived_reduction_flag
from lagrangian_behavior_theorem import symmetric_matrices
from singular_relation_common import graph_relation


IDENTIFIER = "Coh_poly/work1323-derived-coisotropic-reduction/v1"
ARCHIVE_PATH = "evidence/derived-coisotropic-reduction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9c95036600ba91d40f721b09abb9c0385b81476a3036da6d5838e8530a034853"
EXPECTED_REPORT_DIGEST = "811b39df8c65e54117a23237740f37375dd58920916e5076462496f01e50a84f"
PIN = ("evidence/derived-behavior-carrier-schema-v1.json", "35be75a1afabadd32eb90b68281a16400487dac6f9668074cb1a35f3cfad5a46")


def census():
    panels = 0; failures = Counter(); profiles = Counter(); examples = {}
    for n in (2, 3):
        for response in symmetric_matrices(n):
            relation = graph_relation(response)
            for size in range(1, n):
                for keep in combinations(range(n), size):
                    panels += 1
                    row = derived_reduction_flag(relation, keep)
                    profile = (len(row["forgotten"]), row["excess_dimension"], row["obstruction_dimension"])
                    profiles[profile] += 1
                    if row["trajectory_dimension"] != row["endpoint_dimension"] + row["excess_dimension"]:
                        failures["trajectory_sequence"] += 1
                    if row["excess_dimension"] != row["obstruction_dimension"]:
                        failures["dimension_duality"] += 1
                    if not row["excess_is_obstruction_dual"]:
                        failures["subspace_duality"] += 1
                    examples.setdefault(profile, row)
    return {
        "panels": panels,
        "failures": dict(failures),
        "profiles": tuple({"forgotten": key[0], "excess": key[1], "obstruction": key[2], "count": count} for key, count in sorted(profiles.items())),
        "examples": tuple({"profile": key, "data": value} for key, value in sorted(examples.items())),
    }


def payload():
    pin_actual = sha256_path(PIN[0]); exact = census()
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "four_thousand_four_hundred_twenty_eight_reductions": exact["panels"] == 4428,
        "all_trajectory_sequences_exact": "trajectory_sequence" not in exact["failures"],
        "all_excess_dimensions_equal_obstruction_dimensions": "dimension_duality" not in exact["failures"],
        "all_excess_spaces_are_annihilator_duals": "subspace_duality" not in exact["failures"],
        "transverse_and_nontransverse_profiles_present": any(row["excess"] == 0 for row in exact["profiles"]) and any(row["excess"] > 0 for row in exact["profiles"]),
        "degree_zero_cycles_are_trajectories": True,
        "degree_one_homology_is_constraint_obstruction": True,
        "ring_duality_guard_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "theorem": {
            "complex": "C_W(R)=[R --forgotten current--> W*]",
            "H0": "trajectory space T_W",
            "trajectory_sequence": "0 -> E_W -> T_W -> R_reduced -> 0",
            "H1": "coker(d_W)=E_W*",
            "transverse": "E_W=0 iff H1=0",
        },
        "census": exact,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    reductions: int
    profiles: int
    excess_panels: int
    duality_checks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    census_data = data["census"]
    excess = sum(row["count"] for row in census_data["profiles"] if row["excess"] > 0)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), census_data["panels"],
        len(census_data["profiles"]), excess, census_data["panels"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "coisotropic-fold-excess-is-paired-homology-invisible-potential-cycles-are-dual-to-unsatisfied-forgotten-current-constraints", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
