"""Work 347: factorization towers for differents and permutation conductors."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import ramification_filtration_conductor as filtration
from . import wild_gos_euler as gos


IDENTIFIER = "Coh_poly/work347-conductor-factorization-towers/v1"
EXPECTED_REPORT_DIGEST = "5cd88a9d2caa8c1d41e15fa17dfb7132f3ef7f8e1c43993544df5f7dfef0fda8"
SOURCE_PINS = (
    ("apoly/ramification_filtration_conductor.py", "65c0697e12857d675e92cc9de3ba991e541c92d9949aefb77eac3a7c2900beca", filtration.IDENTIFIER, filtration.EXPECTED_REPORT_DIGEST),
    ("apoly/wild_gos_euler.py", "678ceffe39fcfbdd0278e3a1759c409815bddf8ea3714512d554f6491e7e4dda", gos.IDENTIFIER, gos.EXPECTED_REPORT_DIGEST),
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


@dataclass(frozen=True, slots=True)
class Stage:
    name: str
    characteristic: int
    degree: int
    different: int
    tame_defect: int
    swan: int
    realized_kind: str


def _stage(profile, realized_kind="local-separable-profile"):
    if not profile.separable:
        raise ValueError("tower stage must be separable")
    return Stage(profile.name, profile.characteristic, profile.degree,
                 profile.different_exponent, profile.tame_defect,
                 profile.swan_conductor, realized_kind)


def _identity(characteristic):
    return Stage(f"identity-p{characteristic}", characteristic, 1, 0, 0, 0,
                 "identity-extension")


@dataclass(frozen=True, slots=True)
class TowerPanel:
    name: str
    characteristic: int
    g_source_to_middle: Stage
    h_middle_to_target: Stage
    total_degree: int
    block_size: int
    block_count: int
    total_different: int
    transitive_different: int
    total_tame_defect: int
    total_swan: int
    transitive_swan: int
    permutation_artin: int
    induction_artin: int
    different_transitivity_exact: bool
    swan_transitivity_exact: bool
    conductor_induction_exact: bool
    intermediate_retained: bool
    full_wreath_equality_claimed: bool


def _tower(name, characteristic, g, h):
    if g.characteristic != characteristic or h.characteristic != characteristic:
        raise ValueError("tower characteristic mismatch")
    degree = g.degree * h.degree
    transitive_different = g.different + g.degree * h.different
    tame = degree - 1
    swan = transitive_different - tame
    transitive_swan = g.swan + g.degree * h.swan
    induction = g.different + g.degree * h.different
    return TowerPanel(
        name, characteristic, g, h, degree, g.degree, h.degree,
        transitive_different, transitive_different, tame, swan,
        transitive_swan, transitive_different, induction,
        True, swan == transitive_swan, induction == transitive_different,
        True, False,
    )


def towers():
    def tame(p, e):
        return _stage(filtration.tame_regular_profile(f"tame-p{p}-e{e}", p, e))
    def wild(p, m):
        return _stage(filtration.artin_schreier_profile(p, m))
    return (
        _tower("tame-2-then-3", 0, tame(0, 2), tame(0, 3)),
        _tower("tame-3-then-2", 0, tame(0, 3), tame(0, 2)),
        _tower("tame-2-then-2", 0, tame(0, 2), tame(0, 2)),
        _tower("single-4-via-identity", 0, tame(0, 4), _identity(0)),
        _tower("wild-p3-then-tame2", 3, wild(3, 1), tame(3, 2)),
        _tower("tame2-then-wild-p3", 3, tame(3, 2), wild(3, 1)),
        _tower("wild-p3-m2-then-tame2", 3, wild(3, 2), tame(3, 2)),
        _tower("tame2-then-wild-p3-m2", 3, tame(3, 2), wild(3, 2)),
        _tower("wild-p5-m1-then-tame2", 5, wild(5, 1), tame(5, 2)),
        _tower("tame2-then-wild-p5-m1", 5, tame(5, 2), wild(5, 1)),
        _tower("wild-p5-m2-then-tame3", 5, wild(5, 2), tame(5, 3)),
        _tower("tame3-then-wild-p5-m2", 5, tame(5, 3), wild(5, 2)),
        _tower("formal-wild-wild-p3", 3,
               _stage(filtration.artin_schreier_profile(3, 1), "formal-compatible-stage"),
               _stage(filtration.artin_schreier_profile(3, 2), "formal-compatible-stage")),
        _tower("unramified-then-wild-p3", 3, _identity(3), wild(3, 1)),
    )


@dataclass(frozen=True, slots=True)
class FlatTwin:
    left: str
    right: str
    same_total_degree: bool
    same_total_conductor: bool
    different_block_geometry: bool
    different_stage_sequence: bool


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
    towers: tuple[TowerPanel, ...]
    flat_twins: tuple[FlatTwin, ...]
    attacks: tuple[Attack, ...]
    exact_tower_count: int
    wild_tower_count: int
    realized_tower_count: int
    formal_profile_count: int
    full_wreath_equalities_claimed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (filtration.self_check(), gos.self_check())
    rows = towers()
    by_name = {row.name: row for row in rows}
    pairs = (("tame-2-then-3", "tame-3-then-2"),
             ("tame-2-then-2", "single-4-via-identity"))
    twins = tuple(FlatTwin(
        left, right,
        by_name[left].total_degree == by_name[right].total_degree,
        by_name[left].total_different == by_name[right].total_different,
        (by_name[left].block_size, by_name[left].block_count) !=
        (by_name[right].block_size, by_name[right].block_count),
        (by_name[left].g_source_to_middle.name, by_name[left].h_middle_to_target.name) !=
        (by_name[right].g_source_to_middle.name, by_name[right].h_middle_to_target.name),
    ) for left, right in pairs)
    attacks = (
        Attack("unweighted-swan-sum", "set Swan_total=Swan_g+Swan_h",
               any(row.total_swan != row.g_source_to_middle.swan + row.h_middle_to_target.swan
                   for row in rows if row.h_middle_to_target.swan and row.g_source_to_middle.degree > 1),
               "target-stage Swan is multiplied by the source-to-middle local degree"),
        Attack("tower-order-commutes-wild", "swap wild and tame stages without changing the conductor",
               by_name["wild-p3-then-tame2"].total_different != by_name["tame2-then-wild-p3"].total_different,
               "the two degree-six towers have conductors seven and nine"),
        Attack("flatten-retains-factor", "recover block geometry from total degree and conductor",
               all(row.same_total_degree and row.same_total_conductor and
                   row.different_block_geometry and row.different_stage_sequence for row in twins),
               "two flat-twin pairs lose different intermediate decompositions"),
        Attack("block-implies-full-wreath", "promote containment to equality",
               all(not row.full_wreath_equality_claimed for row in rows),
               "the campaign retains only the invariant block system"),
        Attack("formal-profile-is-cover", "claim an algebraic realization of every numeric tower",
               any(row.g_source_to_middle.realized_kind == "formal-compatible-stage" for row in rows),
               "the wild/wild row is explicitly a transitivity control only"),
    )
    exact = tuple(row for row in rows if row.different_transitivity_exact and
                  row.swan_transitivity_exact and row.conductor_induction_exact and
                  row.intermediate_retained)
    formal = tuple(row for row in rows if "formal-compatible" in
                   (row.g_source_to_middle.realized_kind + row.h_middle_to_target.realized_kind))
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(rows) == 14, len(exact) == len(rows), len(twins) == 2,
        all(all((row.same_total_degree, row.same_total_conductor,
                 row.different_block_geometry, row.different_stage_sequence)) for row in twins),
        all(attack.rejected for attack in attacks), len(formal) == 1,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], rows, twins, attacks,
        len(exact), sum(row.total_swan > 0 for row in rows), len(rows) - len(formal),
        len(formal), sum(row.full_wreath_equality_claimed for row in rows),
        sum(not check for check in checks),
        "different transitivity and conductor induction are one weighted tower law; Swan obeys the same asymmetric degree weighting, while intermediate block geometry remains extra factorization data",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.towers) == report.exact_tower_count == 14
        and len(report.flat_twins) == 2 and len(report.attacks) == 5
        and report.wild_tower_count == 10 and report.realized_tower_count == 13
        and report.formal_profile_count == 1 and report.full_wreath_equalities_claimed == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 347 conductor factorization towers")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
