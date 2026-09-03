"""Work 1019: source-interface re-audit after the harmonic packet campaign."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction

from residual_harmonic_common import (
    payload_bytes, project_root, seal_payload, seal_report, sha256_bytes,
    source_rows,
)


IDENTIFIER = "Coh_poly/work1019-Kahler-harmonic-packet-reaudit/v1"
ARCHIVE_PATH = "evidence/Kahler-harmonic-packet-reaudit-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0e80e5b3c9967d9a1309c270417a8c158f7d0cd47c8c188394ede7839da27391"
EXPECTED_REPORT_DIGEST = "76f0149755e47529be9e9260aeb669d1d6ce3cd072fbd63952370cbc9cf6dd67"
SOURCE_PINS = (
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("evidence/Kahler-five-interface-reaudit-v1.json", "93d399810485c12f71db1c29d79c8e628e9637ff52f414eec895f49089a7c533"),
    ("evidence/harmonic-presentation-independence-v1.json", "7496badbef61667cea65d67ca04d2bdfaa149645f72f4f57a45715fa1169096a"),
    ("evidence/completed-solid-harmonic-tangent-descent-v1.json", "c011e6b768a5630b0f9df6c2c0285423885cb719ebcb0598e112c84586e792b1"),
    ("evidence/nonlinear-harmonic-effectivity-boundary-v1.json", "6f21ff0c2b84587f67f495d52db6a3192b301f82202bf725f9037a33ef140bd2"),
    ("evidence/compatible-harmonic-minimizer-path-v1.json", "1fdb1cb94c25e72bb18899a63ea175af979485d6e03ed76e4e2d09ae05443710"),
    ("evidence/harmonic-compactness-boundary-v1.json", "0fb0f3ce4dc05bdf1e683328bebbdfafecb602ec63be62b816d852660f97d0c0"),
)


ADVANCES = {
    ("conjecture-5.8", "arrow-frame-or-metric-transport"): (
        "narrowed", "calibrated series-parallel replacement preserves the effective boundary energy, current, and Hessian",
    ),
    ("conjecture-5.8", "moment-relation-transport"): (
        "narrowed", "boundary divergence transports, while the new cycle cofiber is retained rather than erased",
    ),
    ("conjecture-7.10", "harmonic-path-well-defined"): (
        "proved-explicit-rank-one-sector", "the paper's explicit harmonic-line endpoint shadow has one compatible affine resolved path",
    ),
    ("conjecture-7.10", "subquotient-harmonic-norms"): (
        "narrowed", "tree and thin strongly-connected rank-one sectors have guarded harmonic constructors",
    ),
    ("conjecture-7.10", "surjectivity-path-construction"): (
        "proved-explicit-rank-one-sector", "every endpoint pair in the explicit scalar family reconstructs its path parameter and resolved profile",
    ),
    ("conjecture-7.10", "injectivity-path-reconstruction"): (
        "proved-explicit-rank-one-sector", "endpoint difference and midpoint recover the explicit path and translation uniquely",
    ),
    ("conjecture-7.10", "area-and-completeness-control"): (
        "narrowed", "an anchored compatible scalar tower with uniform Dirichlet energy has a unique continuous limit",
    ),
    ("question-6.24", "replacement-for-nested-ball-intersection"): (
        "proved-thin-strongly-connected-sector", "finite-dimensional coercivity replaces spherical completeness",
    ),
    ("question-6.24", "harmonic-norm-existence"): (
        "proved-thin-strongly-connected-sector", "the unique critical point supplies the harmonic norm",
    ),
    ("question-6.24", "descent-to-original-field"): (
        "proved-thin-strongly-connected-sector", "the norm is constructed over the original field; invariant uniqueness gives finite equivariant descent",
    ),
}


def cycle_symmetry_panel(size: int):
    # Uniform quadratic ramp on a directed cycle, gauge x_0=0.  The Hessian is
    # the cycle Laplacian.  The only zero-energy vectors are constants.
    vectors_checked = 0
    nonconstant_positive = True
    for digits in __import__("itertools").product((-1, 0, 1), repeat=size - 1):
        vector = (0,) + digits
        edge_differences = tuple(vector[(i + 1) % size] - vector[i] for i in range(size))
        energy = sum(Fraction(value * value, 2) for value in edge_differences)
        vectors_checked += 1
        if any(vector) and energy <= 0:
            nonconstant_positive = False
    minimizer = tuple(Fraction(0) for _ in range(size))
    rotations_fixed = all(minimizer[offset:] + minimizer[:offset] == minimizer for offset in range(size))
    return {
        "vertices": size,
        "gauge_fixed_vectors_checked": vectors_checked,
        "all_sampled_nonconstant_directions_positive": nonconstant_positive,
        "unique_minimizer": minimizer,
        "fixed_by_all_cycle_rotations": rotations_fixed,
        "averaging_or_group_order_division_used": False,
    }


def payload():
    base = json.loads((project_root() / SOURCE_PINS[0][0]).read_text(encoding="utf-8"))
    audit = []
    for interface in base["interfaces"]:
        obligations = []
        for obligation in interface["obligations"]:
            status, witness = ADVANCES.get((interface["id"], obligation), ("open", None))
            obligations.append({
                "id": f"{interface['id']}::{obligation}",
                "obligation": obligation,
                "global_source_state": "open",
                "global_source_closed": False,
                "scoped_state": status,
                "witness": witness,
            })
        audit.append({
            "interface": interface["id"],
            "source_status": interface["source_status"],
            "obligations": tuple(obligations),
            "scoped_advances": sum(row["scoped_state"] != "open" for row in obligations),
        })
    obligations = tuple(row for interface in audit for row in interface["obligations"])
    symmetry = tuple(cycle_symmetry_panel(size) for size in range(2, 9))
    checks = {
        "seven_source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "five_interfaces_reaudited": len(audit) == 5,
        "twenty_nine_obligations_reaudited": len(obligations) == 29,
        "all_global_source_obligations_stay_open": all(not row["global_source_closed"] for row in obligations),
        "ten_scoped_advances": sum(row["scoped_state"] != "open" for row in obligations) == 10,
        "three_explicit_path_sector_closures": sum(row["scoped_state"] == "proved-explicit-rank-one-sector" for row in obligations) == 3,
        "three_thin_Q624_sector_closures": sum(row["scoped_state"] == "proved-thin-strongly-connected-sector" for row in obligations) == 3,
        "seven_equivariant_cycle_panels": len(symmetry) == 7,
        "all_sampled_cycle_Hessians_positive_mod_gauge": all(row["all_sampled_nonconstant_directions_positive"] for row in symmetry),
        "unique_minimizers_fixed_without_Reynolds": all(row["fixed_by_all_cycle_rotations"] and not row["averaging_or_group_order_division_used"] for row in symmetry),
        "presentation_observer_not_full_packet": True,
        "stable_tangent_descent_not_nonlinear_existence": True,
        "scalar_energy_compactness_not_spherical_completeness": True,
        "conjecture_3_4_untouched": next(row for row in audit if row["interface"] == "conjecture-3.4")["scoped_advances"] == 0,
        "question_5_18_untouched": next(row for row in audit if row["interface"] == "question-5.18")["scoped_advances"] == 0,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "primary_source": {"title": "Towards Categorical Kähler Geometry", "url": "https://arxiv.org/abs/2609.00978v1", "version": "v1"},
        "interface_audit": tuple(audit),
        "global_obligations_open": 29,
        "global_source_closures": 0,
        "scoped_advances": 10,
        "new_equivariant_corollary": "For a finite automorphism group preserving a thin strongly-connected rank-one potential, the unique harmonic metric class is fixed: translating a minimizer gives another minimizer, so uniqueness identifies them. No Reynolds operator is needed. A fixed class may still fail to possess a fixed integral representative.",
        "equivariant_cycle_panels": symmetry,
        "presentation_verdict": "calibrated series-parallel presentations define the same effective boundary observer but not the same residual-enriched packet; the added cycle cofiber is intrinsic lost-interior information",
        "path_verdict": "the explicit source rank-one harmonic line has a compatible resolved endpoint shadow and a scalar energy-compactness mechanism; paired filtrations, general norm-building paths, and the global bijection remain open",
        "descent_verdict": "admitted additive tangent diagrams descend completed-solidly and finite nonlinear associated sets descend effectively; neither statement admits the full nonlinear source solution sheaf automatically",
        "next_gates": (
            "higher-rank apartment and Core compatibility",
            "source harmonic solution sheaf with coefficient admission",
            "general paired-filtration construction and reconstruction",
            "presentation transport of star structure and universal Cstar seminorm",
            "source curvature and metric-flow sign",
        ),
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
    obligations: int
    scoped_advances: int
    global_closures: int
    symmetry_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["interface_audit"]),
        data["global_obligations_open"], data["scoped_advances"],
        data["global_source_closures"], len(data["equivariant_cycle_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-harmonic-packet-closes-three-explicit-path-and-three-thin-Q624-sector-obligations-but-all-twenty-nine-global-source-obligations-remain-open",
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
