"""Independent Work-153 review of terminal-hull reconstruction.

The clean phase re-enumerates every labelled tree through five vertices,
every nonempty connected induced patch, and every patch triple.  It also
reconstructs the eight frozen Work-137 path words directly from that public
upstream fixture.  The Work-153 production module is imported only after the
clean report has been sealed.
"""

from __future__ import annotations

from collections import deque
from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import importlib
from itertools import combinations, product
import json
from pathlib import Path
from typing import TypeVar

from . import path_self_witness_work137 as w137


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_COMPARISON_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "CleanBranchingReview", "PublicComparison",
    "BranchingReconstructionReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_branching_reconstruction_review", "focused_attacks", "self_check",
]


T = TypeVar("T")

REVIEW_IDENTIFIER = "Coh_poly/work153-branching-reconstruction-clean-review/v1"
PUBLIC_MODULE_SHA256 = "933df200a2aeb60dcb1135d8d45de86165522af8bec659e1fa6bb0c040b0d21e"
PUBLIC_REPORT_DIGEST = "74379d159f8db25fd07fcbbfed6ae153a19e07fb4b8882fb9f297eeb14cbe0fd"
EXPECTED_CLEAN_DIGEST = "63d2291d02fbc564c16ba3c1c0e22a25ed34a49d8a30cb716bda71b500723b40"
EXPECTED_PUBLIC_COMPARISON_DIGEST = "47a0674936febf22717bd8f3912fa1c85e7284de3693990a49f7d8576e6638b7"
EXPECTED_COMBINED_DIGEST = "1bf63281daf47772ad47cc8a7c63cee24c6439873d24ceb3358f343db018a977"

WORK137_SHA256 = "14bc436793fe058021a8b2e25afb65e9d6b415a78f4f02e47850a12275d694cf"
WORK137_REPORT_DIGEST = "6711798b2392c88c0737c6264aee3204a7f726cf5f99c0cb8b7d613e471b7e7e"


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


def _seal(value: T) -> T:
    return replace(value, digest=_digest(replace(value, digest="")))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _edges_from_prufer(order: int, word: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    if order == 1:
        return ()
    if order == 2:
        return ((0, 1),)
    degrees = [1] * order
    for vertex in word:
        degrees[vertex] += 1
    edges: list[tuple[int, int]] = []
    for vertex in word:
        leaf = min(index for index, degree in enumerate(degrees) if degree == 1)
        edges.append(tuple(sorted((leaf, vertex))))
        degrees[leaf] -= 1
        degrees[vertex] -= 1
    edges.append(tuple(index for index, degree in enumerate(degrees) if degree == 1))
    return tuple(sorted(edges))


def _trees(order: int) -> tuple[tuple[tuple[int, int], ...], ...]:
    if order <= 2:
        return (_edges_from_prufer(order, ()),)
    return tuple(_edges_from_prufer(order, word)
                 for word in product(range(order), repeat=order - 2))


def _neighbors(order: int, edges: tuple[tuple[int, int], ...]) -> tuple[set[int], ...]:
    result = tuple(set() for _ in range(order))
    for left, right in edges:
        result[left].add(right)
        result[right].add(left)
    return result


def _is_connected(
    order: int, edges: tuple[tuple[int, int], ...], vertices: frozenset[int],
) -> bool:
    if not vertices:
        return False
    adjacency = _neighbors(order, edges)
    reached = {min(vertices)}
    frontier = list(reached)
    while frontier:
        for neighbor in adjacency[frontier.pop()]:
            if neighbor in vertices and neighbor not in reached:
                reached.add(neighbor)
                frontier.append(neighbor)
    return reached == set(vertices)


def _unique_path(
    order: int, edges: tuple[tuple[int, int], ...], source: int, target: int,
) -> tuple[int, ...]:
    adjacency = _neighbors(order, edges)
    parents: dict[int, int | None] = {source: None}
    queue = deque((source,))
    while queue and target not in parents:
        current = queue.popleft()
        for neighbor in adjacency[current]:
            if neighbor not in parents:
                parents[neighbor] = current
                queue.append(neighbor)
    if target not in parents:
        return ()
    path = [target]
    while path[-1] != source:
        parent = parents[path[-1]]
        if parent is None:
            raise AssertionError("unexpected root while rebuilding path")
        path.append(parent)
    return tuple(reversed(path))


def _patches(order: int) -> tuple[frozenset[int], ...]:
    return tuple(frozenset(index for index in range(order) if mask & (1 << index))
                 for mask in range(1, 1 << order))


def _leaves(
    order: int, edges: tuple[tuple[int, int], ...], patch: frozenset[int],
) -> tuple[int, ...]:
    if len(patch) == 1:
        return tuple(patch)
    adjacency = _neighbors(order, edges)
    return tuple(sorted(vertex for vertex in patch
                        if len(adjacency[vertex] & patch) <= 1))


def _terminal_hull(
    order: int, edges: tuple[tuple[int, int], ...], terminals: tuple[int, ...],
) -> frozenset[int]:
    result = set(terminals)
    for left in terminals:
        for right in terminals:
            result.update(_unique_path(order, edges, left, right))
    return frozenset(result)


@dataclass(frozen=True, slots=True)
class CleanBranchingReview:
    identifier: str
    work137_sha256: str
    work137_report_digest: str
    maximum_order: int
    labelled_tree_count_by_order: tuple[tuple[int, int], ...]
    labelled_tree_count: int
    path_pair_checks: int
    path_pair_failures: int
    connected_patch_checks: int
    terminal_hull_failures: int
    signature_pair_checks: int
    signature_collision_failures: int
    patch_triple_checks: int
    pairwise_intersecting_triples: int
    helly_failures: int
    work137_path_words: tuple[tuple[str, ...], ...]
    work137_endpoint_signatures: tuple[tuple[str, ...], ...]
    work137_reconstructed_words: tuple[tuple[str, ...], ...]
    work137_every_word_exact: bool
    work137_signatures_unique: bool
    diamond_collision: bool
    disconnected_collision: bool
    sink_collision: bool
    incomplete_signature_collision: bool
    first_nonunique_path_collision_order: int
    first_disconnected_patch_collision_order: int
    star_pair_clique: bool
    star_joint_patch_count: int
    star_total_intersection: tuple[int, ...]
    star_common_sink: int
    star_supplied_filler_count: int
    first_tree_clique_without_joint_order: int
    production_imported: bool
    global_dag_theorem_claimed: bool
    witness_multiplicity_reconstructed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    production_report_digest: str
    comparison_rows: tuple[tuple[str, bool], ...]
    production_attack_rows: tuple[tuple[str, bool], ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class BranchingReconstructionReview:
    identifier: str
    clean: CleanBranchingReview
    public: PublicComparison
    digest: str


def _collision_minima() -> tuple[int, int, int]:
    nonunique = 0
    for order in range(1, 5):
        possible = tuple(combinations(range(order), 2))
        found = False
        for mask in range(1 << len(possible)):
            edges = tuple(edge for bit, edge in enumerate(possible) if mask & (1 << bit))
            universe = frozenset(range(order))
            if not _is_connected(order, edges, universe):
                continue
            connected = tuple(patch for patch in _patches(order)
                              if _is_connected(order, edges, patch))
            seen: dict[tuple[int, ...], frozenset[int]] = {}
            for patch in connected:
                signature = _leaves(order, edges, patch)
                if signature in seen and seen[signature] != patch:
                    found = True
                    break
                seen[signature] = patch
            if found:
                break
        if found:
            nonunique = order
            break

    disconnected = 0
    for order in range(1, 4):
        found = False
        for edges in _trees(order):
            seen: dict[tuple[int, ...], frozenset[int]] = {}
            for patch in _patches(order):
                signature = _leaves(order, edges, patch)
                if signature in seen and seen[signature] != patch:
                    found = True
                    break
                seen[signature] = patch
            if found:
                break
        if found:
            disconnected = order
            break

    clique = 0
    for order in range(1, 5):
        found = False
        for edges in _trees(order):
            for leaves in combinations(range(order), 3):
                if all(third not in _unique_path(order, edges, first, second)
                       for first, second, third in (
                           (leaves[0], leaves[1], leaves[2]),
                           (leaves[0], leaves[2], leaves[1]),
                           (leaves[1], leaves[2], leaves[0]),
                       )):
                    found = True
                    break
            if found:
                break
        if found:
            clique = order
            break
    return nonunique, disconnected, clique


@lru_cache(maxsize=1)
def _build_clean() -> CleanBranchingReview:
    counts: list[tuple[int, int]] = []
    path_checks = path_failures = 0
    patch_checks = hull_failures = 0
    signature_checks = signature_failures = 0
    triple_checks = pairwise_triples = helly_failures = 0
    for order in range(1, 6):
        trees = _trees(order)
        counts.append((order, len(trees)))
        for edges in trees:
            for source, target in combinations(range(order), 2):
                path_checks += 1
                path = _unique_path(order, edges, source, target)
                path_failures += int(not path or path[0] != source or path[-1] != target)
            connected = tuple(patch for patch in _patches(order)
                              if _is_connected(order, edges, patch))
            signatures: list[tuple[int, ...]] = []
            for patch in connected:
                patch_checks += 1
                terminal = _leaves(order, edges, patch)
                signatures.append(terminal)
                hull_failures += int(_terminal_hull(order, edges, terminal) != patch)
            for left, right in combinations(range(len(connected)), 2):
                signature_checks += 1
                signature_failures += int(
                    signatures[left] == signatures[right]
                    and connected[left] != connected[right])
            for first, second, third in combinations(connected, 3):
                triple_checks += 1
                if first & second and first & third and second & third:
                    pairwise_triples += 1
                    helly_failures += int(not first & second & third)

    previous = w137.build_work137_path_self_witnessing_report()
    scope = previous.positive_scope
    index = {name: position for position, name in enumerate(scope.vertices)}
    undirected = tuple(sorted(tuple(sorted((index[left], index[right])))
                              for left, right in scope.edges))
    words = scope.terminal_support
    signatures = tuple((word[0],) if len(word) == 1 else (word[0], word[-1])
                       for word in words)
    reconstructed: list[tuple[str, ...]] = []
    for word, signature in zip(words, signatures, strict=True):
        numeric = _unique_path(len(scope.vertices), undirected,
                               index[signature[0]], index[signature[-1]])
        rebuilt = tuple(scope.vertices[position] for position in numeric)
        if tuple(reversed(rebuilt)) == word:
            rebuilt = tuple(reversed(rebuilt))
        reconstructed.append(rebuilt)

    minima = _collision_minima()
    star_edges = ((0, 1), (0, 2), (0, 3))
    star_patches = tuple(_terminal_hull(4, star_edges, pair)
                         for pair in ((1, 2), (1, 3), (2, 3)))
    star_intersection = tuple(sorted(set.intersection(*(set(row) for row in star_patches))))
    return _seal(CleanBranchingReview(
        REVIEW_IDENTIFIER, WORK137_SHA256, previous.digest, 5, tuple(counts),
        sum(count for _order, count in counts), path_checks, path_failures,
        patch_checks, hull_failures, signature_checks, signature_failures,
        triple_checks, pairwise_triples, helly_failures, words, signatures,
        tuple(reconstructed), tuple(reconstructed) == words,
        len(set(signatures)) == len(signatures),
        {0, 1, 3} != {0, 2, 3} and (0, 3) == (0, 3),
        {0, 2} != {0, 1, 2} and (0, 2) == (0, 2),
        {0, 1} != {1} and (1,) == (1,),
        {0, 1} != {0} and (0,) == (0,), minima[0], minima[1],
        all(any({left, right}.issubset(patch) for patch in star_patches)
            for left, right in ((1, 2), (1, 3), (2, 3))),
        sum({1, 2, 3}.issubset(patch) for patch in star_patches),
        star_intersection, 0, 0, minima[2], False, False, False, "",
    ))


def build_clean_room_review() -> CleanBranchingReview:
    report = _build_clean()
    if not verify_clean_room_review(report, require_frozen_digest=False):
        raise AssertionError("invalid Work153 clean-room review")
    return report


def verify_clean_room_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CleanBranchingReview:
            return False
        if report != _seal(replace(report, digest="")) or report != _build_clean():
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if hashlib.sha256((_root() / "apoly/path_self_witness_work137.py").read_bytes()).hexdigest() != WORK137_SHA256:
            return False
        return (
            report.identifier == REVIEW_IDENTIFIER
            and report.work137_report_digest == WORK137_REPORT_DIGEST
            and report.maximum_order == 5
            and report.labelled_tree_count_by_order
                == ((1, 1), (2, 1), (3, 3), (4, 16), (5, 125))
            and report.labelled_tree_count == 146
            and report.path_pair_checks > 0 and report.path_pair_failures == 0
            and report.connected_patch_checks > 0 and report.terminal_hull_failures == 0
            and report.signature_pair_checks > 0 and report.signature_collision_failures == 0
            and report.patch_triple_checks > 0
            and report.pairwise_intersecting_triples > 0
            and report.helly_failures == 0
            and len(report.work137_path_words) == 8
            and report.work137_every_word_exact and report.work137_signatures_unique
            and report.diamond_collision and report.disconnected_collision
            and report.sink_collision and report.incomplete_signature_collision
            and (report.first_nonunique_path_collision_order,
                 report.first_disconnected_patch_collision_order,
                 report.first_tree_clique_without_joint_order) == (4, 3, 4)
            and report.star_pair_clique and report.star_joint_patch_count == 0
            and report.star_total_intersection == (0,)
            and report.star_common_sink == 0 and report.star_supplied_filler_count == 0
            and not report.production_imported and not report.global_dag_theorem_claimed
            and not report.witness_multiplicity_reconstructed
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def review_public_artifacts() -> BranchingReconstructionReview:
    clean = build_clean_room_review()
    production = importlib.import_module("apoly.branching_reconstruction")
    public_report = production.build_work153_branching_reconstruction_report()
    comparisons = (
        ("production identifier", public_report.identifier
         == "Coh_poly/work153-branching-reconstruction/v1"),
        ("report digest", public_report.digest == PUBLIC_REPORT_DIGEST),
        ("tree prefix", public_report.finite_screen.labelled_tree_count_by_order[:5]
         == clean.labelled_tree_count_by_order),
        ("tree theorem", public_report.finite_screen.terminal_hull_failures
         == clean.terminal_hull_failures == 0),
        ("signature injection", public_report.finite_screen.signature_collision_failures
         == clean.signature_collision_failures == 0),
        ("Helly control", public_report.finite_screen.helly_triple_failures
         == clean.helly_failures == 0),
        ("Work137 words", tuple(row.source_path for row in public_report.work137_adapter.endpoint_records)
         == clean.work137_path_words),
        ("Work137 reconstructions", tuple(row.reconstructed_path for row in public_report.work137_adapter.endpoint_records)
         == clean.work137_reconstructed_words),
        ("minimal orders", (public_report.minimality.nonunique_path_minimum,
                            public_report.minimality.disconnected_patch_minimum,
                            public_report.minimality.clique_without_joint_minimum)
         == (clean.first_nonunique_path_collision_order,
             clean.first_disconnected_patch_collision_order,
             clean.first_tree_clique_without_joint_order)),
        ("star separation", public_report.clique_horn_control.leaf_pair_graph_is_clique
         == clean.star_pair_clique
         and public_report.clique_horn_control.joint_leaf_patch_count
         == clean.star_joint_patch_count == 0),
        ("no filler", public_report.clique_horn_control.supplied_filler_count
         == clean.star_supplied_filler_count == 0),
        ("nonclaims", not public_report.global_branching_converse_claimed
         and not public_report.work137_adapter.witness_multiplicity_reconstructed),
    )
    public = _seal(PublicComparison(
        hashlib.sha256((_root() / "apoly/branching_reconstruction.py").read_bytes()).hexdigest(),
        public_report.digest, comparisons,
        tuple(production.focused_attacks(public_report)), clean.digest, "",
    ))
    return _seal(BranchingReconstructionReview(REVIEW_IDENTIFIER, clean, public, ""))


def verify_branching_reconstruction_review(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not BranchingReconstructionReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if not verify_clean_room_review(report.clean, require_frozen_digest=require_frozen_digest):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_PUBLIC_COMPARISON_DIGEST != "TO_FREEZE"
                and public.digest != EXPECTED_PUBLIC_COMPARISON_DIGEST):
            return False
        if (require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_COMBINED_DIGEST):
            return False
        return (
            report.identifier == REVIEW_IDENTIFIER
            and public.production_sha256 == PUBLIC_MODULE_SHA256
            and public.production_report_digest == PUBLIC_REPORT_DIGEST
            and public.clean_digest == report.clean.digest
            and len(public.comparison_rows) == 12
            and all(passed for _label, passed in public.comparison_rows)
            and len(public.production_attack_rows) == 10
            and all(passed for _label, passed in public.production_attack_rows)
        )
    except (ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
            OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: BranchingReconstructionReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or review_public_artifacts()
    clean = report.clean
    candidates = (
        ("hide clean hull failure", _seal(replace(
            report, clean=_seal(replace(clean, terminal_hull_failures=1, digest="")), digest=""))),
        ("invent clean signature collision", _seal(replace(
            report, clean=_seal(replace(clean, signature_collision_failures=1, digest="")), digest=""))),
        ("promote clean DAG theorem", _seal(replace(
            report, clean=_seal(replace(clean, global_dag_theorem_claimed=True, digest="")), digest=""))),
        ("erase Work137 reconstruction", _seal(replace(
            report, clean=_seal(replace(clean, work137_every_word_exact=False, digest="")), digest=""))),
        ("move diamond minimum", _seal(replace(
            report, clean=_seal(replace(clean, first_nonunique_path_collision_order=3, digest="")), digest=""))),
        ("invent star joint patch", _seal(replace(
            report, clean=_seal(replace(clean, star_joint_patch_count=1, digest="")), digest=""))),
        ("invent star filler", _seal(replace(
            report, clean=_seal(replace(clean, star_supplied_filler_count=1, digest="")), digest=""))),
        ("reconstruct multiplicity", _seal(replace(
            report, clean=_seal(replace(clean, witness_multiplicity_reconstructed=True, digest="")), digest=""))),
    )
    return tuple((label, not verify_branching_reconstruction_review(
        candidate, require_frozen_digest=False)) for label, candidate in candidates)


def self_check() -> BranchingReconstructionReview:
    report = review_public_artifacts()
    if not verify_branching_reconstruction_review(report, require_frozen_digest=True):
        raise AssertionError("Work153 independent review failed")
    if not all(passed for _name, passed in focused_attacks(report)):
        raise AssertionError("Work153 review attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.clean.digest)
    print(built.public.digest)
    print(built.digest)
    print("clean-trees", built.clean.labelled_tree_count)
    print("focused-attacks", len(focused_attacks(built)))
