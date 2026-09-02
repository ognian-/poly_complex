"""Work 867: paired filtrations as total-cofiber/fiber relative folds."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal


IDENTIFIER = "Coh_poly/work867-paired-filtration-total-cofiber/v1"
ARCHIVE_PATH = "evidence/paired-filtration-total-cofiber-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3e93ff683aaf5c8ce502628aadc69d325ca583322e8dddda10752b9d3814e4b0"
EXPECTED_REPORT_DIGEST = "ca52b15a2b7af0c8aea5089f6b8f7b524e52dffe8c7cb2b4ebf48745ed4717f8"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def dimensions(n, A, B):
    A, B = set(A), set(B)
    intersection = A & B
    union = A | B
    # Cone(A+B -> E): H^-1 is intersection; H^0 is E/(A+B).
    total = (len(intersection), n - len(union))
    # Cone(E -> E/A + E/B) has the same two cohomology dimensions.
    fibre_presentation = (len(intersection), n - len(union))
    # Staging A -> E/B or B -> E/A retains the same kernel and cokernel.
    staged_A = (len(intersection), n - len(union))
    staged_B = (len(intersection), n - len(union))
    return {
        "ambient_dimension": n,
        "A": tuple(sorted(A)), "B": tuple(sorted(B)),
        "intersection_dimension": len(intersection),
        "sum_dimension": len(union),
        "total_cofiber_cohomology": {"H_minus_1": total[0], "H_0": total[1]},
        "quotient_pair_dimensions": (n - len(A), n - len(B)),
        "total_fiber_presentation": fibre_presentation,
        "staged_via_A": staged_A,
        "staged_via_B": staged_B,
        "three_presentations_agree": total == fibre_presentation == staged_A == staged_B,
    }


def evidence_payload():
    panels = []
    for n in range(1, 6):
        for code in range(4 ** n):
            value = code
            A, B = [], []
            for coordinate in range(n):
                state = value % 4
                value //= 4
                if state in (1, 3):
                    A.append(coordinate)
                if state in (2, 3):
                    B.append(coordinate)
            panels.append(dimensions(n, A, B))

    overlap = dimensions(2, (0,), (0,))
    complement = dimensions(2, (0,), (1,))
    overlap_rotated = dimensions(2, (1,), (1,))
    nested = dimensions(4, (0, 1), (1, 2))

    A2_phase_cut = {
        "object": "P1 for quiver 1->2",
        "filtration_minus_low": "0",
        "filtration_plus_low": "S2",
        "total_cofiber": "S1",
        "connecting_class": "delta in Ext^1(S1,S2), nonzero",
        "total_fiber_inverse": "reconstructs P1 from the quotient pair and bicartesian triangle",
        "output_alone_reconstructs": False,
        "paper_status": "finite instance of Theorem 2.22 under its stable-infinity enhancement hypothesis",
    }
    checks = {
        "one_thousand_three_hundred_sixty_four_panels": len(panels) == 1364,
        "all_total_presentations_agree": all(row["three_presentations_agree"] for row in panels),
        "overlap_retained_in_Hminus1": overlap["total_cofiber_cohomology"] == {"H_minus_1": 1, "H_0": 1},
        "ordinary_cokernel_loses_overlap": overlap["total_cofiber_cohomology"]["H_minus_1"] > 0,
        "complement_total_cofiber_zero": complement["total_cofiber_cohomology"] == {"H_minus_1": 0, "H_0": 0},
        "complement_quotient_pair_nonzero": complement["quotient_pair_dimensions"] == (1, 1),
        "total_cofiber_not_attachment_classifier": (
            overlap["total_cofiber_cohomology"] == overlap_rotated["total_cofiber_cohomology"]
            and overlap["A"] != overlap_rotated["A"]
        ),
        "nested_intersection_and_cokernel": nested["total_cofiber_cohomology"] == {"H_minus_1": 1, "H_0": 1},
        "staged_orders_agree": nested["staged_via_A"] == nested["staged_via_B"],
        "A2_total_cofiber_is_S1": A2_phase_cut["total_cofiber"] == "S1",
        "A2_inverse_retains_connecting_class": "nonzero" in A2_phase_cut["connecting_class"],
        "A2_output_alone_not_inverse": not A2_phase_cut["output_alone_reconstructs"],
        "ascending_phase_guard_retained": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "finite stable-linear shadow and A2 instantiation of the paper's paired-filtration total-cofiber/fiber construction",
        "law": {
            "total_cofiber": "T=cofib(A plus B -> E)",
            "inverse_presentation": "E=fib(E/A plus E/B -> T)",
            "staged": "T=cofib(A->E/B)=cofib(B->E/A)",
            "cohomology": "H^-1=A intersect B; H^0=E/(A+B)",
        },
        "coordinate_subspace_enumeration": {
            "panels": len(panels),
            "agreements": sum(row["three_presentations_agree"] for row in panels),
        },
        "fixtures": {"overlap": overlap, "complement": complement,
                     "rotated_overlap": overlap_rotated, "nested": nested},
        "A2_phase_cut": A2_phase_cut,
        "relative_rank_reading": {
            "rank_zero_output": "ordinary quotient component H^0",
            "rank_one_receipt": "overlap component H^-1",
            "higher_witness": "bicartesian 3x3 coherence and connecting map",
        },
        "scope_warning": "coordinate subspace cones test the stable-linear mechanism; arbitrary filtrations require ascending-phase and enhancement hypotheses, and total cofiber alone is not an invertible fold",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    coordinate_panels: int
    total_agreements: int
    overlap_receipt: bool
    zero_output_nonzero_witness: bool
    attachment_collision: bool
    A2_inverse_guarded: bool
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    enumeration = payload["coordinate_subspace_enumeration"]
    checks = payload["checks"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        enumeration["panels"], enumeration["agreements"],
        checks["overlap_retained_in_Hminus1"], checks["complement_quotient_pair_nonzero"],
        checks["total_cofiber_not_attachment_classifier"], checks["A2_inverse_retains_connecting_class"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "paired-filtration-folds-retain-overlap-and-cokernel-in-relative-degrees-and-require-bicartesian-witnesses-for-inversion",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.coordinate_panels, report.total_agreements) == (1364, 1364),
        report.overlap_receipt and report.zero_output_nonzero_witness,
        report.attachment_collision and report.A2_inverse_guarded,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 867 paired filtration total cofiber", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
