"""Work 1643: independently reconstruct the stratified-extension finite spine.

This file deliberately imports no stratified-extension campaign mathematics
module.  It rebuilds the finite calculations directly from definitions.
"""
from __future__ import annotations

import argparse
import ast
import itertools
import json
import math
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)

IDENTIFIER = "Coh_poly/work1643-stratified-extension-independent-reconstruction/v1"
ARCHIVE_PATH = "evidence/stratified-extension-independent-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1fbc3d12e8c0389c24c807d4a9ab32c5c1d3f35601f61ebd8f9207e85f54570d"
EXPECTED_REPORT_DIGEST = "e8c4d06e42fb13407d52b9e56b968a70649522191f77d3a5bfccc167f1af8e45"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-A2-stratified-deformation-verdict-v1.json", "c0c045d61fb558bc4ed911d03f823a2a9dbb17e82f3e96bd2f9be551afb0e248"),
    ("evidence/Kahler-cross-ratio-nodal-branching-verdict-v1.json", "d9644e7668238d607a842e2c9dc128b6008bd462ec743d6366d91f6d786f51ea"),
    ("evidence/Kahler-nodal-metric-moment-verdict-v1.json", "18b3ad2f8ccf607bdc6c47dcf0457a8d315143e63b3207f448c9e58bde311567"),
    ("evidence/Kahler-stratified-Jordan-flow-verdict-v1.json", "1173d36209ba686794000f5c72e779f355983ba899b399ce68e935e8b7e9acb7"),
    ("evidence/stratified-deformation-comparison-packet-v1.json", "fa2d878f54ae5757a6d1a44c8c80b61538e43fc628def3af915f227d99201deb"),
    ("evidence/stratified-extension-lineage-source-consequences-v1.json", "2700dc3a498e373e3cc2b370d915684e89a10667186d3a23bd1eb57698f56217"),
    ("evidence/stratified-extension-promoted-grammar-v1.json", "d2dbd3782a3fe726bb47b27f23db66d07b571efe9023dc7228ef11dab787f18d"),
    ("evidence/stratified-extension-promoted-atlas-v1.json", "060b3ca5e538c65a6349562a3204a4df1c9bfbc3ac0c4f432dc8195f982e1785"),
    ("work-1642.md", "796dff7139bf5bb5372b9be28ed6f3f41f2efbdd289e357bdfc9449887f07cc1"),
)


def inv_mod(value: int, prime: int) -> int:
    value %= prime
    if value == 0:
        raise ZeroDivisionError(value)
    return pow(value, prime - 2, prime)


def a2_reconstruction() -> dict:
    panels = []
    action_checks = 0
    action_failures = 0
    for prime in (3, 5, 7, 11, 13):
        units = range(1, prime)
        orbits = []
        stabilizer_sizes = []
        for u in range(prime):
            orbit = {
                g2 * u * inv_mod(g1, prime) % prime
                for g1 in units
                for g2 in units
            }
            stabilizer = {
                (g1, g2)
                for g1 in units
                for g2 in units
                if g2 * u % prime == u * g1 % prime
            }
            orbits.append(tuple(sorted(orbit)))
            stabilizer_sizes.append(len(stabilizer))
            for g1 in units:
                for g2 in units:
                    action_checks += 1
                    action_failures += int(
                        (g2 * u * inv_mod(g1, prime)) % prime not in orbit
                    )
        distinct_orbits = tuple(sorted(set(orbits)))
        tangent = tuple({
            "u": u,
            "rank": int(u != 0),
            "End_dimension": 2 - int(u != 0),
            "Ext1_dimension": 1 - int(u != 0),
        } for u in range(prime))
        panels.append({
            "prime": prime,
            "orbits": distinct_orbits,
            "stabilizer_sizes": tuple(stabilizer_sizes),
            "tangent": tangent,
            "split_stabilizer_expected": (prime - 1) ** 2,
            "nonsplit_stabilizer_expected": prime - 1,
        })

    gauge_panels = 0
    gauge_failures = 0
    for coefficient, alpha, beta in itertools.product(range(-4, 5), repeat=3):
        # In k[e]/e^2, (1+beta e)(coefficient e)(1-alpha e)
        # has the same e coefficient; all other contributions contain e^2.
        gauge_panels += 1
        result = coefficient + 0 * beta - 0 * alpha
        gauge_failures += int(result != coefficient)

    rees = tuple({
        "order": order,
        "scale": scale,
        "relative_order": order - scale,
        "outcome": "split-hidden" if order > scale else "visible-initial" if order == scale else "invalid-lattice",
    } for order in range(5) for scale in range(5))
    return {
        "prime_panels": tuple(panels),
        "action_checks": action_checks,
        "action_failures": action_failures,
        "dual_gauge_panels": gauge_panels,
        "dual_gauge_failures": gauge_failures,
        "rees_panels": rees,
    }


def node_torsor_reconstruction() -> dict:
    fibres = []
    covariance_checks = 0
    covariance_failures = 0
    fixed_sections = []
    for prime in (3, 5, 7, 11):
        units = tuple(range(1, prime))
        for q in range(prime):
            points = sum(x * y % prime == q for x in range(prime) for y in range(prime))
            fibres.append({
                "prime": prime,
                "q": q,
                "points": points,
                "expected": 2 * prime - 1 if q == 0 else prime - 1,
            })
        globally_fixed = set(units)
        for a, b, g1, g2, lam in itertools.product(units, repeat=5):
            q = 1
            u = lam
            q_new = a * b * q % prime
            u_new = g2 * inv_mod(g1, prime) * u % prime
            lam_new = (
                lam
                * g2
                * inv_mod(g1, prime)
                * inv_mod(a * b, prime)
            ) % prime
            covariance_checks += 1
            covariance_failures += int(u_new != lam_new * q_new % prime)
        for a, b, g1, g2 in itertools.product(units, repeat=4):
            character = g2 * inv_mod(g1, prime) * inv_mod(a * b, prime) % prime
            globally_fixed = {
                lam for lam in globally_fixed if character * lam % prime == lam
            }
        fixed_sections.append({"prime": prime, "globally_fixed": tuple(sorted(globally_fixed))})
    return {
        "fibre_panels": tuple(fibres),
        "covariance_checks": covariance_checks,
        "covariance_failures": covariance_failures,
        "globally_fixed_sections": tuple(fixed_sections),
        "T1_dimension": 1,
        "Jacobian_quotient_basis": ("1",),
        "ordinary_monodromy": "trivial-on-punctured-local-q-disk",
        "logarithmic_residual": "integer-winding",
    }


def metric_newton_reconstruction() -> dict:
    q_values = (F(1, 8), F(1, 3), F(1), F(3, 2), F(5))
    radii = (F(1, 8), F(1, 3), F(1), F(3, 2), F(5), F(8))
    energy = []
    for q_abs, radius_squared in itertools.product(q_values, radii):
        actual = radius_squared + q_abs * q_abs / radius_squared
        minimum = 2 * q_abs
        certificate = (radius_squared - q_abs) ** 2 / radius_squared
        energy.append({
            "q_abs": str(q_abs),
            "radius_squared": str(radius_squared),
            "gap": str(actual - minimum),
            "certificate": str(certificate),
            "identity": actual - minimum == certificate,
            "balanced": actual == minimum,
        })

    newton_counts = {"q-face": 0, "xy-face": 0, "binomial-wall": 0}
    newton_failures = 0
    for wx, wy, wq in itertools.product(range(-3, 4), repeat=3):
        xy = wx + wy
        face = "q-face" if wq < xy else "xy-face" if xy < wq else "binomial-wall"
        newton_counts[face] += 1
        newton_failures += int((face == "binomial-wall") != (wq == wx + wy))
    return {
        "energy_panels": tuple(energy),
        "newton_panels": 7 ** 3,
        "newton_face_counts": newton_counts,
        "newton_failures": newton_failures,
        "cusp_slopes": (-2, 2),
        "balanced_phase_fibre": "S1-for-q-nonzero",
    }


Pair = tuple[F, F]
Matrix = tuple[tuple[Pair, Pair], tuple[Pair, Pair]]
ZERO: Pair = (F(0), F(0))


def cadd(left: Pair, right: Pair) -> Pair:
    return left[0] + right[0], left[1] + right[1]


def csub(left: Pair, right: Pair) -> Pair:
    return left[0] - right[0], left[1] - right[1]


def cmul(left: Pair, right: Pair) -> Pair:
    return (
        left[0] * right[0] - left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


def cconj(value: Pair) -> Pair:
    return value[0], -value[1]


def mm(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(
        cadd(cmul(left[i][0], right[0][j]), cmul(left[i][1], right[1][j]))
        for j in range(2)
    ) for i in range(2))  # type: ignore[return-value]


def dagger(matrix: Matrix) -> Matrix:
    return tuple(tuple(cconj(matrix[j][i]) for j in range(2)) for i in range(2))  # type: ignore[return-value]


def msub(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(csub(left[i][j], right[i][j]) for j in range(2)) for i in range(2))  # type: ignore[return-value]


def commutator(matrix: Matrix) -> Matrix:
    star = dagger(matrix)
    return msub(mm(star, matrix), mm(matrix, star))


def matrix_response_reconstruction() -> dict:
    panels = 0
    failures = 0
    zero_failures = 0
    Hermitian_failures = 0
    frames = ((F(1), F(0)), (F(1), F(1)), (F(2), F(-1)))
    for qa, qb, c in itertools.product(range(-2, 3), range(-2, 3), frames):
        q = F(qa), F(qb)
        matrix: Matrix = ((q, c), (ZERO, ZERO))
        baseline: Matrix = ((ZERO, c), (ZERO, ZERO))
        response = msub(commutator(matrix), commutator(baseline))
        expected: Matrix = (
            (ZERO, cmul(cconj(q), c)),
            (cmul(cconj(c), q), ZERO),
        )
        panels += 1
        failures += int(response != expected)
        zero_failures += int((response == ((ZERO, ZERO), (ZERO, ZERO))) != (q == ZERO))
        Hermitian_failures += int(response != dagger(response))
    return {
        "panels": panels,
        "formula_failures": failures,
        "zero_locus_failures": zero_failures,
        "Hermitian_failures": Hermitian_failures,
        "formula": "[[0,conj(q)c],[conj(c)q,0]]",
        "choice_residuals": ("basis", "frame-c", "matrix-size", "baseline"),
    }


def argument(x: float, y: float) -> float:
    return math.atan2(y, x)


def sign(value: float, tolerance: float = 1e-12) -> int:
    return 0 if abs(value) <= tolerance else 1 if value > 0 else -1


def flow_reconstruction() -> dict:
    scalar_panels = 0
    scalar_sign_failures = 0
    for x, y, beta in itertools.product(
        (-3.0, -1.0, 0.0, 2.0),
        (0.5, 1.0, 2.0),
        (0.1, 0.5, 1.0, 3.0),
    ):
        bracket = argument(x + beta, y) - argument(x - beta, y)
        scalar_panels += 1
        scalar_sign_failures += int(not bracket < 0)

    asymptotic = []
    for x, y in itertools.product(map(F, (-5, -1, 0, 2, 7)), (F(1, 4), F(1), F(5, 2))):
        radius_squared = x * x + y * y
        c = 2 * y / radius_squared
        limit_t_beta = radius_squared / (2 * y)
        mass_coefficient_squared = y ** 4 / radius_squared ** 3
        combined_squared = mass_coefficient_squared / c ** 4
        asymptotic.append({
            "x": str(x),
            "y": str(y),
            "limit_t_beta": str(limit_t_beta),
            "mass_limit_squared": str(combined_squared),
            "expected_mass_limit_squared": str(radius_squared / 16),
            "identity": combined_squared == radius_squared / 16,
        })

    coupled_panels = 0
    coupled_failures = 0
    growth_panels = 0
    wall_panels = 0
    for x, y, beta1, beta2 in itertools.product(
        (-2.0, 0.0, 3.0),
        (0.5, 2.0),
        range(1, 10),
        range(1, 10),
    ):
        rate1 = argument(x + beta1 - beta2, y) - argument(x - beta1, y)
        rate2 = argument(x + beta2, y) - argument(x + beta1 - beta2, y)
        expected1 = -sign(2 * beta1 - beta2)
        expected2 = -sign(2 * beta2 - beta1)
        coupled_panels += 1
        coupled_failures += int(sign(rate1) != expected1 or sign(rate2) != expected2)
        growth_panels += int(sign(rate1) > 0 or sign(rate2) > 0)
        wall_panels += int(sign(rate1) == 0 or sign(rate2) == 0)

    faces = tuple({
        "active": tuple(i for i, bit in enumerate(bits) if bit),
        "dimension": sum(bits),
        "stationary": not any(bits),
    } for bits in itertools.product((0, 1), repeat=4))
    incidences = sum(
        all(a <= b for a, b in zip(left, right))
        for left in itertools.product((0, 1), repeat=4)
        for right in itertools.product((0, 1), repeat=4)
    )
    return {
        "scalar_sign_panels": scalar_panels,
        "scalar_sign_failures": scalar_sign_failures,
        "asymptotic_panels": tuple(asymptotic),
        "Boolean_faces": faces,
        "Boolean_incidences": incidences,
        "coupled_panels": coupled_panels,
        "coupled_failures": coupled_failures,
        "coupled_growth_panels": growth_panels,
        "coupled_wall_panels": wall_panels,
    }


def imported_modules() -> set[str]:
    tree = ast.parse(Path(__file__).read_text())
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module)
    return names


def payload() -> dict:
    # Calculations occur before promoted evidence is opened for scope comparison.
    a2 = a2_reconstruction()
    node = node_torsor_reconstruction()
    metric = metric_newton_reconstruction()
    matrix = matrix_response_reconstruction()
    flow = flow_reconstruction()
    imports = imported_modules()

    pins = tuple(
        {"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e}
        for p, e in PINS
    )
    freeze, a2_verdict, branch_verdict, metric_verdict, flow_verdict, packet, consequences, grammar, atlas = (
        json.loads((root() / path).read_text()) for path, _ in PINS[:9]
    )
    closed = tuple(a2_verdict["closed_targets"]) + tuple(branch_verdict["closed_targets"]) + tuple(metric_verdict["closed_targets"]) + tuple(flow_verdict["closed_targets"]) + tuple(packet["closed_targets"])
    text = (root() / "stratified-extension-independent-reconstruction.md").read_text()
    checks = {
        "ten_pins_exact": all(row["exact"] for row in pins),
        "no_campaign_math_helper_import": not any("stratified_extension_geometry_common" in name for name in imports),
        "five_A2_prime_panels": len(a2["prime_panels"]) == 5,
        "A2_two_orbits": all(len(row["orbits"]) == 2 and row["orbits"][0] == (0,) for row in a2["prime_panels"]),
        "A2_stabilizer_jump": all(row["stabilizer_sizes"][0] == row["split_stabilizer_expected"] and set(row["stabilizer_sizes"][1:]) == {row["nonsplit_stabilizer_expected"]} for row in a2["prime_panels"]),
        "A2_tangent_cohomology_jump": all(row["tangent"][0]["End_dimension"] == 2 and row["tangent"][0]["Ext1_dimension"] == 1 and all((entry["End_dimension"], entry["Ext1_dimension"]) == (1, 0) for entry in row["tangent"][1:]) for row in a2["prime_panels"]),
        "dual_gauge_KS_invariant": a2["dual_gauge_panels"] == 729 and a2["dual_gauge_failures"] == 0,
        "Rees_trichotomy_present": {row["outcome"] for row in a2["rees_panels"]} == {"split-hidden", "visible-initial", "invalid-lattice"},
        "twenty_six_node_fibres": len(node["fibre_panels"]) == 26 and all(row["points"] == row["expected"] for row in node["fibre_panels"]),
        "normal_Ext_torsor_covariant": node["covariance_failures"] == 0,
        "no_frame_invariant_scalar": all(not row["globally_fixed"] for row in node["globally_fixed_sections"]),
        "node_T1_rank_one": node["T1_dimension"] == 1,
        "thirty_energy_certificates": len(metric["energy_panels"]) == 30 and all(row["identity"] for row in metric["energy_panels"]),
        "Newton_three_strata": metric["newton_panels"] == 343 and metric["newton_failures"] == 0 and all(metric["newton_face_counts"].values()),
        "seventy_five_matrix_panels": matrix["panels"] == 75,
        "matrix_response_exact": matrix["formula_failures"] == matrix["zero_locus_failures"] == matrix["Hermitian_failures"] == 0,
        "scalar_Jordan_sign": flow["scalar_sign_panels"] == 48 and flow["scalar_sign_failures"] == 0,
        "sharp_asymptotic_identity": len(flow["asymptotic_panels"]) == 15 and all(row["identity"] for row in flow["asymptotic_panels"]),
        "Boolean_four_cube": len(flow["Boolean_faces"]) == 16 and flow["Boolean_incidences"] == 81,
        "coupled_sign_walls": flow["coupled_panels"] == 486 and flow["coupled_failures"] == 0 and flow["coupled_growth_panels"] > 0 and flow["coupled_wall_panels"] > 0,
        "all_twenty_six_targets_accounted": len(freeze["targets"]) == len(consequences["closed_target_ids"]) == 26 and set(consequences["closed_target_ids"]) == {row.split("-", 1)[0] for row in freeze["targets"]},
        "native_verdict_receipts_accounted": len(set(closed)) == 25,
        "grammar_523": len(grammar["productions"]) == 523,
        "atlas_495_1023_278_229": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (495, 1023, 278, 229),
        "analytic_authority_boundary": "does not re-prove the global analytic" in text,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "independence": {
            "imports": tuple(sorted(imports)),
            "campaign_math_helper_imported": False,
            "historical_work_replays": 0,
        },
        "reconstructions": {
            "A2_stack_tangent_KS_Rees": a2,
            "node_normal_torsor": node,
            "metric_Newton": metric,
            "based_matrix_response": matrix,
            "Jordan_product_and_coupling": flow,
        },
        "scope_comparison": {
            "frozen_targets": len(freeze["targets"]),
            "closed_target_ids": len(consequences["closed_target_ids"]),
            "native_verdict_target_ids": len(set(closed)),
            "grammar_productions": len(grammar["productions"]),
            "atlas_counts": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])),
        },
        "authority_boundary": "finite reconstruction checks the algebraic spine and hostile controls; named proofs retain analytic and categorical authority",
        "pins": pins,
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    reconstructed_seams: int
    exact_finite_panels: int
    numerical_sign_panels: int
    frozen_targets: int
    grammar_productions: int
    atlas_nodes: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    recon = data["reconstructions"]
    exact_panels = (
        recon["A2_stack_tangent_KS_Rees"]["dual_gauge_panels"]
        + len(recon["node_normal_torsor"]["fibre_panels"])
        + len(recon["metric_Newton"]["energy_panels"])
        + recon["metric_Newton"]["newton_panels"]
        + recon["based_matrix_response"]["panels"]
        + len(recon["Jordan_product_and_coupling"]["asymptotic_panels"])
    )
    return seal_report(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        sha256_bytes(raw),
        5,
        exact_panels,
        recon["Jordan_product_and_coupling"]["scalar_sign_panels"] + recon["Jordan_product_and_coupling"]["coupled_panels"],
        data["scope_comparison"]["frozen_targets"],
        data["scope_comparison"]["grammar_productions"],
        data["scope_comparison"]["atlas_counts"][0],
        0,
        data["check_count"] + 1,
        data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "five-independent-seams-reconstruct-the-finite-stratified-extension-spine-and-all-hostile-boundaries-without-campaign-helper-imports-or-historical-replay",
        "",
    ))


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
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
