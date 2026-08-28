"""Work 319: Hurwitz/braid coherence and a strict proof-admission screen."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from .hurwitz_fox_complex import build_panel, build_report as build_fox_report
from .multibranch_continuation import (
    compose,
    cycle_lengths,
    from_cycles,
    generated_group,
    identity,
    inverse,
    orbit_count,
    product,
)

IDENTIFIER = "Coh_poly/work319-hurwitz-braid-coherence/v1"
EXPECTED_REPORT_DIGEST = "268f6ea525b73d148612bb8936871fe81b6c2b16b368f8b44eaf6e442d678afd"
PINS = (
    ("apoly/nonregular_factor_etp_admission.py", "d359a99002e756e91c6f95efd35e0d97480a731fdda505ad13cbeda32c9a3e88"),
    ("apoly/etp_correction_cells.py", "659bc9babc7468ce2636b7799136e74fb8c6d69a53c918257810650d8b5cc089"),
    ("apoly/taylor_etp_higher_proof.py", "1bf441ea10411add8810a261920e6a7f79933340ff2721987f5fe8464f77078b"),
    ("apoly/factor_etp_conormal_adapter.py", "bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb"),
    ("apoly/higher_power_cyclotomic.py", "958408ad6e97ebd25fb121678c4e7394a4439689251dc24b71608635c50f8003"),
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


def hurwitz_move(tuple_, index):
    """sigma_i(A,B)=(B,B^-1 A B), preserving the written product."""
    tuple_ = tuple(tuple(item) for item in tuple_)
    left, right = tuple_[index], tuple_[index + 1]
    result = list(tuple_)
    result[index] = right
    result[index + 1] = compose(compose(inverse(right), left), right)
    return tuple(result)


def inverse_hurwitz_move(tuple_, index):
    left, right = tuple_[index], tuple_[index + 1]
    result = list(tuple_)
    result[index] = compose(compose(left, right), inverse(left))
    result[index + 1] = left
    return tuple(result)


def apply_route(tuple_, route):
    result = tuple(tuple(item) for item in tuple_)
    for step in route:
        result = hurwitz_move(result, step)
    return result


def simultaneous_conjugate(tuple_, conjugator):
    inverse_conjugator = inverse(conjugator)
    return tuple(compose(compose(conjugator, item), inverse_conjugator) for item in tuple_)


def pairwise_commuting(tuple_):
    return all(compose(left, right) == compose(right, left) for index, left in enumerate(tuple_) for right in tuple_[index + 1:])


@dataclass(frozen=True, slots=True)
class CoherenceCell:
    identifier: str
    fixture: str
    kind: str
    left_route: tuple[int, ...]
    right_route: tuple[int, ...]
    same_endpoint: bool
    product_preserved: bool
    conjugacy_multiset_preserved: bool
    generated_group_order_preserved: bool
    orbit_count_preserved: bool
    fox_homology_preserved: bool
    chain_law_at_endpoint: bool


@dataclass(frozen=True, slots=True)
class SpectrumPanel:
    fixture: str
    cycle_spectra: tuple[tuple[int, ...], ...]
    local_characteristic_factors: tuple[str, ...]
    local_factor_certificate: bool
    pairwise_commuting: bool
    simultaneous_fourier_chart: bool
    global_chart_obstruction: str


@dataclass(frozen=True, slots=True)
class AdmissionAttempt:
    identifier: str
    frozen_signature: str
    required_signature: str
    exact_signature_match: bool
    admitted: bool
    rejection: str


@dataclass(frozen=True, slots=True)
class MissingConstructor:
    identifier: str
    role: str
    required_fields: tuple[str, ...]
    verification_laws: tuple[str, ...]
    supplied_now: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    pins: tuple[tuple[str, str], ...]
    pins_ok: bool
    hurwitz_law: str
    cells: tuple[CoherenceCell, ...]
    spectra: tuple[SpectrumPanel, ...]
    plain_fox_factor_trace_admitted: bool
    local_cycle_factor_certificates_admitted: bool
    attempts: tuple[AdmissionAttempt, ...]
    missing: tuple[MissingConstructor, ...]
    etp_cells_admitted: int
    checks: int
    failures: int
    nonclaims: tuple[str, ...]
    digest: str


def _conjugacy_multiset(tuple_):
    return tuple(sorted(cycle_lengths(item) for item in tuple_))


def _fox_signature(tuple_):
    n, m = len(tuple_[0]), len(tuple_)
    labels = tuple(f"g_{index + 1}" for index in range(m))
    panel = build_panel("coherence", labels, tuple_, orbit_count(tuple_, n))
    return panel.twisted_homology, panel.chain_zero


def _cell(identifier, fixture, kind, source, left_route, right_route):
    left = apply_route(source, left_route)
    right = apply_route(source, right_route)
    n = len(source[0])
    source_product = product(source, n)
    left_product, right_product = product(left, n), product(right, n)
    source_group = len(generated_group(source))
    source_orbits = orbit_count(source, n)
    left_fox, left_chain = _fox_signature(left)
    right_fox, right_chain = _fox_signature(right)
    return CoherenceCell(
        identifier,
        fixture,
        kind,
        tuple(left_route),
        tuple(right_route),
        left == right,
        left_product == right_product == source_product,
        _conjugacy_multiset(left) == _conjugacy_multiset(right) == _conjugacy_multiset(source),
        len(generated_group(left)) == len(generated_group(right)) == source_group,
        orbit_count(left, n) == orbit_count(right, n) == source_orbits,
        left_fox == right_fox,
        left_chain and right_chain,
    )


def _inverse_cell(identifier, fixture, source, index):
    moved = hurwitz_move(source, index)
    returned = inverse_hurwitz_move(moved, index)
    n = len(source[0])
    source_fox, source_chain = _fox_signature(source)
    returned_fox, returned_chain = _fox_signature(returned)
    return CoherenceCell(
        identifier,
        fixture,
        "inverse-cancellation-2-cell",
        (index,),
        (),
        returned == source,
        product(returned, n) == product(source, n),
        _conjugacy_multiset(returned) == _conjugacy_multiset(source),
        len(generated_group(returned)) == len(generated_group(source)),
        orbit_count(returned, n) == orbit_count(source, n),
        returned_fox == source_fox,
        source_chain and returned_chain,
    )


def _naturality_cell(identifier, fixture, source, index):
    n = len(source[0])
    conjugator = from_cycles(n, tuple(range(n))) if n > 1 else identity(1)
    left = hurwitz_move(simultaneous_conjugate(source, conjugator), index)
    right = simultaneous_conjugate(hurwitz_move(source, index), conjugator)
    left_fox, left_chain = _fox_signature(left)
    right_fox, right_chain = _fox_signature(right)
    return CoherenceCell(
        identifier,
        fixture,
        "conjugation-naturality-square",
        (index,),
        (index,),
        left == right,
        product(left, n) == product(right, n),
        _conjugacy_multiset(left) == _conjugacy_multiset(right),
        len(generated_group(left)) == len(generated_group(right)),
        orbit_count(left, n) == orbit_count(right, n),
        left_fox == right_fox,
        left_chain and right_chain,
    )


def _spectrum(name, tuple_):
    spectra = tuple(cycle_lengths(item) for item in tuple_)
    factors = tuple(" * ".join(f"(z^{length}-1)" for length in lengths) for lengths in spectra)
    commuting = pairwise_commuting(tuple_)
    return SpectrumPanel(
        name,
        spectra,
        factors,
        True,
        commuting,
        commuting,
        "none on this tuple" if commuting else "noncommuting normal permutation matrices have no common Fourier eigenbasis",
    )


def build_report():
    fox = build_fox_report()
    tuples = {panel.name: panel.permutations for panel in fox.panels}
    a = from_cycles(4, (0, 1))
    b = from_cycles(4, (1, 2))
    c = from_cycles(4, (2, 3))
    generic = (a, b, c, inverse(product((a, b, c), 4)))
    tuples["generic-simple-quartic"] = generic
    cells = []
    for name, tuple_ in tuples.items():
        if len(tuple_) >= 3:
            cells.append(_cell(f"{name}/braid", name, "braid-hexagon-2-cell", tuple_, (0, 1, 0), (1, 0, 1)))
        if len(tuple_) >= 2:
            cells.append(_inverse_cell(f"{name}/inverse", name, tuple_, 0))
            cells.append(_naturality_cell(f"{name}/naturality", name, tuple_, 0))
    cells.append(_cell("generic-simple-quartic/distant", "generic-simple-quartic", "distant-commuting-square", generic, (0, 2), (2, 0)))
    cells = tuple(cells)
    spectra = tuple(_spectrum(name, tuple_) for name, tuple_ in tuples.items())
    required = "ordered based meridians + oriented relator + right Fox trace + representation + declaration + child paths"
    attempts = (
        AdmissionAttempt("work293-polynomial-syzygy", "commutative polynomial sum a_i f_i=0 with occurrence addresses", required, False, False, "the Fox identity lives in a noncommutative group ring and retains path order"),
        AdmissionAttempt("work224-dg-correction", "two declared parallel dg-chain routes and a homotopy Q", required, False, False, "a relator boundary is not a supplied parallel-route correction"),
        AdmissionAttempt("work262-taylor-shell", "four-generator Taylor subset boundary", required, False, False, "the Hurwitz relator has variable arity and group-ring coefficients"),
        AdmissionAttempt("work309-cyclotomic-spectrum", "one cyclic P_n factor/Fourier/augmentation certificate", required, False, False, "local cycle blocks match plain factor data, but noncommuting branch tuples have no common Fourier chart and Work309 has no ETP constructor"),
    )
    missing = (
        MissingConstructor(
            "missing/hurwitz-fox-relator-proof-cell/v1",
            "presentation-relator:2",
            ("group ring", "basepoint", "ordered oriented generators", "relator", "right Fox derivatives", "typed representation", "declaration", "child path traces"),
            ("Fox fundamental formula exact", "represented product is identity", "d1*d2=0", "Hurwitz changes carry certified basis maps", "children and declaration verify"),
            False,
        ),
        MissingConstructor(
            "missing/branch-cycle-spectrum-proof-cell/v1",
            "branch-spectrum:2",
            ("ordered local cycles", "cyclewise Fourier choices", "conjugacy transport", "characteristic", "declaration"),
            ("cycle factors exact", "local Fourier blocks invertible", "Hurwitz conjugations commute", "wild multiplicities retained"),
            False,
        ),
    )
    failures = sum(
        not (
            cell.same_endpoint
            and cell.product_preserved
            and cell.conjugacy_multiset_preserved
            and cell.generated_group_order_preserved
            and cell.orbit_count_preserved
            and cell.fox_homology_preserved
            and cell.chain_law_at_endpoint
        )
        for cell in cells
    )
    checks = len(cells) * 7 + len(spectra) * 2 + len(attempts)
    return _seal(
        Report(
            IDENTIFIER,
            PINS,
            all(_sha(path) == digest for path, digest in PINS),
            "sigma_i(...,A,B,...)=(...,B,B^-1*A*B,...); inverse=(A*B*A^-1,A)",
            cells,
            spectra,
            True,
            True,
            attempts,
            missing,
            0,
            checks,
            failures,
            (
                "Hurwitz-equivalent ordered tuples are not literally equal generator records",
                "coherence of tuple actions does not itself supply a proof-relevant ETP cell",
                "cyclewise Fourier factorization does not simultaneously diagonalize a nonabelian monodromy group",
                "the two missing constructors are reopening data, not permanent impossibility claims",
            ),
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    kinds = {cell.kind for cell in report.cells}
    return (
        report.identifier == IDENTIFIER
        and report.pins_ok
        and len(report.cells) == 21
        and kinds == {"braid-hexagon-2-cell", "inverse-cancellation-2-cell", "conjugation-naturality-square", "distant-commuting-square"}
        and len(report.spectra) == 8
        and len(report.attempts) == 4
        and not any(attempt.exact_signature_match or attempt.admitted for attempt in report.attempts)
        and len(report.missing) == 2
        and not any(missing.supplied_now for missing in report.missing)
        and report.etp_cells_admitted == 0
        and report.checks == 167
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 319 Hurwitz/braid coherence")
    return report
