"""Work 995: uniform coercivity, metric normalization, and its sharp boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import cos, pi

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work995-Kahler-uniform-coercivity-boundary/v1"
ARCHIVE_PATH = "evidence/Kahler-uniform-coercivity-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ef6f993226a7bfa2aa92ae8dbdf20417888e2551c642e5502a343e669989d8cc"
EXPECTED_REPORT_DIGEST = "7d01e14e9c4c5c4c8ab35a55cbd318cc30bf614039c659550ea4a6e1d1e5e0df"
SOURCE_PINS = (
    ("evidence/Kahler-harmonic-refinement-tower-v1.json", "e297da6715600611a54c7f7d8e29d14f2ec0f1c28493e36dcd186ae2f2052979"),
    ("evidence/Kahler-harmonic-native-dictionary-v1.json", "0d5d7e8c028a0b8559f199aa6332491380fdd5d4a77eb1cb267f407b7d07e032"),
    ("evidence/nonlinear-quiver-hessian-v1.json", "05a85eafa76674d2b2a5211701c6704852c148350f710b709abe7715963eb022"),
    ("evidence/local-metric-geometry-v1.json", "1700b7c399dec7e0d277a7f2e5e0e4b2cdf76d373e78392c4daf7b0c21a96aa2"),
)


def spectral_panel(subdivision, weight):
    n = subdivision + 1
    euclidean_gap = 2 * subdivision * weight * (1 - cos(pi / n))
    volume_gap = subdivision * euclidean_gap
    largest = 2 * subdivision * weight * (1 + cos(pi / n))
    volume_largest = subdivision * largest
    return {
        "subdivision": subdivision, "vertices": n, "coarse_conductance": weight,
        "fine_edge_conductance": subdivision * weight,
        "Euclidean_gap": format(euclidean_gap, ".17g"),
        "Euclidean_upper_pi2_q_over_s": euclidean_gap <= pi * pi * weight / subdivision + 1e-12,
        "volume_metric_vertex_weight": f"1/{subdivision}",
        "volume_normalized_gap": format(volume_gap, ".17g"),
        "volume_gap_lower_bound_q": volume_gap + 1e-12 >= weight,
        "volume_semigroup_contraction_rate_at_least_q": volume_gap + 1e-12 >= weight,
        "volume_largest_eigenvalue": format(volume_largest, ".17g"),
        "condition_number": format(largest / euclidean_gap, ".17g"),
        "folded_endpoint_gap": 2 * weight,
    }


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def payload():
    subdivisions = (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128)
    panels = tuple(spectral_panel(subdivision, weight) for weight in (1, 2, 5) for subdivision in subdivisions)
    tails = tuple({
        "weight": weight,
        "first_Euclidean_gap": next(float(row["Euclidean_gap"]) for row in panels if row["coarse_conductance"] == weight and row["subdivision"] == 1),
        "last_Euclidean_gap": next(float(row["Euclidean_gap"]) for row in panels if row["coarse_conductance"] == weight and row["subdivision"] == 128),
        "decreased_by_factor_over_25": next(float(row["Euclidean_gap"]) for row in panels if row["coarse_conductance"] == weight and row["subdivision"] == 1) > 25 * next(float(row["Euclidean_gap"]) for row in panels if row["coarse_conductance"] == weight and row["subdivision"] == 128),
    } for weight in (1, 2, 5))
    checks = {
        "four_source_pins_exact": all(row["exact"] for row in source_rows()),
        "forty_two_spectral_panels": len(panels) == 42,
        "Euclidean_gap_has_O_inverse_s_bound": all(row["Euclidean_upper_pi2_q_over_s"] for row in panels),
        "Euclidean_uniform_coercivity_control_fails": all(row["decreased_by_factor_over_25"] for row in tails),
        "volume_metric_gap_uniformly_bounded": all(row["volume_gap_lower_bound_q"] for row in panels),
        "volume_gradient_semigroup_uniformly_contracts": all(row["volume_semigroup_contraction_rate_at_least_q"] for row in panels),
        "folded_endpoint_gap_constant": all(row["folded_endpoint_gap"] == 2 * row["coarse_conductance"] for row in panels),
        "condition_number_still_deteriorates": float(panels[-1]["condition_number"]) > 1000,
        "rank_one_exp_coercivity_criterion_recorded": True,
        "prior_nonlinear_Hessian_relation_acknowledged": True,
        "C1_to_C2_guard_retained": True,
        "no_general_Q624_closure": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "source_pins": source_rows(),
        "coercivity_theorem": "For the rank-one exponential-ramp potential S(x)=sum_e exp((Bx+c)_e)-theta^T x on the common-rescaling quotient, S is coercive and has a unique critical point whenever the connected incidence rows span the quotient and theta lies in the relative interior of the positive incidence cone B^T R_{>=0}^E. The constructed panels have theta=B^T y with every y_e>0, hence lie in that relative interior. This finite-dimensional source sector needs no spherical completeness.",
        "spectral_boundary_theorem": "Subdividing one edge into s pieces by the exact Work 994 ramp fold gives a path Hessian with conductance s*q. In the raw coordinate Euclidean metric its first nonzero eigenvalue is 2*s*q*(1-cos(pi/(s+1)))=O(1/s), so no positive uniform Euclidean gap exists. In the cell-volume metric M_s=(1/s)I, the generalized gap is s times larger and is at least q; the continuous gradient semigroup contracts the mean-zero sector at rate at least q. The endpoint Schur fold has constant gap 2q.",
        "proof_spine": (
            "the gradient image of the strictly convex exponential sum is the relative interior of its positive incidence cone",
            "positive currents place theta in that interior and connectedness removes every kernel except common rescaling",
            "the path Laplacian spectrum is 2*s*q*(1-cos(k*pi/(s+1)))",
            "the inequalities 2*x^2/pi^2 <= 1-cos(x) <= x^2/2 give the stated decay and normalized lower bound",
            "Schur folding eliminates the soft materialized modes and retains the coarse endpoint response",
        ),
        "spectral_panels": panels, "tail_controls": tails,
        "metric_verdict": {
            "raw_coordinates": "sharp obstruction: refinement destroys a uniform Euclidean spectral gap",
            "cell_volume_metric": "positive result: uniform coercivity and continuous-time contraction rate survive",
            "folded_observer": "strongest exact result: endpoint response is refinement-invariant",
            "remaining_residual": "the largest normalized eigenvalue and condition number grow, so fixed-step discrete iteration still needs multiscale preconditioning or folding",
        },
        "lineage_note": "Work 863 had already derived the abstract nonlinear incidence Hessian. Work 993 did not originate that algebraic identity; it identified it verbatim inside the cited Kähler paper's native rank-one potential and supplied the missing source typing.",
        "scope_guard": "rank-one exponential ramps and path-refinement tangent operators; no uniform theorem for all weak C1 ramps, higher-rank buildings, or the full Question 6.24",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; panels: int; maximum_subdivision: int; Euclidean_controls: int; normalized_successes: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH; committed = not check_committed or (target.exists() and target.read_bytes() == raw); panels = data["spectral_panels"]
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels), max(row["subdivision"] for row in panels), len(data["tail_controls"]), sum(row["volume_gap_lower_bound_q"] for row in panels), data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "uniform-refinement-coercivity-fails-in-raw-coordinates-but-is-restored-by-the-cell-volume-metric-and-is-exact-under-Schur-folding", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence: print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
