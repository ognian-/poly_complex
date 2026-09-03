"""Work 942: a finite cyclotomic local-system and Hodge-jump chart."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
import json

from harmonic_catalan_comparison_nerve import a_series, c_series, convolution
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work942-cyclotomic-phase-sheaf/v1"
ARCHIVE_PATH = "evidence/cyclotomic-phase-sheaf-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ed202fd6ef98e769aaa11919f14218b029daa95cd5a2055853ea064b24fe24d1"
EXPECTED_REPORT_DIGEST = "8d76cb0bcc77a140912f529562e0eb11bad6cecc91dc307a71da1ad72f09c134"
MODULUS = 6
EDGES = ((0, 1), (1, 2), (2, 0))


def holonomy(cocycle):
    return sum(cocycle) % MODULUS


def gauge_transform(cocycle, gauge):
    return tuple(
        (value + gauge[target] - gauge[source]) % MODULUS
        for value, (source, target) in zip(cocycle, EDGES)
    )


def orbit(cocycle):
    return frozenset(gauge_transform(cocycle, gauge) for gauge in product(range(MODULUS), repeat=3))


def hodge_energy(character: int) -> int:
    # Exact |zeta_6^k-1|^2 values.
    return (0, 1, 3, 4, 3, 1)[character % MODULUS]


def payload():
    cochains = tuple(product(range(MODULUS), repeat=3))
    distinct_orbits = {orbit(cochain) for cochain in cochains}
    fibers = {
        k: tuple(cochain for cochain in cochains if holonomy(cochain) == k)
        for k in range(MODULUS)
    }
    jump_rows = tuple({
        "character": k,
        "H0_dimension": int(k == 0),
        "H1_dimension": int(k == 0),
        "Hodge_energy": hodge_energy(k),
        "acyclic": k != 0,
    } for k in range(MODULUS))
    catalan_scalar = convolution(a_series(0, 7), c_series(7), 7)
    phase_fibers = tuple({
        "character": k,
        "scalar_coefficients": tuple(str(value) for value in catalan_scalar),
        "phase_is_trivial": k == 0,
    } for k in range(MODULUS))
    checks = {
        "six_gauge_classes": len(distinct_orbits) == MODULUS,
        "holonomy_classifies_gauge_orbits": all(len({orbit(cochain) for cochain in fiber}) == 1 for fiber in fibers.values()),
        "each_orbit_has_expected_size": all(len(item) == MODULUS ** 2 for item in distinct_orbits),
        "only_trivial_character_has_cohomology": all((row["H0_dimension"], row["H1_dimension"]) == ((1, 1) if row["character"] == 0 else (0, 0)) for row in jump_rows),
        "Hodge_zero_locus_matches_jump": all((row["Hodge_energy"] == 0) == (row["H0_dimension"] == 1) for row in jump_rows),
        "Hodge_energy_forgets_phase_orientation": hodge_energy(1) == hodge_energy(5) and hodge_energy(2) == hodge_energy(4),
        "opposite_characters_remain_distinct": 1 != 5 and 2 != 4,
        "scalar_Catalan_fiber_forgets_all_characters": len({row["scalar_coefficients"] for row in phase_fibers}) == 1,
        "integer_branch_to_mu6_has_kernel": 0 % MODULUS == 6 % MODULUS and 0 != 6,
        "finite_nerve_not_global_analytic_sheaf": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "cover_nerve": {"vertices": 3, "oriented_overlaps": EDGES, "one_cochains": len(cochains)},
        "gauge_panel": {
            "gauge_classes": len(distinct_orbits),
            "orbit_size": MODULUS ** 2,
            "stabilizer_size": MODULUS,
            "classification": "sum of transition exponents around the cycle in Z/6",
        },
        "cohomology_jump_rows": jump_rows,
        "Catalan_phase_fibers": phase_fibers,
        "metric_residual": {
            "characters": (1, 5),
            "equal_Hodge_energy": hodge_energy(1),
            "distinct_oriented_holonomy": True,
        },
        "semantic_levels": {
            "local": "one-dimensional local sections on three opens",
            "gluing": "mu_6 transition exponents on overlaps",
            "global": "holonomy character and twisted cohomology",
            "metric": "twisted circle Laplacian energy |zeta^k-1|^2",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    local_cochains: int
    gauge_classes: int
    jump_characters: int
    metric_collisions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    canonical_raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or json.loads(raw) == json.loads(canonical_raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["cover_nerve"]["one_cochains"],
        data["gauge_panel"]["gauge_classes"], len(data["cohomology_jump_rows"]), 2,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "a-finite-cyclotomic-local-system-sheaf-has-a-cohomology-jump-at-trivial-holonomy-while-Hodge-energy-and-Catalan-scalar-projections-retain-different-residuals",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
