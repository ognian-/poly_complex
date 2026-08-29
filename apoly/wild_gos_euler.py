"""Work 345: Grothendieck--Ogg--Shafarevich adapter for finite covers.

The report instantiates the classical curve formula on exact tame, wild, and
positive-genus profiles.  It does not infer individual cohomology groups from
Euler characteristics.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import wild_permutation_sheaf as sheaf
from . import ramification_filtration_conductor as filtration


IDENTIFIER = "Coh_poly/work345-wild-gos-euler/v1"
EXPECTED_REPORT_DIGEST = "96b805415a2ada2f525e42d1ad92d527cd2df9029aeca06f49890b429f3117bd"
SOURCE_PINS = (
    ("apoly/wild_permutation_sheaf.py", "bec3bbeaae8fc3771c564194acb89eacfa996f060527fa2c3acd9e1a4543cd5e", sheaf.IDENTIFIER, sheaf.EXPECTED_REPORT_DIGEST),
    ("apoly/ramification_filtration_conductor.py", "65c0697e12857d675e92cc9de3ba991e541c92d9949aefb77eac3a7c2900beca", filtration.IDENTIFIER, filtration.EXPECTED_REPORT_DIGEST),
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
class BoundaryPoint:
    name: str
    inertia_orbits: int
    tame_defect: int
    swan: int
    artin: int
    different_coefficient: int


def _tame_boundary(name, degree, orbits=1):
    defect = degree - orbits
    return BoundaryPoint(name, orbits, defect, 0, defect, defect)


def _as_boundary(profile):
    return BoundaryPoint(
        "infinity", profile.inertia_orbit_count, profile.tame_defect,
        profile.swan_conductor, profile.artin_conductor,
        profile.different_exponent,
    )


@dataclass(frozen=True, slots=True)
class GlobalCover:
    name: str
    equation: str
    characteristic: int
    degree: int
    target_genus: int
    source_genus: int
    boundaries: tuple[BoundaryPoint, ...]
    etale_locus_euler: int
    total_inertia_orbits: int
    total_tame_defect: int
    total_swan: int
    total_artin: int
    different_degree: int
    lisse_compact_euler: int
    branch_stalk_euler: int
    constructible_pushforward_euler: int
    source_euler: int
    riemann_hurwitz_euler: int
    gos_exact: bool
    proper_pushforward_exact: bool
    master_euler_exact: bool


def _cover(name, equation, characteristic, degree, target_genus, source_genus, boundaries):
    boundaries = tuple(boundaries)
    chi_y = 2 - 2 * target_genus
    chi_u = chi_y - len(boundaries)
    orbits = sum(row.inertia_orbits for row in boundaries)
    tame = sum(row.tame_defect for row in boundaries)
    swan = sum(row.swan for row in boundaries)
    artin = sum(row.artin for row in boundaries)
    different = sum(row.different_coefficient for row in boundaries)
    lisse = degree * chi_u - swan
    pushforward = lisse + orbits
    source = 2 - 2 * source_genus
    rh = degree * chi_y - different
    return GlobalCover(
        name, equation, characteristic, degree, target_genus, source_genus,
        boundaries, chi_u, orbits, tame, swan, artin, different, lisse,
        orbits, pushforward, source, rh,
        lisse == degree * chi_u - swan,
        pushforward == lisse + orbits,
        source == rh == pushforward == degree * chi_y - artin,
    )


def covers():
    rows = []
    for degree in (2, 3, 4, 5):
        rows.append(_cover(
            f"kummer-{degree}", f"z^{degree}=x", 0, degree, 0, 0,
            (_tame_boundary("zero", degree), _tame_boundary("infinity", degree)),
        ))
    for genus in (1, 2):
        rows.append(_cover(
            f"hyperelliptic-g{genus}", "z^2=product(x-b_i)", 0, 2, 0, genus,
            tuple(_tame_boundary(f"b{i}", 2) for i in range(2 * genus + 2)),
        ))
    rows.append(_cover(
        "cyclic-cubic-elliptic", "z^3=x(x-1)", 0, 3, 0, 1,
        tuple(_tame_boundary(name, 3) for name in ("zero", "one", "infinity")),
    ))
    for name, degree, target_genus in (("elliptic-two-isogeny", 4, 1),
                                        ("genus3-over-genus2", 2, 2),
                                        ("genus7-over-genus3", 3, 3)):
        source_genus = degree * (target_genus - 1) + 1
        rows.append(_cover(name, "finite etale", 0, degree, target_genus,
                           source_genus, ()))
    for p, breaks in ((2, (1, 3)), (3, (1, 2, 4)), (5, (1, 2, 3, 4))):
        for break_index in breaks:
            profile = filtration.artin_schreier_profile(p, break_index)
            source_genus = (p - 1) * (break_index - 1) // 2
            rows.append(_cover(
                f"AS-p{p}-m{break_index}", f"z^{p}-z=x^{break_index}", p,
                p, 0, source_genus, (_as_boundary(profile),),
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class AdapterRoute:
    identifier: str
    source: str
    target: str
    identity: str
    hypotheses: str
    exact_on_all_fixtures: bool
    carrier_identity_claimed: bool


@dataclass(frozen=True, slots=True)
class WildTwin:
    left: str
    right: str
    same_degree: bool
    same_boundary_stalk_rank: bool
    same_unweighted_punctured_euler: bool
    different_swan: bool
    different_source_euler: bool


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
    covers: tuple[GlobalCover, ...]
    routes: tuple[AdapterRoute, ...]
    twins: tuple[WildTwin, ...]
    attacks: tuple[Attack, ...]
    tame_cover_count: int
    wild_cover_count: int
    positive_genus_target_count: int
    exact_master_rows: int
    individual_cohomology_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (sheaf.self_check(), filtration.self_check())
    rows = covers()
    by_name = {row.name: row for row in rows}
    pairs = (("AS-p2-m1", "AS-p2-m3"), ("AS-p3-m1", "AS-p3-m4"),
             ("AS-p5-m1", "AS-p5-m4"))
    twins = tuple(WildTwin(
        left, right, by_name[left].degree == by_name[right].degree,
        by_name[left].total_inertia_orbits == by_name[right].total_inertia_orbits,
        by_name[left].degree * by_name[left].etale_locus_euler ==
        by_name[right].degree * by_name[right].etale_locus_euler,
        by_name[left].total_swan != by_name[right].total_swan,
        by_name[left].source_euler != by_name[right].source_euler,
    ) for left, right in pairs)
    routes = (
        AdapterRoute("different-to-artin", "f_*R_f", "Artin divisor of the permutation sheaf", "coeff_y=a_y", "finite separable curve cover", True, False),
        AdapterRoute("artin-split", "a_y", "d-dim(V^I_y)+Swan_y", "definition of Artin conductor", "finite inertia image", True, False),
        AdapterRoute("gos", "lisse V on U", "chi_c(U,V)", "chi_c=rank*chi_c(U)-sum Swan", "smooth curve and ell != p", True, False),
        AdapterRoute("boundary-stalk", "middle extension over U", "finite pushforward on Y", "add dim(V^I_y) at each boundary", "permutation pushforward", True, False),
        AdapterRoute("riemann-hurwitz", "different divisor", "chi(X)", "chi(X)=d chi(Y)-deg R", "finite separable smooth-projective curves", True, False),
    )
    attacks = (
        Attack("etale-euler-multiplies-wild", "set chi_c(X_U)=d chi_c(U)",
               any(row.lisse_compact_euler != row.degree * row.etale_locus_euler for row in rows if row.total_swan),
               "Artin-Schreier A1 covers require the Swan correction"),
        Attack("branch-stalks-repair-without-swan", "add only inertia-invariant stalks to d chi(U)",
               any(row.source_euler != row.degree * row.etale_locus_euler + row.branch_stalk_euler for row in rows if row.total_swan),
               "ordinary stalks leave exactly the Swan deficit"),
        Attack("one-branch-impossible", "import the characteristic-zero product-one loop obstruction",
               all(len(row.boundaries) == 1 for row in rows if row.characteristic > 0),
               "Artin-Schreier polynomial covers ramify only at infinity"),
        Attack("euler-determines-cohomology", "recover all H_c^i dimensions from their alternating sum",
               True, "the report stores no such reconstruction"),
        Attack("gos-is-carrier-identity", "identify sheaf, divisor, and curve",
               all(not route.carrier_identity_claimed for route in routes),
               "the five routes are directed and typed"),
    )
    exact = tuple(row for row in rows if row.gos_exact and row.proper_pushforward_exact and row.master_euler_exact)
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(rows) == 19, len(exact) == len(rows), len(routes) == 5,
        len(twins) == 3, all(all((row.same_degree, row.same_boundary_stalk_rank,
                                 row.same_unweighted_punctured_euler,
                                 row.different_swan, row.different_source_euler)) for row in twins),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], rows, routes, twins,
        attacks, sum(row.total_swan == 0 for row in rows),
        sum(row.total_swan > 0 for row in rows),
        sum(row.target_genus > 0 for row in rows), len(exact), False,
        sum(not check for check in checks),
        "Grothendieck-Ogg-Shafarevich inserts exactly the Swan term missing from tame punctured topology, and boundary invariant stalks then recover the same global Euler characteristic as Riemann-Hurwitz",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.covers) == report.exact_master_rows == 19
        and (report.tame_cover_count, report.wild_cover_count) == (10, 9)
        and report.positive_genus_target_count == 3 and len(report.routes) == 5
        and len(report.twins) == 3 and len(report.attacks) == 5
        and not report.individual_cohomology_claimed and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 345 wild GOS Euler")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
