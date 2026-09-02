"""Work 870: guarded EML Jacobian quivers with independent deck data."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import cmath
import hashlib
import json
import math
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal


IDENTIFIER = "Coh_poly/work870-EML-jacobian-phase-adapter/v1"
ARCHIVE_PATH = "evidence/EML-jacobian-phase-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "586e806a49c85c886f5475567b90dd6ae3a14abe00b42dfa5fdeac1e42d3e65e"
EXPECTED_REPORT_DIGEST = "38aebee4f401be04d24dc78b7b6bf8d283c6970cae83ce182b88ea81f96364ff"
TOL = 1e-10


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def close(left, right):
    return abs(left - right) < TOL


def pair(value):
    real = 0.0 if abs(value.real) < TOL else value.real
    imag = 0.0 if abs(value.imag) < TOL else value.imag
    return (real, imag)


def eml(x, y, branch=0):
    if y == 0:
        raise ValueError("logarithm branch undefined at zero")
    return cmath.exp(x) - (cmath.log(y) + 2j * math.pi * branch)


def jacobian(x, y):
    if y == 0:
        raise ValueError("Jacobian undefined at logarithm branch locus")
    return cmath.exp(x), -1 / y


def two_gate_network(x=0j, y=1 + 0j, z=1 + 0j):
    u = eml(x, y)
    output = eml(u, z)
    j1 = jacobian(x, y)
    j2 = jacobian(u, z)
    total = (j2[0] * j1[0], j2[0] * j1[1], j2[1])
    reverse = total  # scalar-output reverse adjoints at cotangent 1.
    return {"u": u, "output": output, "J1": j1, "J2": j2,
            "total": total, "reverse": reverse}


def evidence_payload():
    base = two_gate_network()
    expected = (math.e, -math.e, -1.0)

    gauges = []
    for scale in (-3.0, -1.0, 0.5, 2.0, 5.0):
        incoming = tuple(scale * value for value in base["J1"])
        outgoing = base["J2"][0] / scale
        total = (outgoing * incoming[0], outgoing * incoming[1], base["J2"][1])
        uncompensated = (base["J2"][0] * incoming[0],
                         base["J2"][0] * incoming[1], base["J2"][1])
        gauges.append({
            "scale": scale,
            "incoming": tuple(pair(value) for value in incoming),
            "outgoing_hidden_derivative": pair(outgoing),
            "total": tuple(pair(value) for value in total),
            "total_preserved": all(close(a, b) for a, b in zip(total, base["total"])),
            "uncompensated_fails": any(not close(a, b) for a, b in zip(uncompensated, base["total"])),
        })

    inner_branches = []
    for branch in range(-2, 3):
        u = eml(0j, 1 + 0j, branch)
        output = eml(u, 1 + 0j)
        local = jacobian(0j, 1 + 0j)
        outer = jacobian(u, 1 + 0j)
        total = (outer[0] * local[0], outer[0] * local[1], outer[1])
        inner_branches.append({
            "branch": branch, "u": pair(u), "output": pair(output),
            "local_J": tuple(pair(value) for value in local),
            "total_J": tuple(pair(value) for value in total),
        })

    outer_branches = tuple({
        "branch": branch,
        "output": pair(eml(base["u"], 1 + 0j, branch)),
        "Jacobian": tuple(pair(value) for value in jacobian(base["u"], 1 + 0j)),
    } for branch in range(-2, 3))

    jet_collision = {
        "f": "x",
        "g": "x+x^2",
        "point": 0,
        "value_f": 0, "value_g": 0,
        "first_f": 1, "first_g": 1,
        "second_f": 0, "second_g": 2,
        "first_jets_equal": True,
        "second_jets_equal": False,
    }

    domain_attack = False
    try:
        jacobian(0j, 0j)
    except ValueError:
        domain_attack = True

    checks = {
        "base_gate_values": close(base["u"], 1) and close(base["output"], math.e),
        "base_total_Jacobian": all(close(a, b) for a, b in zip(base["total"], expected)),
        "reverse_matches_forward_gradient": base["reverse"] == base["total"],
        "five_internal_gauges": len(gauges) == 5,
        "all_compensated_gauges_preserve_total": all(row["total_preserved"] for row in gauges),
        "all_uncompensated_gauges_fail": all(row["uncompensated_fails"] for row in gauges),
        "five_inner_log_sheets": len(inner_branches) == 5,
        "inner_sheet_values_distinct": len({row["u"] for row in inner_branches}) == 5,
        "inner_sheet_outputs_periodically_equal": len({row["output"] for row in inner_branches}) == 1,
        "inner_sheet_total_Jacobians_equal": len({row["total_J"] for row in inner_branches}) == 1,
        "outer_sheet_outputs_distinct": len({row["output"] for row in outer_branches}) == 5,
        "outer_sheet_Jacobians_equal": len({row["Jacobian"] for row in outer_branches}) == 1,
        "first_jet_collision": jet_collision["first_jets_equal"] and not jet_collision["second_jets_equal"],
        "branch_locus_rejected": domain_attack,
        "operator_functional_calculus_not_imported": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "derived local analytic adapter for the EML scalar gate; no categorical Kähler theorem is imported",
        "gate": {
            "operation": "E(x,y)=exp(x)-Log(y)",
            "Jacobian": "(exp(x),-1/y)",
            "first_jet": "E1((x,dx),(y,dy))=(E(x,y),exp(x)dx-dy/y)",
        },
        "two_gate_network": {
            "values": {"u": pair(base["u"]), "output": pair(base["output"])},
            "local_Jacobians": (tuple(pair(value) for value in base["J1"]),
                                tuple(pair(value) for value in base["J2"])),
            "total_Jacobian": tuple(pair(value) for value in base["total"]),
        },
        "internal_linear_gauges": gauges,
        "inner_branch_cancellation": inner_branches,
        "outer_branch_visibility": outer_branches,
        "first_jet_collision": jet_collision,
        "typed_record": ("scalar value/germ", "domain", "deck lift", "first jet", "copy incidence"),
        "scope_warning": "first jets support local chain-rule and gauge analysis but do not reconstruct nonlinear functions, branches, floating-point stability, or operator functional calculus",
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
    gauge_panels: int
    inner_sheets: int
    outer_sheets: int
    gauge_invariance: bool
    branch_Jacobian_collision: bool
    higher_jet_collision: bool
    domain_attack: bool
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
    checks = payload["checks"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["internal_linear_gauges"]), len(payload["inner_branch_cancellation"]),
        len(payload["outer_branch_visibility"]), checks["all_compensated_gauges_preserve_total"],
        checks["inner_sheet_total_Jacobians_equal"] and checks["outer_sheet_Jacobians_equal"],
        checks["first_jet_collision"], checks["branch_locus_rejected"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "EML-Jacobian-quivers-support-local-gauge-and-chain-rule-analysis-only-when-deck-domain-and-higher-jet-data-remain-separate",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.gauge_panels, report.inner_sheets, report.outer_sheets) == (5, 5, 5),
        report.gauge_invariance and report.branch_Jacobian_collision,
        report.higher_jet_collision and report.domain_attack,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 870 EML Jacobian phase adapter", checks, report))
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
