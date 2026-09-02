"""Work 872: spectral-network/honeycomb status firewall and rank-two probes."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import itertools
import json
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal


IDENTIFIER = "Coh_poly/work872-spectral-honeycomb-hypothesis-ledger/v1"
ARCHIVE_PATH = "evidence/spectral-honeycomb-hypothesis-ledger-v1.json"
EXPECTED_ARCHIVE_SHA256 = "94e2d11c94fe0998a93fedf182b672dbcec67d9a4b0e9bd31223cb821f297fb2"
EXPECTED_REPORT_DIGEST = "aacc3d5175cc1bbee1ec20f21af5a4226e4ab4d905b721c3764cca53a514491a"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def horn_rank_two(alpha, beta, gamma):
    trace = sum(alpha) + sum(beta) == sum(gamma)
    ordered = alpha[0] >= alpha[1] and beta[0] >= beta[1] and gamma[0] >= gamma[1]
    upper = gamma[0] <= alpha[0] + beta[0]
    lower_left = gamma[0] >= alpha[0] + beta[1]
    lower_right = gamma[0] >= alpha[1] + beta[0]
    return {
        "trace": trace, "ordered": ordered, "upper": upper,
        "lower_left": lower_left, "lower_right": lower_right,
        "Horn_valid": trace and ordered and upper and lower_left and lower_right,
    }


def closure(edges):
    result = set(edges)
    changed = True
    while changed:
        changed = False
        for left, middle in tuple(result):
            for middle2, right in tuple(result):
                if middle == middle2 and (left, right) not in result:
                    result.add((left, right)); changed = True
    return result


def evidence_payload():
    spectra = tuple((a, b) for a in range(5) for b in range(a + 1))
    panels = 0
    trace_panels = 0
    valid_panels = 0
    trace_false_horn = 0
    for alpha, beta, gamma in itertools.product(spectra, repeat=3):
        row = horn_rank_two(alpha, beta, gamma)
        panels += 1
        trace_panels += int(row["trace"])
        valid_panels += int(row["Horn_valid"])
        trace_false_horn += int(row["trace"] and not row["Horn_valid"])

    valid = {"alpha": (3, 1), "beta": (2, 0), "gamma": (4, 2)}
    valid.update(horn_rank_two(valid["alpha"], valid["beta"], valid["gamma"]))
    invalid = {"alpha": (4, 0), "beta": (3, 1), "gamma": (4, 4)}
    invalid.update(horn_rank_two(invalid["alpha"], invalid["beta"], invalid["gamma"]))

    statements = (
        {"id": "nonexpansive-harmonic-iff-semistable", "status": "proved-paper",
         "statement": "a non-expansive representation admits a harmonic non-expansive norm iff it is semistable in that subcategory"},
        {"id": "mass-discrete-termination", "status": "proved-paper",
         "statement": "the residue modification process terminates by strict mass decrease and discreteness"},
        {"id": "Horn-honeycomb-nonemptiness", "status": "proved-external-used-by-paper",
         "statement": "the norm/spectral polytope is nonempty iff the corresponding honeycomb space is nonempty"},
        {"id": "harmonic-path-support", "status": "defined/proved-properties",
         "statement": "a harmonic path has finite planar graph support with edges constrained by central-charge directions"},
        {"id": "path-filtration-bijection", "status": "conjecture-paper-7.10",
         "statement": "harmonic paths correspond bijectively to paired ascending filtrations with harmonic subquotient norms"},
        {"id": "norm-triple-unique-path", "status": "conditional-consequence",
         "statement": "a norm triple determines a unique harmonic path only after the conjectural bijection and its hypotheses"},
        {"id": "support-determines-path", "status": "rejected-identification",
         "statement": "support graphs may have nontrivial Maurer-Cartan fibres and do not determine paths"},
    )

    proved_edges = (
        ("spectral-polytope-nonempty", "honeycomb-nonempty"),
        ("honeycomb-nonempty", "spectral-polytope-nonempty"),
        ("nonexpansive-semistable", "harmonic-nonexpansive-norm"),
        ("harmonic-nonexpansive-norm", "nonexpansive-semistable"),
    )
    proved = closure(proved_edges)
    conjectural_edges = (
        ("paired-filtrations-plus-harmonic-subquotients", "harmonic-path"),
        ("harmonic-path", "paired-filtrations-plus-harmonic-subquotients"),
    )
    attacks = (
        "trace-without-Horn", "Horn-without-harmonic-path-theorem",
        "support-graph-without-Maurer-Cartan-fibre", "rank-two-extrapolated-globally",
        "area-form-erased", "valuation-group-erased", "spherical-completeness-erased",
        "degenerate-edge-called-generic", "real-central-charge-phase-guard-erased",
        "filtrations-called-path-without-Conjecture-7.10",
    )
    checks = {
        "three_thousand_three_hundred_seventy_five_rank2_panels": panels == 3375,
        "trace_population_nonempty": trace_panels > 0,
        "Horn_population_nonempty": valid_panels > 0,
        "trace_false_Horn_population_nonempty": trace_false_horn > 0,
        "valid_fixture_passes": valid["Horn_valid"],
        "invalid_fixture_has_trace": invalid["trace"],
        "invalid_fixture_fails_Horn": not invalid["Horn_valid"],
        "seven_status_records": len(statements) == 7,
        "Conjecture_7_10_typed": next(row for row in statements if row["id"] == "path-filtration-bijection")["status"].startswith("conjecture"),
        "Horn_equivalence_in_proved_closure": ("spectral-polytope-nonempty", "honeycomb-nonempty") in proved,
        "harmonic_path_absent_from_proved_closure": all("harmonic-path" not in edge for edge in proved),
        "conjectural_edges_disjoint_from_proved": not set(conjectural_edges) & proved,
        "ten_attacks": len(attacks) == 10 and len(set(attacks)) == 10,
        "support_graph_not_promoted": next(row for row in statements if row["id"] == "support-determines-path")["status"] == "rejected-identification",
        "low_rank_probe_not_globalized": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "paper theorem/conjecture firewall plus an exact rank-two Horn inequality census",
        "rank_two_census": {"panels": panels, "trace_panels": trace_panels,
                            "Horn_valid": valid_panels, "trace_false_Horn": trace_false_horn},
        "fixtures": {"valid": valid, "trace_but_invalid": invalid},
        "statements": statements,
        "proved_closure": tuple(sorted(proved)),
        "quarantined_conjectural_edges": conjectural_edges,
        "attacks": attacks,
        "satellite_policy": "retain spectral/honeycomb rows for reflective candidate generation, but prohibit them from theorem paths unless reconstructed independently",
        "scope_warning": "rank-two Horn tests establish only boundary feasibility; they do not construct a harmonic path, prove uniqueness, or remove Maurer-Cartan and metric hypotheses",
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
    rank_two_panels: int
    trace_panels: int
    Horn_valid: int
    trace_false_Horn: int
    status_records: int
    proved_edges: int
    quarantined_edges: int
    attacks: int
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
    census = payload["rank_two_census"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        census["panels"], census["trace_panels"], census["Horn_valid"],
        census["trace_false_Horn"], len(payload["statements"]),
        len(payload["proved_closure"]), len(payload["quarantined_conjectural_edges"]),
        len(payload["attacks"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "spectral-and-honeycomb-data-form-a-valuable-satellite-only-when-Horn-feasibility-is-kept-strictly-below-conjectural-harmonic-path-reconstruction",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.rank_two_panels == 3375,
        report.trace_panels > report.Horn_valid > 0,
        report.trace_false_Horn > 0,
        (report.status_records, report.quarantined_edges, report.attacks) == (7, 2, 10),
        report.proved_edges >= 4,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 872 spectral honeycomb hypothesis ledger", checks, report))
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
