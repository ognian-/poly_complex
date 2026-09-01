"""Work 677: singular residual metric folds with harmonic data.

Positive-semidefinite block forms admit a generalized Schur fold because
positivity forces the cross block into the range of the vertical form.  The
coupling is then a class modulo the vertical harmonic kernel.  Exact bounded
calculations test reconstruction, completed squares, Moore--Penrose
representatives, minimizer fibres, and nested composition modulo harmonics.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
from itertools import combinations, product
import json
from pathlib import Path

import sympy as sp

from . import quadratic_residual_fold as q675


IDENTIFIER = "Coh_poly/work677-singular-harmonic-metric-fold/v1"
ARCHIVE_PATH = "evidence/singular-harmonic-metric-fold-v1.json"
EXPECTED_REPORT_DIGEST = "58e1489224996b8bd2c348ab6da21d744eed42922e2ddf6c7f7c2919bcdbe7c6"
SOURCE_PINS = (
    ("work-676.md", "71e589e6190df4e1deb652c39df072b2711d0fcc76613a1b3e2d49d236b83fa8"),
    ("apoly/nested_schur_metric_fold.py", "3a0d5487119bea52120fd6ffa20a51b0f889ec069c2730a3e774334ef980049c"),
    ("evidence/nested-schur-metric-fold-v1.json", "e4f01a23273fc6b59010b8c080686609ad11d8f9cb1352aeb708b97ecbe6b681"),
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


def rref(a):
    if not a:
        return tuple(), tuple()
    rows, cols = q675.shape(a)
    work = [list(row) for row in a]
    pivot_row = 0
    pivots = []
    for col in range(cols):
        pivot = next((row for row in range(pivot_row, rows) if work[row][col]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        value = work[pivot_row][col]
        work[pivot_row] = [entry / value for entry in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][col]:
                factor = work[row][col]
                work[row] = [x - factor * y for x, y in zip(work[row], work[pivot_row])]
        pivots.append(col)
        pivot_row += 1
        if pivot_row == rows:
            break
    return tuple(tuple(row) for row in work), tuple(pivots)


def nullspace(a):
    rows, cols = q675.shape(a)
    reduced, pivots = rref(a)
    free = tuple(col for col in range(cols) if col not in pivots)
    basis = []
    for free_col in free:
        vector = [Fraction(0) for _ in range(cols)]
        vector[free_col] = 1
        for row, pivot_col in enumerate(pivots):
            vector[pivot_col] = -reduced[row][free_col]
        basis.append(tuple(vector))
    return tuple(basis)


def solve_columns(a, b):
    n, m = q675.shape(a)
    rows_b, rhs = q675.shape(b)
    if n != m or rows_b != n:
        raise ValueError("solve shape")
    augmented = tuple(tuple(a[i]) + tuple(b[i]) for i in range(n))
    reduced, pivots_all = rref(augmented)
    pivots = tuple(pivot for pivot in pivots_all if pivot < n)
    for row in reduced:
        if not any(row[:n]) and any(row[n:]):
            return None
    result = [[Fraction(0) for _ in range(rhs)] for _ in range(n)]
    for row, pivot_col in enumerate(pivots):
        for j in range(rhs):
            result[pivot_col][j] = reduced[row][n + j]
    return tuple(tuple(row) for row in result)


def pseudo_inverse(a):
    sym = sp.Matrix([[sp.Rational(value.numerator, value.denominator) for value in row] for row in a])
    result = sym.pinv()
    return tuple(tuple(Fraction(int(result[i, j].p), int(result[i, j].q))
                       for j in range(result.cols)) for i in range(result.rows))


def principal_psd(a):
    n, m = q675.shape(a)
    if n != m or a != q675.transpose(a):
        return False
    for size in range(1, n + 1):
        for indices in combinations(range(n), size):
            minor = tuple(tuple(a[i][j] for j in indices) for i in indices)
            if q675.determinant(minor) < 0:
                return False
    return True


def generalized_package(g, retained):
    n = len(g)
    h = retained
    ghh = q675.submatrix(g, 0, h, 0, h)
    ghv = q675.submatrix(g, 0, h, h, n)
    gvh = q675.submatrix(g, h, n, 0, h)
    gvv = q675.submatrix(g, h, n, h, n)
    coupling = solve_columns(gvv, gvh)
    harmonic = nullspace(gvv)
    if coupling is None:
        return {
            "range_condition": False,
            "ghh": ghh,
            "ghv": ghv,
            "gvh": gvh,
            "gvv": gvv,
            "harmonic": harmonic,
        }
    effective = q675.msub(ghh, q675.matmul(ghv, coupling))
    correction = q675.matmul(ghv, coupling)
    reconstructed = q675.block_matrix(
        q675.madd(effective, q675.matmul(q675.transpose(coupling), q675.matmul(gvv, coupling))),
        q675.matmul(q675.transpose(coupling), gvv),
        q675.matmul(gvv, coupling),
        gvv,
    )
    pinv = pseudo_inverse(gvv)
    mp_coupling = q675.matmul(pinv, gvh)
    return {
        "range_condition": True,
        "ghh": ghh,
        "ghv": ghv,
        "gvh": gvh,
        "gvv": gvv,
        "coupling": coupling,
        "mp_coupling": mp_coupling,
        "effective": effective,
        "correction": correction,
        "harmonic": harmonic,
        "reconstructed": reconstructed,
    }


def generated_forms():
    rows = []
    for h in range(1, 4):
        for v in range(1, 5):
            for vertical_rank in range(v + 1):
                for seed in range(4):
                    transform = [list(row) for row in q675.identity(v)]
                    if v > 1:
                        transform[0][-1] = Fraction((seed % 3) - 1)
                        transform[-1][0] = Fraction(((seed + 1) % 3) - 1)
                        if q675.determinant(tuple(tuple(row) for row in transform)) == 0:
                            transform[-1][0] = 0
                    transform = tuple(tuple(row) for row in transform)
                    diagonal = tuple(tuple(Fraction((i + 1) if i == j and i < vertical_rank else 0)
                                           for j in range(v)) for i in range(v))
                    vertical = q675.matmul(q675.transpose(transform), q675.matmul(diagonal, transform))
                    base = [[Fraction(0) for _ in range(h)] for _ in range(h)]
                    for i in range(h):
                        base[i][i] = 1 + (seed + i) % 3
                        for j in range(i + 1, h):
                            base[i][j] = base[j][i] = Fraction(((seed + i + 2 * j) % 3) - 1)
                    base = q675.madd(q675.matmul(q675.transpose(tuple(tuple(row) for row in base)), tuple(tuple(row) for row in base)), q675.identity(h))
                    coupling = tuple(tuple(Fraction(((seed + 2 * i + 3 * j) % 5) - 2)
                                                   for j in range(h)) for i in range(v))
                    correction = q675.matmul(q675.transpose(coupling), q675.matmul(vertical, coupling))
                    g = q675.block_matrix(
                        q675.madd(base, correction),
                        q675.matmul(q675.transpose(coupling), vertical),
                        q675.matmul(vertical, coupling),
                        vertical,
                    )
                    rows.append((f"h{h}-v{v}-r{vertical_rank}-s{seed}", g, h, coupling))
    unique = {}
    for row in rows:
        unique[(row[1], row[2])] = row
    return tuple(unique[key] for key in sorted(unique, key=repr))


def test_vectors(n, seed):
    rows = [tuple(Fraction(i == j) for i in range(n)) for j in range(n)]
    rows.append(tuple(Fraction(1) for _ in range(n)))
    rows.append(tuple(Fraction(-1 if i % 2 else 1) for i in range(n)))
    rows.extend(tuple(Fraction(((seed + i + shift) % 5) - 2) for i in range(n)) for shift in range(3))
    return tuple(dict.fromkeys(rows))


def encoded_vectors(vectors):
    return tuple(tuple((value.numerator, value.denominator) for value in vector) for vector in vectors)


def column_values(a, vector):
    return tuple(row[0] for row in q675.matmul(a, tuple((value,) for value in vector)))


@dataclass(frozen=True, slots=True)
class HarmonicWitness:
    dimensions: tuple[int, int]
    source: tuple
    vertical: tuple
    effective: tuple
    canonical_coupling: tuple
    moore_penrose_coupling: tuple
    harmonic_basis: tuple
    minimizer_offset: tuple
    distinct_minimizers: tuple
    common_minimum_energy: tuple[int, int]
    digest: str


@dataclass(frozen=True, slots=True)
class RangeFailure:
    source: tuple
    vertical: tuple
    cross: tuple
    harmonic_witness: tuple
    cross_on_harmonic: tuple
    pseudoinverse_coupling: tuple
    reconstruction_with_pseudoinverse_exact: bool
    negative_energy_vector: tuple
    negative_energy: tuple[int, int]
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    forms: int
    singular_forms: int
    nonsingular_forms: int
    psd_principal_checks: int
    psd_principal_failures: int
    automatic_range_checks: int
    automatic_range_failures: int
    reconstruction_checks: int
    reconstruction_failures: int
    completed_square_checks: int
    completed_square_failures: int
    moore_penrose_solution_checks: int
    moore_penrose_solution_failures: int
    coupling_class_checks: int
    coupling_class_failures: int
    harmonic_minimizer_checks: int
    harmonic_minimizer_failures: int
    nullity_checks: int
    nullity_failures: int
    nested_singular_cases: int
    nested_effective_checks: int
    nested_effective_failures: int
    nested_coupling_class_checks: int
    nested_coupling_class_failures: int
    nested_canonical_coupling_mismatches: int
    nested_harmonic_additivity_checks: int
    nested_harmonic_additivity_failures: int
    range_failure_controls: int
    range_failure_rejections: int
    harmonic_witness: HarmonicWitness
    range_failure: RangeFailure
    corpus_digest: str
    harmonic_kernel_retained: bool
    moore_penrose_representative_called_intrinsic: bool
    unchecked_generalized_schur_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 677 source pin changed: {path}")
    forms = generated_forms()
    singular = nonsingular = psd_failures = range_failures = reconstruction_failures = 0
    square_checks = square_failures = mp_failures = class_checks = class_failures = 0
    minimizer_checks = minimizer_failures = nullity_failures = 0
    harmonic_witness = None
    for case_index, (_, g, h, generated_coupling) in enumerate(forms):
        package = generalized_package(g, h)
        v = len(g) - h
        nullity_v = len(package["harmonic"])
        singular += nullity_v > 0
        nonsingular += nullity_v == 0
        psd_failures += not principal_psd(g)
        range_failures += not package["range_condition"]
        reconstruction_failures += package["reconstructed"] != g
        mp_failures += q675.matmul(package["gvv"], package["mp_coupling"]) != package["gvh"]
        difference = q675.msub(generated_coupling, package["coupling"])
        class_checks += 1
        class_failures += q675.matmul(package["gvv"], difference) != q675.zeros(v, h)
        for vector in test_vectors(len(g), case_index):
            horizontal = vector[:h]
            vertical = vector[h:]
            ah = column_values(package["coupling"], horizontal)
            shifted = tuple(x + y for x, y in zip(vertical, ah))
            square_checks += 1
            square_failures += q675.quad(g, vector) != (
                q675.quad(package["effective"], horizontal) + q675.quad(package["gvv"], shifted)
            )
        if package["harmonic"]:
            horizontal = tuple(Fraction(1) for _ in range(h))
            offset = tuple(-value for value in column_values(package["coupling"], horizontal))
            minimizers = [offset]
            for harmonic in package["harmonic"]:
                minimizers.append(tuple(x + y for x, y in zip(offset, harmonic)))
                minimizers.append(tuple(x - 2 * y for x, y in zip(offset, harmonic)))
            energies = tuple(q675.quad(g, tuple(horizontal) + tuple(vertical)) for vertical in minimizers)
            minimum = q675.quad(package["effective"], horizontal)
            minimizer_checks += len(energies)
            minimizer_failures += sum(value != minimum for value in energies)
            if harmonic_witness is None and package["gvv"] != q675.zeros(v, v):
                harmonic_witness = seal(HarmonicWitness(
                    dimensions=(h, v),
                    source=q675.encoded(g),
                    vertical=q675.encoded(package["gvv"]),
                    effective=q675.encoded(package["effective"]),
                    canonical_coupling=q675.encoded(package["coupling"]),
                    moore_penrose_coupling=q675.encoded(package["mp_coupling"]),
                    harmonic_basis=encoded_vectors(package["harmonic"]),
                    minimizer_offset=encoded_vectors((offset,))[0],
                    distinct_minimizers=encoded_vectors(tuple(minimizers[:3])),
                    common_minimum_energy=(minimum.numerator, minimum.denominator),
                    digest="",
                ))
        nullity_failures += (len(g) - q675.rank(g)) != nullity_v
    nested_cases = nested_effective_failures = nested_class_failures = nested_canonical_mismatches = nested_nullity_failures = 0
    for _, g, h, _ in forms:
        total_vertical = len(g) - h
        if total_vertical < 2:
            continue
        for middle in range(1, total_vertical):
            retained_first = h + middle
            first = generalized_package(g, retained_first)
            second = generalized_package(first["effective"], h)
            direct = generalized_package(g, h)
            nested_cases += 1
            nested_effective_failures += second["effective"] != direct["effective"]
            avh = tuple(tuple(row[j] for j in range(h)) for row in first["coupling"])
            avm = tuple(tuple(row[j] for j in range(h, h + middle)) for row in first["coupling"])
            lower = q675.msub(avh, q675.matmul(avm, second["coupling"]))
            composed = tuple(second["coupling"]) + tuple(lower)
            difference = q675.msub(composed, direct["coupling"])
            total_vertical_form = direct["gvv"]
            nested_class_failures += q675.matmul(total_vertical_form, difference) != q675.zeros(total_vertical, h)
            nested_canonical_mismatches += composed != direct["coupling"]
            nested_nullity_failures += len(direct["harmonic"]) != len(first["harmonic"]) + len(second["harmonic"])
    hostile_rows = []
    for scale in (1, 2, 3, 5):
        g = q675.matrix(((scale, 0, 1), (0, 1, 0), (1, 0, 0)))
        package = generalized_package(g, 1)
        vertical = package["gvv"]
        cross = package["gvh"]
        harmonic = nullspace(vertical)[0]
        cross_harmonic = column_values(q675.transpose(cross), harmonic)
        pinv_coupling = q675.matmul(pseudo_inverse(vertical), cross)
        reconstructed = q675.block_matrix(
            q675.madd(package["ghh"], q675.zeros(1, 1)),
            q675.matmul(q675.transpose(pinv_coupling), vertical),
            q675.matmul(vertical, pinv_coupling),
            vertical,
        )
        t = Fraction(-(scale + 1))
        negative_vector = (Fraction(1), Fraction(0), t)
        energy = q675.quad(g, negative_vector)
        hostile_rows.append((g, package, harmonic, cross_harmonic, pinv_coupling, reconstructed, negative_vector, energy))
    rejected = sum(not row[1]["range_condition"] and row[7] < 0 and row[5] != row[0] for row in hostile_rows)
    g, package, harmonic, cross_harmonic, pinv_coupling, reconstructed, negative_vector, energy = hostile_rows[0]
    hostile_witness = seal(RangeFailure(
        source=q675.encoded(g),
        vertical=q675.encoded(package["gvv"]),
        cross=q675.encoded(package["gvh"]),
        harmonic_witness=encoded_vectors((harmonic,))[0],
        cross_on_harmonic=encoded_vectors((cross_harmonic,))[0],
        pseudoinverse_coupling=q675.encoded(pinv_coupling),
        reconstruction_with_pseudoinverse_exact=reconstructed == g,
        negative_energy_vector=encoded_vectors((negative_vector,))[0],
        negative_energy=(energy.numerator, energy.denominator),
        digest="",
    ))
    checks = (
        psd_failures == 0,
        range_failures == 0,
        reconstruction_failures == 0,
        square_failures == 0,
        mp_failures == 0,
        class_failures == 0,
        minimizer_failures == 0,
        nullity_failures == 0,
        singular > 0,
        nonsingular > 0,
        nested_cases > 0,
        nested_effective_failures == 0,
        nested_class_failures == 0,
        nested_nullity_failures == 0,
        nested_canonical_mismatches > 0,
        rejected == len(hostile_rows),
        harmonic_witness is not None,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        forms=len(forms),
        singular_forms=singular,
        nonsingular_forms=nonsingular,
        psd_principal_checks=len(forms),
        psd_principal_failures=psd_failures,
        automatic_range_checks=len(forms),
        automatic_range_failures=range_failures,
        reconstruction_checks=len(forms),
        reconstruction_failures=reconstruction_failures,
        completed_square_checks=square_checks,
        completed_square_failures=square_failures,
        moore_penrose_solution_checks=len(forms),
        moore_penrose_solution_failures=mp_failures,
        coupling_class_checks=class_checks,
        coupling_class_failures=class_failures,
        harmonic_minimizer_checks=minimizer_checks,
        harmonic_minimizer_failures=minimizer_failures,
        nullity_checks=len(forms),
        nullity_failures=nullity_failures,
        nested_singular_cases=nested_cases,
        nested_effective_checks=nested_cases,
        nested_effective_failures=nested_effective_failures,
        nested_coupling_class_checks=nested_cases,
        nested_coupling_class_failures=nested_class_failures,
        nested_canonical_coupling_mismatches=nested_canonical_mismatches,
        nested_harmonic_additivity_checks=nested_cases,
        nested_harmonic_additivity_failures=nested_nullity_failures,
        range_failure_controls=len(hostile_rows),
        range_failure_rejections=rejected,
        harmonic_witness=harmonic_witness,
        range_failure=hostile_witness,
        corpus_digest=digest(tuple((identifier, q675.encoded(g), h) for identifier, g, h, _ in forms)),
        harmonic_kernel_retained=True,
        moore_penrose_representative_called_intrinsic=False,
        unchecked_generalized_schur_claimed=False,
        failures=sum(not check for check in checks),
        conclusion=(
            "positive-semidefinite-folds-have-effective-forms-and-coupling-"
            "classes-modulo-the-retained-harmonic-kernel-while-range-failure-"
            "is-an-unbounded-energy-obstruction-not-a-pseudoinverse-detail"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "source_forms_psd": report.psd_principal_failures == 0,
        "positivity_forces_range": report.automatic_range_failures == 0,
        "singular_reconstruction_exact": report.reconstruction_failures == 0,
        "completed_square_exact": report.completed_square_failures == 0,
        "Moore_Penrose_solves_cross_block": report.moore_penrose_solution_failures == 0,
        "coupling_class_mod_harmonic_exact": report.coupling_class_failures == 0,
        "harmonic_minimizer_fibres_exact": report.harmonic_minimizer_failures == 0,
        "source_nullity_is_harmonic_nullity": report.nullity_failures == 0,
        "nested_effective_exact": report.nested_effective_failures == 0,
        "nested_coupling_class_exact": report.nested_coupling_class_failures == 0,
        "canonical_representatives_can_differ": report.nested_canonical_coupling_mismatches > 0,
        "nested_harmonic_additivity_exact": report.nested_harmonic_additivity_failures == 0,
        "range_failures_rejected": report.range_failure_rejections == report.range_failure_controls,
        "harmonic_retained": report.harmonic_kernel_retained,
        "Moore_Penrose_not_called_intrinsic": not report.moore_penrose_representative_called_intrinsic,
        "no_unchecked_generalized_Schur": not report.unchecked_generalized_schur_claimed,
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
        report.automatic_range_failures == 0,
        report.reconstruction_failures == 0,
        report.nested_coupling_class_failures == 0,
        report.range_failure_rejections == report.range_failure_controls,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 677 singular harmonic metric fold")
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
