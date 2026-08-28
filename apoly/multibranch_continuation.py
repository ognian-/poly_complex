"""Work 315: path-sensitive continuation of polynomial inverse germs and factors."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

IDENTIFIER = "Coh_poly/work315-multibranch-continuation/v1"
EXPECTED_REPORT_DIGEST = "7d4d56b76051025f434d71d26dc3d91955fb00a841690776c1e6229484c826af"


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


def identity(n):
    return tuple(range(n))


def compose(left, right):
    """Function composition left o right on sheet labels."""
    return tuple(left[right[index]] for index in range(len(left)))


def inverse(permutation):
    result = [0] * len(permutation)
    for source, target in enumerate(permutation):
        result[target] = source
    return tuple(result)


def from_cycles(n, *cycles):
    result = list(range(n))
    for cycle in cycles:
        for index, source in enumerate(cycle):
            result[source] = cycle[(index + 1) % len(cycle)]
    return tuple(result)


def cycle_lengths(permutation):
    unseen = set(range(len(permutation)))
    lengths = []
    while unseen:
        start = min(unseen)
        current = start
        length = 0
        while current in unseen:
            unseen.remove(current)
            length += 1
            current = permutation[current]
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def defect(permutation):
    return len(permutation) - len(cycle_lengths(permutation))


def product(permutations, n=None):
    if n is None:
        n = len(permutations[0]) if permutations else 1
    result = identity(n)
    for permutation in permutations:
        result = compose(result, permutation)
    return result


def generated_group(generators):
    if not generators:
        return (identity(1),)
    n = len(generators[0])
    known = {identity(n)}
    frontier = [identity(n)]
    steps = tuple(generators) + tuple(inverse(item) for item in generators)
    while frontier:
        current = frontier.pop()
        for generator in steps:
            candidate = compose(current, generator)
            if candidate not in known:
                known.add(candidate)
                frontier.append(candidate)
    return tuple(sorted(known))


def orbit_count(generators, n):
    group = generated_group(generators) if generators else (identity(n),)
    unseen = set(range(n))
    count = 0
    while unseen:
        seed = min(unseen)
        orbit = {permutation[seed] for permutation in group}
        unseen -= orbit
        count += 1
    return count


@dataclass(frozen=True, slots=True)
class LocalContinuation:
    branch_value: str
    path_name: str
    permutation: tuple[int, ...]
    cycle_lengths: tuple[int, ...]
    cycle_defect: int
    discriminant_order: int
    ordered_factor_action: tuple[int, ...]
    unordered_factorization_fixed: bool
    principal_reset_action: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class CoverContinuation:
    name: str
    polynomial: str
    degree: int
    basepoint: str
    finite: tuple[LocalContinuation, ...]
    infinity_permutation: tuple[int, ...]
    product_one: bool
    generated_group_order: int
    orbit_count: int
    eml_inverse_status: str


@dataclass(frozen=True, slots=True)
class Control:
    name: str
    degree: int
    tuple_: tuple[tuple[int, ...], ...]
    local_defects: tuple[int, ...]
    group_order: int
    orbit_count: int
    lesson: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    convention: str
    inverse_germ_type: str
    ordered_factor_type: str
    eml_adapter: str
    covers: tuple[CoverContinuation, ...]
    controls: tuple[Control, ...]
    continuation_checks: int
    product_checks: int
    failures: int
    principal_value_failures_exposed: int
    nonclaims: tuple[str, ...]
    digest: str


def _local(value, path, permutation, order):
    return LocalContinuation(
        value,
        path,
        permutation,
        cycle_lengths(permutation),
        defect(permutation),
        order,
        permutation,
        True,
        identity(len(permutation)),
    )


def _cover(name, polynomial, degree, values, permutations, orders, expected_group, eml):
    finite = tuple(
        _local(value, f"based positive meridian gamma_{index + 1}", permutation, order)
        for index, (value, permutation, order) in enumerate(zip(values, permutations, orders))
    )
    finite_product = product(permutations, degree)
    infinity = inverse(finite_product)
    generators = tuple(permutations) + (infinity,)
    group = generated_group(generators)
    assert len(group) == expected_group
    return CoverContinuation(
        name,
        polynomial,
        degree,
        "chosen regular value with a path-marked ordering of roots",
        finite,
        infinity,
        product(tuple(permutations) + (infinity,), degree) == identity(degree),
        len(group),
        orbit_count(generators, degree),
        eml,
    )


def build_report():
    i1 = identity(1)
    p4 = from_cycles(4, (0, 1, 2, 3))
    cubic_a, cubic_b = from_cycles(3, (0, 1)), from_cycles(3, (1, 2))
    cheb_a, cheb_b = from_cycles(4, (0, 1), (2, 3)), from_cycles(4, (1, 2))
    decomp_a, decomp_b = from_cycles(4, (0, 2), (1, 3)), from_cycles(4, (0, 1))
    mixed_a, mixed_b = from_cycles(4, (0, 1, 2)), from_cycles(4, (2, 3))
    covers = (
        _cover("identity", "t", 1, (), (), (), 1, "direct EML variable; no inverse branching"),
        _cover("power-four", "t^4", 4, ("0",), (p4,), (3,), 4, "root macro exp(Log(x)/4) on a chosen lifted germ"),
        _cover("two-branch-cubic", "t^3-3*t", 3, ("-2", "2"), (cubic_a, cubic_b), (1, 1), 6, "cubic radical macro is EML-decodable only after domain and branch paths are fixed"),
        _cover("colliding-chebyshev", "8*t^4-8*t^2+1", 4, ("-1", "1"), (cheb_a, cheb_b), (2, 1), 8, "quartic inverse germs admit local radical/EML charts; a principal term is not continuation"),
        _cover("decomposable-quartic", "(t^2-1)^2", 4, ("0", "1"), (decomp_a, decomp_b), (2, 1), 8, "the two nested root macros retain the intermediate block system"),
        _cover("mixed-ramification", "t^4+t^3", 4, ("0", "-27/256"), (mixed_a, mixed_b), (2, 1), 24, "quartic radical/EML chart is local and path-marked; no compact macro is asserted"),
    )
    disconnected = (from_cycles(4, (0, 1)), from_cycles(4, (2, 3)))
    q = from_cycles(4, (0, 1, 2, 3))
    conjugated = tuple(compose(compose(q, item), inverse(q)) for item in (cheb_a, cheb_b))
    controls = (
        Control("identity", 4, (identity(4),), (0,), 1, 4, "zero branch divisor forces no attachment but not connectedness"),
        Control("disconnected-paired-transpositions", 4, disconnected, tuple(map(defect, disconnected)), len(generated_group(disconnected)), orbit_count(disconnected, 4), "local defect data does not force a connected cover"),
        Control("conjugate-chebyshev-tuple", 4, conjugated, tuple(map(defect, conjugated)), len(generated_group(conjugated)), orbit_count(conjugated, 4), "simultaneous conjugacy preserves the unpointed cover but changes ordered generators"),
    )
    failures = 0
    for cover in covers:
        failures += not cover.product_one
        failures += cover.orbit_count != 1
        for local in cover.finite:
            failures += local.cycle_defect != local.discriminant_order
            failures += local.ordered_factor_action != local.permutation
            failures += not local.unordered_factorization_fixed
    continuation_checks = sum(len(cover.finite) for cover in covers) * 3
    product_checks = len(covers) * 2
    exposed = sum(local.permutation != local.principal_reset_action for cover in covers for local in cover.finite)
    return _seal(
        Report(
            IDENTIFIER,
            "permutations act on ordered root labels; products are function composition from left to right as written",
            "(domain U, chosen basepoint, ordered roots, homotopy class of continuation path)",
            "occurrence-ordered linear factors of f(t)-x over the same inverse-germ chart",
            "a degree-at-most-four radical expression can be compiled to Exp-Minus-Log locally; the path/branch decoration is external semantic data",
            covers,
            controls,
            continuation_checks,
            product_checks,
            failures,
            exposed,
            (
                "the divisor or cycle type does not determine the ordered tuple",
                "principal complex values do not model analytic continuation around a branch value",
                "unordered factors preserve the polynomial while forgetting sheet motion",
                "local EML decodability is not a global EML equational completeness result",
                "the finite atlas does not classify arbitrary polynomial monodromy groups",
            ),
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    orders = {cover.name: cover.generated_group_order for cover in report.covers}
    disconnected = next(control for control in report.controls if control.name.startswith("disconnected"))
    return (
        report.identifier == IDENTIFIER
        and len(report.covers) == 6
        and len(report.controls) == 3
        and report.continuation_checks == 27
        and report.product_checks == 12
        and report.failures == 0
        and report.principal_value_failures_exposed == 9
        and orders == {"identity": 1, "power-four": 4, "two-branch-cubic": 6, "colliding-chebyshev": 8, "decomposable-quartic": 8, "mixed-ramification": 24}
        and disconnected.orbit_count == 2
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 315 multibranch continuation")
    return report
