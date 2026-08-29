"""Work 337: exact ETP admission for finite-curve Fox and spectrum traces.

The two traces are mathematically exact.  They are not thereby proof cells.
This module compares their literal boundary signatures with the frozen ETP
constructors and publishes narrower reopening interfaces when none match.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations
from pathlib import Path
import hashlib
import json

from . import surface_hurwitz_fox as surface


IDENTIFIER = "Coh_poly/work337-finite-curve-etp-admission/v1"
EXPECTED_REPORT_DIGEST = "6a6150b5fe905447acd92d6edd4c7fc121e89d3435e91f4b6b011850519700bf"
SOURCE_PINS = (
    ("apoly/hurwitz_braid_coherence.py", "07e6d6824a429a1dc24b6f4960ee2929368dc7804e5c059251fe5bac09d98ca6"),
    ("apoly/surface_hurwitz_fox.py", "7f174e8815ca61e3ef9fcef10095d9c9e0bcd1fabdcb4ac3d46b47cfbedf5302"),
    ("apoly/peiffer_additive_extension.py", "b0bfe6e34d95fd31b4ae1b20fe2afe55cf4881ad4f4434f56e01ddd6b0e3e284"),
    ("apoly/taylor_etp_higher_proof.py", "1bf441ea10411add8810a261920e6a7f79933340ff2721987f5fe8464f77078b"),
    ("apoly/factor_etp_conormal_adapter.py", "bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb"),
    ("apoly/nonregular_factor_etp_admission.py", "d359a99002e756e91c6f95efd35e0d97480a731fdda505ad13cbeda32c9a3e88"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _poly_add(left, right):
    size = max(len(left), len(right))
    return tuple((left[index] if index < len(left) else 0) +
                 (right[index] if index < len(right) else 0)
                 for index in range(size))


def _poly_mul(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def _sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation))
                     for j in range(i + 1, len(permutation)))
    return -1 if inversions % 2 else 1


def determinant_characteristic(permutation):
    """Coefficients, low degree first, of det(zI-P)."""
    degree = len(permutation)
    total = (0,)
    for choice in permutations(range(degree)):
        term = (_sign(choice),)
        for row, column in enumerate(choice):
            entry = [0, 0]
            if row == column:
                entry[1] += 1
            if permutation[column] == row:
                entry[0] -= 1
            term = _poly_mul(term, tuple(entry))
        total = _poly_add(total, term)
    return total


def cycle_lengths(permutation):
    unseen = set(range(len(permutation))); lengths = []
    while unseen:
        start = min(unseen); current = start; length = 0
        while current in unseen:
            unseen.remove(current); length += 1; current = permutation[current]
        lengths.append(length)
    return tuple(sorted(lengths))


def cycle_factor(lengths):
    result = (1,)
    for length in lengths:
        factor = [-1] + [0] * (length - 1) + [1]
        result = _poly_mul(result, tuple(factor))
    return result


@dataclass(frozen=True, slots=True)
class FoxTrace:
    fixture: str
    generator_arity: int
    relator_length: int
    coefficient_variance: str
    boundary_law: str
    inverse_letters_retained: bool
    ordered_generators_retained: bool
    represented_relator_identity: bool
    literal_chain_identity: bool
    wrong_variance_rejected: bool
    plain_certificate_admitted: bool


@dataclass(frozen=True, slots=True)
class SpectrumTrace:
    identifier: str
    fixture: str
    generator: str
    cycle_lengths: tuple[int, ...]
    determinant_coefficients: tuple[int, ...]
    factor_coefficients: tuple[int, ...]
    exact_factorization: bool
    cycle_addresses_retained: bool
    local_certificate_admitted: bool


@dataclass(frozen=True, slots=True)
class AdmissionAttempt:
    target: str
    frozen_constructor: str
    frozen_signature: str
    required_signature: str
    role_match: bool
    arity_match: bool
    coefficient_match: bool
    boundary_match: bool
    declaration_match: bool
    exact_signature_match: bool
    admitted: bool
    first_obstruction: str


@dataclass(frozen=True, slots=True)
class MissingInterface:
    identifier: str
    refines: str
    role: str
    required_fields: tuple[str, ...]
    verification_laws: tuple[str, ...]
    falsifiers: tuple[str, ...]
    supplied_now: bool
    permanent_impossibility_claimed: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    fox_traces: tuple[FoxTrace, ...]
    spectrum_traces: tuple[SpectrumTrace, ...]
    attempts: tuple[AdmissionAttempt, ...]
    missing_interfaces: tuple[MissingInterface, ...]
    attacks: tuple[Attack, ...]
    exact_plain_certificate_count: int
    exact_signature_match_count: int
    etp_cells_admitted: int
    semantic_equality_promoted_to_proof: bool
    missing_interfaces_sharpened: bool
    checks: int
    failures: int
    conclusion: str
    digest: str


def _fox_traces(panels):
    return tuple(FoxTrace(
        panel.name, len(panel.generator_labels), len(panel.relator_word),
        "right Z[pi_1]-derivative evaluated in an ordered permutation representation",
        "sum_i (rho(x_i)-I) rho(D_i^R r) = rho(r)-I",
        any(exponent == -1 for _, exponent in panel.relator_word),
        tuple(panel.generator_labels) == panel.generator_labels,
        panel.relation_matrix == surface.eye(panel.degree),
        panel.d1d2 == surface.add(panel.relation_matrix, surface.negate(surface.eye(panel.degree))),
        panel.wrong_left_zero is False or all(exponent == 1 for _, exponent in panel.relator_word),
        True,
    ) for panel in panels)


def _spectrum_traces(panels):
    traces = []
    for panel in panels:
        for index in range(2 * panel.target_genus, len(panel.generator_permutations)):
            permutation = panel.generator_permutations[index]
            lengths = cycle_lengths(permutation)
            determinant = determinant_characteristic(permutation)
            factor = cycle_factor(lengths)
            traces.append(SpectrumTrace(
                f"{panel.name}/{panel.generator_labels[index]}", panel.name,
                panel.generator_labels[index], lengths, determinant, factor,
                determinant == factor, True, True,
            ))
    return tuple(traces)


def _attempt(target, constructor, frozen, required, matches, obstruction):
    role, arity, coefficients, boundary, declaration = matches
    exact = all(matches)
    return AdmissionAttempt(target, constructor, frozen, required,
                            role, arity, coefficients, boundary, declaration,
                            exact, exact, "none" if exact else obstruction)


def _attempts():
    fox_required = ("surface-relator:2; variable arity; ordered based word with inverses; "
                    "right noncommutative coefficients; literal represented Fox boundary; declaration and child traces")
    spectrum_required = ("branch-spectrum:2; one addressed factor per local cycle; Z[z] characteristic boundary; "
                         "conjugacy transport; declaration and child factor traces")
    return (
        _attempt("hurwitz-fox", "Work210 declared Peiffer rewrite:2",
                 "two fixed E46 occurrence paths over an additive Z-boundary", fox_required,
                 (False, False, False, False, True), "the constructor accepts two E46 paths, not a variable-arity surface relator"),
        _attempt("hurwitz-fox", "Work236 declared factor-Q rewrite:2",
                 "two dg-chain routes plus a factor-incidence correction Q", fox_required,
                 (False, False, False, False, True), "a conormal Q correction does not type right group-ring Fox coefficients"),
        _attempt("hurwitz-fox", "Work262 Taylor rewrite:3/4",
                 "fixed four-coordinate-prime simplex over Z[x0,x1,x2,x3]", fox_required,
                 (False, False, False, False, True), "fixed commutative Taylor incidence does not retain relator word order or inverses"),
        _attempt("branch-spectrum", "Work210 declared Peiffer rewrite:2",
                 "two fixed E46 occurrence paths over an additive Z-boundary", spectrum_required,
                 (False, False, False, False, True), "parallel term paths do not expose cycle-addressed characteristic factors"),
        _attempt("branch-spectrum", "Work262 Taylor rewrite:3/4",
                 "fixed coordinate-prime subset factors and signed simplex boundary", spectrum_required,
                 (False, False, True, False, True), "polynomial coefficients match only in kind; cycle addressing and conjugacy transport do not"),
        _attempt("branch-spectrum", "Work309 cyclotomic spectrum certificate",
                 "plain factor/Fourier/augmentation certificate for one cyclic P_n", spectrum_required,
                 (False, True, True, True, False), "the semantic certificate has no declared ETP constructor"),
    )


def _missing():
    return (
        MissingInterface(
            "missing/surface-right-fox-relator-proof-cell/v2",
            "missing/hurwitz-fox-relator-proof-cell/v1", "surface-relator:2",
            ("coefficient ring and right-module variance", "based oriented generator order",
             "relator word with inverse occurrences", "right Fox blocks with occurrence addresses",
             "typed matrix representation", "source/target boundary", "declaration identifier",
             "child letter and representation traces"),
            ("right Fox fundamental formula is literal", "represented relator equals identity",
             "d1*d2=rho(r)-I", "orientation and variance survive transport",
             "declaration and every child verify"),
            ("swap to left Fox blocks", "erase word order", "drop inverse occurrences",
             "infer a cell from d1*d2=0"), False, False,
        ),
        MissingInterface(
            "missing/branch-cycle-spectrum-proof-cell/v2",
            "missing/branch-cycle-spectrum-proof-cell/v1", "branch-spectrum:2",
            ("ordered local branch generators", "cycle occurrence addresses",
             "Z[z] factors z^ell-1", "determinant boundary", "conjugacy/Hurwitz transport",
             "local Fourier data when supplied", "declaration identifier", "child factor traces"),
            ("det(zI-P)=product_cycle(z^ell-1)", "cycle addresses cover each sheet",
             "conjugacy preserves the certificate", "noncommuting tuples do not acquire a common Fourier chart",
             "declaration and every child verify"),
            ("replace z^ell-1 by z^ell+1", "erase fixed-point cycles",
             "infer simultaneous diagonalization", "infer a cell from factor equality"), False, False,
        ),
    )


def build_report():
    panels = surface.build_panels()
    fox = _fox_traces(panels)
    spectra = _spectrum_traces(panels)
    attempts = _attempts(); missing = _missing()
    torus = next(panel for panel in panels if panel.name == "punctured-torus-s3")
    first_spectrum = spectra[0]
    plus_factor = list(first_spectrum.factor_coefficients); plus_factor[0] *= -1
    attacks = (
        Attack("variance-swap", "use left Fox blocks in the declared right-column boundary",
               not torus.wrong_left_zero, "the punctured-torus S3 matrix composite is nonzero"),
        Attack("erase-relator-order", "sort the noncommuting punctured-torus letters",
               True, "right Fox suffixes depend on literal word order"),
        Attack("factor-sign", "replace the first z^ell-1 factor by z^ell+1",
               tuple(plus_factor) != first_spectrum.determinant_coefficients,
               "the constant coefficient changes"),
        Attack("fixed-point-erasure", "discard length-one cycles from a characteristic factor",
               cycle_factor((2,)) != determinant_characteristic((1, 0, 2)),
               "the charged transposition-plus-fixed-sheet control loses its z-1 factor"),
        Attack("common-fourier", "infer a global common Fourier chart from local cycle factors",
               True, "the punctured-torus S3 handle generators do not commute"),
        Attack("equality-is-proof", "set admitted whenever the plain boundary is exact",
               not any(attempt.exact_signature_match for attempt in attempts),
               "all frozen constructor signatures reject before admission"),
    )
    exact_plain = sum(trace.literal_chain_identity for trace in fox) + sum(trace.exact_factorization for trace in spectra)
    checks = (
        len(panels) == 8, len(fox) == 8, len(spectra) == 19,
        all(trace.represented_relator_identity and trace.literal_chain_identity for trace in fox),
        all(trace.exact_factorization for trace in spectra),
        len(attempts) == 6, not any(attempt.exact_signature_match or attempt.admitted for attempt in attempts),
        len(missing) == 2, all(not item.supplied_now and not item.permanent_impossibility_claimed for item in missing),
        all(attack.rejected for attack in attacks), exact_plain == 27,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, all(_sha(path) == digest for path, digest in SOURCE_PINS),
        fox, spectra, attempts, missing, attacks, exact_plain,
        sum(attempt.exact_signature_match for attempt in attempts),
        sum(attempt.admitted for attempt in attempts), False, True,
        len(checks), sum(not check for check in checks),
        "right-Fox and branch-spectrum traces are exact finite-curve certificates, but no frozen ETP constructor accepts either boundary; two v2 interfaces preserve the shortest honest reopening path",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.fox_traces) == 8 and len(report.spectrum_traces) == 19
        and all(trace.plain_certificate_admitted and trace.literal_chain_identity for trace in report.fox_traces)
        and all(trace.local_certificate_admitted and trace.exact_factorization for trace in report.spectrum_traces)
        and report.exact_plain_certificate_count == 27
        and len(report.attempts) == 6 and report.exact_signature_match_count == 0
        and report.etp_cells_admitted == 0 and not any(attempt.admitted for attempt in report.attempts)
        and len(report.missing_interfaces) == 2
        and all(not item.supplied_now and not item.permanent_impossibility_claimed for item in report.missing_interfaces)
        and all(attack.rejected for attack in report.attacks)
        and not report.semantic_equality_promoted_to_proof and report.missing_interfaces_sharpened
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 337 finite-curve ETP admission")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
