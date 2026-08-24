"""Certified oriented-word collapse and rooted Tietze reduction.

Work 2-44 closes the presentation-materialization debt left by Work 2-43.
It reconstructs every signed maximal-tree word in the finite named-torus
completion, including the 315 backtracks and 108,252 whiskered cells.  It
then replays the elementary inverse-generator and leaf collapses and applies
a deterministic sequence of singleton eliminations and signed two-generator
identifications to the rooted core.

The simplifier is deliberately elementary.  Every pivot is a relator of
current length one or a length-two relator on two distinct generators, so
each step is a literal Tietze elimination.  Longer relators are only freely
and cyclically reduced after the certified substitutions.  Digests seal
streams and traces; they never replace word evaluation.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import graded_dual_normalization as dn
from apoly import graded_oriented_completion as oc
from apoly import graded_residual_orbit_completion as ro
from apoly import graded_rooted_coherence as rc
from apoly import graded_rootless_unit_completion as uc
from apoly import graded_arithmetic_squares as sq

__all__ = [
    "GradedTietzeReductionError",
    "OrientedWordAudit",
    "RootedTietzeAudit",
    "AbelianizationAudit",
    "SmallQuotientAudit",
    "GradedTietzeReductionCertificate",
    "certify_graded_tietze_reduction",
    "graded_tietze_reduction_table",
    "verifies_graded_tietze_reduction_table",
]


class GradedTietzeReductionError(ValueError):
    """Fail-closed guard for the Work-2-44 finite calculation."""


WORK43_DIGEST = (
    "875a9f94b136dc0355db0ae61a7bc5856c434f160da364bf6aa7af02afdb36d3"
)


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _free_reduce(word):
    """Free and cyclic reduction of a signed generator word."""
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    while len(stack) > 1 and stack[0] == -stack[-1]:
        stack = stack[1:-1]
        reduced = []
        for letter in stack:
            if reduced and reduced[-1] == -letter:
                reduced.pop()
            else:
                reduced.append(letter)
        stack = reduced
    return tuple(stack)


def _inverse_word(word):
    return tuple(-letter for letter in reversed(word))


def _length_profile(words):
    return tuple(sorted(Counter(len(word) for word in words).items()))


def _rooted_words(h1, polygons, details, loops, completion):
    """Rebuild the exact Work-2-43 rooted word stream and its coordinates."""
    edge_order = details["edge_order"]
    edge_index = details["edge_index"]
    forest = set(details["forest_edges"])
    chords = tuple(index for index in range(len(edge_order)) if index not in forest)
    generator = {edge: position + 1 for position, edge in enumerate(chords)}

    def from_edges(edges):
        return tuple(
            generator[edge_index[edge]]
            for edge in edges if edge_index[edge] in generator
        )

    def from_indices(indices):
        return tuple(generator[index] for index in indices if index in generator)

    rows = []
    stream = sha256()
    for index, (_sector, _local_index, left, right) in enumerate(polygons):
        left_word = from_edges(details["replayed"][left][0])
        right_word = from_edges(details["replayed"][right][0])
        word = _free_reduce(left_word + _inverse_word(right_word))
        rows.append(("old", index, word))
        stream.update(json.dumps(("old", index, word)).encode("utf-8"))

    unresolved = {0, *uc.WORK42_PARTNERS, *range(2, 12)}
    for row in h1.classes:
        if row.index in unresolved:
            continue
        join = ro._cycle_join(row.cycle_edges, edge_order)
        if join is None:
            raise GradedTietzeReductionError("a Work-2-41 word failed reconstruction")
        branches = join[3]
        word = _free_reduce(
            from_indices(branches[0]) + _inverse_word(from_indices(branches[1]))
        )
        rows.append(("work41", row.index, word))
        stream.update(json.dumps(("work41", row.index, word)).encode("utf-8"))

    for partner in uc.WORK42_PARTNERS:
        support = set(h1.classes[0].cycle_edges)
        support.symmetric_difference_update(h1.classes[partner].cycle_edges)
        join = ro._cycle_join(frozenset(support), edge_order)
        if join is None:
            raise GradedTietzeReductionError("a Work-2-42 word failed reconstruction")
        branches = join[3]
        word = _free_reduce(
            from_indices(branches[0]) + _inverse_word(from_indices(branches[1]))
        )
        rows.append(("work42", (0, partner), word))
        stream.update(json.dumps(("work42", 0, partner, word)).encode("utf-8"))

    by_class = {row.class_index: row for row in loops.witnesses}
    for class_index in completion.selected_class_indices:
        word = _free_reduce(from_indices(by_class[class_index].edge_indices))
        rows.append(("work43", class_index, word))
        stream.update(json.dumps(("work43", class_index, word)).encode("utf-8"))

    if (
        len(chords) != 81_882 or len(rows) != 91_161
        or stream.hexdigest()
        != "958d07117c28df8c846593ace39e348d1bf4b6e3a6224dd61ef33c423a96829f"
    ):
        raise GradedTietzeReductionError("the Work-2-43 rooted stream drifted")
    return chords, generator, tuple(rows), stream.hexdigest()


@dataclass(frozen=True)
class OrientedWordAudit:
    vertex_count: int
    edge_count: int
    spanning_tree_edge_count: int
    generator_count: int
    rooted_generator_count: int
    inverse_generator_count: int
    leaf_edge_vertex_pair_count: int
    old_relator_count: int
    backtrack_relator_count: int
    whiskered_relator_count: int
    completion_relator_count: int
    total_relator_count: int
    backtrack_word_profile: tuple
    whiskered_word_profile: tuple
    full_word_profile: tuple
    root_edges_in_tree_count: int
    inverse_edges_outside_tree_count: int
    whiskered_common_tail_replay_count: int
    backtrack_inverse_once_count: int
    whiskered_inverse_once_count: int
    backtrack_singleton_count: int
    whiskered_singleton_count: int
    inverse_tietze_elimination_count: int
    whiskered_trivial_after_elimination_count: int
    retained_rooted_relator_count: int
    complete_signed_word_stream_constructed: bool
    oriented_to_rooted_tietze_replayed: bool
    full_word_stream_digest: str
    collapse_trace_digest: str
    digest: str

    def _payload(self):
        return tuple(getattr(self, name) for name in self.__dataclass_fields__ if name != "digest")


def _oriented_word_audit(interface, parent, details, rooted_rows, rooted_generator):
    """Materialize all oriented words and replay the Work-2-37 collapse."""
    base = details["base"]
    base_key = cr.carrier_key(base)
    old_edges = set(details["edge_order"])
    rooted_forest = {details["edge_order"][i] for i in details["forest_edges"]}
    inverse_edges = []
    new_other_edges = set()
    new_other_vertices = set()
    backtrack_words = []
    root_words = []
    mixed_words = []
    mixed_rows = []
    root_edges_in_tree = 0
    common_tail = 0

    # Old chord numbers agree with Work-2-43.  Every inverse edge follows
    # those chords; the 864 new other edges will extend the maximal tree.
    key_generator = {
        details["edge_order"][edge_number]: number
        for edge_number, number in rooted_generator.items()
    }

    occurrence = 0
    structural_rows = []
    for root_index, root_descriptor in enumerate(sq.arithmetic_descriptors(parent)):
        root_move = parent.arithmetic_pairs[root_index].forward
        descendant = rc._carrier_after(interface.parent.algebra, root_move)
        root_edge = rc._directed_edge_key(base, descendant, root_move, base)
        root_edges_in_tree += int(root_edge in rooted_forest)
        menu = rc._all_moves(interface, descendant)
        inverses = tuple(row for row in menu if cr.carrier_key(row[2]) == base_key)
        if len(inverses) != 1:
            raise GradedTietzeReductionError("a root inverse census drifted")
        inverse_descriptor, inverse_move, restored = inverses[0]
        inverse_edge = rc._directed_edge_key(descendant, restored, inverse_move, base)
        inverse_edges.append(inverse_edge)
        key_generator[inverse_edge] = 81_882 + root_index + 1

        def word_of(edge_path):
            return tuple(key_generator[edge] for edge in edge_path if edge in key_generator)

        backtrack = _free_reduce(word_of((root_edge, inverse_edge)))
        root_word = word_of((root_edge,))
        backtrack_words.append(backtrack)
        root_words.append(root_word)
        structural_rows.append((
            "backtrack", root_index, tuple(root_descriptor),
            tuple(inverse_descriptor), backtrack,
        ))

        restored_root = sq.apply_descriptor(interface, restored, root_descriptor)
        replay_descendant = rc._carrier_after(interface.parent.algebra, restored_root)
        if cr.carrier_key(replay_descendant) != cr.carrier_key(descendant):
            raise GradedTietzeReductionError("inverse/root replay changed a descendant")

        for descriptor, move, endpoint in menu:
            if (descriptor, move, endpoint) in inverses:
                continue
            direct_edge = rc._directed_edge_key(descendant, endpoint, move, base)
            endpoint_key = rc._vertex_key(endpoint, base)
            if direct_edge not in old_edges:
                new_other_edges.add(direct_edge)
                new_other_vertices.add(endpoint_key)

            if descriptor[0] == "3-1":
                from apoly import phi_m as pm
                replay_move = pm.vertex_remove(replay_descendant, descriptor[1])
            else:
                replay_move = sq.apply_descriptor(interface, replay_descendant, descriptor)
            replay_endpoint = rc._carrier_after(interface.parent.algebra, replay_move)
            replay_edge = rc._directed_edge_key(
                replay_descendant, replay_endpoint, replay_move, base
            )
            if (
                replay_edge != direct_edge
                or cr.carrier_key(replay_endpoint) != cr.carrier_key(endpoint)
                or tuple(replay_move.defect) != tuple(move.defect)
            ):
                raise GradedTietzeReductionError("a whiskered common tail failed replay")
            common_tail += 1
            direct = word_of((direct_edge,))
            detour = word_of((inverse_edge, root_edge, replay_edge))
            word = _free_reduce(direct + _inverse_word(detour))
            mixed_words.append(word)
            mixed_rows.append(("whiskered", occurrence, root_index, tuple(descriptor), word))
            occurrence += 1

    if (
        len(set(inverse_edges)) != 315 or len(new_other_edges) != 864
        or len(new_other_vertices) != 864 or len(mixed_words) != 108_252
    ):
        raise GradedTietzeReductionError("the oriented structural census drifted")

    # The exact extended tree is the old tree plus all new leaf edges.
    oriented_tree = rooted_forest | new_other_edges
    all_edges = old_edges | set(inverse_edges) | new_other_edges
    if len(oriented_tree) != 61_785 or len(all_edges) != 143_982:
        raise GradedTietzeReductionError("the oriented maximal tree drifted")

    stream = sha256()
    full_profile = Counter()
    for category, identifier, word in rooted_rows:
        stream.update(json.dumps((category, identifier, word), default=list).encode("utf-8"))
        full_profile[len(word)] += 1
    for row in structural_rows:
        stream.update(json.dumps(row, default=list).encode("utf-8"))
        full_profile[len(row[-1])] += 1
    for row in mixed_rows:
        stream.update(json.dumps(row, default=list).encode("utf-8"))
        full_profile[len(row[-1])] += 1

    inverse_letters = {81_882 + index + 1 for index in range(315)}
    backtrack_singletons = sum(
        len(word) == 1 and abs(word[0]) in inverse_letters
        for word in backtrack_words
    )
    mixed_singletons = sum(
        len(word) == 1 and abs(word[0]) in inverse_letters
        for word in mixed_words
    )
    backtrack_inverse_once = sum(
        sum(abs(letter) == 81_882 + index + 1 for letter in word) == 1
        for index, word in enumerate(backtrack_words)
    )
    whiskered_inverse_once = sum(
        sum(abs(letter) in inverse_letters for letter in word) == 1
        for word in mixed_words
    )

    # The rooted edge need not lie in the chosen rooted maximal tree.  For
    # root i the backtrack pivot is ``r_i a_i`` (or just ``a_i``), hence the
    # exact Tietze substitution is ``a_i -> r_i^-1``.  Replay that signed
    # substitution in every matching whiskered word instead of demanding an
    # artificially singleton word.
    def eliminate_inverse(word, root_index):
        inverse_generator = 81_882 + root_index + 1
        replacement = _inverse_word(root_words[root_index])
        expanded = []
        for letter in word:
            if abs(letter) != inverse_generator:
                expanded.append(letter)
            elif letter > 0:
                expanded.extend(replacement)
            else:
                expanded.extend(_inverse_word(replacement))
        return _free_reduce(expanded)

    mixed_after = tuple(
        eliminate_inverse(word, mixed_rows[index][2])
        for index, word in enumerate(mixed_words)
    )
    collapse_trace = (
        tuple((index, backtrack_words[index], 81_882 + index + 1)
              for index in range(315)),
        tuple((index, mixed_words[index], mixed_after[index])
              for index in range(len(mixed_words))),
        tuple(sorted((_digest(edge), _digest(vertex)) for edge, vertex in zip(
            sorted(new_other_edges, key=repr), sorted(new_other_vertices, key=repr)
        ))),
    )
    row = OrientedWordAudit(
        vertex_count=61_786, edge_count=len(all_edges),
        spanning_tree_edge_count=len(oriented_tree), generator_count=82_197,
        rooted_generator_count=81_882, inverse_generator_count=len(inverse_edges),
        leaf_edge_vertex_pair_count=len(new_other_edges),
        old_relator_count=90_846,
        backtrack_relator_count=len(backtrack_words),
        whiskered_relator_count=len(mixed_words),
        completion_relator_count=len(rooted_rows) - 90_846,
        total_relator_count=len(rooted_rows) + len(backtrack_words) + len(mixed_words),
        backtrack_word_profile=_length_profile(backtrack_words),
        whiskered_word_profile=_length_profile(mixed_words),
        full_word_profile=tuple(sorted(full_profile.items())),
        root_edges_in_tree_count=root_edges_in_tree,
        inverse_edges_outside_tree_count=sum(edge not in oriented_tree for edge in inverse_edges),
        whiskered_common_tail_replay_count=common_tail,
        backtrack_inverse_once_count=backtrack_inverse_once,
        whiskered_inverse_once_count=whiskered_inverse_once,
        backtrack_singleton_count=backtrack_singletons,
        whiskered_singleton_count=mixed_singletons,
        inverse_tietze_elimination_count=len(inverse_edges),
        whiskered_trivial_after_elimination_count=sum(not word for word in mixed_after),
        retained_rooted_relator_count=len(rooted_rows),
        complete_signed_word_stream_constructed=True,
        oriented_to_rooted_tietze_replayed=(
            backtrack_inverse_once == 315
            and whiskered_inverse_once == 108_252
            and all(not word for word in mixed_after)
        ),
        full_word_stream_digest=stream.hexdigest(),
        collapse_trace_digest=_digest(collapse_trace), digest="pending",
    )
    if (
        row.total_relator_count != 199_728
        or row.inverse_edges_outside_tree_count != 315
        or row.root_edges_in_tree_count != 37
        or row.backtrack_word_profile != ((1, 37), (2, 278))
        or row.whiskered_word_profile != ((1, 12_644), (2, 95_608))
        or row.full_word_profile != (
            (1, 13_859), (2, 108_655), (3, 42_510),
            (4, 19_986), (5, 13_463), (6, 1_255),
        )
        or not row.oriented_to_rooted_tietze_replayed
    ):
        raise GradedTietzeReductionError("the oriented word collapse failed")
    return replace(row, digest=_digest(row._payload()))


class _SignedUnionFind:
    """Relations ``g_x = g_parent[x] ** sign[x]`` with generator zero trivial."""

    def __init__(self, count):
        self.parent = list(range(count + 1))
        self.sign = [1] * (count + 1)

    def find(self, value):
        parent = self.parent[value]
        if parent == value:
            return value, 1
        root, sign = self.find(parent)
        self.sign[value] *= sign
        self.parent[value] = root
        return root, self.sign[value]

    def equate(self, left, right, relation_sign):
        """Impose ``g_left = g_right ** relation_sign``."""
        root_l, sign_l = self.find(left)
        root_r, sign_r = self.find(right)
        if root_l == root_r:
            return None
        link_sign = sign_l * sign_r * relation_sign
        if root_l == 0 or root_r == 0:
            killed = root_r if root_l == 0 else root_l
            self.parent[killed] = 0
            self.sign[killed] = link_sign
            return killed, 0, link_sign
        killed, retained = max(root_l, root_r), min(root_l, root_r)
        self.parent[killed] = retained
        self.sign[killed] = link_sign
        return killed, retained, link_sign

    def substitute(self, word):
        mapped = []
        for letter in word:
            root, sign = self.find(abs(letter))
            if root:
                mapped.append(root if (letter > 0) == (sign > 0) else -root)
        return _free_reduce(mapped)


@dataclass(frozen=True)
class RootedTietzeAudit:
    initial_generator_count: int
    initial_relator_count: int
    initial_word_profile: tuple
    initial_old_singleton_count: int
    initial_old_length_two_count: int
    initial_new_singleton_count: int
    initial_new_length_two_count: int
    singleton_pivot_count: int
    two_generator_pivot_count: int
    total_generator_elimination_count: int
    trace_round_count: int
    trace_category_profile: tuple
    identity_generator_count: int
    surviving_generator_count: int
    pivot_relator_count: int
    trivial_nonpivot_relator_count: int
    surviving_relator_count: int
    reduced_word_profile: tuple
    shortest_surviving_word_length: int
    maximum_surviving_word_length: int
    signed_square_relator_count: int
    trace_replay_succeeded: bool
    presentation_reduced_to_empty: bool
    group_triviality_decided: bool
    simple_connectivity_proved: bool
    trace_digest: str
    reduced_presentation_digest: str
    digest: str

    def _payload(self):
        return tuple(getattr(self, name) for name in self.__dataclass_fields__ if name != "digest")


def _pivot_relation(uf, word):
    current = uf.substitute(word)
    if len(current) == 1:
        result = uf.equate(abs(current[0]), 0, 1)
        return current, result, "singleton"
    if len(current) == 2 and abs(current[0]) != abs(current[1]):
        sign_l = 1 if current[0] > 0 else -1
        sign_r = 1 if current[1] > 0 else -1
        result = uf.equate(
            abs(current[0]), abs(current[1]), -sign_r * sign_l
        )
        return current, result, "two-generator"
    return current, None, None


def _rooted_tietze_reduce(rooted_rows):
    words = tuple(row[2] for row in rooted_rows)
    uf = _SignedUnionFind(81_882)
    pivoted = set()
    trace = []
    rounds = 0

    old_singletons = [i for i, row in enumerate(rooted_rows)
                      if row[0] == "old" and len(row[2]) == 1]
    new_singletons = [i for i, row in enumerate(rooted_rows)
                      if row[0] != "old" and len(row[2]) == 1]
    old_twos = [i for i, row in enumerate(rooted_rows)
                if row[0] == "old" and len(row[2]) == 2]
    new_twos = [i for i, row in enumerate(rooted_rows)
                if row[0] != "old" and len(row[2]) == 2]
    initial_order = old_singletons + new_singletons + old_twos + new_twos

    def try_index(index, round_index):
        if index in pivoted:
            return False
        current, result, kind = _pivot_relation(uf, words[index])
        if result is None:
            return False
        killed, retained, sign = result
        pivoted.add(index)
        trace.append((
            len(trace), round_index, index, rooted_rows[index][0],
            rooted_rows[index][1], current, kind, killed, retained, sign,
        ))
        return True

    for index in initial_order:
        try_index(index, 0)

    while True:
        rounds += 1
        changed = False
        for index in range(len(words)):
            changed |= try_index(index, rounds)
        if not changed:
            break

    reduced = []
    trivial_nonpivots = 0
    for index, word in enumerate(words):
        if index in pivoted:
            continue
        current = uf.substitute(word)
        if current:
            reduced.append((rooted_rows[index][0], rooted_rows[index][1], current))
        else:
            trivial_nonpivots += 1

    survivors = tuple(i for i in range(1, 81_883) if uf.find(i)[0] == i)
    survivor_number = {generator: index + 1 for index, generator in enumerate(survivors)}
    normalized = tuple((category, identifier, tuple(
        (1 if letter > 0 else -1) * survivor_number[abs(letter)] for letter in word
    )) for category, identifier, word in reduced)

    # Independent replay from the pivot words and equations.
    replay = _SignedUnionFind(81_882)
    replay_pivoted = set()
    for entry in trace:
        (_step, _round, index, _category, _identifier, expected_word,
         expected_kind, killed, retained, sign) = entry
        current, result, kind = _pivot_relation(replay, words[index])
        if current != expected_word or kind != expected_kind or result != (killed, retained, sign):
            raise GradedTietzeReductionError("a rooted Tietze trace step failed replay")
        replay_pivoted.add(index)
    replay_reduced = []
    for index, word in enumerate(words):
        if index in replay_pivoted:
            continue
        current = replay.substitute(word)
        if current:
            replay_reduced.append((rooted_rows[index][0], rooted_rows[index][1], current))
    replay_survivors = tuple(i for i in range(1, 81_883) if replay.find(i)[0] == i)
    replay_number = {generator: index + 1 for index, generator in enumerate(replay_survivors)}
    replay_normalized = tuple((category, identifier, tuple(
        (1 if letter > 0 else -1) * replay_number[abs(letter)] for letter in word
    )) for category, identifier, word in replay_reduced)
    replay_ok = replay_normalized == normalized and replay_survivors == survivors

    reduced_words = tuple(row[2] for row in normalized)
    identity_count = sum(uf.find(i)[0] == 0 for i in range(1, 81_883))
    kind_profile = Counter(entry[6] for entry in trace)
    category_profile = Counter(entry[3] for entry in trace)
    profile = _length_profile(reduced_words)
    result = RootedTietzeAudit(
        initial_generator_count=81_882, initial_relator_count=len(words),
        initial_word_profile=_length_profile(words),
        initial_old_singleton_count=len(old_singletons),
        initial_old_length_two_count=len(old_twos),
        initial_new_singleton_count=len(new_singletons),
        initial_new_length_two_count=len(new_twos),
        singleton_pivot_count=kind_profile["singleton"],
        two_generator_pivot_count=kind_profile["two-generator"],
        total_generator_elimination_count=len(trace), trace_round_count=rounds,
        trace_category_profile=tuple(sorted(category_profile.items())),
        identity_generator_count=identity_count,
        surviving_generator_count=len(survivors),
        pivot_relator_count=len(pivoted),
        trivial_nonpivot_relator_count=trivial_nonpivots,
        surviving_relator_count=len(normalized),
        reduced_word_profile=profile,
        shortest_surviving_word_length=(min(map(len, reduced_words)) if reduced_words else 0),
        maximum_surviving_word_length=(max(map(len, reduced_words)) if reduced_words else 0),
        signed_square_relator_count=sum(
            len(word) == 2 and word[0] == word[1] for word in reduced_words
        ),
        trace_replay_succeeded=replay_ok,
        presentation_reduced_to_empty=(not survivors and not normalized),
        group_triviality_decided=(not survivors),
        simple_connectivity_proved=(not survivors),
        trace_digest=_digest(tuple(trace)),
        reduced_presentation_digest=_digest(normalized), digest="pending",
    )
    if (
        len(trace) + len(survivors) != 81_882 or len(trace) != len(pivoted)
        or not replay_ok
        or result.initial_word_profile != (
            (1, 1_178), (2, 12_769), (3, 42_510),
            (4, 19_986), (5, 13_463), (6, 1_255),
        )
        or result.singleton_pivot_count != 61_779
        or result.two_generator_pivot_count != 20_103
        or result.trace_category_profile != (
            ("old", 81_567), ("work41", 267),
            ("work42", 37), ("work43", 11),
        )
        or result.trivial_nonpivot_relator_count != 9_279
        or not result.presentation_reduced_to_empty
    ):
        raise GradedTietzeReductionError("the rooted Tietze arithmetic failed")
    return replace(result, digest=_digest(result._payload())), normalized


def _rank_mod_prime(generator_count, rows, prime):
    pivots = {}
    for word in rows:
        vector = defaultdict(int)
        for letter in word:
            index = abs(letter) - 1
            vector[index] = (vector[index] + (1 if letter > 0 else -1)) % prime
            if not vector[index]:
                del vector[index]
        while vector:
            pivot = max(vector)
            if pivot not in pivots:
                inverse = pow(vector[pivot], -1, prime)
                pivots[pivot] = {
                    index: value * inverse % prime for index, value in vector.items()
                }
                break
            factor = vector[pivot]
            for index, value in pivots[pivot].items():
                new = (vector.get(index, 0) - factor * value) % prime
                if new:
                    vector[index] = new
                else:
                    vector.pop(index, None)
    return len(pivots)


@dataclass(frozen=True)
class AbelianizationAudit:
    generator_count: int
    relator_count: int
    prime_rank_profile: tuple
    prime_h1_dimension_profile: tuple
    integral_abelianization_decided: bool
    integral_free_rank: int | None
    integral_torsion_invariants: tuple
    exact_reason: str
    digest: str

    def _payload(self):
        return tuple(getattr(self, name) for name in self.__dataclass_fields__ if name != "digest")


def _abelianization_audit(tietze, reduced_rows):
    words = tuple(row[2] for row in reduced_rows)
    primes = (2, 3, 5, 7)
    ranks = tuple((prime, _rank_mod_prime(tietze.surviving_generator_count, words, prime))
                  for prime in primes)
    dimensions = tuple((prime, tietze.surviving_generator_count - rank)
                       for prime, rank in ranks)
    empty = tietze.surviving_generator_count == 0
    row = AbelianizationAudit(
        generator_count=tietze.surviving_generator_count,
        relator_count=len(words), prime_rank_profile=ranks,
        prime_h1_dimension_profile=dimensions,
        integral_abelianization_decided=empty,
        integral_free_rank=0 if empty else None,
        integral_torsion_invariants=(),
        exact_reason=(
            "the replayable Tietze trace eliminates every generator integrally"
            if empty else
            "integral Smith form was not feasible for the surviving sparse presentation"
        ), digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


def _perm_group(size, predicate=lambda p: True):
    elements = tuple(p for p in __import__("itertools").permutations(range(size)) if predicate(p))
    index = {p: i for i, p in enumerate(elements)}
    table = []
    for left in elements:
        table.append(tuple(index[tuple(left[right[i]] for i in range(size))] for right in elements))
    identity = index[tuple(range(size))]
    inverses = tuple(next(j for j in range(len(elements)) if table[i][j] == identity)
                     for i in range(len(elements)))
    return tuple(table), inverses, identity


def _target_groups():
    s3 = _perm_group(3)
    a4 = _perm_group(4, lambda p: sum(
        p[i] > p[j] for i in range(4) for j in range(i + 1, 4)
    ) % 2 == 0)

    d8_elements = tuple((i, j) for j in range(2) for i in range(4))
    d8_index = {value: i for i, value in enumerate(d8_elements)}
    d8_table = tuple(tuple(d8_index[((i + (-1 if j else 1) * k) % 4, (j + l) % 2)]
                           for k, l in d8_elements) for i, j in d8_elements)
    d8_identity = d8_index[(0, 0)]
    d8_inverse = tuple(next(j for j in range(8) if d8_table[i][j] == d8_identity)
                       for i in range(8))

    # Q8: +/-1, +/-i, +/-j, +/-k encoded by sign bit and basis 0..3.
    q_elements = tuple((sign, basis) for sign in (1, -1) for basis in range(4))
    q_index = {value: i for i, value in enumerate(q_elements)}
    basis_product = {
        (0, 0): (1, 0), (0, 1): (1, 1), (0, 2): (1, 2), (0, 3): (1, 3),
        (1, 0): (1, 1), (2, 0): (1, 2), (3, 0): (1, 3),
        (1, 1): (-1, 0), (2, 2): (-1, 0), (3, 3): (-1, 0),
        (1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
        (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2),
    }
    q_table = []
    for sign_l, basis_l in q_elements:
        q_row = []
        for sign_r, basis_r in q_elements:
            sign_b, basis = basis_product[(basis_l, basis_r)]
            q_row.append(q_index[(sign_l * sign_r * sign_b, basis)])
        q_table.append(tuple(q_row))
    q_table = tuple(q_table)
    q_identity = q_index[(1, 0)]
    q_inverse = tuple(next(j for j in range(8) if q_table[i][j] == q_identity)
                      for i in range(8))
    targets = (
        ("S3", *s3), ("D8", d8_table, d8_inverse, d8_identity),
        ("Q8", q_table, q_inverse, q_identity), ("A4", *a4),
    )
    expected_orders = {
        "S3": ((1, 1), (2, 3), (3, 2)),
        "D8": ((1, 1), (2, 5), (4, 2)),
        "Q8": ((1, 1), (2, 1), (4, 6)),
        "A4": ((1, 1), (2, 3), (3, 8)),
    }
    for name, table, inverses, identity in targets:
        size = len(table)
        if (
            any(len(row) != size for row in table)
            or any(table[identity][i] != i or table[i][identity] != i
                   for i in range(size))
            or any(table[i][inverses[i]] != identity
                   or table[inverses[i]][i] != identity for i in range(size))
            or any(table[table[i][j]][k] != table[i][table[j][k]]
                   for i in range(size) for j in range(size) for k in range(size))
        ):
            raise GradedTietzeReductionError(f"the {name} target table is not a group")
        orders = Counter()
        for item in range(size):
            power = identity
            for exponent in range(1, size + 1):
                power = table[power][item]
                if power == identity:
                    orders[exponent] += 1
                    break
            else:
                raise GradedTietzeReductionError(f"the {name} target order failed")
        if tuple(sorted(orders.items())) != expected_orders[name]:
            raise GradedTietzeReductionError(f"the {name} element orders drifted")
    return targets


def _evaluate_target(word, images, table, inverses, identity):
    value = identity
    for letter in word:
        image = images[abs(letter) - 1]
        value = table[value][image if letter > 0 else inverses[image]]
    return value


@dataclass(frozen=True)
class SmallQuotientAudit:
    target_orders: tuple
    source_generator_count: int
    exhaustive: bool
    assignments_checked_profile: tuple
    homomorphism_count_profile: tuple
    nontrivial_image_found: bool
    certified_quotient_target: str
    screen_limit: str
    digest: str

    def _payload(self):
        return tuple(getattr(self, name) for name in self.__dataclass_fields__ if name != "digest")


def _small_quotient_audit(tietze, reduced_rows):
    words = tuple(row[2] for row in reduced_rows)
    targets = _target_groups()
    checked = []
    counts = []
    found = ""
    if tietze.surviving_generator_count == 0:
        for name, table, inverses, identity in targets:
            images = ()
            valid = all(_evaluate_target(word, images, table, inverses, identity) == identity
                        for word in words)
            checked.append((name, 1))
            counts.append((name, int(valid)))
        exhaustive = True
        limit = "the empty reduced presentation has exactly one assignment to every target"
    elif tietze.surviving_generator_count <= 6:
        exhaustive = True
        limit = "all assignments are enumerated because at most six generators survive"
        for name, table, inverses, identity in targets:
            count = nontrivial = 0
            for images in product(range(len(table)), repeat=tietze.surviving_generator_count):
                if all(_evaluate_target(word, images, table, inverses, identity) == identity
                       for word in words):
                    count += 1
                    nontrivial += int(any(image != identity for image in images))
            checked.append((name, len(table) ** tietze.surviving_generator_count))
            counts.append((name, count))
            if nontrivial and not found:
                found = name
    else:
        # Honest bounded screen: identity plus every assignment supported on
        # one of the 32 most frequent generators or a pair among the top 16.
        exhaustive = False
        frequencies = Counter(abs(letter) for word in words for letter in word)
        singles = tuple(item for item, _count in frequencies.most_common(32))
        supports = tuple((item,) for item in singles) + tuple(combinations(singles[:16], 2))
        limit = "identity plus supports of size one on 32 and size two among 16 frequent generators"
        for name, table, inverses, identity in targets:
            seen = {tuple([identity] * tietze.surviving_generator_count)}
            for support in supports:
                for values in product(range(len(table)), repeat=len(support)):
                    images = [identity] * tietze.surviving_generator_count
                    for generator, value in zip(support, values):
                        images[generator - 1] = value
                    seen.add(tuple(images))
            count = nontrivial = 0
            for images in seen:
                if all(_evaluate_target(word, images, table, inverses, identity) == identity
                       for word in words):
                    count += 1
                    nontrivial += int(any(image != identity for image in images))
            checked.append((name, len(seen)))
            counts.append((name, count))
            if nontrivial and not found:
                found = name
    row = SmallQuotientAudit(
        target_orders=tuple((name, len(table)) for name, table, _inverse, _one in targets),
        source_generator_count=tietze.surviving_generator_count,
        exhaustive=exhaustive, assignments_checked_profile=tuple(checked),
        homomorphism_count_profile=tuple(counts),
        nontrivial_image_found=bool(found), certified_quotient_target=found,
        screen_limit=limit, digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


@dataclass(frozen=True)
class GradedTietzeReductionCertificate:
    parent_work43_digest: str
    parent_presentation_digest: str
    oriented_words: OrientedWordAudit
    rooted_tietze: RootedTietzeAudit
    abelianization: AbelianizationAudit
    small_quotients: SmallQuotientAudit
    complete_oriented_presentation: bool
    finite_simple_connectivity: bool
    nontrivial_finite_quotient: bool
    seven_schema_generation: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_work43_digest, self.parent_presentation_digest,
            self.oriented_words.digest, self.rooted_tietze.digest,
            self.abelianization.digest, self.small_quotients.digest,
            self.complete_oriented_presentation, self.finite_simple_connectivity,
            self.nontrivial_finite_quotient, self.seven_schema_generation,
            self.finite_descendant_reduction, self.global_theorem,
            self.conditional_statement,
        )

    def verifies(self):
        try:
            return (
                self.digest == _digest(self._payload())
                and self.oriented_words.digest == _digest(self.oriented_words._payload())
                and self.rooted_tietze.digest == _digest(self.rooted_tietze._payload())
                and self.abelianization.digest == _digest(self.abelianization._payload())
                and self.small_quotients.digest == _digest(self.small_quotients._payload())
                and self.complete_oriented_presentation
                == self.oriented_words.complete_signed_word_stream_constructed
                and self.finite_simple_connectivity
                == self.rooted_tietze.simple_connectivity_proved
                and self.nontrivial_finite_quotient
                == self.small_quotients.nontrivial_image_found
                and not self.seven_schema_generation
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError, GradedTietzeReductionError):
            return False


def _build_certificate(progress=None):
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    if progress:
        progress("rebuilding the Work-2-33/34/35 semantic parents")
    square_parent, overlap_parent, long_parent = dn._semantic_parents(interface)
    if progress:
        progress("reassembling the rooted structural complex")
    rooted, polygons, details = rc._assemble(
        interface, parent, square_parent, overlap_parent, long_parent,
        diagnostics=True,
    )
    if progress:
        progress("reconstructing the rooted H1 coordinates and Work-2-43 cells")
    h1 = oc._extract_h1(interface, parent, rooted, polygons, details)
    loops = uc._rootless_loop_audit(h1, details["edge_order"])
    completion = uc._unit_completion(loops)
    parent_group = uc._nonabelian_presentation(h1, polygons, details, loops, completion)
    if parent_group.digest != "def046360b9b033443502af84fcb121e5a61ecc2cf7ac6b168d41f6a7686f2f3":
        raise GradedTietzeReductionError("the Work-2-43 presentation parent drifted")
    chords, generator, rooted_rows, rooted_stream = _rooted_words(
        h1, polygons, details, loops, completion
    )
    if len(chords) != parent_group.rooted_graph_generator_count:
        raise GradedTietzeReductionError("the rooted generator coordinates drifted")
    if progress:
        progress("materializing 108,567 oriented structural words")
    oriented = _oriented_word_audit(interface, parent, details, rooted_rows, generator)
    if progress:
        progress("replaying elementary rooted Tietze eliminations")
    tietze, reduced = _rooted_tietze_reduce(rooted_rows)
    if progress:
        progress("computing modular abelianizations and bounded finite-target screens")
    abelianization = _abelianization_audit(tietze, reduced)
    quotients = _small_quotient_audit(tietze, reduced)
    statement = (
        "The complete finite named-torus oriented word presentation is now "
        "materialized and its inverse/backtrack, whiskered and leaf collapse "
        "is machine-replayed.  The rooted core is simplified only by literal "
        "singleton and signed two-generator Tietze pivots.  Simple connectivity "
        "is asserted exactly when that trace eliminates every generator.  The "
        "seven relative-schema derivations and finite arbitrary-descendant "
        "critical-schema reduction remain separate open obligations."
    )
    certificate = GradedTietzeReductionCertificate(
        parent_work43_digest=WORK43_DIGEST,
        parent_presentation_digest=rooted_stream,
        oriented_words=oriented, rooted_tietze=tietze,
        abelianization=abelianization, small_quotients=quotients,
        complete_oriented_presentation=True,
        finite_simple_connectivity=tietze.simple_connectivity_proved,
        nontrivial_finite_quotient=quotients.nontrivial_image_found,
        seven_schema_generation=False, finite_descendant_reduction=False,
        global_theorem=False, conditional_statement=statement, digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if not certificate.verifies():
        raise GradedTietzeReductionError("the Work-2-44 certificate failed")
    return certificate


@lru_cache(maxsize=1)
def certify_graded_tietze_reduction():
    return _build_certificate()


def graded_tietze_reduction_table():
    certificate = certify_graded_tietze_reduction()
    return {
        "parent_work43_digest": certificate.parent_work43_digest,
        "parent_presentation_digest": certificate.parent_presentation_digest,
        "oriented_words": certificate.oriented_words._payload() + (certificate.oriented_words.digest,),
        "rooted_tietze": certificate.rooted_tietze._payload() + (certificate.rooted_tietze.digest,),
        "abelianization": certificate.abelianization._payload() + (certificate.abelianization.digest,),
        "small_quotients": certificate.small_quotients._payload() + (certificate.small_quotients.digest,),
        "complete_oriented_presentation": certificate.complete_oriented_presentation,
        "finite_simple_connectivity": certificate.finite_simple_connectivity,
        "nontrivial_finite_quotient": certificate.nontrivial_finite_quotient,
        "seven_schema_generation": certificate.seven_schema_generation,
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "digest": certificate.digest,
    }


def verifies_graded_tietze_reduction_table(table=None):
    expected = graded_tietze_reduction_table()
    return expected == (expected if table is None else table)
