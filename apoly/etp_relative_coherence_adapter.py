"""Work 506: ETP proof transport with a supplied relative 3-coherence.

The shared carrier is interpreted conditionally: edges are invertible proof
comparisons, faces are supplied relations between them, and the literal
3-cell is a supplied relation among those relations.  A permutation action
checks flatness and coefficient visibility, but is not mistaken for the
interior proof carried by the 3-cell.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from typed_three_complex_format import expand_shell, free_reduce
from twisted_relative_three_chain import (
    archive_words,
    flat_source_representation,
    identity,
    matrix,
    multiply,
    negate,
    physical_relation,
    quotient_complex,
    rank_q,
    source_complex,
    zero,
)


IDENTIFIER = "Coh_poly/work506-etp-relative-coherence-adapter/v1"
EXPECTED_REPORT_DIGEST = "42906585f37eee449041b3629632a7d942331a9962d8470a735f8d2b70a3034a"
SOURCE_ARCHIVE = "evidence/relative-fold-relator-carrier-v1.json"
QUOTIENT_ARCHIVE = "evidence/relative-fold-relator-quotient-v1.json"
SOURCE_PINS = (
    ("work-505.md", "745071690079d5a5fc0329fef91a38b1c124cb82957f00a9020f5bd62a42476d"),
    ("apoly/twisted_relative_three_chain.py", "36b6d8dffef2a50930c8c5e7e93a86b63439e7513442c692f48a88876ccf3037"),
    (SOURCE_ARCHIVE, "fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d"),
    (QUOTIENT_ARCHIVE, "07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def compose(left, right):
    """Permutation composition: left after right."""
    return tuple(left[right[index]] for index in range(len(left)))


def invert(value):
    result = [0] * len(value)
    for source, target in enumerate(value):
        result[target] = source
    return tuple(result)


def power(value, exponent):
    result = tuple(range(len(value)))
    for _ in range(exponent):
        result = compose(value, result)
    return result


def permutation_matrix(value):
    return matrix([[int(value[column] == row) for column in range(len(value))]
                   for row in range(len(value))])


def generated_group(generators):
    unit = tuple(range(len(generators[0])))
    group, frontier = {unit}, [unit]
    while frontier:
        left = frontier.pop()
        for right in generators:
            for value in (compose(left, right), compose(right, left)):
                if value not in group:
                    group.add(value)
                    frontier.append(value)
    return frozenset(group)


def evaluate_word(word, representation):
    unit = tuple(range(len(next(iter(representation.values())))))
    result = unit
    for generator, orientation in word:
        factor = representation[generator]
        if orientation == -1:
            factor = invert(factor)
        result = compose(result, factor)
    return result


def sign(value):
    inversions = sum(value[i] > value[j] for i in range(len(value))
                     for j in range(i + 1, len(value)))
    return -1 if inversions % 2 else 1


def load_pinned_archives():
    rows = []
    for relative, expected in SOURCE_PINS[2:]:
        raw = (_root() / relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"archive pin {relative}")
        rows.append(json.loads(raw))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class RelationPanel:
    face: str
    word: str
    evaluates_to_identity: bool
    proof_reading: str


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    rejected: bool
    boundary: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    adapter_scope: str
    proof_states: int
    quotient_proof_images_a_t_x_z: tuple[tuple[int, ...], ...]
    fold_proof_comparison: tuple[int, ...]
    image_group_order: int
    image_group_identification: str
    image_group_nonabelian: bool
    image_action_transitive: bool
    fixed_proof_states: int
    linear_invariant_dimension: int
    relations: tuple[RelationPanel, ...]
    all_face_relations_flat: bool
    source_crossing_whisker_load_bearing: bool
    literal_three_shell_freely_trivial: bool
    three_cell_coherence_supplied_not_inferred: bool
    quotient_boundary_squares_d1d2_d2d3: tuple[bool, bool]
    source_boundary_squares_d1d2_d2d3: tuple[bool, bool]
    quotient_homology_h3_h2_h1_h0: tuple[int, int, int, int]
    source_homology_h3_h2_h1_h0: tuple[int, int, int, int]
    trivial_rank_three_homology_h3_h2_h1_h0: tuple[int, int, int, int]
    h2_without_three_cell: int
    h2_with_three_cell: int
    three_cell_image_rank: int
    h2_directions_removed_by_supplied_coherence: int
    residual_h2_called_number_of_etp_coherences: bool
    ordinary_h2_reflects_twisted_etp_h2: bool
    attacks: tuple[Attack, ...]
    attacks_rejected: int
    directed_repairs_promoted_to_local_system_arrows: bool
    frozen_native_etp_modified: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    source_archive, quotient_archive = load_pinned_archives()
    generators, words = archive_words(quotient_archive)
    unit = (0, 1, 2)
    transposition = (1, 0, 2)
    cycle = (1, 2, 0)
    fold = (0, 2, 1)
    representation = {
        "a": unit,
        "t": transposition,
        "x": unit,
        "z": cycle,
    }
    relation_values = tuple(evaluate_word(word, representation) for word in words)
    relations = (
        RelationPanel("kill-a", "a", relation_values[0] == unit,
                      "the leaf proof automorphism is supplied as null"),
        RelationPanel("kill-x", "x", relation_values[1] == unit,
                      "the root proof automorphism is supplied as null"),
        RelationPanel("relate-a-x", "x a^-1", relation_values[2] == unit,
                      "fold transport identifies the two null proof loops"),
        RelationPanel("torsion-t", "t^2", relation_values[3] == unit,
                      "the surviving proof automorphism is involutive"),
    )
    group = generated_group((transposition, cycle))
    fixed = tuple(state for state in range(3)
                  if all(value[state] == state for value in group))
    unseen, orbits = set(range(3)), []
    while unseen:
        state = min(unseen)
        orbit = {value[state] for value in group}
        unseen -= orbit
        orbits.append(orbit)

    matrix_representation = {name: permutation_matrix(value)
                             for name, value in representation.items()}
    quotient = quotient_complex(quotient_archive, matrix_representation)
    source = source_complex(quotient, matrix_representation,
                            permutation_matrix(fold))
    trivial = quotient_complex(
        quotient_archive, {generator: identity(3) for generator in generators}
    )
    quotient_squares = (
        quotient[5] == zero(3, 12),
        quotient[6] == zero(12, 3),
    )
    source_squares = (
        multiply(source[0], source[1]) == zero(6, 12),
        multiply(source[1], source[2]) == zero(15, 3),
    )

    faces = {row["id"]: row for row in source_archive["faces"]}
    shell = source_archive["three_cells"][0]
    literal_shell = not free_reduce(expand_shell(shell, faces))

    # A separate crossing-only witness makes the fold whisker observable.
    # Its local a and x actions are conjugate, although neither is killed.
    probe = permutation_matrix(transposition)
    fold_matrix = permutation_matrix(fold)
    probe_q = {"a": probe, "t": identity(3), "x": probe, "z": identity(3)}
    probe_source = flat_source_representation(probe_q, fold_matrix)
    correct_crossing = (("f", 1), ("x", 1), ("f", -1), ("a", -1))
    erased_crossing = (("x", 1), ("a", -1))
    crossing_load = (
        physical_relation(correct_crossing, probe_source) == identity(3)
        and physical_relation(erased_crossing, probe_source) != identity(3)
    )

    h2_without = 4 * 3 - rank_q(quotient[1])
    h2_with = quotient[8][1]
    removed = h2_without - h2_with

    # The ordinary -I shell guess erases proof transport and breaks d2 d3.
    wrong_rows = [list(row) for row in source[2]]
    minus_unit = negate(identity(3))
    x_offset = 3  # face order A,X,R,T
    for i in range(3):
        for j in range(3):
            wrong_rows[x_offset + i][j] = minus_unit[i][j]
    wrong_shell = matrix(wrong_rows)
    wrong_shell_breaks = multiply(source[1], wrong_shell) != zero(15, 3)

    # Moving A past the whiskered X term destroys literal shell cancellation.
    bad_shell = dict(shell)
    bad_shell["shell"] = [shell["shell"][0], shell["shell"][2], shell["shell"][1]]
    reordered_nontrivial = bool(free_reduce(expand_shell(bad_shell, faces)))

    nonbijective = (0, 0, 2)
    bad_a = dict(representation, a=transposition)
    bad_x = dict(representation, x=transposition)
    bad_t = dict(representation, t=cycle)
    attacks = (
        Attack("nontrivial-killed-a",
               evaluate_word(words[0], bad_a) != unit,
               "the A face supplies nullity of a"),
        Attack("nontrivial-killed-x",
               evaluate_word(words[1], bad_x) != unit,
               "the X face supplies nullity of x"),
        Attack("order-three-t",
               evaluate_word(words[3], bad_t) != unit,
               "the T face requires an involution"),
        Attack("directed-nonbijection",
               len(set(nonbijective)) != len(nonbijective),
               "directed repair is not invertible proof transport"),
        Attack("erase-relative-whisker", crossing_load,
               "crossing transport cannot be deleted before quotienting"),
        Attack("reorder-shell-terms", reordered_nontrivial,
               "the 3-shell is ordered, signed, and based"),
        Attack("drop-three-cell",
               h2_without == h2_with + rank_q(quotient[2]),
               "flat faces do not synthesize the supplied relation among relations"),
        Attack("ordinary-shell-coefficients", wrong_shell_breaks,
               "the X shell block must retain fold proof transport"),
        Attack("permutation-sign-reflection",
               sign(cycle) == sign(unit) and cycle != unit,
               "sign forgets the surviving order-three proof action"),
        Attack("fixed-state-linear-invariant-conflation",
               not fixed and len(orbits) == 1,
               "no fixed proof state coexists with one invariant vector"),
        Attack("residual-h2-as-proof-count", h2_with == 1,
               "twisted H2 is an adapter invariant, not a proof-cell count"),
    )
    checks = (
        generators == ("a", "t", "x", "z"),
        len(group) == 6,
        any(compose(left, right) != compose(right, left)
            for left in group for right in group),
        len(orbits) == 1,
        len(fixed) == 0,
        all(row.evaluates_to_identity for row in relations),
        literal_shell,
        crossing_load,
        all(quotient_squares),
        all(source_squares),
        quotient[8] == (0, 1, 2, 1),
        source[4] == quotient[8],
        trivial[8] == (0, 0, 3, 3),
        h2_without == 4,
        h2_with == 1,
        rank_q(quotient[2]) == 3,
        removed == 3,
        wrong_shell_breaks,
        len(attacks) == 11,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER,
        SOURCE_PINS,
        "conditional ETP reading with invertible proof comparisons, supplied 2-relations, and one supplied 3-relation among them",
        3,
        tuple(representation[name] for name in generators),
        fold,
        len(group),
        "S3",
        True,
        len(orbits) == 1,
        len(fixed),
        len(orbits),
        relations,
        all(row.evaluates_to_identity for row in relations),
        crossing_load,
        literal_shell,
        True,
        quotient_squares,
        source_squares,
        quotient[8],
        source[4],
        trivial[8],
        h2_without,
        h2_with,
        rank_q(quotient[2]),
        removed,
        False,
        False,
        attacks,
        sum(row.rejected for row in attacks),
        False,
        False,
        sum(not check for check in checks),
        "the-relative-three-carrier-admits-a-flat-transitive-nonabelian-S3-etp-proof-action-with-no-fixed-proof-state-and-one-linear-invariant-the-fold-whisker-is-load-bearing-the-literal-three-cell-supplies-rather-than-infers-a-relation-among-the-A-X-R-proof-relations-and-its-rank-three-image-reduces-twisted-H2-from-four-to-one-while-source-and-relative-quotient-homology-agree-and-neither-ordinary-H2-permutation-sign-directed-repair-nor-the-residual-twisted-class-reflects-the-supplied-proof-coherence",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.failures == 0
        and report.proof_states == 3
        and report.image_group_order == 6
        and report.image_group_identification == "S3"
        and report.image_group_nonabelian
        and report.image_action_transitive
        and report.fixed_proof_states == 0
        and report.linear_invariant_dimension == 1
        and report.all_face_relations_flat
        and report.source_crossing_whisker_load_bearing
        and report.literal_three_shell_freely_trivial
        and report.three_cell_coherence_supplied_not_inferred
        and all(report.quotient_boundary_squares_d1d2_d2d3)
        and all(report.source_boundary_squares_d1d2_d2d3)
        and report.quotient_homology_h3_h2_h1_h0 == (0, 1, 2, 1)
        and report.source_homology_h3_h2_h1_h0 == (0, 1, 2, 1)
        and report.trivial_rank_three_homology_h3_h2_h1_h0 == (0, 0, 3, 3)
        and report.h2_without_three_cell == 4
        and report.h2_with_three_cell == 1
        and report.three_cell_image_rank == 3
        and report.h2_directions_removed_by_supplied_coherence == 3
        and not report.residual_h2_called_number_of_etp_coherences
        and not report.ordinary_h2_reflects_twisted_etp_h2
        and report.attacks_rejected == 11
        and not report.directed_repairs_promoted_to_local_system_arrows
        and not report.frozen_native_etp_modified
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 506 ETP relative coherence adapter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
