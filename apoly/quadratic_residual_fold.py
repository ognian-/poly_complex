"""Work 675: exact positive quadratic residual folds.

For a positive form split into retained and vertical coordinates, the Schur
form, vertical form, and coupling reconstruct the source exactly.  Exact
rational calculations test the completed-square, block-LDL, determinant,
inverse-block, and section-distortion identities on a bounded integer corpus.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work675-quadratic-residual-fold/v1"
ARCHIVE_PATH = "evidence/quadratic-residual-fold-v1.json"
EXPECTED_REPORT_DIGEST = "27ee73bd84711a3efb59f6e2d01a57b2daff31b76b58a21bff5ead05f2bd006c"
SOURCE_PINS = (
    ("work-674.md", "37afe7c2c9457d5eb9cf63e45808dbce1e2d1ffd6c20ff3e22c3b502ce5cd954"),
    ("apoly/metric_provenance_transfer.py", "fd519576faf5c86b7f6d7bbcb185ce368bd5d44f88739b1851615366ba30c7bf"),
    ("evidence/metric-provenance-transfer-v1.json", "d87436a4cb1781403552d5c184526fa098d197849373e9dd07edfa4d655f60e6"),
    ("work-616.md", "dc77289557da0a25f5a6b679f944732c5e6e94ed0e89a9aeb89b21282ba6c599"),
    ("theory-43.md", "1c88bbe6a9bb9fd2a8b51bc642bdd6b1807ae2df4a93088db516d00a1d1d321f"),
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


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def matrix(rows):
    return tuple(tuple(Fraction(value) for value in row) for row in rows)


def shape(a):
    return len(a), len(a[0]) if a else 0


def transpose(a):
    rows, cols = shape(a)
    return tuple(tuple(a[i][j] for i in range(rows)) for j in range(cols))


def matmul(a, b):
    rows, inner = shape(a)
    inner_b, cols = shape(b)
    if inner != inner_b:
        raise ValueError("matrix shape")
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(inner)), Fraction(0))
                       for j in range(cols)) for i in range(rows))


def madd(a, b):
    return tuple(tuple(x + y for x, y in zip(row_a, row_b)) for row_a, row_b in zip(a, b))


def msub(a, b):
    return tuple(tuple(x - y for x, y in zip(row_a, row_b)) for row_a, row_b in zip(a, b))


def mneg(a):
    return tuple(tuple(-x for x in row) for row in a)


def identity(n):
    return tuple(tuple(Fraction(i == j) for j in range(n)) for i in range(n))


def zeros(rows, cols):
    return tuple(tuple(Fraction(0) for _ in range(cols)) for _ in range(rows))


def block_matrix(tl, tr, bl, br):
    top = tuple(tuple(tl[i]) + tuple(tr[i]) for i in range(len(tl)))
    bottom = tuple(tuple(bl[i]) + tuple(br[i]) for i in range(len(bl)))
    return top + bottom


def submatrix(a, row_start, row_stop, col_start, col_stop):
    return tuple(tuple(a[i][j] for j in range(col_start, col_stop))
                 for i in range(row_start, row_stop))


def inverse(a):
    n, m = shape(a)
    if n != m:
        raise ValueError("inverse shape")
    work = [list(row) + list(identity(n)[i]) for i, row in enumerate(a)]
    for col in range(n):
        pivot = next((row for row in range(col, n) if work[row][col]), None)
        if pivot is None:
            raise ZeroDivisionError("singular matrix")
        work[col], work[pivot] = work[pivot], work[col]
        value = work[col][col]
        work[col] = [entry / value for entry in work[col]]
        for row in range(n):
            if row != col and work[row][col]:
                factor = work[row][col]
                work[row] = [x - factor * y for x, y in zip(work[row], work[col])]
    return tuple(tuple(row[n:]) for row in work)


def determinant(a):
    n, m = shape(a)
    if n != m:
        raise ValueError("determinant shape")
    work = [list(row) for row in a]
    result = Fraction(1)
    for col in range(n):
        pivot = next((row for row in range(col, n) if work[row][col]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            result = -result
        value = work[col][col]
        result *= value
        for row in range(col + 1, n):
            if work[row][col]:
                factor = work[row][col] / value
                for j in range(col, n):
                    work[row][j] -= factor * work[col][j]
    return result


def rank(a):
    if not a:
        return 0
    rows, cols = shape(a)
    work = [list(row) for row in a]
    pivot_row = 0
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
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def quad(a, vector):
    column = tuple((Fraction(value),) for value in vector)
    return matmul(transpose(column), matmul(a, column))[0][0]


def concatenate_vectors(left, right):
    return tuple(Fraction(value) for value in (*left, *right))


def leading_positive(a):
    n, m = shape(a)
    return n == m and all(determinant(submatrix(a, 0, k, 0, k)) > 0 for k in range(1, n + 1))


def quadratic_package(g, retained):
    n = len(g)
    h = retained
    ghh = submatrix(g, 0, h, 0, h)
    ghv = submatrix(g, 0, h, h, n)
    gvh = submatrix(g, h, n, 0, h)
    gvv = submatrix(g, h, n, h, n)
    inv_v = inverse(gvv)
    coupling = matmul(inv_v, gvh)
    correction = matmul(ghv, coupling)
    effective = msub(ghh, correction)
    left = block_matrix(identity(h), transpose(coupling), zeros(n - h, h), identity(n - h))
    diagonal = block_matrix(effective, zeros(h, n - h), zeros(n - h, h), gvv)
    right = block_matrix(identity(h), zeros(h, n - h), coupling, identity(n - h))
    reconstructed = matmul(left, matmul(diagonal, right))
    return {
        "ghh": ghh,
        "ghv": ghv,
        "gvh": gvh,
        "gvv": gvv,
        "effective": effective,
        "coupling": coupling,
        "correction": correction,
        "reconstructed": reconstructed,
    }


def generated_forms():
    rows = []
    for n in range(2, 8):
        for seed in range(18):
            b = [[Fraction(0) for _ in range(n)] for _ in range(n)]
            for i in range(n):
                b[i][i] = 1 + (seed + 2 * i) % 3
                for j in range(i + 1, n):
                    b[i][j] = ((seed + 2 * i + 3 * j + i * j) % 5) - 2
            b = matrix(b)
            g = matmul(transpose(b), b)
            for retained in range(1, n):
                rows.append((f"generated-n{n}-s{seed}-h{retained}", g, retained))
        diagonal = matrix(tuple(tuple((i + 1) if i == j else 0 for j in range(n)) for i in range(n)))
        for retained in range(1, n):
            rows.append((f"diagonal-n{n}-h{retained}", diagonal, retained))
    for effective in (1, 2, 3):
        for vertical in (1, 2, 3):
            for coupling in (-2, -1, 0, 1, 2):
                g = matrix(((effective + coupling * coupling * vertical, coupling * vertical),
                            (coupling * vertical, vertical)))
                rows.append((f"residual-e{effective}-v{vertical}-a{coupling}", g, 1))
    unique = {}
    for identifier, g, retained in rows:
        unique[(g, retained)] = (identifier, g, retained)
    return tuple(unique[key] for key in sorted(unique, key=repr))


def test_vectors(n, seed):
    vectors = []
    vectors.extend(tuple(Fraction(i == j) for i in range(n)) for j in range(n))
    vectors.extend(tuple(Fraction(-1 if (i + shift) % 2 else 1) for i in range(n)) for shift in range(2))
    vectors.append(tuple(Fraction(1) for _ in range(n)))
    vectors.append(tuple(Fraction(i + 1) for i in range(n)))
    for shift in range(5):
        vectors.append(tuple(Fraction(((seed + 2 * i + shift) % 5) - 2) for i in range(n)))
    return tuple(dict.fromkeys(vectors))


def encoded(a):
    return tuple(tuple((value.numerator, value.denominator) for value in row) for row in a)


@dataclass(frozen=True, slots=True)
class EffectiveCollision:
    effective: tuple[tuple[tuple[int, int], ...], ...]
    left_identifier: str
    right_identifier: str
    left_source: tuple[tuple[tuple[int, int], ...], ...]
    right_source: tuple[tuple[tuple[int, int], ...], ...]
    left_vertical: tuple[tuple[tuple[int, int], ...], ...]
    right_vertical: tuple[tuple[tuple[int, int], ...], ...]
    left_coupling: tuple[tuple[tuple[int, int], ...], ...]
    right_coupling: tuple[tuple[tuple[int, int], ...], ...]
    source_matrices_differ: bool
    residual_packages_differ: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    forms: int
    dimensions: tuple[int, ...]
    coupled_forms: int
    orthogonal_split_forms: int
    fractional_effective_forms: int
    maximum_denominator: int
    positivity_checks: int
    positivity_failures: int
    block_reconstruction_checks: int
    block_reconstruction_failures: int
    completed_square_checks: int
    completed_square_failures: int
    quotient_minimizer_checks: int
    quotient_minimizer_failures: int
    correction_nonnegative_checks: int
    correction_nonnegative_failures: int
    determinant_checks: int
    determinant_failures: int
    inverse_block_checks: int
    inverse_block_failures: int
    effective_only_collision_classes: int
    full_residual_collision_classes: int
    selected_collision: EffectiveCollision
    corpus_digest: str
    full_residual_package_conservative: bool
    full_residual_package_called_compression: bool
    effective_form_alone_conservative_claimed: bool
    coupling_intrinsic_without_splitting_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 675 source pin changed: {path}")
    forms = generated_forms()
    positivity_checks = positivity_failures = reconstruction_failures = 0
    square_checks = square_failures = minimizer_checks = minimizer_failures = 0
    correction_checks = correction_failures = determinant_failures = inverse_failures = 0
    coupled = orthogonal = fractional = maximum_denominator = 0
    effective_groups = defaultdict(list)
    residual_groups = defaultdict(list)
    case_rows = []
    for case_index, (identifier, g, retained) in enumerate(forms):
        package = quadratic_package(g, retained)
        positivity_claims = (
            leading_positive(g),
            leading_positive(package["gvv"]),
            leading_positive(package["effective"]),
        )
        positivity_checks += len(positivity_claims)
        positivity_failures += sum(not claim for claim in positivity_claims)
        reconstruction_failures += package["reconstructed"] != g
        is_coupled = any(value for row in package["coupling"] for value in row)
        coupled += is_coupled
        orthogonal += not is_coupled
        denominators = [value.denominator for row in package["effective"] for value in row]
        denominators += [value.denominator for row in package["coupling"] for value in row]
        maximum_denominator = max(maximum_denominator, *denominators)
        fractional += any(value > 1 for value in denominators)
        h = retained
        vdim = len(g) - h
        for vector in test_vectors(len(g), case_index):
            horizontal = vector[:h]
            vertical = vector[h:]
            ah = tuple(row[0] for row in matmul(package["coupling"], tuple((x,) for x in horizontal)))
            shifted = tuple(x + y for x, y in zip(vertical, ah))
            left_energy = quad(g, vector)
            right_energy = quad(package["effective"], horizontal) + quad(package["gvv"], shifted)
            square_checks += 1
            square_failures += left_energy != right_energy
            optimum_vertical = tuple(-value for value in ah)
            optimum = concatenate_vectors(horizontal, optimum_vertical)
            minimizer_checks += 1
            minimizer_failures += quad(g, optimum) != quad(package["effective"], horizontal)
            correction_checks += 1
            correction_failures += quad(package["correction"], horizontal) < 0
        determinant_failures += determinant(g) != determinant(package["effective"]) * determinant(package["gvv"])
        inv_g = inverse(g)
        inverse_failures += submatrix(inv_g, 0, h, 0, h) != inverse(package["effective"])
        effective_signature = (retained, len(g) - retained, encoded(package["effective"]))
        residual_signature = (
            effective_signature,
            encoded(package["gvv"]),
            encoded(package["coupling"]),
        )
        row = (identifier, g, retained, package)
        effective_groups[effective_signature].append(row)
        residual_groups[residual_signature].append(row)
        case_rows.append((identifier, encoded(g), retained))
    effective_collisions = []
    for signature, members in effective_groups.items():
        if len({encoded(member[1]) for member in members}) > 1:
            effective_collisions.append((signature, members))
    residual_collisions = []
    for signature, members in residual_groups.items():
        if len({encoded(member[1]) for member in members}) > 1:
            residual_collisions.append((signature, members))
    coupling_pairs = []
    for signature, members in effective_collisions:
        for index, left_member in enumerate(members):
            for right_member in members[index + 1:]:
                if left_member[3]["coupling"] != right_member[3]["coupling"]:
                    residual_control = left_member[0].startswith("residual-") and right_member[0].startswith("residual-")
                    coupling_pairs.append((not residual_control, repr(signature), left_member[0], right_member[0], left_member, right_member))
    _, _, _, _, left, right = sorted(coupling_pairs)[0]
    collision = seal(EffectiveCollision(
        effective=encoded(left[3]["effective"]),
        left_identifier=left[0],
        right_identifier=right[0],
        left_source=encoded(left[1]),
        right_source=encoded(right[1]),
        left_vertical=encoded(left[3]["gvv"]),
        right_vertical=encoded(right[3]["gvv"]),
        left_coupling=encoded(left[3]["coupling"]),
        right_coupling=encoded(right[3]["coupling"]),
        source_matrices_differ=left[1] != right[1],
        residual_packages_differ=(left[3]["gvv"], left[3]["coupling"]) != (right[3]["gvv"], right[3]["coupling"]),
        digest="",
    ))
    checks = (
        positivity_failures == 0,
        reconstruction_failures == 0,
        square_failures == 0,
        minimizer_failures == 0,
        correction_failures == 0,
        determinant_failures == 0,
        inverse_failures == 0,
        coupled > 0,
        orthogonal > 0,
        fractional > 0,
        len(effective_collisions) > 0,
        len(residual_collisions) == 0,
        collision.source_matrices_differ,
        collision.residual_packages_differ,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        forms=len(forms),
        dimensions=tuple(sorted({len(g) for _, g, _ in forms})),
        coupled_forms=coupled,
        orthogonal_split_forms=orthogonal,
        fractional_effective_forms=fractional,
        maximum_denominator=maximum_denominator,
        positivity_checks=positivity_checks,
        positivity_failures=positivity_failures,
        block_reconstruction_checks=len(forms),
        block_reconstruction_failures=reconstruction_failures,
        completed_square_checks=square_checks,
        completed_square_failures=square_failures,
        quotient_minimizer_checks=minimizer_checks,
        quotient_minimizer_failures=minimizer_failures,
        correction_nonnegative_checks=correction_checks,
        correction_nonnegative_failures=correction_failures,
        determinant_checks=len(forms),
        determinant_failures=determinant_failures,
        inverse_block_checks=len(forms),
        inverse_block_failures=inverse_failures,
        effective_only_collision_classes=len(effective_collisions),
        full_residual_collision_classes=len(residual_collisions),
        selected_collision=collision,
        corpus_digest=digest(tuple(case_rows)),
        full_residual_package_conservative=True,
        full_residual_package_called_compression=False,
        effective_form_alone_conservative_claimed=False,
        coupling_intrinsic_without_splitting_claimed=False,
        failures=sum(not check for check in checks),
        conclusion=(
            "a-positive-quadratic-fold-is-exactly-recoordinatized-by-its-"
            "effective-form-vertical-form-and-splitting-coupling-while-the-"
            "Schur-form-alone-forgets-a-nonnegative-section-correction"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "positive_blocks": report.positivity_failures == 0,
        "block_reconstruction_exact": report.block_reconstruction_failures == 0,
        "completed_square_exact": report.completed_square_failures == 0,
        "quotient_minimizer_exact": report.quotient_minimizer_failures == 0,
        "correction_nonnegative": report.correction_nonnegative_failures == 0,
        "determinant_factorization_exact": report.determinant_failures == 0,
        "inverse_retained_block_exact": report.inverse_block_failures == 0,
        "coupled_and_orthogonal_controls": report.coupled_forms > 0 and report.orthogonal_split_forms > 0,
        "effective_collisions_present": report.effective_only_collision_classes > 0,
        "full_residual_collisions_absent": report.full_residual_collision_classes == 0,
        "residual_package_conservative": report.full_residual_package_conservative,
        "residual_package_not_called_compression": not report.full_residual_package_called_compression,
        "effective_not_called_conservative": not report.effective_form_alone_conservative_claimed,
        "coupling_not_called_intrinsic": not report.coupling_intrinsic_without_splitting_claimed,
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
        report.block_reconstruction_failures == 0,
        report.completed_square_failures == 0,
        report.effective_only_collision_classes > 0,
        report.full_residual_collision_classes == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 675 quadratic residual fold")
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
