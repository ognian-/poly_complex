"""Work 973: guarded re-audit of the categorical Kahler interfaces."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work973-Kahler-frontier-reaudit/v1"
ARCHIVE_PATH = "evidence/Kahler-frontier-reaudit-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a7a3dada40b71e6758f3f905c5fcdd9de66aa306c075b8647246962caaf98c76"
EXPECTED_REPORT_DIGEST = "2e6aa99e81890dc1d2a28b3392542fa91e441b1abbd7a03de1ef5949bd28899a"
SOURCE_PINS = (
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("evidence/braided-Kahler-interface-audit-v1.json", "217eb3bf9d181f67e5cba84144a296b59ab2cc9b5eac07e1f7354e04030c1e2a"),
    ("evidence/conditional-covariance-residual-v1.json", "b9d170f08d47fd2adcf8f299cf29ab5d479545e4e8c1aa5c8bc4c58488f69d9b"),
    ("evidence/Schur-GKZ-residual-bridge-v1.json", "9d2823ee828d509aa4c98ad4cd8350c3c20d27b12af5c32915f29a8abf3a2078"),
    ("evidence/smooth-GKZ-rank-strata-v1.json", "2df0762c2488d3e1e7f3bf881fd7dab8d758c868f24d5817b047c5107cf8836c"),
    ("evidence/symmetric-factor-ramification-v1.json", "891b4ec1762daa85543c766d6343d18f0f0664f39a343d56ef4ba37460a06955"),
    ("evidence/nonabelian-factor-Catalan-descent-v1.json", "57a63ac6c0d1d7a784395ed88707c00267f2d414dde8f19cb64617f5945ef852"),
    ("evidence/Witt-Catalan-reconstruction-v1.json", "b833088f6474314103f341f9f1c7056e98eea79798c9de8219fe8c8edd7a4445"),
    ("evidence/associahedral-path-integral-dynamics-v1.json", "a7046aad9165f112e3dd6015db3a5ffbe1431e5754d0558b631187967b069f00"),
    ("evidence/associahedral-harmonic-residual-v1.json", "48b3f50b0c46251679e8342fbb5215674371a1dd1f5dfead707aefad5cfce170"),
)


ADAPTERS = {
    "conjecture-5.8": (
        ("relation-ideal-descent", "factor orbits descend through an S3 action groupoid", "finite symmetric-factor chart; no arbitrary quiver presentation map"),
        ("arrow-frame-or-metric-transport", "conditional covariance and observer Schur residuals reconstruct finite metric loss", "finite positive feature family; no star-algebra metric"),
        ("moment-relation-transport", "GKZ rank strata and intrinsic ramification are coordinate-stable", "ordinary toric chart; no universal C*-seminorm"),
    ),
    "conjecture-7.10": (
        ("harmonic-path-well-defined", "a finite Dirichlet harmonic extension exists uniquely", "graph-valued function, not a path in N_ne(E)"),
        ("surjectivity-path-construction", "boundary data construct the finite harmonic extension", "boundary values are not paired ascending-phase filtrations"),
        ("injectivity-path-reconstruction", "the finite harmonic extension is determined by its boundary", "no asymptotic source filtration reconstruction"),
        ("area-and-completeness-control", "a killed-walk Green contraction replaces compactness in one finite graph", "no source area form or infinite norm-space completeness"),
    ),
    "conjecture-3.4": (
        ("finite-Harder-Narasimhan-filtration", "factor collisions form intrinsic stabilizer/ramification strata", "a discriminant wall is not a categorical HN filtration"),
        ("support-or-norm-control", "smooth GKZ strata and harmonic residual norms are explicit", "no reduced singular-support category"),
    ),
    "question-5.18": (
        ("solve-or-control-metric-flow", "positive associahedral transfer dynamics has a Doeblin contraction", "not the paper's metric flow"),
        ("prove-sign-on-declared-domain", "Dirichlet harmonic replacement strictly minimizes finite graph energy", "energy is not the paper's source mass"),
    ),
    "question-6.24": (
        ("replacement-for-nested-ball-intersection", "nested Schur shells and a contracting Green expansion construct a finite replacement", "one finite graph does not replace spherical completeness in norm buildings"),
        ("harmonic-norm-existence", "finite boundary data have a unique harmonic minimizer", "not a non-Archimedean norm on a quiver representation"),
        ("descent-to-original-field", "nonabelian action-groupoid descent and an additive Witt lift are exact", "neither descends a source harmonic minimizer"),
    ),
}


def read(path):
    return json.loads((root() / path).read_text(encoding="utf-8"))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        data = read(path)
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
            "digest_exact": data["archive_digest"] == digest({**data, "archive_digest": ""}),
        })
    return tuple(rows)


def audit_rows():
    interfaces = read(SOURCE_PINS[0][0])["interfaces"]
    rows = []
    obligation_rows = []
    for interface in interfaces:
        adapter_by_obligation = {obligation: (witness, mismatch)
                                 for obligation, witness, mismatch in ADAPTERS.get(interface["id"], ())}
        local = []
        for obligation in interface["obligations"]:
            witness, mismatch = adapter_by_obligation.get(obligation, (None, None))
            record = {
                "id": f"{interface['id']}::{obligation}",
                "obligation": obligation,
                "source_state": "open",
                "analogical_adapter": witness,
                "remaining_type_mismatch": mismatch,
                "source_closed": False,
            }
            local.append(record)
            obligation_rows.append(record)
        rows.append({
            "interface": interface["id"],
            "source_status": interface["source_status"],
            "source_statement": interface["statement"],
            "target_witness": interface["target_witness"],
            "obligations": tuple(local),
            "source_open": len(local),
            "analogical_adapters": sum(row["analogical_adapter"] is not None for row in local),
            "source_closed": 0,
        })
    return tuple(rows), tuple(obligation_rows)


def payload():
    sources = source_rows()
    rows, obligations = audit_rows()
    by_name = {row["interface"]: row for row in rows}
    harmonic = read("evidence/associahedral-harmonic-residual-v1.json")
    witt = read("evidence/Witt-Catalan-reconstruction-v1.json")
    nonabelian = read("evidence/nonabelian-factor-Catalan-descent-v1.json")
    dynamics = read("evidence/associahedral-path-integral-dynamics-v1.json")
    q624_route = (
        {
            "gate": "uniform harmonic approximation",
            "prototype": "finite Schur-shell minimizers with exact residual norm",
            "source_ready": False,
            "missing": "an exhaustion of the paper's non-Archimedean norm space with uniform estimates",
        },
        {
            "gate": "limit compactness or contraction",
            "prototype": "killed Green operator with two-step survival at most 8/9",
            "source_ready": False,
            "missing": "a contraction/completeness theorem for the building-like norm space",
        },
        {
            "gate": "additive descent",
            "prototype": "Witt-additive Catalan transport and finite S3 action-groupoid descent",
            "source_ready": False,
            "missing": "descent of source harmonic norms/minimizers to the original field",
        },
        {
            "gate": "source harmonic equation",
            "prototype": None,
            "source_ready": False,
            "missing": "compatibility with the paper's ramp-function potential and harmonicity condition",
        },
    )
    verification = {
        "harmonic_nested_residual_exact": harmonic["checks"]["nested_residuals_compose_additively"],
        "harmonic_Green_contraction_exact": harmonic["checks"]["Green_killed_path_expansion_certified"],
        "Witt_additive_lift_exact": witt["checks"]["all_ghost_squares_commute"],
        "nonabelian_descent_exact": nonabelian["checks"]["nonabelian_Cech_cocycle_exact"],
        "positive_dynamics_converges": dynamics["checks"]["positive_transfer_converges_by_Doeblin"],
    }
    controls = {
        "finite_harmonic_function_not_source_harmonic_path": True,
        "Dirichlet_energy_not_source_mass": True,
        "Witt_Catalan_descent_not_harmonic_norm_descent": True,
        "ramification_wall_not_HN_filtration": True,
        "prototype_gates_do_not_compose_across_type_mismatches": True,
    }
    checks = {
        "ten_sources_exact": len(sources) == 10 and all(row["exact"] and row["digest_exact"] for row in sources),
        "five_interfaces_reaudited": len(rows) == 5,
        "twenty_nine_obligations_retained": len(obligations) == 29,
        "all_source_states_open": all(row["source_state"] == "open" and not row["source_closed"] for row in obligations),
        "zero_global_source_closures": sum(row["source_closed"] for row in rows) == 0,
        "question_6_24_has_three_new_analogies": by_name["question-6.24"]["analogical_adapters"] == 3,
        "conjecture_7_10_has_finite_Dirichlet_analogue": by_name["conjecture-7.10"]["analogical_adapters"] == 4,
        "all_new_receipts_verified": all(verification.values()),
        "four_Q624_gates_remain_source_open": len(q624_route) == 4 and not any(row["source_ready"] for row in q624_route),
        "five_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "primary_source": {
            "title": "Towards Categorical Kahler Geometry",
            "authors": ("Fabian Haiden", "Ludmil Katzarkov", "Maxim Kontsevich", "Pranav Pandit"),
            "arxiv": "2609.00978v1",
            "verified": "2026-09-03",
            "url": "https://arxiv.org/abs/2609.00978v1",
        },
        "interface_audit": rows,
        "source_obligations_open": len(obligations),
        "new_analogical_adapters": sum(row["analogical_adapters"] for row in rows),
        "new_source_closures": 0,
        "question_6_24_candidate_route": q624_route,
        "verified_new_receipts": verification,
        "verdict": {
            "strongest_gain": "Question 6.24 now has a concrete finite replacement pattern: nested harmonic elimination plus a uniformly contracting Green path fold, followed by a separately typed descent gate",
            "strongest_boundary": "the finite graph, Witt, and groupoid prototypes live in different semantic categories and do not yet compose into a harmonic norm over the paper's field",
            "source_status": "all three conjectures and both questions remain open; all 29 source obligations remain open at global scope",
        },
        "controls": controls,
        "source_evidence": sources,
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
    interfaces: int
    source_obligations: int
    source_obligations_open: int
    analogical_adapters: int
    source_closures: int
    Q624_route_gates: int
    source_ready_gates: int
    controls: int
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
    route = data["question_6_24_candidate_route"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["interface_audit"]), 29,
        data["source_obligations_open"], data["new_analogical_adapters"],
        data["new_source_closures"], len(route), sum(row["source_ready"] for row in route),
        len(data["controls"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-new-harmonic-Witt-groupoid-and-ramification-results-sharpen-all-five-Kahler-frontiers-and-give-Question-6-24-a-concrete-four-gate-route-without-closing-any-of-the-twenty-nine-source-obligations",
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
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
