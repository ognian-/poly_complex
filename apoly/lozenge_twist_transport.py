"""Work 859: nonlinear Lozenge twist and ordered transport laws."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path

from lozenge_curvature_adapter import (
    add, block_odd, canonical, digest, even_ad, homogeneous_basis, mul,
    neg, nonzero, odd_inner_d, seal, sub, zero,
)


IDENTIFIER = "Coh_poly/work859-lozenge-twist-transport/v1"
ARCHIVE_PATH = "evidence/lozenge-twist-transport-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b6b7c39d6e5ad53b52197627f1eaf3d4989c28c5d585e5a9b55e80e42668f097"
EXPECTED_REPORT_DIGEST = "e0ed5535f9c24007610a10f3e90d629d6c146dd1610e4f9797c9cc766e9c5dfa"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def scale(a, scalar):
    return tuple(tuple(scalar * value for value in row) for row in a)


def curvature(A):
    return mul(A, A)


def twist_curvature(A, delta):
    return add(add(curvature(A), odd_inner_d(A, 1, delta)), mul(delta, delta))


def twist_panel(A, delta, split):
    new_A = add(A, delta)
    direct_F = curvature(new_A)
    transported_F = twist_curvature(A, delta)
    rows = []
    for degree, value in homogeneous_basis(len(A), split):
        base = odd_inner_d(A, degree, value)
        correction = odd_inner_d(delta, degree, value)
        direct_d = odd_inner_d(new_A, degree, value)
        direct_d2 = odd_inner_d(new_A, 1 - degree, direct_d)
        rows.append({
            "d_transport": direct_d == add(base, correction),
            "d2_is_transported_ad": direct_d2 == even_ad(transported_F, value),
        })
    return {
        "dimension": len(A),
        "basis_panels": len(rows),
        "curvature_direct": direct_F,
        "curvature_transport": transported_F,
        "curvature_exact": direct_F == transported_F,
        "d_transport_exact": all(row["d_transport"] for row in rows),
        "d2_transport_exact": all(row["d2_is_transported_ad"] for row in rows),
        "twisted_Bianchi_equals_base": (
            odd_inner_d(new_A, 0, transported_F)
            == odd_inner_d(A, 0, curvature(A))
        ),
        "linear_term_nonzero": nonzero(odd_inner_d(A, 1, delta)),
        "quadratic_term_nonzero": nonzero(mul(delta, delta)),
        "drop_linear_fails": direct_F != add(curvature(A), mul(delta, delta)),
        "drop_quadratic_fails": direct_F != add(curvature(A), odd_inner_d(A, 1, delta)),
    }


def abstract_bianchi_obstruction():
    """Check a square-zero graded algebra where dF is central but nonzero."""
    # Basis (1,y,z) has degrees (0,2,3); positive-degree products vanish.
    degrees = (0, 2, 3)
    one, y, z = range(3)

    def product(i, j):
        if i == one:
            return {j: 1}
        if j == one:
            return {i: 1}
        return {}

    def differential(i):
        return {z: 1} if i == y else {}

    def linear_d(vector):
        out = {}
        for i, coefficient in vector.items():
            for j, value in differential(i).items():
                out[j] = out.get(j, 0) + coefficient * value
        return {i: value for i, value in out.items() if value}

    def linear_product(left, right):
        out = {}
        for i, a in left.items():
            for j, b in right.items():
                for k, value in product(i, j).items():
                    out[k] = out.get(k, 0) + a * b * value
        return {i: value for i, value in out.items() if value}

    basis_vectors = ({one: 1}, {y: 1}, {z: 1})
    leibniz = []
    central = []
    F = {y: 1}
    for i, left in enumerate(basis_vectors):
        for right in basis_vectors:
            lhs = linear_d(linear_product(left, right))
            rhs = dict(linear_product(linear_d(left), right))
            signed = linear_product(left, linear_d(right))
            sign = -1 if degrees[i] % 2 else 1
            for key, value in signed.items():
                rhs[key] = rhs.get(key, 0) + sign * value
            rhs = {key: value for key, value in rhs.items() if value}
            leibniz.append(lhs == rhs)
            central.append(linear_product(F, right) == linear_product(right, F))
    d2 = all(not linear_d(linear_d(value)) for value in basis_vectors)
    dF = linear_d(F)
    dF_central = all(
        linear_product(dF, value) == linear_product(value, dF)
        for value in basis_vectors
    )
    return {
        "basis": ("1", "y", "z"),
        "degrees": degrees,
        "positive_ideal_square_zero": True,
        "derivation_Leibniz": all(leibniz),
        "d2_zero": d2,
        "adF_zero": all(central),
        "dF": "z" if dF == {z: 1} else "unexpected",
        "dF_nonzero_central": dF == {z: 1} and dF_central,
        "Lozenge_truncation_excludes_degree3": True,
    }


def composition_panel(A, delta, epsilon):
    first_A = add(A, delta)
    sequential = add(
        add(twist_curvature(A, delta), odd_inner_d(first_A, 1, epsilon)),
        mul(epsilon, epsilon),
    )
    combined = twist_curvature(A, add(delta, epsilon))
    direct = curvature(add(add(A, delta), epsilon))
    cross = add(mul(delta, epsilon), mul(epsilon, delta))
    unordered_bad = add(
        add(add(curvature(A), odd_inner_d(A, 1, delta)), mul(delta, delta)),
        add(odd_inner_d(A, 1, epsilon), mul(epsilon, epsilon)),
    )
    return {
        "sequential": sequential,
        "combined": combined,
        "direct": direct,
        "cross_term": cross,
        "cross_term_nonzero": nonzero(cross),
        "sequential_equals_combined": sequential == combined,
        "combined_equals_direct": combined == direct,
        "drop_cross_term_fails": unordered_bad != direct,
    }


def evidence_payload():
    A0 = block_odd(((1, 1), (0, 1)), ((1, 0), (1, 2)))
    delta0 = block_odd(((0, 1), (1, 0)), ((2, 0), (1, 1)))
    epsilon0 = block_odd(((1, -1), (0, 2)), ((0, 1), (1, 0)))

    # Sixteen coefficient panels test zero, sign, and nonlinear cases.
    panels = []
    for a in (-1, 0, 1, 2):
        for b in (-1, 0, 1, 2):
            panels.append(twist_panel(scale(A0, a), scale(delta0, b), 2))

    composition = composition_panel(A0, delta0, epsilon0)
    bianchi_obstruction = abstract_bianchi_obstruction()

    # Isolate why both terms are indispensable.
    linear_control = twist_panel(A0, scale(delta0, 0), 2)
    quadratic_control = twist_panel(zero(4), delta0, 2)
    full_panel = twist_panel(A0, delta0, 2)

    checks = {
        "all_curvature_transports_exact": all(row["curvature_exact"] for row in panels),
        "all_d_transports_exact": all(row["d_transport_exact"] for row in panels),
        "all_d2_transports_exact": all(row["d2_transport_exact"] for row in panels),
        "all_Bianchi_obstructions_transported": all(row["twisted_Bianchi_equals_base"] for row in panels),
        "sixteen_coefficient_panels": len(panels) == 16,
        "two_hundred_fifty_six_basis_checks": sum(row["basis_panels"] for row in panels) == 256,
        "full_linear_term_nonzero": full_panel["linear_term_nonzero"],
        "full_quadratic_term_nonzero": full_panel["quadratic_term_nonzero"],
        "drop_linear_fails": full_panel["drop_linear_fails"],
        "drop_quadratic_fails": full_panel["drop_quadratic_fails"],
        "pure_quadratic_control": quadratic_control["quadratic_term_nonzero"] and not quadratic_control["linear_term_nonzero"],
        "zero_twist_control": not linear_control["linear_term_nonzero"] and not linear_control["quadratic_term_nonzero"],
        "successive_twists_compose": composition["sequential_equals_combined"],
        "combined_twist_is_direct": composition["combined_equals_direct"],
        "ordered_cross_term_detected": composition["cross_term_nonzero"] and composition["drop_cross_term_fails"],
        "curvature_law_only_centralizes_dF": bianchi_obstruction["dF_nonzero_central"],
        "abstract_obstruction_is_derivation": bianchi_obstruction["derivation_Leibniz"],
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "derived exact inner-superderivation realization of the Lozenge twisting formula",
        "law": {
            "d_delta": "d+[delta,-]_s",
            "F_delta": "F+d(delta)+delta^2",
            "composition": "twist(delta) then twist(epsilon) = twist(delta+epsilon), with d_delta(epsilon) retaining ordered cross terms",
        },
        "coefficient_panels": panels,
        "full_panel": full_panel,
        "pure_quadratic_control": quadratic_control,
        "zero_twist_control": linear_control,
        "composition_panel": composition,
        "abstract_Bianchi_obstruction": bianchi_obstruction,
        "scope_warning": "addition of odd inner twists is exact here; no quotient by gauge equivalence or general Lozenge deformation moduli is claimed",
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
    coefficient_panels: int
    homogeneous_basis_checks: int
    linear_drop_caught: bool
    quadratic_drop_caught: bool
    ordered_composition: bool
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
        len(payload["coefficient_panels"]),
        sum(row["basis_panels"] for row in payload["coefficient_panels"]),
        payload["full_panel"]["drop_linear_fails"],
        payload["full_panel"]["drop_quadratic_fails"],
        payload["composition_panel"]["sequential_equals_combined"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "Lozenge-curvature-transport-is-nonlinear-and-composes-only-with-the-ordered-cross-term-retained",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.coefficient_panels, report.homogeneous_basis_checks) == (16, 256),
        report.linear_drop_caught and report.quadratic_drop_caught,
        report.ordered_composition,
        report.checks == report.passed == 17,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 859 Lozenge twist transport", checks, report))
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
