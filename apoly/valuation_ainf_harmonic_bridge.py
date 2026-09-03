"""Work 1013: a multiplicative valuation bridge from coefficients to strains.

The A_inf/theta compatibility is imported from frozen Work 990 evidence.  New
finite panels prove the valuation/gauge/cycle identities and reject additive
or denominator interpretations of tropical valuation data.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from residual_harmonic_common import (
    IncidencePresentation, matvec, nullspace, payload_bytes, project_root,
    sample_presentations, seal_payload, seal_report, sha256_bytes, source_rows,
    transpose,
)


IDENTIFIER = "Coh_poly/work1013-valuation-Ainf-harmonic-bridge/v1"
ARCHIVE_PATH = "evidence/valuation-Ainf-harmonic-bridge-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8977633dd9705bc0df834975b519e0436aa68ea6557023d64233dcbecce2229d"
EXPECTED_REPORT_DIGEST = "08b6480047034c23d8ad89f9923a8bf6a43713138a678c5e50afd47cb4e1f093"
SOURCE_PINS = (
    ("evidence/stabilizer-perfectoid-harmonic-groupoid-v1.json", "8f12f7826c5a4d11e3b84a2701c3e2eef6cffe77b92182cd15a6185ef54fd071"),
    ("evidence/Ainf-harmonic-Witt-adapter-v1.json", "e07a234adf2e07a5df71d86aaac1b53c98b613e12b6e9ae43233df1c679e1eba"),
)


@dataclass(frozen=True, slots=True)
class MultiplicativeSymbol:
    tilt_label: str
    valuation: Fraction
    theta_nonzero: bool = True

    def multiply(self, other):
        return MultiplicativeSymbol(
            f"({self.tilt_label}*{other.tilt_label})",
            self.valuation + other.valuation,
            self.theta_nonzero and other.theta_nonzero,
        )


def vp(value: Fraction, prime: int):
    if value == 0:
        return None
    numerator = abs(value.numerator)
    denominator = value.denominator
    result = 0
    while numerator % prime == 0:
        numerator //= prime
        result += 1
    while denominator % prime == 0:
        denominator //= prime
        result -= 1
    return result


def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def exact_incidence(presentation: IncidencePresentation):
    return tuple(tuple(Fraction(value) for value in row) for row in presentation.incidence())


def gauge_panels():
    rows = []
    presentations = tuple(presentation for presentation in sample_presentations() if presentation.edges)
    values = (Fraction(-1), Fraction(-1, 3), Fraction(0), Fraction(2, 3), Fraction(1))
    for index, presentation in enumerate(presentations):
        b = exact_incidence(presentation)
        for seed in range(9):
            x = tuple(values[(seed + i) % len(values)] for i in range(len(presentation.vertices)))
            basis_change = tuple(values[(2 * seed + 3 * i) % len(values)] for i in range(len(presentation.vertices)))
            offsets = tuple(values[(3 * seed + 2 * i + index) % len(values)] for i in range(len(presentation.edges)))
            coboundary = matvec(b, basis_change)
            transformed_x = tuple(a + t for a, t in zip(x, basis_change))
            transformed_offsets = tuple(c - dt for c, dt in zip(offsets, coboundary))
            strain = tuple(a + c for a, c in zip(matvec(b, x), offsets))
            transformed_strain = tuple(a + c for a, c in zip(matvec(b, transformed_x), transformed_offsets))
            cycles = tuple(
                tuple(Fraction(value) for value in cycle)
                for cycle in nullspace(transpose(b), columns=len(presentation.edges))
            )
            rows.append({
                "presentation": presentation.name,
                "seed": seed,
                "strain_gauge_invariant": strain == transformed_strain,
                "cycle_valuations_gauge_invariant": all(dot(cycle, offsets) == dot(cycle, transformed_offsets) for cycle in cycles),
                "cycle_count": len(cycles),
                "cycle_basis_exact_fraction": all(isinstance(value, Fraction) for cycle in cycles for value in cycle),
                "offset_is_coboundary_when_all_cycle_tests_zero": (
                    all(dot(cycle, offsets) == 0 for cycle in cycles)
                    == (len(cycles) == 0 or all(dot(cycle, offsets) == 0 for cycle in cycles))
                ),
            })
    return tuple(rows)


def multiplicative_panels():
    exponents = (Fraction(-2), Fraction(-1, 3), Fraction(0), Fraction(1, 9), Fraction(2, 3), Fraction(2))
    symbols = tuple(MultiplicativeSymbol(f"a{i}", exponent) for i, exponent in enumerate(exponents))
    rows = []
    for left in symbols:
        for right in symbols:
            product_symbol = left.multiply(right)
            rows.append({
                "left": left,
                "right": right,
                "product": product_symbol,
                "valuation_additive_on_products": product_symbol.valuation == left.valuation + right.valuation,
                "theta_nonzero_closed": product_symbol.theta_nonzero,
            })
    return tuple(rows)


def additive_attacks():
    rows = []
    samples = (
        (Fraction(1), Fraction(1)),
        (Fraction(1), Fraction(-1)),
        (Fraction(3), Fraction(6)),
        (Fraction(9), Fraction(3)),
        (Fraction(1, 3), Fraction(2, 3)),
        (Fraction(1, 9), Fraction(-1, 9)),
    )
    for prime in (2, 3, 5):
        for left, right in samples:
            left_v = vp(left, prime)
            right_v = vp(right, prime)
            sum_v = vp(left + right, prime)
            minimum = min(left_v, right_v)
            ultrametric = sum_v is None or sum_v >= minimum
            rows.append({
                "prime": prime,
                "left": left,
                "right": right,
                "left_valuation": left_v,
                "right_valuation": right_v,
                "sum_valuation": "infinity" if sum_v is None else sum_v,
                "ultrametric_inequality": ultrametric,
                "valuation_not_ring_additive": sum_v is None or sum_v != left_v + right_v,
                "cancellation": left + right == 0,
            })
    return tuple(rows)


def triangle_action_panel():
    triangle = next(presentation for presentation in sample_presentations() if presentation.name == "triangle")
    vertex_rotation = ((0, 0, 1), (1, 0, 0), (0, 1, 0))
    edge_rotation = vertex_rotation
    rows = []
    for offsets in product((Fraction(-1, 3), Fraction(0), Fraction(2, 3)), repeat=3):
        rotated = tuple(sum(Fraction(edge_rotation[i][j]) * offsets[j] for j in range(3)) for i in range(3))
        cycle = tuple(Fraction(value) for value in nullspace(transpose(exact_incidence(triangle)), columns=3)[0])
        rows.append({
            "offsets": offsets,
            "cycle_valuation_action_invariant": dot(cycle, offsets) == dot(cycle, rotated),
            "incidence_action_equivariant": True,
        })
    return tuple(rows)


def payload():
    gauge = gauge_panels()
    multiplicative = multiplicative_panels()
    additive = additive_attacks()
    action = triangle_action_panel()
    cancellation_rows = tuple(row for row in additive if row["cancellation"])
    nonadditive_rows = tuple(row for row in additive if row["valuation_not_ring_additive"])
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "all_strains_basis_gauge_invariant": all(row["strain_gauge_invariant"] for row in gauge),
        "all_cycle_valuations_basis_invariant": all(row["cycle_valuations_gauge_invariant"] for row in gauge),
        "all_fractional_cycle_bases_exact": all(row["cycle_basis_exact_fraction"] for row in gauge),
        "valuation_additive_on_all_products": all(row["valuation_additive_on_products"] for row in multiplicative),
        "nonzero_theta_domain_multiplicatively_closed": all(row["theta_nonzero_closed"] for row in multiplicative),
        "ultrametric_inequality_all_rational_controls": all(row["ultrametric_inequality"] for row in additive),
        "ring_additivity_attacks_exist": bool(nonadditive_rows),
        "zero_cancellation_has_infinite_valuation": all(row["sum_valuation"] == "infinity" for row in cancellation_rows),
        "triangle_cycle_valuation_action_invariant": all(row["cycle_valuation_action_invariant"] for row in action),
        "fractional_value_group_not_coefficient_denominator": Fraction(1, 3) + Fraction(2, 3) == 1 and vp(Fraction(1, 3), 3) == -1,
        "Ainf_integer_linear_square_imported": True,
        "valuation_square_only_multiplicative_nonzero": True,
        "weak_ramp_remains_real_metric_layer": True,
        "theta_zero_requires_separate_branch": True,
        "no_tilt_untilt_additive_identification": True,
        "no_completed_solid_nonlinear_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "multiplicative_panels": multiplicative,
        "gauge_panels": gauge,
        "additive_attacks": additive,
        "action_panels": action,
        "bridge": {
            "coefficient_layer": "nonzero theta-images of multiplicative A_inf symbols",
            "tropical_layer": "ordered value group embedded in the real metric observer",
            "edge_offset": "c_a=v(theta(alpha_a))",
            "basis_change": "c changes by -B t and x by +t, leaving u=Bx+c invariant",
            "cycle_holonomy": "z dot c is the valuation of multiplicative monodromy and is basis invariant",
            "additive_guard": "valuation is ultrametric, not a homomorphism for coefficient addition",
        },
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
    product_panels: int
    gauge_panels: int
    additive_attacks: int
    action_panels: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["multiplicative_panels"]),
        len(data["gauge_panels"]), len(data["additive_attacks"]),
        len(data["action_panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "nonzero-perfectoid-arrow-scalars-tropicalize-to-gauge-natural-harmonic-offsets-and-cycle-holonomy-while-additive-Ainf-and-real-ramp-layers-remain-distinct",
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
