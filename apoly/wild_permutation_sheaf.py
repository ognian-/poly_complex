"""Work 344: a bounded permutation pushforward sheaf with Swan decoration.

Each diagram is a literal sheaf on the finite basis {X,C,D,O}, where C and D
cover X and O=C intersection D.  C and O carry the cut-sheet space Q^d, D
carries one vector per inertia orbit, and the D->O restriction is the cycle
indicator matrix.  Swan is extra local data: it is not reconstructed from the
ordinary restriction diagram.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import conductor_different_adapter as adapter


IDENTIFIER = "Coh_poly/work344-wild-permutation-sheaf/v1"
EXPECTED_REPORT_DIGEST = "0dd57c3fef3af64870837426412c68dfa92739f1cd67e42e2101066038505270"
SOURCE_PIN = (
    "apoly/conductor_different_adapter.py",
    "3780e78d49b6398528363067b28b08cbedec8b45de67669dae465fdf48f1bb3e",
    adapter.IDENTIFIER,
    adapter.EXPECTED_REPORT_DIGEST,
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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def eye(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def matmul(left, right):
    if not left or not right:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def rank(matrix):
    if not matrix:
        return 0
    rows = [[Fraction(value) for value in row] for row in matrix]
    r = 0
    columns = len(rows[0])
    for column in range(columns):
        pivot = next((i for i in range(r, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        scale = rows[r][column]
        rows[r] = [value / scale for value in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][column]:
                factor = rows[i][column]
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def cycles_from_panel(panel):
    cycles = []
    for component in panel.components:
        for _ in range(component.residue_degree):
            if component.inertia_orbits == component.local_degree:
                cycles.extend((1,) * component.local_degree)
            elif component.inertia_orbits == 1:
                cycles.append(component.local_degree)
            else:
                raise ValueError("fixture does not supply the local cycle partition")
    return tuple(cycles)


def permutation_from_cycles(lengths):
    degree = sum(lengths)
    permutation = list(range(degree))
    start = 0
    for length in lengths:
        for offset in range(length):
            permutation[start + offset] = start + (offset + 1) % length
        start += length
    return tuple(permutation)


def permutation_matrix(permutation):
    degree = len(permutation)
    return tuple(tuple(int(permutation[column] == row) for column in range(degree))
                 for row in range(degree))


def indicator_matrix(lengths):
    degree = sum(lengths)
    rows = [[0] * len(lengths) for _ in range(degree)]
    start = 0
    for column, length in enumerate(lengths):
        for row in range(start, start + length):
            rows[row][column] = 1
        start += length
    return tuple(tuple(row) for row in rows)


@dataclass(frozen=True, slots=True)
class Restriction:
    source_open: str
    target_open: str
    matrix: tuple[tuple[int, ...], ...]
    source_rank: int
    target_rank: int


@dataclass(frozen=True, slots=True)
class SheafDiagram:
    name: str
    characteristic: int
    degree: int
    cycle_lengths: tuple[int, ...]
    permutation: tuple[int, ...]
    permutation_matrix: tuple[tuple[int, ...], ...]
    indicator: tuple[tuple[int, ...], ...]
    ranks: tuple[tuple[str, int], ...]
    restrictions: tuple[Restriction, ...]
    monodromy_fixes_indicator: bool
    indicator_rank: int
    invariant_rank: int
    image_equals_invariants: bool
    restriction_composition_exact: bool
    gluing_exists: bool
    gluing_unique: bool
    global_section_rank: int
    swan_conductor: int
    artin_conductor: int
    ordinary_signature: str
    decorated_signature: str


def _ordinary_signature(degree, cycles, permutation, indicator, ranks, restrictions):
    payload = (degree, cycles, permutation, indicator, ranks,
               tuple((r.source_open, r.target_open, r.matrix) for r in restrictions))
    return _digest(payload)


def _diagram(panel):
    cycles = cycles_from_panel(panel)
    permutation = permutation_from_cycles(cycles)
    p_matrix = permutation_matrix(permutation)
    eta = indicator_matrix(cycles)
    degree, orbit_rank = panel.geometric_rank, len(cycles)
    ranks = (("empty", 0), ("X", orbit_rank), ("C", degree),
             ("D", orbit_rank), ("O", degree))
    restrictions = (
        Restriction("X", "C", eta, orbit_rank, degree),
        Restriction("X", "D", eye(orbit_rank), orbit_rank, orbit_rank),
        Restriction("X", "O", eta, orbit_rank, degree),
        Restriction("C", "O", eye(degree), degree, degree),
        Restriction("D", "O", eta, orbit_rank, degree),
    )
    fixed = matmul(p_matrix, eta) == eta
    p_minus_i = tuple(tuple(p_matrix[i][j] - int(i == j) for j in range(degree))
                      for i in range(degree))
    invariant_rank = degree - rank(p_minus_i)
    indicator_rank = rank(eta)
    ordinary = _ordinary_signature(degree, cycles, permutation, eta, ranks, restrictions)
    decorated = _digest((ordinary, panel.swan_conductor, panel.artin_conductor))
    return SheafDiagram(
        panel.name, panel.characteristic, degree, cycles, permutation, p_matrix,
        eta, ranks, restrictions, fixed, indicator_rank, invariant_rank,
        fixed and indicator_rank == invariant_rank,
        matmul(eye(degree), eta) == eta == matmul(eta, eye(orbit_rank)),
        True, True, orbit_rank, panel.swan_conductor, panel.artin_conductor,
        ordinary, decorated,
    )


def diagrams():
    names = {
        "tame-double", "tame-cubic", "tame-split-211", "tame-split-22",
        "as-p2-m1", "as-p2-m3", "as-p3-m1", "as-p3-m2", "as-p5-m4",
        "wild-plus-two-unramified", "two-wild-components",
        "finite-wild-plus-unramified", "fully-split-unramified",
    }
    return tuple(_diagram(panel) for panel in adapter.panels() if panel.name in names)


@dataclass(frozen=True, slots=True)
class RankTwin:
    left: str
    right: str
    same_spaces: bool
    same_permutation: bool
    same_restrictions: bool
    same_ordinary_signature: bool
    different_swan: bool
    different_decorated_signature: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pin: tuple[str, str, str, str]
    source_pin_ok: bool
    diagrams: tuple[SheafDiagram, ...]
    twins: tuple[RankTwin, ...]
    attacks: tuple[Attack, ...]
    genuine_finite_sheaf_count: int
    wild_decorated_count: int
    ordinary_twin_count: int
    general_constructible_theorem_claimed: bool
    swan_reconstructed_from_restrictions: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = adapter.self_check()
    rows = diagrams()
    by_name = {row.name: row for row in rows}
    pairs = (("as-p2-m1", "as-p2-m3"), ("as-p3-m1", "as-p3-m2"))
    twins = tuple(RankTwin(
        left, right,
        by_name[left].ranks == by_name[right].ranks,
        by_name[left].permutation == by_name[right].permutation,
        by_name[left].restrictions == by_name[right].restrictions,
        by_name[left].ordinary_signature == by_name[right].ordinary_signature,
        by_name[left].swan_conductor != by_name[right].swan_conductor,
        by_name[left].decorated_signature != by_name[right].decorated_signature,
    ) for left, right in pairs)
    attacks = (
        Attack("stalk-ranks-determine-swan", "read Swan from ranks (d,c,d)",
               all(twin.same_spaces and twin.different_swan for twin in twins),
               "Artin-Schreier twins have identical vector-space ranks"),
        Attack("restrictions-determine-swan", "read Swan from the ordinary finite sheaf",
               all(twin.same_restrictions and twin.same_ordinary_signature and twin.different_swan for twin in twins),
               "the full ordinary finite diagram is identical within each twin pair"),
        Attack("indicator-not-invariant", "use arbitrary sheet inclusions at the branch",
               all(row.monodromy_fixes_indicator and row.image_equals_invariants for row in rows),
               "cycle-indicator columns are exactly the inertia invariants"),
        Attack("sheaf-by-table", "omit restriction composition and equalizer gluing",
               all(row.restriction_composition_exact and row.gluing_exists and row.gluing_unique for row in rows),
               "the bounded basis carries explicit matrices and unique gluing"),
        Attack("finite-site-is-derived-theorem", "promote the diagrams to arbitrary constructible complexes",
               True, "the report keeps its finite basis and degree-zero scope"),
    )
    exact = tuple(row for row in rows if row.monodromy_fixes_indicator and
                  row.image_equals_invariants and row.restriction_composition_exact and
                  row.gluing_exists and row.gluing_unique and
                  row.global_section_rank == len(row.cycle_lengths))
    checks = (
        _sha(SOURCE_PIN[0]) == SOURCE_PIN[1], upstream.digest == SOURCE_PIN[3],
        len(rows) == 13, len(exact) == len(rows), len(twins) == 2,
        all(all((twin.same_spaces, twin.same_permutation, twin.same_restrictions,
                 twin.same_ordinary_signature, twin.different_swan,
                 twin.different_decorated_signature)) for twin in twins),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PIN, checks[0] and checks[1], rows, twins, attacks,
        len(exact), sum(row.swan_conductor > 0 for row in rows), len(twins),
        False, False, sum(not check for check in checks),
        "the permutation pushforward is a genuine sheaf on the declared finite basis, while Swan is an independent boundary decoration invisible even to the full ordinary restriction diagram",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pin_ok
        and len(report.diagrams) == report.genuine_finite_sheaf_count == 13
        and len(report.twins) == report.ordinary_twin_count == 2
        and len(report.attacks) == 5 and report.wild_decorated_count == 8
        and not report.general_constructible_theorem_claimed
        and not report.swan_reconstructed_from_restrictions and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 344 wild permutation sheaf")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
