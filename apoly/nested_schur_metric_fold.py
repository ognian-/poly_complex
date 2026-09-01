"""Work 676: nested Schur folds, splitting gauge, and scoped base change."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from . import quadratic_residual_fold as q675


IDENTIFIER = "Coh_poly/work676-nested-schur-metric-fold/v1"
ARCHIVE_PATH = "evidence/nested-schur-metric-fold-v1.json"
EXPECTED_REPORT_DIGEST = "8b3a8d40949e89b7248bee5075158e76225483f695f9efbaab3eaa6d96fbc74a"
SOURCE_PINS = (
    ("work-675.md", "80fae587bfeb2ddd7f39ee27adaa289677cc5474fa52d5f8308a42522ba2029b"),
    ("apoly/quadratic_residual_fold.py", "ff90c0abe03d268b4dd304166f7e203f4f82e47837480bd080153593aaba39ff"),
    ("evidence/quadratic-residual-fold-v1.json", "435d128167cbd0e2773f7d5a9a28820431224984868891fc6cdf4b877111ae6c"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def column_block(a, start, stop):
    return tuple(tuple(row[j] for j in range(start, stop)) for row in a)


def row_stack(a, b):
    return tuple(a) + tuple(b)


def congruence(g, transform):
    return q675.matmul(q675.transpose(transform), q675.matmul(g, transform))


def change_matrix(n, seed):
    result = [list(row) for row in q675.identity(n)]
    if n == 1:
        result[0][0] = Fraction(-1 if seed % 2 else 2)
    else:
        result[0][1] = Fraction(1 if seed % 2 else -1)
        if seed % 3 == 0:
            result[-1][-1] = Fraction(-1)
    return tuple(tuple(row) for row in result)


def section_shift(vertical, horizontal, seed):
    return tuple(tuple(Fraction(((seed + 2 * i + 3 * j) % 5) - 2)
                       for j in range(horizontal)) for i in range(vertical))


def injective_map(horizontal, seed):
    if horizontal == 1:
        return ((Fraction(2 if seed % 2 else -1),),)
    target = horizontal - 1
    rows = [[Fraction(0) for _ in range(target)] for _ in range(horizontal)]
    for i in range(target):
        rows[i][i] = 1
    for j in range(target):
        rows[-1][j] = Fraction(((seed + j) % 3) - 1)
    return tuple(tuple(row) for row in rows)


def unique_forms():
    unique = {}
    for _, g, _ in q675.generated_forms():
        unique[g] = g
    return tuple(unique[key] for key in sorted(unique, key=repr))


@dataclass(frozen=True, slots=True)
class NestedWitness:
    dimension_split: tuple[int, int, int]
    source: tuple
    direct_effective: tuple
    staged_effective: tuple
    direct_coupling: tuple
    staged_coupling: tuple
    vertical_first_coupling: tuple
    middle_after_vertical: tuple
    digest: str


@dataclass(frozen=True, slots=True)
class GaugeWitness:
    dimensions: tuple[int, int]
    source: tuple
    shift: tuple
    old_effective: tuple
    new_effective: tuple
    old_coupling: tuple
    new_coupling: tuple
    orthogonalized_source: tuple
    orthogonalized_coupling: tuple
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_forms: int
    nested_cases: int
    staged_effective_checks: int
    staged_effective_failures: int
    staged_coupling_checks: int
    staged_coupling_failures: int
    staged_determinant_checks: int
    staged_determinant_failures: int
    nested_reconstruction_checks: int
    nested_reconstruction_failures: int
    gauge_cases: int
    gauge_effective_checks: int
    gauge_effective_failures: int
    gauge_vertical_checks: int
    gauge_vertical_failures: int
    gauge_coupling_checks: int
    gauge_coupling_failures: int
    orthogonalization_checks: int
    orthogonalization_failures: int
    block_base_change_cases: int
    block_base_change_checks: int
    block_base_change_failures: int
    injective_pullback_cases: int
    injective_pullback_checks: int
    injective_pullback_failures: int
    hostile_mixing_cases: int
    hostile_naive_invariance_rejections: int
    selected_nested: NestedWitness
    selected_gauge: GaugeWitness
    corpus_digest: str
    nested_residual_package_conservative: bool
    coupling_called_splitting_invariant: bool
    arbitrary_commutative_base_change_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 676 source pin changed: {path}")
    forms = unique_forms()
    nested_cases = effective_failures = coupling_failures = determinant_failures = reconstruction_failures = 0
    nested_witness = None
    for g in forms:
        n = len(g)
        if n < 3:
            continue
        for h in range(1, n - 1):
            for m in range(1, n - h):
                v = n - h - m
                nested_cases += 1
                first = q675.quadratic_package(g, h + m)
                second = q675.quadratic_package(first["effective"], h)
                direct = q675.quadratic_package(g, h)
                effective_failures += second["effective"] != direct["effective"]
                avh = column_block(first["coupling"], 0, h)
                avm = column_block(first["coupling"], h, h + m)
                lower = q675.msub(avh, q675.matmul(avm, second["coupling"]))
                staged_coupling = row_stack(second["coupling"], lower)
                coupling_failures += staged_coupling != direct["coupling"]
                determinant_failures += q675.determinant(g) != (
                    q675.determinant(first["gvv"])
                    * q675.determinant(second["gvv"])
                    * q675.determinant(second["effective"])
                )
                reconstruction_failures += first["reconstructed"] != g
                reconstruction_failures += second["reconstructed"] != first["effective"]
                if nested_witness is None and any(value for row in lower for value in row):
                    nested_witness = seal(NestedWitness(
                        dimension_split=(h, m, v),
                        source=q675.encoded(g),
                        direct_effective=q675.encoded(direct["effective"]),
                        staged_effective=q675.encoded(second["effective"]),
                        direct_coupling=q675.encoded(direct["coupling"]),
                        staged_coupling=q675.encoded(staged_coupling),
                        vertical_first_coupling=q675.encoded(first["coupling"]),
                        middle_after_vertical=q675.encoded(second["gvv"]),
                        digest="",
                    ))
    gauge_cases = gauge_effective_failures = gauge_vertical_failures = gauge_coupling_failures = 0
    orthogonal_checks = orthogonal_failures = 0
    block_cases = block_checks = block_failures = 0
    injective_cases = injective_checks = injective_failures = 0
    hostile_cases = hostile_rejections = 0
    gauge_witness = None
    original_cases = q675.generated_forms()
    for case_index, (_, g, h) in enumerate(original_cases):
        n = len(g)
        v = n - h
        package = q675.quadratic_package(g, h)
        shift = section_shift(v, h, case_index)
        section_transform = q675.block_matrix(
            q675.identity(h), q675.zeros(h, v), shift, q675.identity(v),
        )
        shifted_g = congruence(g, section_transform)
        shifted = q675.quadratic_package(shifted_g, h)
        gauge_cases += 1
        gauge_effective_failures += shifted["effective"] != package["effective"]
        gauge_vertical_failures += shifted["gvv"] != package["gvv"]
        gauge_coupling_failures += shifted["coupling"] != q675.madd(package["coupling"], shift)
        orthogonal_shift = q675.mneg(package["coupling"])
        orthogonal_transform = q675.block_matrix(
            q675.identity(h), q675.zeros(h, v), orthogonal_shift, q675.identity(v),
        )
        orthogonal_g = congruence(g, orthogonal_transform)
        orthogonal = q675.quadratic_package(orthogonal_g, h)
        orthogonal_checks += 2
        orthogonal_failures += any(value for row in orthogonal["coupling"] for value in row)
        orthogonal_failures += orthogonal["ghh"] != package["effective"]
        if gauge_witness is None and shift != q675.zeros(v, h) and package["coupling"] != q675.zeros(v, h):
            gauge_witness = seal(GaugeWitness(
                dimensions=(h, v),
                source=q675.encoded(g),
                shift=q675.encoded(shift),
                old_effective=q675.encoded(package["effective"]),
                new_effective=q675.encoded(shifted["effective"]),
                old_coupling=q675.encoded(package["coupling"]),
                new_coupling=q675.encoded(shifted["coupling"]),
                orthogonalized_source=q675.encoded(orthogonal_g),
                orthogonalized_coupling=q675.encoded(orthogonal["coupling"]),
                digest="",
            ))
        u = change_matrix(h, case_index)
        w = change_matrix(v, case_index + 1)
        block_transform = q675.block_matrix(u, q675.zeros(h, v), q675.zeros(v, h), w)
        changed_g = congruence(g, block_transform)
        changed = q675.quadratic_package(changed_g, h)
        expected_effective = congruence(package["effective"], u)
        expected_vertical = congruence(package["gvv"], w)
        expected_coupling = q675.matmul(q675.inverse(w), q675.matmul(package["coupling"], u))
        block_cases += 1
        claims = (
            changed["effective"] == expected_effective,
            changed["gvv"] == expected_vertical,
            changed["coupling"] == expected_coupling,
        )
        block_checks += len(claims)
        block_failures += sum(not claim for claim in claims)
        pullback = injective_map(h, case_index)
        hp = len(pullback[0])
        pull_transform = q675.block_matrix(
            pullback, q675.zeros(h, v), q675.zeros(v, hp), q675.identity(v),
        )
        pulled_g = congruence(g, pull_transform)
        pulled = q675.quadratic_package(pulled_g, hp)
        expected_pull_effective = congruence(package["effective"], pullback)
        expected_pull_coupling = q675.matmul(package["coupling"], pullback)
        injective_cases += 1
        claims = (
            pulled["effective"] == expected_pull_effective,
            pulled["gvv"] == package["gvv"],
            pulled["coupling"] == expected_pull_coupling,
            q675.leading_positive(pulled_g),
        )
        injective_checks += len(claims)
        injective_failures += sum(not claim for claim in claims)
        mixing = [list(row) for row in q675.zeros(h, v)]
        mixing[0][0] = 1
        mixing = tuple(tuple(row) for row in mixing)
        hostile_transform = q675.block_matrix(
            q675.identity(h), mixing, q675.zeros(v, h), q675.identity(v),
        )
        hostile_g = congruence(g, hostile_transform)
        hostile = q675.quadratic_package(hostile_g, h)
        hostile_cases += 1
        hostile_rejections += hostile["effective"] != package["effective"]
    checks = (
        nested_cases > 0,
        effective_failures == 0,
        coupling_failures == 0,
        determinant_failures == 0,
        reconstruction_failures == 0,
        gauge_effective_failures == 0,
        gauge_vertical_failures == 0,
        gauge_coupling_failures == 0,
        orthogonal_failures == 0,
        block_failures == 0,
        injective_failures == 0,
        hostile_rejections > 0,
        nested_witness is not None,
        gauge_witness is not None,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        source_forms=len(forms),
        nested_cases=nested_cases,
        staged_effective_checks=nested_cases,
        staged_effective_failures=effective_failures,
        staged_coupling_checks=nested_cases,
        staged_coupling_failures=coupling_failures,
        staged_determinant_checks=nested_cases,
        staged_determinant_failures=determinant_failures,
        nested_reconstruction_checks=2 * nested_cases,
        nested_reconstruction_failures=reconstruction_failures,
        gauge_cases=gauge_cases,
        gauge_effective_checks=gauge_cases,
        gauge_effective_failures=gauge_effective_failures,
        gauge_vertical_checks=gauge_cases,
        gauge_vertical_failures=gauge_vertical_failures,
        gauge_coupling_checks=gauge_cases,
        gauge_coupling_failures=gauge_coupling_failures,
        orthogonalization_checks=orthogonal_checks,
        orthogonalization_failures=orthogonal_failures,
        block_base_change_cases=block_cases,
        block_base_change_checks=block_checks,
        block_base_change_failures=block_failures,
        injective_pullback_cases=injective_cases,
        injective_pullback_checks=injective_checks,
        injective_pullback_failures=injective_failures,
        hostile_mixing_cases=hostile_cases,
        hostile_naive_invariance_rejections=hostile_rejections,
        selected_nested=nested_witness,
        selected_gauge=gauge_witness,
        corpus_digest=digest(tuple(q675.encoded(g) for g in forms)),
        nested_residual_package_conservative=True,
        coupling_called_splitting_invariant=False,
        arbitrary_commutative_base_change_claimed=False,
        failures=sum(not check for check in checks),
        conclusion=(
            "positive-quadratic-elimination-is-associative-with-composed-"
            "coupling-the-effective-form-is-splitting-gauge-invariant-and-"
            "base-change-holds-for-fold-preserving-block-or-injective-maps"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "staged_effective_exact": report.staged_effective_failures == 0,
        "staged_coupling_exact": report.staged_coupling_failures == 0,
        "staged_determinant_exact": report.staged_determinant_failures == 0,
        "nested_reconstruction_exact": report.nested_reconstruction_failures == 0,
        "gauge_effective_invariant": report.gauge_effective_failures == 0,
        "gauge_vertical_invariant": report.gauge_vertical_failures == 0,
        "gauge_coupling_affine": report.gauge_coupling_failures == 0,
        "orthogonal_gauge_exact": report.orthogonalization_failures == 0,
        "block_base_change_exact": report.block_base_change_failures == 0,
        "injective_pullback_exact": report.injective_pullback_failures == 0,
        "nonpreserving_mixing_rejected": report.hostile_naive_invariance_rejections > 0,
        "nested_package_conservative": report.nested_residual_package_conservative,
        "coupling_not_intrinsic": not report.coupling_called_splitting_invariant,
        "no_arbitrary_base_change": not report.arbitrary_commutative_base_change_claimed,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes()
    )
    checks = (
        report.failures == 0,
        report.staged_effective_failures == 0,
        report.staged_coupling_failures == 0,
        report.gauge_coupling_failures == 0,
        report.block_base_change_failures == 0,
        report.hostile_naive_invariance_rejections > 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 676 nested Schur metric fold")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
