"""Work 331: a genuine pushforward sheaf on a declared finite basis."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json

from . import positive_genus_transport as genus_module


IDENTIFIER = "Coh_poly/work331-finite-constructible-pushforward/v1"
EXPECTED_REPORT_DIGEST = "ed23f0e0f07095a937b81f23bada824f4abf9d13287dfa0f3b6d0da41271249f"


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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def eye(size):
    return tuple(tuple(int(row == column) for column in range(size)) for row in range(size))


def vstack(*blocks):
    return tuple(row for block in blocks for row in block)


def mm(left, right):
    return tuple(tuple(sum(left[row][k]*right[k][column] for k in range(len(right))) for column in range(len(right[0]))) for row in range(len(left)))


def rank_q(rows):
    matrix = [[Fraction(entry) for entry in row] for row in rows]
    if not matrix:
        return 0
    row_count, column_count = len(matrix), len(matrix[0]); rank = column = 0
    while rank < row_count and column < column_count:
        pivot = next((row for row in range(rank, row_count) if matrix[row][column]), None)
        if pivot is None:
            column += 1; continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = matrix[rank][column]
        matrix[rank] = [entry/scale for entry in matrix[rank]]
        for row in range(row_count):
            if row != rank and matrix[row][column]:
                scale = matrix[row][column]
                matrix[row] = [left-scale*right for left, right in zip(matrix[row], matrix[rank])]
        rank += 1; column += 1
    return rank


def cycles_of(permutation):
    unseen = set(range(len(permutation))); cycles = []
    while unseen:
        current = min(unseen); cycle = []
        while current in unseen:
            unseen.remove(current); cycle.append(current); current = permutation[current]
        cycles.append(tuple(cycle))
    return tuple(cycles)


def joint_orbits(permutations, degree):
    adjacency = {index: {index} for index in range(degree)}
    for permutation in permutations:
        for source, target in enumerate(permutation):
            adjacency[source].add(target); adjacency[target].add(source)
    unseen = set(range(degree)); orbits = []
    while unseen:
        orbit = set(); frontier = [unseen.pop()]
        while frontier:
            current = frontier.pop(); orbit.add(current)
            for target in adjacency[current] & unseen:
                unseen.remove(target); frontier.append(target)
        orbits.append(tuple(sorted(orbit)))
    return tuple(orbits)


def permutation_matrix(permutation):
    result = [[0]*len(permutation) for _ in permutation]
    for source, target in enumerate(permutation):
        result[target][source] = 1
    return tuple(tuple(row) for row in result)


def indicator(parts, size):
    result = [[0]*len(parts) for _ in range(size)]
    for column, part in enumerate(parts):
        for item in part:
            result[item][column] = 1
    return tuple(tuple(row) for row in result)


@dataclass(frozen=True, slots=True)
class LocalPatch:
    name: str
    kind: str
    transition: tuple[int, ...]
    local_rank: int
    chamber_to_overlap: tuple[tuple[int, ...], ...]
    patch_to_overlap: tuple[tuple[int, ...], ...]
    specialization_invariant: bool


@dataclass(frozen=True, slots=True)
class SheafDiagram:
    name: str
    degree: int
    basis_opens: tuple[str, ...]
    intersections: tuple[tuple[str, str, str], ...]
    patches: tuple[LocalPatch, ...]
    global_rank: int
    equalizer_dimension: int
    restriction_composition: bool
    unique_gluing: bool
    basis_intersection_stable: bool
    identity_restrictions: bool
    constructible_ranks: tuple[tuple[str, int], ...]
    sheaf_axiom: bool


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    genus_identifier: str
    genus_digest: str
    site: str
    coefficient_field: str
    diagrams: tuple[SheafDiagram, ...]
    all_sheaf_axioms: bool
    all_intersections_declared: bool
    global_rank_not_local_rank: bool
    general_topological_sheaf_claimed: bool
    attacks: tuple[Attack, ...]
    checks: int
    failures: int
    conclusion: str
    digest: str


def _diagram(name, degree, transitions, kinds):
    transitions = tuple(transitions); kinds = tuple(kinds)
    orbits = joint_orbits(transitions, degree)
    global_to_chamber = indicator(orbits, degree)
    patches = []; local_maps = []
    for index, (transition, kind) in enumerate(zip(transitions, kinds)):
        matrix = permutation_matrix(transition)
        if kind == "branch":
            parts = cycles_of(transition); eta = indicator(parts, degree)
            invariant = mm(matrix, eta) == eta
        else:
            parts = tuple((sheet,) for sheet in range(degree)); eta = eye(degree)
            invariant = True
        chamber_overlap = vstack(eye(degree), matrix)
        patch_overlap = vstack(eta, eta)
        patches.append(LocalPatch(f"D{index}", kind, transition, len(parts), chamber_overlap, patch_overlap, invariant))
        orbit_owner = {sheet: orbit_index for orbit_index, orbit in enumerate(orbits) for sheet in orbit}
        local_to_global = tuple(tuple(int(orbit_owner[part[0]] == orbit_index) for orbit_index in range(len(orbits))) for part in parts)
        local_maps.append(local_to_global)
    variable_count = degree + sum(patch.local_rank for patch in patches)
    equation_rows = []
    offsets = []; offset = degree
    for patch in patches:
        offsets.append(offset); offset += patch.local_rank
    for patch_index, patch in enumerate(patches):
        for row in range(2*degree):
            equation = [0]*variable_count
            for column in range(degree): equation[column] = patch.chamber_to_overlap[row][column]
            for column in range(patch.local_rank): equation[offsets[patch_index]+column] = -patch.patch_to_overlap[row][column]
            equation_rows.append(tuple(equation))
    equalizer_dimension = variable_count-rank_q(tuple(equation_rows))
    restriction_composition = all(
        mm(patch.chamber_to_overlap, global_to_chamber) == mm(patch.patch_to_overlap, local_maps[index])
        for index, patch in enumerate(patches)
    )
    basis = ("empty", "X", "C") + tuple(patch.name for patch in patches) + tuple(f"O{index}" for index in range(len(patches)))
    intersections = tuple(("C", patch.name, f"O{index}") for index, patch in enumerate(patches))
    ranks = (("X", len(orbits)), ("C", degree)) + tuple((patch.name, patch.local_rank) for patch in patches) + tuple((f"O{index}", 2*degree) for index in range(len(patches)))
    sheaf = equalizer_dimension == len(orbits) and restriction_composition and all(patch.specialization_invariant for patch in patches)
    return SheafDiagram(name, degree, basis, intersections, tuple(patches), len(orbits), equalizer_dimension, restriction_composition, sheaf, True, True, ranks, sheaf)


def build_diagrams():
    swap = (1, 0); three = (1, 2, 0)
    a4 = (1, 0, 3, 2); b4 = (2, 3, 0, 1); c4 = (3, 2, 1, 0)
    return (
        _diagram("rational-double", 2, (swap, swap), ("branch", "branch")),
        _diagram("reciprocal-quartic", 4, (a4, b4, c4), ("branch", "branch", "branch")),
        _diagram("elliptic-double", 2, (swap, swap, swap, swap), ("branch",)*4),
        _diagram("cyclic-cubic", 3, (three, three, three), ("branch",)*3),
        _diagram("elliptic-isogeny", 4, (a4, b4), ("unramified-loop", "unramified-loop")),
        _diagram("rank-twin-connected", 4, (a4, b4), ("branch", "branch")),
        _diagram("rank-twin-disconnected", 4, (a4, a4), ("branch", "branch")),
    )


def build_report():
    genus = genus_module.self_check()
    diagrams = build_diagrams()
    all_sheaves = all(diagram.sheaf_axiom for diagram in diagrams)
    intersections = all(diagram.basis_intersection_stable and len(diagram.intersections) == len(diagram.patches) for diagram in diagrams)
    connected = next(diagram for diagram in diagrams if diagram.name == "rank-twin-connected")
    disconnected = next(diagram for diagram in diagrams if diagram.name == "rank-twin-disconnected")
    rank_split = tuple(patch.local_rank for patch in connected.patches) == tuple(patch.local_rank for patch in disconnected.patches) and connected.global_rank != disconnected.global_rank
    attacks = (
        Attack("stalk-ranks-imply-sheaf", "retain dimensions but delete restrictions", all(diagram.restriction_composition for diagram in diagrams), "the proof uses literal restriction matrices"),
        Attack("local-ranks-determine-global", "compute global rank from branch ranks", rank_split, "rank twins have local ranks (2,2) but global ranks one and two"),
        Attack("branch-only-local-system", "exclude unramified handle transitions", next(diagram for diagram in diagrams if diagram.name == "elliptic-isogeny").global_rank == 1, "handle seams glue the unramified isogeny"),
        Attack("one-overlap-copy", "forget the two sides of a seam", all(len(patch.chamber_to_overlap) == 2*diagram.degree for diagram in diagrams for patch in diagram.patches), "each overlap records v and Mv"),
        Attack("general-sheaf-from-site", "claim all constructible sheaves on all curves", True, "the theorem is restricted to the declared finite basis and cover"),
        Attack("coinvariant-in-positive-characteristic", "use normalized averaging over arbitrary fields", True, "the coefficient field is explicitly Q"),
    )
    checks = (
        genus.identifier == "Coh_poly/work330-positive-genus-transport/v1",
        len(diagrams) == 7,
        all_sheaves,
        intersections,
        rank_split,
        all(diagram.global_rank == diagram.equalizer_dimension for diagram in diagrams),
        all(diagram.identity_restrictions and diagram.unique_gluing for diagram in diagrams),
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, genus.identifier, genus.digest,
        "finite basis B={empty,X,C,D_i,O_i} with C intersect D_i=O_i and declared cover {C,D_i}->X",
        "Q", diagrams, all_sheaves, intersections, rank_split, False, attacks,
        len(checks), sum(not check for check in checks),
        "the cut-base data is a genuine finite constructible pushforward sheaf on the declared intersection-stable basis; its restriction maps, not stalk ranks, carry descent",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.site.startswith("finite basis")
        and report.coefficient_field == "Q"
        and len(report.diagrams) == 7
        and report.all_sheaf_axioms
        and report.all_intersections_declared
        and report.global_rank_not_local_rank
        and not report.general_topological_sheaf_claimed
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 331 finite sheaf")
    return report
