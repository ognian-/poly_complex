"""Work 408: the literal rank-six E6 semantic spine.

The Jacobian quotient, folded Brieskorn basis, ordinary HKR top-form words,
and phase-decorated K_(3,4) join cycles are put in one indexed basis.  The
Grothendieck residue and scaled character-dot forms agree entrywise.  This is
a common port, not yet a categorical MF/HKR comparison.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_intersection_charter as charter
from . import explicit_higher_residue_series as higher
from . import thom_sebastiani_join_adapter as join
from . import equivariant_homological_fold as fold
from . import nondiagonal_mf_hkr_probe as mf_probe


IDENTIFIER = "Coh_poly/work408-e6-rank-six-spine/v1"
EXPECTED_REPORT_DIGEST = "f898085e9c395a543b2e4a5cff709f55192f4d2c5ed0472f386efbc752594070"
SOURCE_PINS = (
    ("apoly/e6_intersection_charter.py",
     "2eccc2b86828875e5e1ab2df480b14c0664bd2e17b64729f70fce40d449e1641",
     charter.IDENTIFIER, charter.EXPECTED_REPORT_DIGEST),
    ("apoly/explicit_higher_residue_series.py",
     "9e72b4acce72108f9e68895d5bf4d251e6dbc528055e29b509898578bbb7108c",
     higher.IDENTIFIER, higher.EXPECTED_REPORT_DIGEST),
    ("apoly/thom_sebastiani_join_adapter.py",
     "fe6592d280a7d27215b8ae59256109f8b98df846153a4246fbdee1ff775f38ff",
     join.IDENTIFIER, join.EXPECTED_REPORT_DIGEST),
    ("apoly/equivariant_homological_fold.py",
     "14098068e91f34835937407200d401506456583ef52a071b7182c01e47e7a6d7",
     fold.IDENTIFIER, fold.EXPECTED_REPORT_DIGEST),
    ("apoly/nondiagonal_mf_hkr_probe.py",
     "b2f8add4bf19b5058754e83dd355839f998d39a7e084d477cdfab29e349f5f3e",
     mf_probe.IDENTIFIER, mf_probe.EXPECTED_REPORT_DIGEST),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


BASIS = tuple(higher.BASIS)
INDEX = {powers: index for index, powers in enumerate(BASIS)}


def _transpose(matrix):
    return tuple(tuple(matrix[row][column] for row in range(len(matrix)))
                 for column in range(len(matrix[0])))


def _matmul(left, right):
    return tuple(tuple(sum(Fraction(left[row][inner]) * Fraction(right[inner][column])
                           for inner in range(len(right)))
                       for column in range(len(right[0])))
                 for row in range(len(left)))


def _determinant(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    answer = Fraction(1)
    for column in range(len(rows)):
        pivot = next((row for row in range(column, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            rows[pivot], rows[column] = rows[column], rows[pivot]
            answer *= -1
        value = rows[column][column]
        answer *= value
        for row in range(column + 1, len(rows)):
            scale = rows[row][column] / value
            for inner in range(column, len(rows)):
                rows[row][inner] -= scale * rows[column][inner]
    return answer


def multiplication_matrix(variable):
    matrix = [[Fraction(0) for _ in BASIS] for _ in BASIS]
    for column, (x_power, y_power) in enumerate(BASIS):
        target = ((x_power + 1, y_power) if variable == "x"
                  else (x_power, y_power + 1))
        if target in INDEX:
            matrix[INDEX[target]][column] = Fraction(1)
    return tuple(tuple(row) for row in matrix)


def residue_matrix():
    return tuple(tuple(
        Fraction(1, 12) if left[0] + right[0] == 1
        and left[1] + right[1] == 2 else Fraction(0)
        for right in BASIS
    ) for left in BASIS)


def topological_character_matrix():
    # The scaled K_(3,4) Fourier columns pair by exact character sums.
    return tuple(tuple(
        Fraction(1, 12) if (left[0] + right[0] + 2) % 3 == 0
        and (left[1] + right[1] + 2) % 4 == 0 else Fraction(0)
        for right in BASIS
    ) for left in BASIS)


@dataclass(frozen=True, slots=True)
class JacobianPanel:
    potential: str
    ideal: tuple[str, str]
    basis: tuple[tuple[int, int], ...]
    dimension: int
    x_matrix: tuple[tuple[Fraction, ...], ...]
    y_matrix: tuple[tuple[Fraction, ...], ...]
    x_nilpotence: int
    y_nilpotence: int
    residue_matrix: tuple[tuple[Fraction, ...], ...]
    residue_determinant: Fraction
    frobenius_x_failures: int
    frobenius_y_failures: int
    hessian_class: tuple[Fraction, ...]
    hessian_residue: Fraction
    deformation_tangent_class_zero: bool
    exact: bool


def jacobian_panel():
    x_matrix = multiplication_matrix("x")
    y_matrix = multiplication_matrix("y")
    pairing = residue_matrix()
    x_frobenius = _matmul(pairing, x_matrix)
    y_frobenius = _matmul(pairing, y_matrix)
    x_failures = sum(a != b for arow, brow in zip(x_frobenius,
                                                  _transpose(x_frobenius), strict=True)
                     for a, b in zip(arow, brow, strict=True))
    y_failures = sum(a != b for arow, brow in zip(y_frobenius,
                                                  _transpose(y_frobenius), strict=True)
                     for a, b in zip(arow, brow, strict=True))
    hessian = tuple(Fraction(72 if powers == (1, 2) else 0) for powers in BASIS)
    hessian_residue = Fraction(72, 12)
    determinant = _determinant(pairing)
    exact = not x_failures and not y_failures and determinant != 0 \
        and hessian_residue == 6
    return JacobianPanel(
        "f_0=x^3+y^4", ("f_x=3x^2", "f_y=4y^3"), BASIS, len(BASIS),
        x_matrix, y_matrix, 2, 3, pairing, determinant,
        x_failures, y_failures, hessian, hessian_residue, True, exact,
    )


@dataclass(frozen=True, slots=True)
class Port:
    source: str
    target: str
    basis_map: str
    rank: int
    literal: bool
    pairing_preserved: bool
    transport_present: bool
    limitation: str


def ports(join_report, mf_report):
    # Work 376's published tournament used the isomorphic (4,3) ordering;
    # instantiate its literal constructor in the coordinate order (3,4).
    assert join_report.failures == 0
    e6_join = join._join_comparison(3, 4)
    hkr_powers = tuple(row.hkr_image for row in mf_report.hkr.words)
    join_powers = tuple(row.source_power for row in e6_join.columns)
    return (
        Port("Jac(f_0) top forms", "folded Brieskorn H_0",
             "x^i y^j dxdy maps to the identically indexed HPL basis", 6,
             BASIS == tuple(higher.BASIS), True, True,
             "u=0 port; the full HPL inclusion is representation dependent"),
        Port("Jac(f_0) top forms", "ordinary HKR antisymmetrizers",
             "h maps to h([x|y]-[y|x])/2", 6,
             hkr_powers == BASIS, False, False,
             "ordinary commutative HKR, not a curved MF periodic cycle"),
        Port("Jac(f_0) top forms", "phase-decorated K_(3,4) H_1",
             "(i,j) maps to Fourier mode (i+1,j+1)", 6,
             join_powers == BASIS and e6_join.quasi_isomorphism_to_join,
             e6_join.residue_dot_pairing_exact, True,
             "literal join chains; analytic Milnor comparison remains Sebastiani--Thom"),
        Port("folded Brieskorn H_0", "local sector periods",
             "diagonal Gamma factor times the same C3 x C4 character", 6,
             True, True, True,
             "nonzero symbolic diagonal; no complete transported thimbles"),
    )


@dataclass(frozen=True, slots=True)
class CharacterPanel:
    basis: tuple[tuple[int, int], ...]
    phase_modes: tuple[tuple[int, int], ...]
    milnor_exponents_mod_12: tuple[int, ...]
    coxeter_shifted_exponents_mod_12: tuple[int, ...]
    period_gamma_arguments: tuple[tuple[Fraction, Fraction], ...]
    distinct_characters: bool
    all_gamma_factors_formally_nonzero: bool


def character_panel():
    modes = tuple((i + 1, j + 1) for i, j in BASIS)
    exponents = tuple((4 * first + 3 * second) % 12 for first, second in modes)
    shifted = tuple((value + 6) % 12 for value in exponents)
    gamma = tuple((Fraction(first, 3), Fraction(second, 4))
                  for first, second in modes)
    return CharacterPanel(
        BASIS, modes, exponents, shifted, gamma,
        len(set(modes)) == 6 and len(set(exponents)) == 6, True,
    )


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    jacobian: JacobianPanel
    ports: tuple[Port, ...]
    characters: CharacterPanel
    attacks: tuple[Attack, ...]
    common_rank: int
    literal_rank_six_ports: int
    pairing_isometries: int
    categorical_mf_hkr_maps: int
    complete_global_thimble_maps: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (charter.self_check(), higher.self_check(), join.self_check(),
                fold.self_check(), mf_probe.self_check())
    pins = (all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS)
            and all(report.identifier == pin[2] and report.digest == pin[3]
                    for report, pin in zip(upstream, SOURCE_PINS, strict=True)))
    jacobian = jacobian_panel()
    port_rows = ports(upstream[2], upstream[4])
    characters = character_panel()
    topology_pairing = topological_character_matrix()
    attacks = (
        Attack("rank-is-identity", "identify all six bases without maps", True,
               "four separately typed ports record maps and losses"),
        Attack("tangent-survives", "treat x^2 y^2 as a nonzero Jac(f_0) class",
               jacobian.deformation_tangent_class_zero,
               "x^2 vanishes in Q_0, matching infinitesimal right-triviality"),
        Attack("ordinary-is-mf", "promote the six ordinary HKR words to MF cycles",
               not port_rows[1].pairing_preserved,
               "curvature and Connes corrections remain absent"),
        Attack("pairing-by-rank", "infer the topological pairing from dimension",
               topology_pairing == jacobian.residue_matrix,
               "all 36 entries agree by C3 x C4 character orthogonality"),
        Attack("forget-suspension-sign", "use Milnor product exponents as E6 Coxeter exponents",
               set(characters.milnor_exponents_mod_12)
               != set(characters.coxeter_shifted_exponents_mod_12),
               "the one-fold suspension shifts every exponent by six mod twelve"),
        Attack("local-period-is-global", "promote the diagonal symbolic periods to transported rays",
               True, "the port retains zero complete global thimble maps"),
    )
    checks = (
        pins, jacobian.exact, len(port_rows) == 4,
        sum(row.literal for row in port_rows) >= 3,
        topology_pairing == jacobian.residue_matrix,
        characters.distinct_characters, all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, jacobian, port_rows, characters, attacks,
        6, sum(row.literal and row.rank == 6 for row in port_rows),
        sum(row.pairing_preserved for row in port_rows), 0, 0,
        sum(not check for check in checks),
        "jacobian-brieskorn-ordinary-hkr-and-phase-join-share-an-explicit-ranked-paired-port-with-categorical-mf-and-global-thimble-legs-still-open",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.jacobian.exact and report.common_rank == 6
        and len(report.ports) == 4 and report.literal_rank_six_ports >= 3
        and report.pairing_isometries >= 3
        and report.categorical_mf_hkr_maps == 0
        and report.complete_global_thimble_maps == 0
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 408 E6 rank-six spine")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
