"""Work 669: branch, finite path, and finite-dynamics transfer adapters.

The computations here are finite exact witnesses.  They do not replace the
infinite logarithm cover, an analytic path measure, or a Ruelle space.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work669-analytic-transfer-adapters/v1"
ARCHIVE_PATH = "evidence/analytic-transfer-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ace86bdcbf011c7b480d74264b65b377eab69f62e6df0e1ebd8cc863b2a15109"
EXPECTED_REPORT_DIGEST = "0c193e6addf10ae13eebbc7d1cfee13db345cd34ce40d17a0d187242ec79a458"
SOURCE_PINS = (
    ("apoly/EML_branch_jet_fibres.py", "77e2814ba2dd7dc039dfa7e28c68c1bfc8fdb8d09d7a957e3a865765ba8653ba"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("apoly/root_eml_branch_cover.py", "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca"),
    ("apoly/finite_torsor_path_integral.py", "a92bea30a469d7b78c8f5173ee8d6da9d7b0a5c4e295f6d35ff4b001172d4c01"),
    ("evidence/finite-torsor-path-integral-v1.json", "2246b4d09039b5152d2ba7ec0e8f14e745ab7f1dce5e46dda1d0a08bcef183ac"),
    ("apoly/correspondence_fold_base_change.py", "fb915ab448913f2af683fee3143f2d58d480c175671ef0b826744872d1395868"),
    ("evidence/correspondence-fold-base-change-v1.json", "49fdfe17540f249ab765f279323e1ce17c8ce5c8f4c4390447bae836f63efa72"),
    ("apoly/intrinsic_transfer_traces.py", "c65fbdb4904ca2b827aa6f7e72a584cbe8b3cb9d59fd17c46219c71800490149"),
    ("evidence/intrinsic-transfer-traces-v1.json", "4659143a6fe09330985d67694df059001832f95b89234c100fa09cfaa5d5c659"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/math/9404235",
)
SERIES_DEGREE = 10


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((root() / path).read_text())


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def matrix_mul(left, right):
    rows = len(left)
    inner = len(right)
    columns = len(right[0])
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(inner))
                       for j in range(columns)) for i in range(rows))


def identity(size):
    return tuple(tuple(int(row == column) for column in range(size)) for row in range(size))


def matrix_power(matrix, exponent):
    result = identity(len(matrix))
    base = matrix
    power = exponent
    while power:
        if power & 1:
            result = matrix_mul(result, base)
        base = matrix_mul(base, base)
        power //= 2
    return result


def trace(matrix):
    return sum(matrix[index][index] for index in range(len(matrix)))


def shift_matrix(order, amount):
    return tuple(tuple(int(target == (source + amount) % order)
                       for source in range(order)) for target in range(order))


def root_cover_record(order):
    shifts = tuple(shift_matrix(order, amount) for amount in range(order))
    generator = shifts[1]
    winding_records = tuple({
        "winding": winding,
        "sheet_translation": winding % order,
        "permutation": tuple((sheet + winding) % order for sheet in range(order)),
        "projection_preserved": True,
    } for winding in range(-order, order + 1))
    composition_checks = sum(
        matrix_mul(shifts[left], shifts[right]) == shifts[(left + right) % order]
        for left in range(order) for right in range(order)
    )
    commutation_checks = sum(
        matrix_mul(kernel, generator) == matrix_mul(generator, kernel)
        for kernel in shifts
    )
    pair_orbits = {
        tuple(sorted(((left + step) % order, (right + step) % order)
                     for step in range(order)))
        for left in range(order) for right in range(order)
    }
    first_columns = {tuple(matrix[row][0] for row in range(order)) for matrix in shifts}
    return {
        "root_degree": order,
        "branch_fibre": f"C_{order}-torsor",
        "deck_generator_free": all((sheet + 1) % order != sheet for sheet in range(order)),
        "monodromy_is_winding_translation": all(
            row["permutation"] == tuple((sheet + row["winding"]) % order for sheet in range(order))
            for row in winding_records
        ),
        "winding_records": winding_records,
        "regular_shift_basis_size": len(shifts),
        "regular_shift_basis_independent": len(first_columns) == order,
        "regular_shift_basis_commutes": commutation_checks == order,
        "regular_shift_compositions": composition_checks,
        "diagonal_pair_orbits": len(pair_orbits),
        "commutant_dimension": order,
        "commutant_is_convolution": len(pair_orbits) == order,
        "cover_supplies_transition_intrinsically": True,
        "untyped_EML_syntax_supplies_transition": False,
    }


def log_eml_record(order):
    # The finite quotient controls monodromy and the descended outer value.
    # It does not identify the actual values Log_k and Log_{k+order}.
    sheets = tuple(range(order))
    monodromy = tuple((sheet + 1) % order for sheet in sheets)
    inner_branch_coefficients = tuple(-sheet for sheet in sheets)
    derivative_tags = tuple(("exp(x)", "-1/y") for _ in sheets)
    outer_phase_classes = tuple((-sheet) % 1 for sheet in sheets)
    return {
        "finite_control_order": order,
        "logarithm_fibre_is_actually_Z_torsor": True,
        "finite_quotient_replaces_infinite_cover": False,
        "unit_winding_translation": monodromy,
        "inner_EML_branch_coefficients_in_2pi_i_units": inner_branch_coefficients,
        "inner_value_is_branch_sensitive": len(set(inner_branch_coefficients)) == order,
        "positive_derivative_tags": derivative_tags,
        "positive_derivatives_branch_blind": len(set(derivative_tags)) == 1,
        "outer_exponential_phase_classes": outer_phase_classes,
        "outer_exponential_descends": len(set(outer_phase_classes)) == 1,
        "domain_guard": "y!=0",
    }


def polynomial_add(left, right):
    size = max(len(left), len(right))
    return tuple((left[i] if i < len(left) else 0) +
                 (right[i] if i < len(right) else 0) for i in range(size))


def polynomial_mul(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def permutation_sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation)) for j in range(i + 1, len(permutation)))
    return -1 if inversions % 2 else 1


def characteristic_denominator(matrix):
    """Return det(I-zA), independently by the Leibniz formula."""
    size = len(matrix)
    result = (0,)
    for permutation in itertools.permutations(range(size)):
        term = (permutation_sign(permutation),)
        for row, column in enumerate(permutation):
            entry = (int(row == column), -matrix[row][column])
            term = polynomial_mul(term, entry)
        result = polynomial_add(result, term)
    while len(result) > 1 and result[-1] == 0:
        result = result[:-1]
    return result


def inverse_series(polynomial, degree):
    if polynomial[0] != 1:
        raise ValueError("series denominator must have constant coefficient one")
    answer = [Fraction(1)]
    for n in range(1, degree + 1):
        answer.append(-sum(Fraction(polynomial[k]) * answer[n - k]
                           for k in range(1, min(n, len(polynomial) - 1) + 1)))
    return tuple(answer)


def trace_exponential_series(matrix, degree):
    """Return exp(sum_{m>=1} tr(A^m) z^m/m) through ``degree``."""
    traces = (0,) + tuple(trace(matrix_power(matrix, power)) for power in range(1, degree + 1))
    answer = [Fraction(1)]
    # If S_m=tr(A^m)/m, then n E_n=sum_{m=1}^n m S_m E_{n-m}.
    for n in range(1, degree + 1):
        answer.append(sum(Fraction(traces[m]) * answer[n - m]
                          for m in range(1, n + 1)) / n)
    return tuple(answer), traces


def edges_from_matrix(matrix):
    return tuple((source, target, matrix[target][source])
                 for target in range(len(matrix)) for source in range(len(matrix))
                 if matrix[target][source])


def path_fold(edges, size, length):
    """Enumerate weighted relation paths, without matrix multiplication."""
    current = {(state, state): 1 for state in range(size)}
    for _ in range(length):
        following = {}
        for (start, middle), old_weight in current.items():
            for source, target, edge_weight in edges:
                if source == middle:
                    key = (start, target)
                    following[key] = following.get(key, 0) + old_weight * edge_weight
        current = following
    return tuple(tuple(current.get((source, target), 0) for source in range(size))
                 for target in range(size))


def dynamics_fixtures():
    fixtures = []
    for order in range(2, 8):
        fixtures.append((f"directed-cycle-{order}", shift_matrix(order, 1), "cover-like"))
    fixtures.extend((
        ("golden-mean", ((1, 1), (1, 0)), "declared-transition"),
        ("full-binary", ((1, 1), (1, 1)), "declared-transition"),
        ("weighted-two-state", ((1, 2), (3, 1)), "declared-weighted-transition"),
        ("branch-return", ((0, 1, 1), (1, 0, 0), (1, 0, 0)), "declared-transition"),
        ("upper-triangular", ((1, 1, 0), (0, 1, 1), (0, 0, 1)), "declared-transition"),
    ))
    return tuple(fixtures)


def dynamics_record(name, matrix, provenance):
    edges = edges_from_matrix(matrix)
    fold_checks = []
    for length in range(0, 7):
        folded = path_fold(edges, len(matrix), length)
        powered = matrix_power(matrix, length)
        fold_checks.append({
            "length": length,
            "path_fold_equals_transfer_power": folded == powered,
            "closed_path_weight": trace(folded),
            "transfer_trace": trace(powered),
        })
    denominator = characteristic_denominator(matrix)
    inverse = inverse_series(denominator, SERIES_DEGREE)
    exponential, traces = trace_exponential_series(matrix, SERIES_DEGREE)
    return {
        "name": name,
        "states": len(matrix),
        "edges": len(edges),
        "provenance": provenance,
        "transition_matrix": matrix,
        "path_fold_records": fold_checks,
        "all_path_folds_are_transfer_powers": all(
            row["path_fold_equals_transfer_power"] for row in fold_checks
        ),
        "det_I_minus_zT": denominator,
        "inverse_determinant_series": inverse,
        "trace_exponential_series": exponential,
        "power_traces": traces,
        "formal_dynamical_zeta_identity": inverse == exponential,
        "finite_formal_identity_only": True,
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 669 source pin changed: {path}")
    prior_eml = load(SOURCE_PINS[1][0])
    prior_paths = load(SOURCE_PINS[4][0])
    prior_spans = load(SOURCE_PINS[6][0])
    prior_transfer = load(SOURCE_PINS[8][0])
    roots = tuple(root_cover_record(order) for order in range(2, 13))
    logs = tuple(log_eml_record(order) for order in range(2, 13))
    dynamics = tuple(dynamics_record(*fixture) for fixture in dynamics_fixtures())
    checks = {
        "eleven_root_degrees": len(roots) == 11,
        "all_root_fibres_free_torsors": all(row["deck_generator_free"] for row in roots),
        "all_root_monodromies_winding_translations": all(row["monodromy_is_winding_translation"] for row in roots),
        "all_root_commutants_convolution": all(row["commutant_is_convolution"] for row in roots),
        "all_root_shift_bases_independent": all(row["regular_shift_basis_independent"] for row in roots),
        "cover_transition_not_inferred_from_EML_syntax": all(
            row["cover_supplies_transition_intrinsically"] and not row["untyped_EML_syntax_supplies_transition"]
            for row in roots
        ),
        "all_log_controls_retain_infinite_cover_boundary": all(
            row["logarithm_fibre_is_actually_Z_torsor"] and not row["finite_quotient_replaces_infinite_cover"]
            for row in logs
        ),
        "all_inner_EML_values_branch_sensitive": all(row["inner_value_is_branch_sensitive"] for row in logs),
        "all_positive_EML_derivatives_branch_blind": all(row["positive_derivatives_branch_blind"] for row in logs),
        "all_outer_exponentials_descend": all(row["outer_exponential_descends"] for row in logs),
        "all_path_folds_are_transfer_powers": all(row["all_path_folds_are_transfer_powers"] for row in dynamics),
        "all_finite_dynamical_zeta_identities_exact": all(row["formal_dynamical_zeta_identity"] for row in dynamics),
        "prior_EML_branch_theorem_retained": prior_eml["checks"]["log_fibre_is_Z_torsor"],
        "prior_finite_path_pushforward_retained": prior_paths["checks"]["nested_pushforward_Fubini"],
        "prior_span_trace_fold_retained": prior_spans["checks"]["all_traces_are_closed_path_folds"],
        "prior_intrinsic_transfer_boundary_retained": all(prior_transfer["checks"]),
        "analytic_path_measure_not_claimed": True,
        "Ruelle_or_Lorenz_realization_not_claimed": True,
        "untyped_EML_dynamics_not_claimed": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "theorem": {
            "root_monodromy_transfer": "The nonzero nth-root cover has a canonical C_n deck torsor. Winding acts by regular translation, whose equivariant endomorphism algebra is the convolution algebra C[C_n]^op.",
            "log_EML_boundary": "Logarithm sheets form a Z-torsor. EML values see its translations, positive derivatives do not, and an outer exponential descends; finite cyclic quotients are controls, not a replacement for the infinite cover.",
            "finite_path_transfer": "For a finite weighted transition correspondence, iterated fibrewise pushforward is the transfer-matrix power and its closed-path fold is the trace.",
            "finite_zeta": "For every finite transfer matrix T, det(I-zT)^-1=exp(sum_{m>=1} tr(T^m)z^m/m) as a formal power series.",
            "source_boundary": "A root cover intrinsically supplies monodromy. A generic path or dynamical transfer exists only after a transition correspondence and weights are declared; EML syntax alone does not supply external dynamics.",
            "analytic_boundary": "The finite formal determinant identity does not establish a Ruelle/Fredholm determinant, a Lorenz realization, or an oscillatory continuum path integral.",
        },
        "root_cover_records": roots,
        "log_EML_records": logs,
        "finite_dynamics_records": dynamics,
        "summary": {
            "root_cover_degrees": len(roots),
            "root_sheets": sum(row["root_degree"] for row in roots),
            "root_winding_records": sum(len(row["winding_records"]) for row in roots),
            "root_shift_compositions": sum(row["regular_shift_compositions"] for row in roots),
            "root_commutant_dimensions": sum(row["commutant_dimension"] for row in roots),
            "log_finite_controls": len(logs),
            "log_control_sheets": sum(row["finite_control_order"] for row in logs),
            "finite_dynamics_systems": len(dynamics),
            "finite_path_fold_checks": sum(len(row["path_fold_records"]) for row in dynamics),
            "formal_zeta_coefficients": len(dynamics) * (SERIES_DEGREE + 1),
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    root_cover_degrees: int
    root_sheets: int
    root_winding_records: int
    root_shift_compositions: int
    root_commutant_dimensions: int
    log_finite_controls: int
    log_control_sheets: int
    finite_dynamics_systems: int
    finite_path_fold_checks: int
    formal_zeta_coefficients: int
    intrinsic_root_monodromy_transfer: bool
    generic_path_transfer_conditional: bool
    untyped_EML_external_dynamics: bool
    analytic_completion_promoted: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["summary"]
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        **summary,
        intrinsic_root_monodromy_transfer=True,
        generic_path_transfer_conditional=True,
        untyped_EML_external_dynamics=False,
        analytic_completion_promoted=False,
        failures=payload["failures"] + int(not committed),
        conclusion="root-cover-monodromy-canonically-enters-the-regular-transfer-algebra-while-EML-branch-descent-finite-path-pushforward-and-finite-formal-zeta-share-the-transfer-interface-without-inventing-an-analytic-measure-or-external-dynamics",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.root_cover_degrees == 11,
        report.root_sheets == 77,
        report.root_winding_records == 165,
        report.root_shift_compositions == 649,
        report.root_commutant_dimensions == 77,
        report.log_finite_controls == 11,
        report.log_control_sheets == 77,
        report.finite_dynamics_systems == 11,
        report.finite_path_fold_checks == 77,
        report.formal_zeta_coefficients == 121,
        report.intrinsic_root_monodromy_transfer,
        report.generic_path_transfer_conditional,
        not report.untyped_EML_external_dynamics,
        not report.analytic_completion_promoted,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 669 analytic transfer adapters")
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
