"""Work 329: projective branch profiles for charged rational maps."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from . import intrinsic_curve_ramification as intrinsic_module


IDENTIFIER = "Coh_poly/work329-rational-curve-profiles/v1"
EXPECTED_REPORT_DIGEST = "18472f09b5fd38e584786daaefc629e29a09cd9e5df7110337604c5abaf8795b"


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


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def product(permutations, degree):
    result = tuple(range(degree))
    for permutation in permutations:
        result = compose(result, permutation)
    return result


def cycle_lengths(permutation):
    unseen = set(range(len(permutation)))
    lengths = []
    while unseen:
        current = min(unseen)
        length = 0
        while current in unseen:
            unseen.remove(current)
            length += 1
            current = permutation[current]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def orbit_count(permutations, degree):
    adjacency = {index: {index} for index in range(degree)}
    for permutation in permutations:
        for source, target in enumerate(permutation):
            adjacency[source].add(target)
            adjacency[target].add(source)
    components = 0
    unseen = set(range(degree))
    while unseen:
        components += 1
        frontier = [unseen.pop()]
        while frontier:
            current = frontier.pop()
            for target in adjacency[current] & unseen:
                unseen.remove(target)
                frontier.append(target)
    return components


@dataclass(frozen=True, slots=True)
class FiberPoint:
    label: str
    local_degree: int


@dataclass(frozen=True, slots=True)
class BranchCycle:
    value: str
    permutation: tuple[int, ...]
    cycle_type: tuple[int, ...]
    defect: int
    discriminant_order: int | None


@dataclass(frozen=True, slots=True)
class RationalProfile:
    name: str
    numerator: str
    denominator: str
    degree: int
    fiber_polynomial: str
    affine_discriminant: str
    infinity_fiber: tuple[FiberPoint, ...]
    branch_cycles: tuple[BranchCycle, ...]
    finite_branch_total: int
    infinity_branch_total: int
    projective_branch_total: int
    product_one: bool
    connected: bool
    unique_infinity_point: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    intrinsic_identifier: str
    intrinsic_digest: str
    profiles: tuple[RationalProfile, ...]
    all_riemann_hurwitz: bool
    all_product_one: bool
    nonpolynomial_infinity_split: bool
    affine_discriminant_not_global_divisor: bool
    attacks: tuple[Attack, ...]
    checks: int
    failures: int
    conclusion: str
    digest: str


def _cycle(value, permutation, discriminant_order):
    lengths = cycle_lengths(permutation)
    return BranchCycle(value, permutation, lengths, len(permutation)-len(lengths), discriminant_order)


def build_profiles():
    identity = (0,)
    swap = (1, 0)
    i4 = (0, 1, 2, 3)
    a4 = (1, 0, 3, 2)
    b4 = (2, 3, 0, 1)
    c4 = (3, 2, 1, 0)
    return (
        RationalProfile("identity", "t", "1", 1, "t-x", "1", (FiberPoint("infinity", 1),), (_cycle("infinity", identity, None),), 0, 0, 0, True, True, True),
        RationalProfile("inverse", "1", "t", 1, "1-x*t", "1", (FiberPoint("zero", 1),), (_cycle("infinity", identity, None),), 0, 0, 0, True, True, True),
        RationalProfile("square", "t^2", "1", 2, "t^2-x", "4*x", (FiberPoint("infinity", 2),), (_cycle("zero", swap, 1), _cycle("infinity", swap, None)), 1, 1, 2, True, True, True),
        RationalProfile("rational-double", "t^2+1", "t", 2, "t^2-x*t+1", "x^2-4", (FiberPoint("zero", 1), FiberPoint("infinity", 1)), (_cycle("-2", swap, 1), _cycle("2", swap, 1), _cycle("infinity", (0, 1), None)), 2, 0, 2, True, True, False),
        RationalProfile("quotient-double", "t^2", "t^2-1", 2, "(1-x)*t^2+x", "4*x*(x-1)", (FiberPoint("-1", 1), FiberPoint("1", 1)), (_cycle("0", swap, 1), _cycle("1", swap, 1), _cycle("infinity", (0, 1), None)), 2, 0, 2, True, True, False),
        RationalProfile("reciprocal-quartic", "t^4+1", "t^2", 4, "t^4-x*t^2+1", "16*(x-2)^2*(x+2)^2", (FiberPoint("zero", 2), FiberPoint("infinity", 2)), (_cycle("2", a4, 2), _cycle("-2", b4, 2), _cycle("infinity", c4, None)), 4, 2, 6, True, True, False),
    )


def build_report():
    intrinsic = intrinsic_module.self_check()
    profiles = build_profiles()
    all_rh = all(profile.projective_branch_total == 2*profile.degree-2 for profile in profiles)
    all_product = all(
        profile.product_one
        and product(tuple(cycle.permutation for cycle in profile.branch_cycles), profile.degree) == tuple(range(profile.degree))
        for profile in profiles
    )
    split = all(not profile.unique_infinity_point for profile in profiles if profile.name in {"rational-double", "quotient-double", "reciprocal-quartic"})
    affine_not_global = any(
        sum(cycle.discriminant_order or 0 for cycle in profile.branch_cycles) != profile.projective_branch_total
        for profile in profiles
    )
    attacks = (
        Attack("one-infinity-point", "give every degree-n map one n-cycle at infinity", split, "three rational fixtures have two points over infinity"),
        Attack("infinity-always-branched", "assign defect n-1 at infinity", next(profile for profile in profiles if profile.name == "rational-double").infinity_branch_total == 0, "t+1/t has two unramified poles"),
        Attack("affine-disc-is-global", "take polynomial degree of the affine discriminant as total ramification", affine_not_global, "square and reciprocal quartic retain ramification over infinity"),
        Attack("poles-imply-ramification", "mark every pole as branched", all(point.local_degree == 1 for profile in profiles if profile.name in {"rational-double", "quotient-double"} for point in profile.infinity_fiber), "simple poles are unramified"),
        Attack("defect-recovers-cycle-type", "invert the scalar defect", any(cycle.defect == 2 and cycle.cycle_type == (2, 2) for profile in profiles for cycle in profile.branch_cycles), "defect two also occurs for cycle type (3,1) in Work 326"),
        Attack("local-data-force-connected", "infer transitivity from each local defect", all(profile.connected == (orbit_count(tuple(cycle.permutation for cycle in profile.branch_cycles), profile.degree) == 1) for profile in profiles), "connectedness requires the joint generated action"),
    )
    checks = (
        intrinsic.identifier == "Coh_poly/work328-intrinsic-curve-ramification/v1",
        len(profiles) == 6,
        all_rh,
        all_product,
        split,
        affine_not_global,
        all(sum(cycle.defect for cycle in profile.branch_cycles) == profile.projective_branch_total for profile in profiles),
        all(profile.connected for profile in profiles),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER,
        intrinsic.identifier,
        intrinsic.digest,
        profiles,
        all_rh,
        all_product,
        split,
        affine_not_global,
        attacks,
        len(checks),
        sum(not check for check in checks),
        "the branch-profile adapters extend projectively to rational maps, but the polynomial infinity n-cycle and affine-discriminant bookkeeping do not",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.profiles) == 6
        and report.all_riemann_hurwitz
        and report.all_product_one
        and report.nonpolynomial_infinity_split
        and report.affine_discriminant_not_global_divisor
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 329 rational profiles")
    return report
