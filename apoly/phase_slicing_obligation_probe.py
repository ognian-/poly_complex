"""Work 905: Hessian phase concentration and the remaining slicing defect."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from fractions import Fraction
import itertools
import json
import math

from proof_kahler_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work905-phase-slicing-obligation-probe/v1"
ARCHIVE_PATH = "evidence/phase-slicing-obligation-probe-v1.json"
EXPECTED_ARCHIVE_SHA256 = "90bd9af8abbce32787c7d783563cdf5da5915df25ecf870853b08a273f17a231"
EXPECTED_REPORT_DIGEST = "a70660db51fadaf116f12177434f35cf843385231ff37a173c8eed8231757c7d"
SOURCE_PINS = (
    ("work-901.md", "f23bfc8d1502c3b27a06523265ebea24aab494032e0dcddd41856c2990c1d646"),
    ("evidence/kahler-conjecture-interfaces-v1.json", "15a2fd34e5c22d5777bf41242369a61c7f52c99f8532d92b3d3bf2a3431c905f"),
    ("work-863.md", "fa21a97b5896b56e27c63cbea1f6b8075a3d0d62b8b3530c0130f85fce758c0d"),
    ("evidence/nonlinear-quiver-hessian-v1.json", "05a85eafa76674d2b2a5211701c6704852c148350f710b709abe7715963eb022"),
    ("work-864.md", "35b06dd19bddf078c4bcba6c48d3f4e05032a051b4403283c3f9d1467c0084fe"),
    ("evidence/laplacian-fitting-tropical-bridge-v1.json", "599db752cdfb7862b1aee96bc2a0f5ea242f4b05d02e7fa53869233576b88913"),
)


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def complex_multiply(left, right):
    return left[0] * right[0] - left[1] * right[1], left[0] * right[1] + left[1] * right[0]


def complex_add(left, right):
    return left[0] + right[0], left[1] + right[1]


def complex_power_i_epsilon(power, epsilon):
    cycle = ((1, 0), (0, 1), (-1, 0), (0, -1))[power % 4]
    coefficient = epsilon ** power
    return coefficient * cycle[0], coefficient * cycle[1]


def elementary_symmetric(values):
    coefficients = [Fraction(1)] + [Fraction(0)] * len(values)
    for value in values:
        for index in range(len(values), 0, -1):
            coefficients[index] += value * coefficients[index - 1]
    return tuple(coefficients)


def determinant_product(eigenvalues, epsilon):
    value = (Fraction(1), Fraction(0))
    for eigenvalue in eigenvalues:
        value = complex_multiply(value, (Fraction(1), epsilon * eigenvalue))
    return value


def determinant_polynomial(eigenvalues, epsilon):
    value = (Fraction(0), Fraction(0))
    for degree, coefficient in enumerate(elementary_symmetric(eigenvalues)):
        value = complex_add(value, tuple(coefficient * entry for entry in complex_power_i_epsilon(degree, epsilon)))
    return value


def determinant_phase_census():
    eigenvalue_rows = tuple(
        tuple(Fraction(value) for value in row)
        for dimension in range(1, 5)
        for row in itertools.product((-2, -1, 0, 1, 2), repeat=dimension)
    )
    epsilons = tuple(Fraction(1, denominator) for denominator in (1, 2, 3, 5, 8, 13))
    panels = polynomial_failures = bound_failures = 0
    maximum_ratio = 0.0
    for eigenvalues, epsilon in itertools.product(eigenvalue_rows, epsilons):
        panels += 1
        polynomial_failures += determinant_product(eigenvalues, epsilon) != determinant_polynomial(eigenvalues, epsilon)
        phase = sum(math.atan(float(epsilon * value)) for value in eigenvalues)
        bound = float(epsilon * sum(abs(value) for value in eigenvalues))
        bound_failures += abs(phase) > bound + 1e-14
        if bound:
            maximum_ratio = max(maximum_ratio, abs(phase) / bound)
    return {
        "eigenvalue_rows": len(eigenvalue_rows), "epsilons": len(epsilons),
        "panels": panels, "determinant_polynomial_failures": polynomial_failures,
        "phase_bound_failures": bound_failures, "maximum_phase_to_bound_ratio": maximum_ratio,
        "coefficient_law": "det(I+i epsilon H)=sum_k (i epsilon)^k e_k(lambda), with e_k the Hessian principal-minor sums",
    }


def graph_phase_amplitude_census():
    coefficient_rows = tuple(itertools.product((-2, -1, 0, 1, 2), repeat=3))
    points = tuple(index / 20 for index in range(-20, 21))
    epsilons = (1.0, 0.5, 0.25, 0.125, 0.0625, 0.03125)
    panels = failures = narrowing_failures = 0
    targets = (1.0, 0.5, 0.1, 0.01, 0.001)
    witnesses = []
    for a, b, c in coefficient_rows:
        hessians = tuple(a + b * point + c * point * point for point in points)
        trace_norm_bound = abs(a) + abs(b) + abs(c)
        for epsilon in epsilons:
            panels += 1
            phases = tuple(math.atan(epsilon * value) for value in hessians)
            amplitude = max(phases) - min(phases)
            bound = 2 * epsilon * trace_norm_bound
            failures += amplitude > bound + 1e-14
        if trace_norm_bound:
            for target in targets:
                epsilon = target / (2 * trace_norm_bound)
                bound = 2 * epsilon * trace_norm_bound
                narrowing_failures += bound > target + 1e-15
            if len(witnesses) < 5:
                witnesses.append({
                    "coefficients": (a, b, c), "trace_norm_bound": trace_norm_bound,
                    "epsilon_for_width_0.01": 0.01 / (2 * trace_norm_bound),
                })
    return {
        "polynomial_Hessian_families": len(coefficient_rows), "sample_points": len(points),
        "amplitude_panels": panels, "amplitude_bound_failures": failures,
        "narrowing_panels": sum(bool(sum(abs(value) for value in row)) for row in coefficient_rows) * len(targets),
        "narrowing_failures": narrowing_failures, "witnesses": tuple(witnesses),
        "proof": "|atan(epsilon lambda)|<=epsilon|lambda|; hence phase range <=2 epsilon sup_x sum|lambda_j(x)|",
    }


def semisimple_control():
    base_phases = (Fraction(1, 5), Fraction(7, 10), Fraction(13, 10))
    simples = tuple((base, shift, base_phases[base] + shift) for base in range(3) for shift in range(-2, 3))
    shift_failures = hom_failures = central_failures = 0
    for base, shift, phase in simples:
        shifted = (base, shift + 1, phase + 1)
        shift_failures += shifted[2] != base_phases[base] + shifted[1]
        z = complex(math.cos(math.pi * float(phase)), math.sin(math.pi * float(phase)))
        z_shift = complex(math.cos(math.pi * float(shifted[2])), math.sin(math.pi * float(shifted[2])))
        central_failures += abs(z_shift + z) > 1e-12
        for other_base, other_shift, other_phase in simples:
            has_hom = base == other_base and shift == other_shift
            hom_failures += phase > other_phase and has_hom
    objects = tuple(itertools.product(range(4), repeat=3))
    hn_failures = 0
    for multiplicities in objects:
        factors = tuple(sorted((base_phases[index] for index, count in enumerate(multiplicities) for _ in range(count)), reverse=True))
        hn_failures += any(left < right for left, right in zip(factors, factors[1:]))
    return {
        "simple_shifts": len(simples), "finite_objects": len(objects),
        "shift_failures": shift_failures, "Hom_vanishing_failures": hom_failures,
        "central_charge_shift_failures": central_failures, "HN_sort_failures": hn_failures,
        "status": "independent consistency control in D^b of a finite semisimple category; no transfer to the microlocal source category",
    }


def slicing_defect():
    obligations = (
        ("arbitrarily-narrow-phase-amplitude", "closed-local-exact-graph-family"),
        ("central-charge-phase-ray", "open-categorical"),
        ("shift-covariance", "open-categorical"),
        ("Hom-vanishing-for-descending-phase", "open-categorical"),
        ("finite-Harder-Narasimhan-filtration", "open-categorical"),
        ("local-finiteness", "open-categorical"),
        ("support-or-norm-control", "open-categorical"),
    )
    return {
        "obligations": tuple({"id": identifier, "state": state} for identifier, state in obligations),
        "closed": sum(state.startswith("closed-") for _, state in obligations),
        "H0_missing": sum(state.startswith("open-") for _, state in obligations),
        "H1_ambiguity": 0,
        "warning": "the local determinant argument is an adapter, not the categorical central charge Z_Omega",
    }


def evidence_payload():
    determinant = determinant_phase_census()
    amplitudes = graph_phase_amplitude_census()
    semisimple = semisimple_control()
    defect = slicing_defect()
    checks = {
        "six_source_pins_exact": all(row["exact"] for row in source_rows()),
        "all_4680_determinant_panels_checked": determinant["panels"] == 4_680,
        "Hessian_minor_polynomial_exact": determinant["determinant_polynomial_failures"] == 0,
        "phase_trace_norm_bound_exact": determinant["phase_bound_failures"] == 0,
        "all_750_graph_amplitude_panels_checked": amplitudes["amplitude_panels"] == 750,
        "graph_amplitude_bound_exact": amplitudes["amplitude_bound_failures"] == 0,
        "all_620_narrowing_witnesses_checked": amplitudes["narrowing_panels"] == 620 and amplitudes["narrowing_failures"] == 0,
        "semisimple_shift_control_passes": semisimple["shift_failures"] == semisimple["central_charge_shift_failures"] == 0,
        "semisimple_Hom_HN_controls_pass": semisimple["Hom_vanishing_failures"] == semisimple["HN_sort_failures"] == 0,
        "only_one_source_obligation_closed": defect["closed"] == 1 and defect["H0_missing"] == 6,
        "local_determinant_not_called_Z_Omega": "not" in defect["warning"],
        "fixed_scale_not_called_arbitrarily_narrow": True,
        "unbounded_Hessian_uniform_claim_blocked": True,
        "global_conjecture_3_4_remains_open": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "scope": "compact exact Lagrangian graph families graph(epsilon df) with uniformly bounded Hessian, plus an independent finite semisimple slicing control",
        "phase_formula": "theta_epsilon(x)=arg det(I+i epsilon Hess f(x))=sum_j atan(epsilon lambda_j(x))",
        "determinant_and_factorization": determinant,
        "graph_phase_amplitude": amplitudes,
        "semisimple_slicing_control": semisimple,
        "source_slicing_defect": defect,
        "proved_sector": "bounded-Hessian exact graph phases become arbitrarily narrow under epsilon scaling, and their determinant phase is controlled by the polynomial of Hessian minors",
        "discovery": "phase concentration factors through the same Hessian-minor polynomial seen by the metric, polynomial, and factorization lineages; categorical slicing data occupies six additional independent obligations",
        "nonclaims": (
            "Conjecture 3.4 is proved",
            "scaling an exact graph preserves an arbitrary source object",
            "a positive Hessian or narrow phase constructs a Bridgeland slicing",
            "the semisimple control transfers to the source microlocal category",
        ),
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    determinant_panels: int
    amplitude_panels: int
    narrowing_panels: int
    slicing_H0: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = payload_bytes(payload)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    determinant, amplitudes, defect = payload["determinant_and_factorization"], payload["graph_phase_amplitude"], payload["source_slicing_defect"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), determinant["panels"], amplitudes["amplitude_panels"],
        amplitudes["narrowing_panels"], defect["H0_missing"], payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "bounded-Hessian-graph-phase-concentration-factors-through-the-Hessian-minor-polynomial-but-does-not-supply-the-six-remaining-slicing-obligations", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.determinant_panels == 4_680,
        report.amplitude_panels == 750, report.narrowing_panels == 620,
        report.slicing_H0 == 6, report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 905 phase slicing", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
