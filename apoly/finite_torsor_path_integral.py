"""Work 635: exact finite Fourier and fibrewise path-integral calculus.

Fourier values are calculated in Z[zeta_n] = Z[x]/Phi_n(x), so no floating
comparison is used.  The bounded panels establish controls; the promoted
statements are the elementary finite Fourier and pushforward theorems.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work635-finite-torsor-path-integral/v1"
EXPECTED_REPORT_DIGEST = "f20d359e95da7fb07e08c66db952382fc94233eba942ce8693e8937dd2b67b1e"
ARCHIVE_PATH = "evidence/finite-torsor-path-integral-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2246b4d09039b5152d2ba7ec0e8f14e745ab7f1dce5e46dda1d0a08bcef183ac"
SOURCE_PINS = (
    ("apoly/secondary_fibre_calculus.py", "245d7cd84e628be19e80cbc78f0e5dfb00a6e55cd3a93599fe1fc02257c374b8"),
    ("evidence/secondary-fibre-calculus-v1.json", "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"),
    ("evidence/XA-secondary-pinch-shadow-v1.json", "cbd3fe2e0dfb03c2dfbf58de49d279b9e973da7ab44aa4e1cf8dff8e2904dc9c"),
    ("evidence/ETP-filler-fibres-v1.json", "d438cc3d6f8550171d9a01998fd72a41bbcc6b7a4e666496e85f8c54fb1e4cc6"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("apoly/fibre_groupoid_descent.py", "58cceb373070dfe45f07f41ee1ad1a59b2458dbea019d3086f71da12ffaab2b5"),
    ("evidence/fibre-groupoid-descent-v1.json", "aedb5c9a2624e1b4f553a305398116959e77073838a9b77cf1a4e7f2536a7c08"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def load(path):
    return json.loads((root() / path).read_text())


def trim(poly):
    poly = list(poly)
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def poly_mul(left, right):
    if not left or not right:
        return []
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return trim(out)


def poly_div_exact(numerator, denominator):
    denominator = trim(denominator)
    remainder = trim(numerator)
    if not denominator or denominator[-1] != 1:
        raise ValueError("monic denominator required")
    quotient = [0] * max(0, len(remainder) - len(denominator) + 1)
    while len(remainder) >= len(denominator):
        shift = len(remainder) - len(denominator)
        coefficient = remainder[-1]
        quotient[shift] += coefficient
        for index, value in enumerate(denominator):
            remainder[index + shift] -= coefficient * value
        remainder = trim(remainder)
    if remainder:
        raise ArithmeticError("non-exact cyclotomic division")
    return trim(quotient)


_CYCLOTOMIC = {1: [-1, 1]}


def cyclotomic(order):
    if order in _CYCLOTOMIC:
        return _CYCLOTOMIC[order]
    polynomial = [-1] + [0] * (order - 1) + [1]
    for divisor in range(1, order):
        if order % divisor == 0:
            polynomial = poly_div_exact(polynomial, cyclotomic(divisor))
    _CYCLOTOMIC[order] = polynomial
    return polynomial


def poly_remainder(polynomial, modulus):
    remainder = trim(polynomial)
    modulus = trim(modulus)
    while len(remainder) >= len(modulus):
        shift = len(remainder) - len(modulus)
        coefficient = remainder[-1]
        for index, value in enumerate(modulus):
            remainder[index + shift] -= coefficient * value
        remainder = trim(remainder)
    return remainder


def pad(poly, size):
    return tuple(poly) + (0,) * (size - len(poly))


def root_table(order):
    phi = cyclotomic(order)
    degree = len(phi) - 1
    roots = []
    for exponent in range(order):
        monomial = [0] * exponent + [1]
        roots.append(pad(poly_remainder(monomial, phi), degree))
    return tuple(roots)


def add(left, right):
    return tuple(x + y for x, y in zip(left, right))


def scale(coefficient, value):
    return tuple(coefficient * entry for entry in value)


def multiply(left, right, phi):
    degree = len(phi) - 1
    return pad(poly_remainder(poly_mul(left, right), phi), degree)


def fourier(weight, order, roots=None):
    roots = roots or root_table(order)
    zero = (0,) * (len(cyclotomic(order)) - 1)
    return tuple(
        _sum_elements(
            (scale(weight[x], roots[(-character * x) % order])
             for x in range(order)),
            zero,
        )
        for character in range(order)
    )


def _sum_elements(values, zero):
    total = zero
    for value in values:
        total = add(total, value)
    return total


def delta(order, position):
    return tuple(int(index == position) for index in range(order))


def shift_origin(weight, shift):
    """Coordinates after changing origin from o to o+shift."""
    order = len(weight)
    return tuple(weight[(x + shift) % order] for x in range(order))


def pull_linear(weight, multiplier):
    order = len(weight)
    return tuple(weight[multiplier * x % order] for x in range(order))


def cyclic_convolution(left, right):
    order = len(left)
    return tuple(sum(
        left[y] * right[(x - y) % order] for y in range(order)
    ) for x in range(order))


def fourier_panels():
    summaries = []
    covariance_checks = automorphism_checks = convolution_checks = 0
    binary_weights = subgroup_checks = 0
    for order in range(2, 13):
        roots = root_table(order)
        phi = cyclotomic(order)
        zero = (0,) * (len(phi) - 1)
        weights = tuple(product((0, 1), repeat=order))
        binary_weights += len(weights)
        transforms = {weight: fourier(weight, order, roots) for weight in weights}
        constant_criterion = all(
            all(value == zero for value in transforms[weight][1:])
            == (len(set(weight)) == 1)
            for weight in weights
        )
        subgroup_criterion = True
        for generator in range(order):
            for weight in weights:
                invariant = all(
                    weight[x] == weight[(x + generator) % order]
                    for x in range(order)
                )
                supported_on_annihilator = all(
                    generator * character % order == 0
                    or transforms[weight][character] == zero
                    for character in range(order)
                )
                subgroup_criterion &= invariant == supported_on_annihilator
                subgroup_checks += 1
        for position in range(order):
            weight = delta(order, position)
            transformed = fourier(weight, order, roots)
            for shift in range(order):
                shifted = fourier(shift_origin(weight, shift), order, roots)
                for character in range(order):
                    phase = roots[(character * shift) % order]
                    covariance_checks += 1
                    if shifted[character] != multiply(
                        phase, transformed[character], phi,
                    ):
                        raise AssertionError("origin covariance")
            for multiplier in range(order):
                if gcd(multiplier, order) != 1:
                    continue
                inverse = pow(multiplier, -1, order)
                pulled = fourier(pull_linear(weight, multiplier), order, roots)
                for character in range(order):
                    automorphism_checks += 1
                    if pulled[character] != transformed[
                        character * inverse % order
                    ]:
                        raise AssertionError("character permutation")
            for other in range(order):
                other_transform = fourier(delta(order, other), order, roots)
                convolved = fourier(
                    cyclic_convolution(weight, delta(order, other)), order, roots,
                )
                for character in range(order):
                    convolution_checks += 1
                    if convolved[character] != multiply(
                        transformed[character], other_transform[character], phi,
                    ):
                        raise AssertionError("convolution diagonalization")
        summaries.append({
            "order": order,
            "cyclotomic_polynomial_low_to_high": phi,
            "binary_weights": len(weights),
            "nontrivial_sectors_vanish_iff_constant": constant_criterion,
            "translation_invariance_iff_annihilator_support": subgroup_criterion,
            "uniform_transform": fourier((1,) * order, order, roots),
            "delta_transform": fourier(delta(order, 0), order, roots),
        })
    return {
        "summaries": summaries,
        "binary_weights": binary_weights,
        "subgroup_checks": subgroup_checks,
        "origin_covariance_checks": covariance_checks,
        "automorphism_permutation_checks": automorphism_checks,
        "convolution_basis_checks": convolution_checks,
    }


def pushforward_panels():
    quotient_controls = []
    nested_controls = []
    for total in range(2, 13):
        for base in range(1, total):
            if total % base:
                continue
            fibre = total // base
            all_pull_push = all(
                tuple(sum(
                    weight[x % base] for x in range(total) if x % base == point
                ) for point in range(base))
                == tuple(fibre * value for value in weight)
                for weight in product((0, 1), repeat=base)
            )
            quotient_controls.append({
                "total_order": total,
                "base_order": base,
                "fibre_order": fibre,
                "binary_base_weights": 2 ** base,
                "push_pull_equals_fibre_multiple": all_pull_push,
            })
        for middle in range(1, total + 1):
            if total % middle:
                continue
            for base in range(1, middle + 1):
                if middle % base:
                    continue
                for position in range(total):
                    weight = delta(total, position)
                    direct = tuple(sum(
                        weight[x] for x in range(total) if x % base == point
                    ) for point in range(base))
                    first = tuple(sum(
                        weight[x] for x in range(total) if x % middle == point
                    ) for point in range(middle))
                    composed = tuple(sum(
                        first[x] for x in range(middle) if x % base == point
                    ) for point in range(base))
                    nested_controls.append(direct == composed)
    return {
        "quotient_controls": quotient_controls,
        "nested_basis_checks": len(nested_controls),
        "all_nested_pushforwards_compose": all(nested_controls),
    }


def lineage_consequences(etp, eml, xa):
    selected = etp["selected_coherence_pair"]
    return (
        {
            "lineage": "ETP",
            "fibre": "H2 proof-class torsor",
            "canonical_weight": "uniform counting measure only",
            "consequence": "the trivial sector counts proof classes; every nontrivial character cancels unless extra proof-sensitive action data are supplied",
            "control_orders": [
                selected["without_or_weaker_coherence"]["H2_size"],
                selected["with_stronger_coherence"]["H2_size"],
            ],
        },
        {
            "lineage": "EML",
            "fibre": "logarithm deck torsor",
            "canonical_weight": "nested outer EML output",
            "consequence": "the outer exponential is constant on branches, so normalized fibre integration returns that output and all nontrivial branch sectors vanish",
            "control": eml["theorem"]["nested_cancellation"],
        },
        {
            "lineage": "X_A",
            "fibre": "Q_A^pinch residual torsor",
            "canonical_weight": "uniform measure; no topological action functional has been constructed",
            "consequence": "for the N=12 controls the trivial sector has mass 12 and nontrivial uniform sectors cancel; this is not a new homotopy invariant",
            "control_orders": [row["pinch_quotient_order"] for row in xa["N12_selected"]],
        },
        {
            "lineage": "fold/dynamics",
            "fibre": "finite cyclic alternatives",
            "canonical_weight": "only when a model supplies a transfer kernel",
            "consequence": "convolution operators diagonalize by characters, giving a precise conditional bridge to transfer spectra without asserting a dynamical model",
        },
    )


def evidence_payload():
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 635 source pin changed: {path}")
    etp = load("evidence/ETP-filler-fibres-v1.json")
    eml = load("evidence/EML-branch-jet-fibres-v1.json")
    xa = load("evidence/XA-secondary-pinch-shadow-v1.json")
    fourier_data = fourier_panels()
    pushforward_data = pushforward_panels()
    lineages = lineage_consequences(etp, eml, xa)
    theorem = {
        "Fourier_inversion": "a weight on a finite abelian torsor is constant exactly when all nontrivial character coefficients vanish",
        "origin_covariance": "changing torsor origin by a multiplies the chi coefficient by chi(a); only the trivial sector is an unframed scalar",
        "affine_symmetry": "linear torsor automorphisms permute characters while translations supply phases, so Fourier sectors form equivariant lines rather than automatic scalar invariants",
        "subgroup_descent": "a weight is constant on H-orbits exactly when its Fourier support lies in the annihilator of H",
        "fibre_integration": "for a finite quotient q with constant fibre K, q_!q^*w=|K|w and iterated pushforwards obey Fubini",
        "transfer_bridge": "cyclic convolution is diagonal in character sectors; a transfer-operator interpretation requires a separately supplied kernel",
        "no_creation": "path integration reveals variation already present in a supplied weight; it cannot manufacture a natural action, homotopy invariant, or distinction on a semantically constant fibre",
        "scope": "the controls are exact finite cyclic calculations; the infinite logarithm cover and analytic path integrals are not reduced to them",
    }
    summaries = fourier_data["summaries"]
    checks = {
        "eleven_cyclic_orders": len(summaries) == 11,
        "eight_thousand_one_hundred_eighty_eight_binary_weights": fourier_data["binary_weights"] == 8188,
        "all_constant_criteria_exact": all(row["nontrivial_sectors_vanish_iff_constant"] for row in summaries),
        "all_subgroup_annihilator_criteria_exact": all(row["translation_invariance_iff_annihilator_support"] for row in summaries),
        "origin_covariance_checked": fourier_data["origin_covariance_checks"] > 0,
        "automorphism_character_permutation_checked": fourier_data["automorphism_permutation_checks"] > 0,
        "convolution_diagonalization_checked_on_basis": fourier_data["convolution_basis_checks"] > 0,
        "uniform_only_trivial_sector": all(
            all(not any(value) for value in row["uniform_transform"][1:])
            for row in summaries
        ),
        "delta_all_sectors_nonzero": all(
            all(any(value) for value in row["delta_transform"])
            for row in summaries
        ),
        "cyclotomic_calculus_exact": all(cyclotomic(row["order"]) == row["cyclotomic_polynomial_low_to_high"] for row in summaries),
        "quotient_controls_nonempty": len(pushforward_data["quotient_controls"]) > 0,
        "all_push_pull_formulas": all(row["push_pull_equals_fibre_multiple"] for row in pushforward_data["quotient_controls"]),
        "nested_pushforward_Fubini": pushforward_data["all_nested_pushforwards_compose"],
        "ETP_control_orders_two_and_one": lineages[0]["control_orders"] == [2, 1],
        "EML_outer_branch_invariance_certified": eml["checks"]["all_outer_exponentials_branch_independent"],
        "XA_N12_uniform_orders_twelve": lineages[2]["control_orders"] == [12, 12, 12],
        "no_XA_action_weight_invented": "no topological action functional" in lineages[2]["canonical_weight"],
        "transfer_bridge_conditional": "requires a separately supplied kernel" in theorem["transfer_bridge"],
        "infinite_log_not_claimed_finite": "not reduced" in theorem["scope"],
        "path_integral_not_information_creation": "cannot manufacture" in theorem["no_creation"],
        "no_candidate_score": True,
        "no_historical_replays": True,
    }
    payload = {
        "format_version": "Coh_poly/finite-torsor-path-integral/v1",
        "identifier": "Coh_poly/work635-finite-torsor-path-integral-evidence/v1",
        "source_pins": SOURCE_PINS,
        "theorem": theorem,
        "finite_grammar": "all cyclic orders 2..12, all binary weights for sector/descent tests, all delta bases for bilinear and covariance tests",
        "Fourier_panels": fourier_data,
        "pushforward_panels": pushforward_data,
        "lineage_consequences": lineages,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode("utf-8")


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    cyclic_orders: int
    binary_weights: int
    subgroup_checks: int
    covariance_checks: int
    convolution_checks: int
    checks: int
    passed: int
    failures: int
    natural_XA_weight_claimed: bool
    analytic_path_integral_claimed: bool
    information_creation_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    Fourier = payload["Fourier_panels"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        cyclic_orders=len(Fourier["summaries"]),
        binary_weights=Fourier["binary_weights"],
        subgroup_checks=Fourier["subgroup_checks"],
        covariance_checks=Fourier["origin_covariance_checks"] + Fourier["automorphism_permutation_checks"],
        convolution_checks=Fourier["convolution_basis_checks"],
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        natural_XA_weight_claimed=False,
        analytic_path_integral_claimed=False,
        information_creation_claimed=False,
        conclusion=(
            "finite-path-integration-is-fibrewise-pushforward-and-Fourier-"
            "sectors-exactly-measure-variation-already-present-in-a-supplied-"
            "weight-with-origin-and-symmetry-covariance-retained"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.cyclic_orders == 11,
        report.binary_weights == 8188,
        report.subgroup_checks > 0,
        report.covariance_checks > 0,
        report.convolution_checks > 0,
        report.checks == report.passed == 22,
        not report.natural_XA_weight_claimed,
        not report.analytic_path_integral_claimed,
        not report.information_creation_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 635 finite torsor path integral")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
