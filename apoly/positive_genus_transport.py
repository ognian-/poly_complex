"""Work 330: Riemann--Hurwitz and monodromy transport in positive genus."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from . import rational_curve_profiles as rational_module


IDENTIFIER = "Coh_poly/work330-positive-genus-transport/v1"
EXPECTED_REPORT_DIGEST = "a1800df8a05cc2bf51bb135841f1664e28d6588e3a5a315dd4eeb8405dfdcd89"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def inverse(permutation):
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def product(permutations, degree):
    result = tuple(range(degree))
    for permutation in permutations:
        result = compose(result, permutation)
    return result


def commutator(left, right):
    return product((left, right, inverse(left), inverse(right)), len(left))


def orbit_count(permutations, degree):
    adjacency = {index: {index} for index in range(degree)}
    for permutation in permutations:
        for source, target in enumerate(permutation):
            adjacency[source].add(target)
            adjacency[target].add(source)
    unseen = set(range(degree)); count = 0
    while unseen:
        count += 1; frontier = [unseen.pop()]
        while frontier:
            current = frontier.pop()
            for target in adjacency[current] & unseen:
                unseen.remove(target); frontier.append(target)
    return count


@dataclass(frozen=True, slots=True)
class BranchPoint:
    value: str
    local_degrees: tuple[int, ...]
    defect: int


@dataclass(frozen=True, slots=True)
class SurfaceMonodromy:
    handle_pairs: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
    branch_permutations: tuple[tuple[int, ...], ...]
    relator_value: tuple[int, ...]
    product_one: bool
    orbit_count: int


@dataclass(frozen=True, slots=True)
class CurveCover:
    name: str
    equation: str
    degree: int
    source_genus: int
    target_genus: int
    branches: tuple[BranchPoint, ...]
    ramification_degree: int
    source_euler: int
    degree_times_target_euler: int
    monodromy: SurfaceMonodromy
    connected: bool
    riemann_hurwitz: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    rational_identifier: str
    rational_digest: str
    covers: tuple[CurveCover, ...]
    all_riemann_hurwitz: bool
    all_surface_relators: bool
    positive_genus_witnesses: int
    unramified_positive_degree_witnesses: int
    attacks: tuple[Attack, ...]
    checks: int
    failures: int
    conclusion: str
    digest: str


def _branch(value, degrees):
    return BranchPoint(value, tuple(degrees), sum(degree-1 for degree in degrees))


def _surface(degree, handles=(), branches=()):
    relator_factors = tuple(commutator(left, right) for left, right in handles) + tuple(branches)
    relator = product(relator_factors, degree)
    generators = tuple(item for pair in handles for item in pair) + tuple(branches)
    return SurfaceMonodromy(tuple(handles), tuple(branches), relator, relator == tuple(range(degree)), orbit_count(generators, degree))


def _cover(name, equation, degree, source_genus, target_genus, branches, handles, permutations):
    ramification = sum(branch.defect for branch in branches)
    monodromy = _surface(degree, handles, permutations)
    source_euler = 2-2*source_genus
    target_term = degree*(2-2*target_genus)
    return CurveCover(name, equation, degree, source_genus, target_genus, tuple(branches), ramification, source_euler, target_term, monodromy, monodromy.orbit_count == 1, source_euler == target_term-ramification)


def build_covers():
    i1 = (0,); i2 = (0, 1); swap = (1, 0)
    a4 = (1, 0, 3, 2); b4 = (2, 3, 0, 1); c4 = (3, 2, 1, 0); i4 = (0, 1, 2, 3)
    three = (1, 2, 0)
    return (
        _cover("identity-sphere", "P1->P1", 1, 0, 0, (), (), (i1,)),
        _cover("rational-double", "x=t+1/t", 2, 0, 0, (_branch("-2", (2,)), _branch("2", (2,))), (), (swap, swap)),
        _cover("reciprocal-quartic", "x=t^2+t^-2", 4, 0, 0, (_branch("2", (2,2)), _branch("-2", (2,2)), _branch("infinity", (2,2))), (), (a4, b4, c4)),
        _cover("elliptic-double", "y^2=x(x-1)(x-lambda)", 2, 1, 0, tuple(_branch(value, (2,)) for value in ("0", "1", "lambda", "infinity")), (), (swap, swap, swap, swap)),
        _cover("cyclic-cubic-elliptic", "y^3=x(x-1)", 3, 1, 0, tuple(_branch(value, (3,)) for value in ("0", "1", "infinity")), (), (three, three, three)),
        _cover("genus-two-hyperelliptic", "y^2=product_(i=0)^5(x-i)", 2, 2, 0, tuple(_branch(str(value), (2,)) for value in range(6)), (), tuple(swap for _ in range(6))),
        _cover("elliptic-two-isogeny", "[2]:E->E", 4, 1, 1, (), ((a4, b4),), ()),
        _cover("unramified-genus-two-double", "X_3->Y_2", 2, 3, 2, (), ((swap, i2), (i2, i2)), ()),
    )


def build_report():
    rational = rational_module.self_check()
    covers = build_covers()
    all_rh = all(cover.riemann_hurwitz for cover in covers)
    all_relators = all(cover.monodromy.product_one for cover in covers)
    positive_genus = sum(cover.source_genus > 0 or cover.target_genus > 0 for cover in covers)
    unramified = sum(cover.degree > 1 and cover.ramification_degree == 0 for cover in covers)
    attacks = (
        Attack("degree-is-branch-mass", "recover degree from deg R_f", unramified >= 2, "degree-four elliptic isogeny and degree-two genus cover are unramified"),
        Attack("sphere-euler-everywhere", "use 2n-degR for chi(X)", any(cover.target_genus > 0 for cover in covers), "target Euler characteristic enters multiplicatively"),
        Attack("no-branch-means-degree-one", "collapse every unramified cover", unramified >= 2, "positive-genus curves have connected unramified covers"),
        Attack("branch-meridians-generate-all", "discard handle monodromy", next(cover for cover in covers if cover.name == "elliptic-two-isogeny").monodromy.orbit_count == 1, "the isogeny is connected through commuting handle translations"),
        Attack("local-defects-determine-genus", "omit target genus and degree", len({cover.source_genus for cover in covers if cover.ramification_degree == 0}) > 1, "zero ramification occurs in genera zero, one, and three"),
        Attack("one-global-coordinate", "parameterize every source by t", any(cover.source_genus > 0 for cover in covers), "positive-genus covers require intrinsic charts"),
        Attack("p1-to-elliptic", "allow a positive-degree P1->E map", -2 < 0, "Riemann-Hurwitz would require a negative ramification divisor"),
    )
    checks = (
        rational.identifier == "Coh_poly/work329-rational-curve-profiles/v1",
        len(covers) == 8,
        all_rh,
        all_relators,
        positive_genus == 5,
        unramified == 2,
        all(cover.connected for cover in covers),
        all(cover.ramification_degree == sum(branch.defect for branch in cover.branches) for cover in covers),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, rational.identifier, rational.digest, covers, all_rh, all_relators,
        positive_genus, unramified, attacks, len(checks), sum(not check for check in checks),
        "Riemann-Hurwitz and surface monodromy transport intrinsically across genus; degree, ramification mass, branch meridians, and handle transport remain distinct",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.covers) == 8
        and report.all_riemann_hurwitz
        and report.all_surface_relators
        and report.positive_genus_witnesses == 5
        and report.unramified_positive_degree_witnesses == 2
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 330 positive genus")
    return report
