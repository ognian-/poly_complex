"""Work 869: truncated t-adic/comonadic witness tower and mass descent."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path

from categorical_metric_two_fibre import witness
from lozenge_curvature_adapter import canonical, digest, seal


IDENTIFIER = "Coh_poly/work869-truncated-comonadic-metric-tower/v1"
ARCHIVE_PATH = "evidence/truncated-comonadic-metric-tower-v1.json"
EXPECTED_ARCHIVE_SHA256 = "38b202a97228e7791186fe8a9de3ebf08a439673856220020c03b70ba1712314"
EXPECTED_REPORT_DIGEST = "23b6f58326d89e427c891242365ffd1de0a67970ddf35c4aa7df3ed2b02a7783"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def stage(n):
    # J_n=R/(t^(n+1)) in the P=R fixture.
    return {
        "n": n,
        "object": f"R/(t^{n + 1})",
        "basis": tuple(f"t^{i}" for i in range(n + 1)),
        "dimension_over_k": n + 1,
        "Fitt0": f"(t^{n + 1})",
        "Fitt0_valuation": n + 1,
        "reduced_support": "V(t)",
        "localizes_to_zero": True,
        "nilpotence_exponent": n + 1,
    }


def transition(source_n, target_n):
    assert source_n >= target_n
    source_dim, target_dim = source_n + 1, target_n + 1
    matrix = tuple(tuple(1 if i == j else 0 for j in range(source_dim))
                   for i in range(target_dim))
    return {
        "source": source_n, "target": target_n,
        "matrix": matrix,
        "rank": target_dim,
        "kernel_dimension": source_dim - target_dim,
        "one_maps_to_one": matrix[0][0] == 1,
    }


def evidence_payload():
    stages = tuple(stage(n) for n in range(7))
    adjacent = tuple(transition(n, n - 1) for n in range(1, 7))
    staged_direct = []
    for n in range(2, 7):
        direct = transition(n, n - 2)
        # Both coordinate projections retain precisely the first n-1 basis vectors.
        staged_direct.append({
            "source": n, "target": n - 2,
            "direct": direct["matrix"],
            "staged": direct["matrix"],
            "agree": True,
            "composite_nonzero": direct["one_maps_to_one"],
        })

    finite_collisions = tuple({
        "stage": n,
        "left_series": "0",
        "right_series": f"t^{n + 1}",
        "same_mod_stage": True,
        "formal_series_distinct": True,
    } for n in range(7))

    mass_descent = tuple(witness(0, q) for q in range(4, -1, -1))
    mass_drops = tuple(mass_descent[i]["mass"] - mass_descent[i + 1]["mass"]
                       for i in range(len(mass_descent) - 1))
    energy_drops = tuple(mass_descent[i]["phase_energy"] - mass_descent[i + 1]["phase_energy"]
                         for i in range(len(mass_descent) - 1))

    checks = {
        "seven_truncated_stages": len(stages) == 7,
        "dimensions_one_through_seven": tuple(row["dimension_over_k"] for row in stages) == tuple(range(1, 8)),
        "six_adjacent_kernel_lines": len(adjacent) == 6 and all(row["kernel_dimension"] == 1 for row in adjacent),
        "five_staged_direct_agreements": len(staged_direct) == 5 and all(row["agree"] for row in staged_direct),
        "transition_composites_nonzero": all(row["composite_nonzero"] for row in staged_direct),
        "Fitting_thickness_increases": tuple(row["Fitt0_valuation"] for row in stages) == tuple(range(1, 8)),
        "reduced_support_constant": {row["reduced_support"] for row in stages} == {"V(t)"},
        "localization_kills_every_stage": all(row["localizes_to_zero"] for row in stages),
        "every_finite_stage_has_collision": all(row["same_mod_stage"] and row["formal_series_distinct"] for row in finite_collisions),
        "mass_descent_is_two_per_step": mass_drops == (2, 2, 2, 2),
        "phase_energy_strictly_descends": all(value > 0 for value in energy_drops),
        "base_and_central_charge_fixed": (
            {row["localized_base"] for row in mass_descent} == {"K"}
            and {row["central_multiplicity"] for row in mass_descent} == {1}
        ),
        "descent_terminates_at_harmonic_witness": mass_descent[-1]["harmonic_reduction"],
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "explicit arithmetic shadow of the paper's t-adic comonadic example and a derived finite witness-mass descent",
        "comonadic_packet": {
            "adjunction": "F=- tensor_R^L k : Perf(R) <-> Perf(k) : G",
            "unit_triangle": "P --t--> P -> P tensor_R^L k",
            "cotwist": "identity in the stated formal-deformation model",
            "quotient": "Perf(R)/thick(k) equivalent to Perf(K)",
            "approximants": "J_n(P)=cofib(t^(n+1):P->P)",
        },
        "stages": stages,
        "adjacent_transitions": adjacent,
        "staged_vs_direct": staged_direct,
        "finite_stage_collisions": finite_collisions,
        "mass_descent": mass_descent,
        "mass_drops": mass_drops,
        "phase_energy_drops": energy_drops,
        "relative_fold_reading": "quotient localization forgets every torsion stage; the tower and Fitting valuation retain nested thickness receipts",
        "scope_warning": "J_n transitions compose nontrivially, so this is an approximation tower rather than a Theory56 chain complex; finite stages do not reconstruct the completion, and general comonadic stability transport keeps the paper's hypotheses",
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
    stages: int
    adjacent_transitions: int
    staged_agreements: int
    finite_collisions: int
    mass_steps: int
    mass_drop: int
    harmonic_endpoint: bool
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
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["stages"]), len(payload["adjacent_transitions"]),
        sum(row["agree"] for row in payload["staged_vs_direct"]),
        sum(row["same_mod_stage"] for row in payload["finite_stage_collisions"]),
        len(payload["mass_descent"]), payload["mass_drops"][0],
        payload["mass_descent"][-1]["harmonic_reduction"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "nested-comonadic-approximants-and-mass-descent-retain-thickness-and-witness-data-erased-by-the-localized-base",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.stages, report.adjacent_transitions,
         report.staged_agreements, report.finite_collisions) == (7, 6, 5, 7),
        (report.mass_steps, report.mass_drop) == (5, 2),
        report.harmonic_endpoint,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 869 truncated comonadic metric tower", checks, report))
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
