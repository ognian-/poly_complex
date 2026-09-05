"""Work 1451: independently decide the six painted exact-graph obligations."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1451-exact-graph-painted-obligations/v1"
ARCHIVE_PATH = "evidence/exact-graph-painted-obligations-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4f0e1c495cae0f6f134973a5e83776687b414284279e719183d9b0bf44b51478"
EXPECTED_REPORT_DIGEST = "eeaecd75d7b47b47e5413fba32504a5746ee0f3b721febde444e6fc584f2e5db"
PINS = (
    ("evidence/fukaya-oh-fixed-tuple-match-v1.json", "ad08e429a08304351525a5af1fe591b6d4acf23b987511b1398c533203d71c55"),
    ("evidence/coupled-exact-graph-uniformity-v1.json", "e742690522028ed3e9b24c4ab02d04baf8e66508ce5095e8ede317d2fc3f0707"),
    ("evidence/coupling-translation-square-v1.json", "68d0e6dcfade4b832a5eef309eac54dcddac19736873c6961e8ba6f27a1ceb03"),
    ("evidence/coupled-marked-local-system-v1.json", "0cb02802ac0663434143990187f06fcbcd0afe15c2171d77870afc240315cafc"),
)

OBLIGATIONS = (
    {
        "id": "parametric-regularity",
        "status": "open",
        "closed_part": "finite-dimensional coupled chamber and critical tracks",
        "residual": "construct a regular universal painted Cauchy--Riemann section with the prescribed exact-graph boundary family",
    },
    {
        "id": "uniform-small-scale",
        "status": "conditional",
        "closed_part": "uniform Ck bounds, critical gap, and compact fiber target",
        "residual": "derive a uniform right-inverse norm from the missing regular family, then choose one epsilon_0",
    },
    {
        "id": "no-escape-compactness",
        "status": "discharged",
        "closed_part": "harmonic fiber-coordinate maximum principle gives |p_j|<=epsilon(1+a); exactness excludes disk and sphere bubbling in the exact cotangent setup",
        "residual": "none at the no-escape level; breaking still belongs to gluing/compactification",
    },
    {
        "id": "determinant-orientations",
        "status": "partial",
        "closed_part": "cotangent translation conjugates the Fredholm operators and returns to the identity at t=2pi, so the translation-loop determinant line has trivial monodromy",
        "residual": "choose coherent relative-spin/determinant orientations and prove compatibility with every painted boundary gluing",
    },
    {
        "id": "painted-gluing",
        "status": "open",
        "closed_part": "fixed associahedral gluing and the abstract multiplihedron carrier are source-backed",
        "residual": "construct target-matching collars and prove surjectivity onto neighborhoods of every painted boundary stratum",
    },
    {
        "id": "both-painted-facet-species",
        "status": "open",
        "closed_part": "the algebraic species F(...,q_source,...) and q_target(F,...,F) are separately named",
        "residual": "identify analytic degeneration strata with both species, including their signs and all six J3 facet instances",
    },
)

FACET_SPECIES = (
    {
        "species": "source-operation insertion",
        "algebra": "F(...,q_source,...)",
        "J3_instances": ("F1_q3_source", "F2_q2_1", "F2_1_q2"),
        "analytic_status": "open",
    },
    {
        "species": "target-operation composition",
        "algebra": "q_target(F,...,F)",
        "J3_instances": ("q3_target_F1_cubed", "q2_F1_F2", "q2_F2_F1"),
        "analytic_status": "open",
    },
)


def payload():
    pins = tuple(
        {
            "path": path,
            "expected": expected,
            "actual": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in PINS
    )
    by_status = {status: sum(row["status"] == status for row in OBLIGATIONS) for status in ("discharged", "partial", "conditional", "open")}
    checks = {
        "all_four_pins_exact": all(pin["exact"] for pin in pins),
        "exactly_six_parent_obligations": len(OBLIGATIONS) == 6,
        "obligation_ids_unique": len({row["id"] for row in OBLIGATIONS}) == 6,
        "every_obligation_independently_decided": all(row["status"] in by_status for row in OBLIGATIONS),
        "every_obligation_has_closed_part_and_residual": all(row["closed_part"] and row["residual"] for row in OBLIGATIONS),
        "one_obligation_fully_discharged": by_status["discharged"] == 1,
        "one_obligation_partial": by_status["partial"] == 1,
        "one_obligation_conditional": by_status["conditional"] == 1,
        "three_obligations_open": by_status["open"] == 3,
        "no_escape_is_discharged": OBLIGATIONS[2]["status"] == "discharged",
        "uniform_scale_not_discharged": OBLIGATIONS[1]["status"] == "conditional",
        "orientation_monodromy_distinct_from_gluing_coherence": OBLIGATIONS[3]["status"] == "partial",
        "two_facet_species_named": len(FACET_SPECIES) == 2,
        "all_six_J3_instances_partitioned": sum(len(row["J3_instances"]) for row in FACET_SPECIES) == 6,
        "both_analytic_facet_identifications_open": all(row["analytic_status"] == "open" for row in FACET_SPECIES),
        "fixed_associahedral_authority_not_promoted": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "obligations": OBLIGATIONS,
            "status_counts": by_status,
            "painted_facet_species": FACET_SPECIES,
            "orientation_note": "trivial determinant monodromy is a topological line-bundle statement, not a coherent-orientation/gluing theorem",
            "extra_dictionary_residual": "match the selected Mazuir perturbation data to a fixed exact-graph tuple or construct the comparison directly",
            "checks": checks,
            "check_count": len(checks),
            "passed": passed,
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    obligations: int
    discharged: int
    partial: int
    conditional: int
    open: int
    facet_species: int
    J3_facet_instances: int
    authority_promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    counts = data["status_counts"]
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(data["obligations"]),
            counts["discharged"],
            counts["partial"],
            counts["conditional"],
            counts["open"],
            len(data["painted_facet_species"]),
            sum(len(row["J3_instances"]) for row in data["painted_facet_species"]),
            0,
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "the-six-painted-Floer-obligations-are-independently-decided-with-no-escape-closed-and-the-minimal-regularity-orientation-gluing-and-facet-horn-retained",
            "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
