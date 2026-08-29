"""Work 343: conductor--different/discriminant adapters on local curve fibers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import ramification_filtration_conductor as filtration


IDENTIFIER = "Coh_poly/work343-conductor-different-adapter/v1"
EXPECTED_REPORT_DIGEST = "0e933db7d225058fa0d5db4f70f66c77c019012784cc7feae767645b4badde4e"
SOURCE_PIN = (
    "apoly/ramification_filtration_conductor.py",
    "65c0697e12857d675e92cc9de3ba991e541c92d9949aefb77eac3a7c2900beca",
    filtration.IDENTIFIER,
    filtration.EXPECTED_REPORT_DIGEST,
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
class BranchComponent:
    address: str
    profile: str
    characteristic: int
    local_degree: int
    inertia_orbits: int
    tame_defect: int
    swan: int
    artin: int
    different: int
    residue_degree: int
    weighted_different: int


def _component(address, profile, residue_degree=1):
    if not profile.separable:
        raise ValueError("a conductor component must be separable")
    return BranchComponent(
        address, profile.name, profile.characteristic, profile.degree,
        profile.inertia_orbit_count, profile.tame_defect,
        profile.swan_conductor, profile.artin_conductor,
        profile.different_exponent, residue_degree,
        residue_degree * profile.different_exponent,
    )


def _unramified(address, characteristic):
    profile = filtration.unramified_profile(f"unramified-{address}", characteristic, 1)
    return _component(address, profile)


@dataclass(frozen=True, slots=True)
class BranchPointPanel:
    name: str
    characteristic: int
    components: tuple[BranchComponent, ...]
    geometric_rank: int
    inertia_invariant_rank: int
    geometric_point_count: int
    tame_orbit_defect: int
    swan_conductor: int
    artin_conductor: int
    branch_divisor_coefficient: int
    discriminant_order: int
    conductor_split_exact: bool
    conductor_different_exact: bool
    pushforward_exact: bool
    ordered_component_addresses_retained: bool


def _panel(name, characteristic, components):
    components = tuple(components)
    if any(row.characteristic != characteristic for row in components):
        raise ValueError("mixed residue characteristics")
    rank = sum(row.local_degree * row.residue_degree for row in components)
    invariants = sum(row.inertia_orbits * row.residue_degree for row in components)
    tame = rank - invariants
    swan = sum(row.swan * row.residue_degree for row in components)
    artin = sum(row.artin * row.residue_degree for row in components)
    branch = sum(row.weighted_different for row in components)
    addresses = tuple(row.address for row in components)
    return BranchPointPanel(
        name, characteristic, components, rank, invariants, invariants,
        tame, swan, artin, branch, branch,
        artin == tame + swan, artin == branch,
        branch == sum(row.residue_degree * row.different for row in components),
        len(addresses) == len(set(addresses)),
    )


def panels():
    profiles = {row.name: row for row in filtration.profiles()}
    return (
        _panel("tame-double", 0, (_component("x0", profiles["tame-char0-e2"]),)),
        _panel("tame-cubic", 0, (_component("x0", profiles["tame-char0-e3"]),)),
        _panel("tame-split-211", 0, (
            _component("x0", profiles["tame-char0-e2"]),
            _unramified("x1", 0), _unramified("x2", 0))),
        _panel("tame-split-22", 0, (
            _component("x0", profiles["tame-char0-e2"]),
            _component("x1", profiles["tame-char0-e2"]))),
        _panel("as-p2-m1", 2, (_component("x0", profiles["AS-p2-m1"]),)),
        _panel("as-p2-m3", 2, (_component("x0", profiles["AS-p2-m3"]),)),
        _panel("as-p3-m1", 3, (_component("x0", profiles["AS-p3-m1"]),)),
        _panel("as-p3-m2", 3, (_component("x0", profiles["AS-p3-m2"]),)),
        _panel("as-p5-m4", 5, (_component("x0", profiles["AS-p5-m4"]),)),
        _panel("wild-plus-two-unramified", 3, (
            _component("x0", profiles["AS-p3-m1"]),
            _unramified("x1", 3), _unramified("x2", 3))),
        _panel("two-wild-components", 3, (
            _component("x0", profiles["AS-p3-m1"]),
            _component("x1", profiles["AS-p3-m2"]))),
        _panel("finite-wild-plus-unramified", 5, (
            _component("x0", profiles["finite-wild-p5"]),
            _unramified("x1", 5))),
        _panel("residue-weight-control", 3, (
            _component("closed-x0", profiles["AS-p3-m1"], residue_degree=2),)),
        _panel("fully-split-unramified", 5, tuple(_unramified(f"x{i}", 5) for i in range(4))),
    )


@dataclass(frozen=True, slots=True)
class Adapter:
    identifier: str
    source: str
    target: str
    map: str
    hypotheses: str
    exact: bool
    invertible_claimed: bool


@dataclass(frozen=True, slots=True)
class Twin:
    left: str
    right: str
    same_rank: bool
    same_invariant_rank: bool
    same_tame_defect: bool
    different_swan: bool
    different_branch_coefficient: bool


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
    panels: tuple[BranchPointPanel, ...]
    adapters: tuple[Adapter, ...]
    twins: tuple[Twin, ...]
    attacks: tuple[Attack, ...]
    exact_panel_count: int
    wild_panel_count: int
    residue_weighted_panel_count: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = filtration.self_check()
    rows = panels()
    by_name = {row.name: row for row in rows}
    twin_names = (("as-p2-m1", "as-p2-m3"), ("as-p3-m1", "as-p3-m2"))
    twins = tuple(Twin(
        left, right,
        by_name[left].geometric_rank == by_name[right].geometric_rank,
        by_name[left].inertia_invariant_rank == by_name[right].inertia_invariant_rank,
        by_name[left].tame_orbit_defect == by_name[right].tame_orbit_defect,
        by_name[left].swan_conductor != by_name[right].swan_conductor,
        by_name[left].branch_divisor_coefficient != by_name[right].branch_divisor_coefficient,
    ) for left, right in twin_names)
    adapters = (
        Adapter("different-to-ramification", "Fitt_0(Omega_X/Y)", "R_f", "take source local lengths delta_x", "finite generically etale maps of smooth curves", True, False),
        Adapter("ramification-pushforward", "R_f", "B_f", "sum residue_degree(x/y)*delta_x at y", "finite separable curve map", True, False),
        Adapter("permutation-conductor", "Ind_{W_x}^{W_y} 1", "Artin divisor", "take local Artin conductor", "ell-adic coefficients with ell != residue characteristic", True, False),
        Adapter("conductor-discriminant", "permutation Artin divisor", "discriminant/different pushforward", "conductor-discriminant formula", "finite separable local extensions", True, False),
        Adapter("artin-split", "Artin conductor", "tame orbit defect plus Swan", "a=rank-dim invariants+Swan", "finite inertia image", True, False),
    )
    attacks = (
        Attack("erase-swan", "replace branch coefficient by rank-invariant_rank",
               any(row.branch_divisor_coefficient != row.tame_orbit_defect for row in rows),
               "wild panels have positive conductor excess"),
        Attack("invert-branch-divisor", "recover component addresses from the coefficient",
               by_name["tame-cubic"].branch_divisor_coefficient == by_name["tame-split-22"].branch_divisor_coefficient,
               "one cubic branch and two quadratic branches both have coefficient two"),
        Attack("drop-residue-degree", "push a closed-point different without residue weight",
               by_name["residue-weight-control"].branch_divisor_coefficient == 2 * by_name["as-p3-m1"].branch_divisor_coefficient,
               "the degree-two residue control doubles the geometric local exponent"),
        Attack("stalk-rank-is-discriminant", "derive discriminant order from rank and invariant rank",
               all(all((row.same_rank, row.same_invariant_rank, row.same_tame_defect,
                        row.different_swan, row.different_branch_coefficient)) for row in twins),
               "wild twins have identical ordinary permutation ranks"),
    )
    exact = tuple(row for row in rows if row.conductor_split_exact and
                  row.conductor_different_exact and row.pushforward_exact and
                  row.ordered_component_addresses_retained)
    checks = (
        _sha(SOURCE_PIN[0]) == SOURCE_PIN[1], upstream.digest == SOURCE_PIN[3],
        len(rows) == 14, len(exact) == len(rows), len(adapters) == 5,
        all(adapter.exact and not adapter.invertible_claimed for adapter in adapters),
        len(twins) == 2, all(attack.rejected for attack in attacks),
        by_name["fully-split-unramified"].artin_conductor == 0,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PIN, checks[0] and checks[1], rows, adapters, twins,
        attacks, len(exact), sum(row.swan_conductor > 0 for row in rows),
        sum(any(component.residue_degree > 1 for component in row.components) for row in rows),
        sum(not check for check in checks),
        "the pushforward different coefficient is exactly the Artin conductor of the permutation representation, whose tame orbit defect and Swan summands remain separately typed",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pin_ok
        and len(report.panels) == report.exact_panel_count == 14
        and len(report.adapters) == 5 and len(report.twins) == 2
        and len(report.attacks) == 4 and report.wild_panel_count == 9
        and report.residue_weighted_panel_count == 1 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 343 conductor different adapter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
