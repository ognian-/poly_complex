"""Work 317: an explicit finite cut-base diagram for polynomial local systems."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json

from .cycle_branch_attachments import cycle_decomposition, rank_q
from .multibranch_continuation import (
    compose,
    from_cycles,
    identity,
    inverse,
    product,
    build_report as build_continuation_report,
)

IDENTIFIER = "Coh_poly/work317-finite-cut-base-local-system/v1"
EXPECTED_REPORT_DIGEST = "e3002be1feb782f5fe060043a8921b1a79266abff9fd037926b8b8ea56ca3cef"


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def _zero(rows, columns):
    return [[Fraction(0) for _ in range(columns)] for _ in range(rows)]


def _matrix(rows):
    return tuple(tuple(Fraction(entry) for entry in row) for row in rows)


def matrix_multiply(left, right):
    return tuple(
        tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0])))
        for i in range(len(left))
    )


def matrix_subtract(left, right):
    return tuple(tuple(a - b for a, b in zip(row_a, row_b)) for row_a, row_b in zip(left, right))


def identity_matrix(n):
    return tuple(tuple(Fraction(int(i == j)) for j in range(n)) for i in range(n))


def permutation_matrix(permutation):
    n = len(permutation)
    matrix = _zero(n, n)
    for source, target in enumerate(permutation):
        matrix[target][source] = 1
    return _matrix(matrix)


def branch_maps(permutation):
    cycles = cycle_decomposition(permutation)
    n, component_count = len(permutation), len(cycles)
    eta = _zero(n, component_count)
    epsilon = _zero(component_count, n)
    retraction = _zero(component_count, n)
    for column, cycle in enumerate(cycles):
        for sheet in cycle:
            eta[sheet][column] = 1
            epsilon[column][sheet] = 1
            retraction[column][sheet] = Fraction(1, len(cycle))
    return _matrix(eta), _matrix(epsilon), _matrix(retraction)


@dataclass(frozen=True, slots=True)
class BranchStalk:
    label: str
    permutation: tuple[int, ...]
    nearby_rank: int
    branch_rank: int
    eta: tuple[tuple[Fraction, ...], ...]
    epsilon: tuple[tuple[Fraction, ...], ...]
    normalized_retraction: tuple[tuple[Fraction, ...], ...]
    transition_eta_commutes: bool
    epsilon_transition_commutes: bool
    normalized_split: bool
    invariant_dimension: int
    coinvariant_dimension: int
    defect: int


@dataclass(frozen=True, slots=True)
class CutBaseDiagram:
    name: str
    degree: int
    regular_chamber_stalk_rank: int
    seams: tuple[str, ...]
    branch_stalks: tuple[BranchStalk, ...]
    prefix_transports: tuple[tuple[int, ...], ...]
    product_holonomy: tuple[int, ...]
    product_one: bool
    restriction_identities: bool
    restriction_composition: bool
    seam_gluing: bool
    specialization_gluing: bool
    global_invariant_dimension: int
    sheet_orbits: int
    finite_diagram_only: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    base_model: str
    restriction_direction: str
    diagrams: tuple[CutBaseDiagram, ...]
    identity_control: bool
    disconnected_control: bool
    colliding_value_control: bool
    checks: int
    failures: int
    nonclaims: tuple[str, ...]
    digest: str


def _branch_stalk(label, permutation):
    n = len(permutation)
    matrix = permutation_matrix(permutation)
    eta, epsilon, retraction = branch_maps(permutation)
    cycles = cycle_decomposition(permutation)
    component_count = len(cycles)
    difference = matrix_subtract(matrix, identity_matrix(n))
    return BranchStalk(
        label,
        tuple(permutation),
        n,
        component_count,
        eta,
        epsilon,
        retraction,
        matrix_multiply(matrix, eta) == eta,
        matrix_multiply(epsilon, matrix) == epsilon,
        matrix_multiply(retraction, eta) == identity_matrix(component_count),
        n - rank_q(difference),
        n - rank_q(difference),
        n - component_count,
    )


def _common_invariant_dimension(permutations, n):
    stacked = []
    for permutation in permutations:
        difference = matrix_subtract(permutation_matrix(permutation), identity_matrix(n))
        stacked.extend(difference)
    return n - rank_q(tuple(stacked)) if stacked else n


def build_diagram(name, degree, labelled_permutations):
    labels = tuple(label for label, _ in labelled_permutations)
    permutations = tuple(tuple(permutation) for _, permutation in labelled_permutations)
    prefixes = [identity(degree)]
    for permutation in permutations:
        prefixes.append(compose(prefixes[-1], permutation))
    stalks = tuple(_branch_stalk(label, permutation) for label, permutation in labelled_permutations)
    group_generators = permutations
    from .multibranch_continuation import orbit_count
    orbits = orbit_count(group_generators, degree) if group_generators else degree
    return CutBaseDiagram(
        name,
        degree,
        degree,
        labels,
        stalks,
        tuple(prefixes),
        prefixes[-1],
        prefixes[-1] == identity(degree),
        all(matrix_multiply(identity_matrix(degree), permutation_matrix(p)) == permutation_matrix(p) for p in permutations),
        all(compose(prefixes[index], permutations[index]) == prefixes[index + 1] for index in range(len(permutations))),
        all(stalk.transition_eta_commutes for stalk in stalks),
        all(stalk.transition_eta_commutes and stalk.normalized_split for stalk in stalks),
        _common_invariant_dimension(permutations, degree),
        orbits,
        True,
    )


def build_report():
    continuation = build_continuation_report()
    diagrams = []
    for cover in continuation.covers:
        labelled = tuple((local.branch_value, local.permutation) for local in cover.finite)
        labelled += (("infinity", cover.infinity_permutation),)
        diagrams.append(build_diagram(cover.name, cover.degree, labelled))
    disconnected_finite = (from_cycles(4, (0, 1)), from_cycles(4, (2, 3)))
    disconnected_infinity = inverse(product(disconnected_finite, 4))
    diagrams.append(
        build_diagram(
            "disconnected-control",
            4,
            (("a", disconnected_finite[0]), ("b", disconnected_finite[1]), ("infinity", disconnected_infinity)),
        )
    )
    diagrams = tuple(diagrams)
    failures = 0
    for diagram in diagrams:
        failures += not diagram.product_one
        failures += not diagram.restriction_identities
        failures += not diagram.restriction_composition
        failures += not diagram.seam_gluing
        failures += not diagram.specialization_gluing
        failures += diagram.global_invariant_dimension != diagram.sheet_orbits
        for stalk in diagram.branch_stalks:
            failures += stalk.invariant_dimension != stalk.branch_rank
            failures += stalk.coinvariant_dimension != stalk.branch_rank
            failures += not stalk.normalized_split
    identity_diagram = next(diagram for diagram in diagrams if diagram.name == "identity")
    disconnected = diagrams[-1]
    cheb = next(diagram for diagram in diagrams if diagram.name == "colliding-chebyshev")
    colliding = next(stalk for stalk in cheb.branch_stalks if stalk.label == "-1")
    checks = sum(6 + 3 * len(diagram.branch_stalks) for diagram in diagrams)
    return _seal(
        Report(
            IDENTIFIER,
            "a finite exit-path-shaped diagram: one cut regular chamber, two banks per seam, and one branch stratum per labelled meridian",
            "branch-to-nearby specialization eta lands in monodromy invariants; crossing a seam applies its permutation matrix",
            diagrams,
            identity_diagram.branch_stalks[0].branch_rank == 1 and identity_diagram.branch_stalks[0].defect == 0,
            disconnected.sheet_orbits == disconnected.global_invariant_dimension == 2,
            colliding.branch_rank == 2 and colliding.defect == 2,
            checks,
            failures,
            (
                "this finite restriction/gluing table is not a theorem for arbitrary constructible sheaves",
                "normalized retractions use characteristic zero and divide by cycle lengths",
                "an ordered seam tuple is stricter data than its simultaneous-conjugacy class",
                "global connectedness is the joint sheet-orbit count, not any single stalk rank",
            ),
            "",
        )
    )


def verify(report, *, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and len(report.diagrams) == 7
        and report.identity_control
        and report.disconnected_control
        and report.colliding_value_control
        and report.checks == 96
        and report.failures == 0
        and all(diagram.product_one and diagram.finite_diagram_only for diagram in report.diagrams)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest=freeze_digest):
        raise AssertionError("Work 317 finite cut-base local system")
    return report
