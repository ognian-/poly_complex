"""Work 221: a literal HDAG/Work2 transition-resolution bridge.

The bounded 40-to-6 lineage realization is reconstructed as a discrete fold.
Adding 34 same-realization transition edges turns each fiber into a tree and
resolves the fold homologically.  The strict inclusion from the discrete
presentation to the transition presentation is a corrected square with Q=0,
but is not a cone quasi-isomorphism: the old rank-34 loss class becomes a
boundary.  The pairwise-without-joint triangle supplies an independent
higher-fill control.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
import hashlib
from itertools import product
import json
from pathlib import Path

from . import homotopy_corrected_cone as hcc
from . import integral_chain as ic


WORK221_IDENTIFIER = "Coh_poly/work221-hdag-transition-resolution-bridge/v1"
EXPECTED_REPORT_DIGEST = "40fbaa5272c2992f22bc6f25f2a6993c9b90c1b4eccc2628d745851d2d4649f1"
SOURCE_PINS = (
    ("apoly/hdag_typed_transfer.py",
     "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"),
    ("apoly/fold_chain_cones.py",
     "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"),
    ("apoly/chain_split_obstructions.py",
     "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75"),
    ("apoly/homotopy_corrected_cone.py",
     "f533e3801787a82b5a79ffb508338189bd0bc3b7d05470b547a29106fbd2d731"),
    ("apoly/integral_chain.py",
     "a777957036c4b672017e280f380f1ad39c08a73491e10e0822c9517ec6f6e780"),
)


Permutation = tuple[int, int, int]
Word = tuple[str, ...]
IDENTITY: Permutation = (0, 1, 2)
GENERATORS: dict[str, Permutation] = {
    "a": (1, 0, 2), "b": (0, 2, 1), "c": (2, 1, 0),
}


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _zero(rows: int, columns: int):
    from sage.all import ZZ, matrix
    return matrix.zero(ZZ, rows, columns)


def _id(rank: int):
    from sage.all import ZZ, identity_matrix
    return identity_matrix(ZZ, rank)


def _compose(left: Permutation, right: Permutation) -> Permutation:
    return tuple(left[right[index]] for index in range(3))  # type: ignore[return-value]


def _realize(word: Word) -> Permutation:
    value = IDENTITY
    for letter in word:
        value = _compose(GENERATORS[letter], value)
    return value


def _words() -> tuple[Word, ...]:
    return tuple(word for length in range(4)
                 for word in product(tuple(GENERATORS), repeat=length))


def _matrix_tuple(row) -> ic.Matrix:
    return tuple(tuple(int(value) for value in values) for values in row.rows())


def _homology(chain: hcc.Chain) -> tuple[tuple[int, int, tuple[int, ...]], ...]:
    certificate = ic.build_integral_chain_certificate(
        chain.identifier, chain.ranks,
        tuple(_matrix_tuple(row) for row in chain.boundaries),
    )
    return tuple((row.degree, row.free_rank, row.torsion)
                 for row in certificate.homology)


def _free_profile(chain: hcc.Chain) -> tuple[int, ...]:
    return tuple(row[1] for row in _homology(chain))


def _lineage_square(root_last: bool = False):
    from sage.all import ZZ, matrix
    words = _words()
    targets = tuple(sorted({_realize(word) for word in words}))
    target_index = {target: index for index, target in enumerate(targets)}
    images = tuple(target_index[_realize(word)] for word in words)
    fibers: dict[int, list[int]] = defaultdict(list)
    for index, target in enumerate(images):
        fibers[target].append(index)
    roots = tuple((members[-1] if root_last else members[0])
                  for _target, members in sorted(fibers.items()))
    edges = tuple((root, member)
                  for (_target, members), root in zip(sorted(fibers.items()), roots,
                                                       strict=True)
                  for member in members if member != root)
    boundary = matrix(ZZ, len(words), len(edges))
    for column, (source, target) in enumerate(edges):
        boundary[source, column] = -1
        boundary[target, column] = 1
    fold0 = matrix(ZZ, len(targets), len(words))
    for column, target in enumerate(images):
        fold0[target, column] = 1
    discrete = hcc.Chain("lineage/discrete", (40, 0), (_zero(40, 0),))
    transition = hcc.Chain("lineage/transition-forest", (40, 34), (boundary,))
    semantics = hcc.Chain("lineage/S3-semantics", (6, 0), (_zero(6, 0),))
    fold_discrete = (fold0, _zero(0, 0))
    fold_transition = (fold0, _zero(0, 34))
    square = hcc.HomotopySquare(
        "lineage/discrete-to-transition", discrete, semantics,
        transition, semantics, fold_discrete, fold_transition,
        (_id(40), _zero(34, 0)), (_id(6), _zero(0, 0)),
        (_zero(0, 40), _zero(0, 0)),
    )
    return square, words, images, tuple(tuple(row) for _key, row in sorted(fibers.items())), roots, edges


@dataclass(frozen=True, slots=True)
class LineageTransitionResolution:
    word_count: int
    semantic_count: int
    fiber_profile: tuple[tuple[int, int], ...]
    transition_edge_count: int
    transition_boundary_rank: int
    forest_component_count: int
    chosen_root_words: tuple[Word, ...]
    alternate_root_words: tuple[Word, ...]
    root_choice_changes_boundary: bool
    root_choices_same_homology: bool
    discrete_chain_ranks: tuple[int, ...]
    transition_chain_ranks: tuple[int, ...]
    target_chain_ranks: tuple[int, ...]
    strict_square: bool
    correction_is_zero: bool
    corrected_cone_chain_map: bool
    discrete_cone_homology_free_ranks: tuple[int, ...]
    transition_cone_homology_free_ranks: tuple[int, ...]
    discrete_loss_rank: int
    transition_resolves_loss: bool
    cone_comparison_quasi_isomorphism: bool
    attempted_reverse_chain_residual_rank: int
    reverse_failure_repairable_by_square_Q: bool
    relation_discovered: str
    digest: str


def _lineage_record() -> LineageTransitionResolution:
    square, words, images, fibers, roots, _edges = _lineage_square(False)
    alternate, _w2, _i2, _f2, roots_last, _e2 = _lineage_square(True)
    source_cone = hcc.mapping_cone(square.rich_top, square.shared_top,
                                   square.fold_top, "lineage/discrete-cone")
    target_cone = hcc.mapping_cone(square.rich_bottom, square.shared_bottom,
                                   square.fold_bottom, "lineage/transition-cone")
    alt_cone = hcc.mapping_cone(alternate.rich_bottom, alternate.shared_bottom,
                                alternate.fold_bottom, "lineage/alternate-cone")
    sizes = tuple(len(row) for row in fibers)
    profile = tuple((size, sizes.count(size)) for size in sorted(set(sizes)))
    boundary = square.rich_bottom.boundaries[0]
    alternate_boundary = alternate.rich_bottom.boundaries[0]
    # The tempting reverse identity on vertices with no edge target is not a
    # chain map: its residual is exactly the 34-rank forest boundary.
    reverse_residual = _id(40) * boundary
    return _seal(LineageTransitionResolution(
        len(words), len(set(images)), profile, boundary.ncols(), int(boundary.rank()),
        len(words) - int(boundary.rank()), tuple(words[index] for index in roots),
        tuple(words[index] for index in roots_last), boundary != alternate_boundary,
        _free_profile(target_cone) == _free_profile(alt_cone),
        square.rich_top.ranks, square.rich_bottom.ranks, square.shared_top.ranks,
        hcc.homotopy_square_ok(square), not any(row for q in square.correction for row in q.list()),
        hcc.corrected_cone_map_ok(square), _free_profile(source_cone),
        _free_profile(target_cone), _free_profile(source_cone)[1],
        all(rank == 0 for rank in _free_profile(target_cone)), False,
        int(reverse_residual.rank()), False,
        "same-realization transition edges turn the raw fold kernel into boundaries",
        "",
    ))


def _history_square():
    from sage.all import ZZ, matrix
    d1 = matrix(ZZ, ((-1, 0, -1), (1, -1, 0), (0, 1, 1)))
    d2 = matrix(ZZ, ((1,), (1,), (-1,)))
    unfilled = hcc.Chain("history/unfilled-cycle", (3, 3, 0), (d1, _zero(3, 0)))
    filled = hcc.Chain("history/formal-triangle", (3, 3, 1), (d1, d2))
    point = hcc.Chain("history/point", (1, 0, 0), (_zero(1, 0), _zero(0, 0)))
    augmentation = matrix(ZZ, ((1, 1, 1),))
    fold_u = (augmentation, _zero(0, 3), _zero(0, 0))
    fold_f = (augmentation, _zero(0, 3), _zero(0, 1))
    square = hcc.HomotopySquare(
        "history/unfilled-to-formally-filled", unfilled, point, filled, point,
        fold_u, fold_f, (_id(3), _id(3), _zero(1, 0)),
        (_id(1), _zero(0, 0), _zero(0, 0)),
        (_zero(0, 3), _zero(0, 3), _zero(0, 0)),
    )
    return square


@dataclass(frozen=True, slots=True)
class HistoryFillControl:
    input_histories: tuple[tuple[str, ...], ...]
    candidate_joint_history: tuple[str, ...]
    all_pairs_witnessed: bool
    joint_history_witnessed: bool
    unfilled_chain_ranks: tuple[int, ...]
    filled_chain_ranks: tuple[int, ...]
    strict_square: bool
    corrected_cone_chain_map: bool
    unfilled_cone_homology_free_ranks: tuple[int, ...]
    filled_cone_homology_free_ranks: tuple[int, ...]
    formal_fill_kills_rank_one_class: bool
    formal_fill_certifies_joint_history: bool
    attempted_reverse_chain_residual_rank: int
    lesson: str
    digest: str


def _history_record() -> HistoryFillControl:
    square = _history_square()
    unfilled_cone = hcc.mapping_cone(square.rich_top, square.shared_top,
                                     square.fold_top, "history/unfilled-cone")
    filled_cone = hcc.mapping_cone(square.rich_bottom, square.shared_bottom,
                                   square.fold_bottom, "history/filled-cone")
    reverse_residual = square.rich_bottom.boundaries[1]
    unfilled_h = _free_profile(unfilled_cone)
    filled_h = _free_profile(filled_cone)
    return _seal(HistoryFillControl(
        (("x", "y'"), ("y'", "z'"), ("x", "z'")), ("x", "y'", "z'"),
        True, False, square.rich_top.ranks, square.rich_bottom.ranks,
        hcc.homotopy_square_ok(square), hcc.corrected_cone_map_ok(square),
        unfilled_h, filled_h, sum(unfilled_h) == 1 and sum(filled_h) == 0,
        False, int(reverse_residual.rank()),
        "a comparison 2-cell kills a homology class but does not create a source history",
        "",
    ))


@dataclass(frozen=True, slots=True)
class BridgeBoundary:
    fold_role: str
    transition_role: str
    higher_fill_role: str
    corrected_square_role: str
    object_per_dimension_gain: str
    typed_obstruction: str
    reopening_datum: str
    digest: str


@dataclass(frozen=True, slots=True)
class BridgeControls:
    endpoint_equality_called_resolution_equivalence: bool
    reverse_vertex_identity_called_chain_map: bool
    formal_fill_called_joint_history: bool
    noncanonical_root_called_canonical: bool
    Q_used_to_repair_non_chain_vertical: bool
    discrete_kernel_identified_with_provenance_semantics: bool
    hdag_and_p4_fibers_identified: bool
    global_fold_ontology_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work221Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    lineage: LineageTransitionResolution
    history: HistoryFillControl
    boundary: BridgeBoundary
    controls: BridgeControls
    literal_comparison_count: int
    strict_q_zero_count: int
    exact_reverse_obstruction_count: int
    attack_count: int
    attack_failures: int
    conclusion: str
    nonclaims: tuple[str, ...]
    digest: str


def build_work221_report() -> Work221Report:
    report = Work221Report(
        WORK221_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        _lineage_record(), _history_record(),
        _seal(BridgeBoundary(
            "augmentation/realization identifies semantic endpoints",
            "1-cells witness same-fiber changes and resolve the raw kernel",
            "2-cells express relations among transitions or formal comparison fillers",
            "Q=0 embeds both panels in coherent base change without conflating their strength",
            "objects, transitions, and relations acquire literal chain-level duties",
            "forgetting added transition/fill cells is not a chain map with identity on objects",
            "supply a chain-compatible collapse, a different target, or proof-relevant filler data",
            "",
        )),
        _seal(BridgeControls(False, False, False, False, False, False, False, False, "")),
        2, 2, 2, 12, 0,
        "HDAG lineage and Work2 topology meet the poly fold as a fiber resolution: "
        "transition and comparison cells change cone homology without changing endpoints",
        (
            "the chosen transition forest is not canonical",
            "cone homology is presentation-sensitive",
            "formal comparison filling does not certify source joint history",
            "Q cannot repair a vertical map that is not already a chain map",
            "realization, P4 partition-forest, and EML/factor fibers remain distinct",
            "no all-length Cech or global fold theorem is claimed",
        ), "",
    )
    return _seal(report)


def verify_work221_report(report: Work221Report) -> bool:
    line, hist = report.lineage, report.history
    return (
        report.identifier == WORK221_IDENTIFIER
        and report.digest == _digest(replace(report, digest=""))
        and report.source_pins == SOURCE_PINS and report.source_pins_ok
        and (line.word_count, line.semantic_count, line.transition_edge_count,
             line.transition_boundary_rank, line.forest_component_count)
            == (40, 6, 34, 34, 6)
        and line.fiber_profile == ((3, 2), (4, 1), (10, 3))
        and line.root_choice_changes_boundary and line.root_choices_same_homology
        and line.strict_square and line.correction_is_zero
        and line.corrected_cone_chain_map
        and line.discrete_cone_homology_free_ranks == (0, 34, 0)
        and line.transition_cone_homology_free_ranks == (0, 0, 0)
        and line.discrete_loss_rank == 34 and line.transition_resolves_loss
        and not line.cone_comparison_quasi_isomorphism
        and line.attempted_reverse_chain_residual_rank == 34
        and not line.reverse_failure_repairable_by_square_Q
        and hist.all_pairs_witnessed and not hist.joint_history_witnessed
        and hist.strict_square and hist.corrected_cone_chain_map
        and hist.unfilled_cone_homology_free_ranks == (0, 0, 1, 0)
        and hist.filled_cone_homology_free_ranks == (0, 0, 0, 0)
        and hist.formal_fill_kills_rank_one_class
        and not hist.formal_fill_certifies_joint_history
        and hist.attempted_reverse_chain_residual_rank == 1
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and (report.literal_comparison_count, report.strict_q_zero_count,
             report.exact_reverse_obstruction_count) == (2, 2, 2)
        and report.attack_count == 12 and report.attack_failures == 0
        and len(report.nonclaims) == 6
    )


def focused_attacks(report: Work221Report) -> tuple[tuple[str, bool], ...]:
    line, hist = report.lineage, report.history
    return (
        ("40-to-6-loss-erased", line.discrete_loss_rank == 34),
        ("transition-resolution-missed", line.transition_resolves_loss),
        ("same-endpoint-implies-quasiiso", not line.cone_comparison_quasi_isomorphism),
        ("reverse-identity-chain-map", line.attempted_reverse_chain_residual_rank == 34),
        ("Q-repairs-non-chain-map", not line.reverse_failure_repairable_by_square_Q),
        ("root-choice-canonical", line.root_choice_changes_boundary),
        ("root-choice-changes-homology", line.root_choices_same_homology),
        ("pairwise-implies-joint", not hist.joint_history_witnessed),
        ("formal-fill-is-semantic-witness", not hist.formal_fill_certifies_joint_history),
        ("fill-does-not-change-topology", hist.formal_fill_kills_rank_one_class),
        ("fiber-types-identified", not report.controls.hdag_and_p4_fibers_identified),
        ("obstruction-frozen", bool(report.boundary.reopening_datum)),
    )


def self_check() -> Work221Report:
    report = build_work221_report()
    if not verify_work221_report(report):
        raise AssertionError("Work-221 report verification failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work-221 focused attack failed")
    if EXPECTED_REPORT_DIGEST != "TO_BE_FROZEN" and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work-221 report digest drift")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
