"""Alternative inverse-law presentation and exact rooted inverse taxonomy.

Work 2-46 tests the nonabelian content of the generic guarded inverse/unit
law isolated in Work 2-45.  It replaces the 267+37+11 basis-selected
completion relators by the deterministic 315 independent inverse bigons,
constructs their signed maximal-tree words, and applies only literal
singleton and signed two-generator Tietze eliminations.

The second audit classifies every one of the 16,956 old-edge guarded inverse
pairs by the provenance-, label-, carrier- and defect-preserving local-star
normal form introduced in Work 2-43.  Torus closure is checked on a
representative of every exact type.  This is an exhaustive finite rooted
inverse inventory, not an exhaustion of arbitrary-descendant critical
pairs.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import graded_dual_normalization as dn
from apoly import graded_oriented_completion as oc
from apoly import graded_overlap_diamonds as od
from apoly import graded_relative_schema_derivation as rs
from apoly import graded_residual_orbit_completion as ro
from apoly import graded_rooted_coherence as rc
from apoly import graded_rootless_unit_completion as uc
from apoly import graded_tietze_reduction as tr

__all__ = [
    "GradedInverseLawTietzeError",
    "AlternativeWordAudit",
    "AlternativeTietzeAudit",
    "InverseLocalStarType",
    "InverseLocalStarAudit",
    "GradedInverseLawTietzeCertificate",
    "certify_graded_inverse_law_tietze",
    "graded_inverse_law_tietze_table",
    "verifies_graded_inverse_law_tietze_table",
]


class GradedInverseLawTietzeError(ValueError):
    """Fail-closed guard for the Work-2-46 finite calculation."""


WORK45_DIGEST = (
    "dfe37a054fe81be7e4c62431e69815926590119fbb3aa92990dcb688fa323425"
)
H1_DIGEST = (
    "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
)
INVERSE_REGISTRY_DIGEST = (
    "571856d575071177868086ebd9d7ce31302207385118ba25aa8ff6de284a7785"
)


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def _length_profile(words):
    return tuple(sorted(Counter(len(word) for word in words).items()))


def _old_edge_values(h1, edge_order):
    """Reconstruct the 315 dual coordinates directly on rooted old edges."""
    values = [0] * len(edge_order)
    for dual_index, row in enumerate(h1.classes):
        for edge_index in row.dual_edges:
            values[edge_index] ^= 1 << dual_index
    return {edge: values[index] for index, edge in enumerate(edge_order) if values[index]}


@dataclass(frozen=True)
class AlternativeWordAudit:
    generator_count: int
    spanning_tree_edge_count: int
    old_relator_count: int
    inverse_relator_count: int
    total_relator_count: int
    old_word_profile: tuple
    inverse_word_profile: tuple
    full_word_profile: tuple
    inverse_composable_loop_count: int
    inverse_exact_reverse_count: int
    inverse_equal_defect_count: int
    inverse_zero_total_defect_count: int
    selected_evaluation_support_profile: tuple
    selected_evaluation_rank: int
    complete_signed_word_stream_constructed: bool
    old_word_stream_digest: str
    inverse_word_stream_digest: str
    full_word_stream_digest: str
    digest: str

    def _payload(self):
        return tuple(
            getattr(self, name)
            for name in self.__dataclass_fields__ if name != "digest"
        )


def _alternative_rooted_words(h1, polygons, details, internals):
    edge_order = details["edge_order"]
    edge_index = details["edge_index"]
    forest = set(details["forest_edges"])
    chords = tuple(
        index for index in range(len(edge_order)) if index not in forest
    )
    generator = {edge: position + 1 for position, edge in enumerate(chords)}

    def from_edges(edges):
        return tuple(
            generator[edge_index[edge]]
            for edge in edges if edge_index[edge] in generator
        )

    def from_indices(indices):
        return tuple(generator[index] for index in indices if index in generator)

    rows = []
    old_hasher = sha256()
    inverse_hasher = sha256()
    full_hasher = sha256()
    for index, (_sector, _local_index, left, right) in enumerate(polygons):
        left_word = from_edges(details["replayed"][left][0])
        right_word = from_edges(details["replayed"][right][0])
        word = tr._free_reduce(left_word + tr._inverse_word(right_word))
        row = ("old", index, word)
        rows.append(row)
        encoded = json.dumps(row).encode("utf-8")
        old_hasher.update(encoded)
        full_hasher.update(encoded)

    composable = exact = equal = zero = 0
    selected_evaluations = []
    for selected_index, pair_index in enumerate(internals["selected"]):
        left, right = internals["pairs"][pair_index]
        left_edge, right_edge = edge_order[left], edge_order[right]
        composable += int(
            left_edge[1] == right_edge[0] and right_edge[1] == left_edge[0]
        )
        exact += int(uc._exact_reverse(left_edge, right_edge))
        left_defect = ro._edge_defect(left_edge)
        right_defect = ro._edge_defect(right_edge)
        equal += int(left_defect == right_defect)
        zero += int(tuple(a ^ b for a, b in zip(
            left_defect, right_defect
        )) == (0, 0, 0, 0))
        evaluation = internals["evaluations"][pair_index]
        selected_evaluations.append(evaluation)
        word = tr._free_reduce(from_indices((left, right)))
        identifier = (
            selected_index, pair_index, left, right,
            tuple(_bits(evaluation)),
        )
        row = ("inverse", identifier, word)
        rows.append(row)
        encoded = json.dumps(row).encode("utf-8")
        inverse_hasher.update(encoded)
        full_hasher.update(encoded)

    old_words = tuple(row[2] for row in rows[:len(polygons)])
    inverse_words = tuple(row[2] for row in rows[len(polygons):])
    all_words = old_words + inverse_words
    audit = AlternativeWordAudit(
        generator_count=len(chords),
        spanning_tree_edge_count=len(forest),
        old_relator_count=len(polygons),
        inverse_relator_count=len(internals["selected"]),
        total_relator_count=len(rows),
        old_word_profile=_length_profile(old_words),
        inverse_word_profile=_length_profile(inverse_words),
        full_word_profile=_length_profile(all_words),
        inverse_composable_loop_count=composable,
        inverse_exact_reverse_count=exact,
        inverse_equal_defect_count=equal,
        inverse_zero_total_defect_count=zero,
        selected_evaluation_support_profile=tuple(sorted(Counter(
            value.bit_count() for value in selected_evaluations
        ).items())),
        selected_evaluation_rank=rs._rank(selected_evaluations),
        complete_signed_word_stream_constructed=True,
        old_word_stream_digest=old_hasher.hexdigest(),
        inverse_word_stream_digest=inverse_hasher.hexdigest(),
        full_word_stream_digest=full_hasher.hexdigest(), digest="pending",
    )
    if (
        audit.generator_count != 81_882
        or audit.spanning_tree_edge_count != 60_921
        or audit.old_relator_count != 90_846
        or audit.inverse_relator_count != 315
        or audit.total_relator_count != 91_161
        or audit.old_word_profile != (
            (1, 900), (2, 12_732), (3, 42_510),
            (4, 19_986), (5, 13_463), (6, 1_255),
        )
        or audit.inverse_word_profile != ((1, 279), (2, 36))
        or audit.full_word_profile != (
            (1, 1_179), (2, 12_768), (3, 42_510),
            (4, 19_986), (5, 13_463), (6, 1_255),
        )
        or composable != 315 or exact != 315 or equal != 315 or zero != 315
        or audit.selected_evaluation_support_profile != ((1, 279), (3, 36))
        or audit.selected_evaluation_rank != 315
        or audit.old_word_stream_digest
        != "d94ef2478862a0c11b51ce013ffaa4070127be91346af1632f15f5e2fc0f38a1"
        or audit.inverse_word_stream_digest
        != "f39d6463ed2ca2ce457b86078b0377412e3b10a530a259677913b604ad95c125"
        or audit.full_word_stream_digest
        != "5f5d926a346f146e4c201c53ab172477942e5440ebf40a07ef790b58a121c3c2"
    ):
        raise GradedInverseLawTietzeError(
            "the alternative signed word stream drifted"
        )
    return replace(audit, digest=_digest(audit._payload())), tuple(rows)


@dataclass(frozen=True)
class AlternativeTietzeAudit:
    initial_generator_count: int
    initial_relator_count: int
    initial_word_profile: tuple
    initial_old_singleton_count: int
    initial_old_length_two_count: int
    initial_inverse_singleton_count: int
    initial_inverse_length_two_count: int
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
    trace_replay_succeeded: bool
    presentation_reduced_to_empty: bool
    simple_connectivity_proved: bool
    trace_digest: str
    reduced_presentation_digest: str
    digest: str

    def _payload(self):
        return tuple(
            getattr(self, name)
            for name in self.__dataclass_fields__ if name != "digest"
        )


def _alternative_tietze_reduce(rooted_rows, generator_count=81_882):
    words = tuple(row[2] for row in rooted_rows)
    uf = tr._SignedUnionFind(generator_count)
    pivoted = set()
    trace = []

    old_singletons = [
        index for index, row in enumerate(rooted_rows)
        if row[0] == "old" and len(row[2]) == 1
    ]
    inverse_singletons = [
        index for index, row in enumerate(rooted_rows)
        if row[0] == "inverse" and len(row[2]) == 1
    ]
    old_twos = [
        index for index, row in enumerate(rooted_rows)
        if row[0] == "old" and len(row[2]) == 2
    ]
    inverse_twos = [
        index for index, row in enumerate(rooted_rows)
        if row[0] == "inverse" and len(row[2]) == 2
    ]
    initial_order = old_singletons + inverse_singletons + old_twos + inverse_twos

    def try_index(index, round_index):
        if index in pivoted:
            return False
        current, result, kind = tr._pivot_relation(uf, words[index])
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

    rounds = 0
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

    survivors = tuple(
        index for index in range(1, generator_count + 1)
        if uf.find(index)[0] == index
    )
    survivor_number = {
        generator: index + 1 for index, generator in enumerate(survivors)
    }
    normalized = tuple((category, identifier, tuple(
        (1 if letter > 0 else -1) * survivor_number[abs(letter)]
        for letter in word
    )) for category, identifier, word in reduced)

    # Replay every elementary equation from a fresh signed union-find.
    replay = tr._SignedUnionFind(generator_count)
    replay_pivoted = set()
    for entry in trace:
        (_step, _round, index, _category, _identifier, expected_word,
         expected_kind, killed, retained, sign) = entry
        current, result, kind = tr._pivot_relation(replay, words[index])
        if (
            current != expected_word or kind != expected_kind
            or result != (killed, retained, sign)
        ):
            raise GradedInverseLawTietzeError(
                "an alternative Tietze trace step failed replay"
            )
        replay_pivoted.add(index)
    replay_reduced = []
    for index, word in enumerate(words):
        if index in replay_pivoted:
            continue
        current = replay.substitute(word)
        if current:
            replay_reduced.append((
                rooted_rows[index][0], rooted_rows[index][1], current
            ))
    replay_survivors = tuple(
        index for index in range(1, generator_count + 1)
        if replay.find(index)[0] == index
    )
    replay_number = {
        generator: index + 1
        for index, generator in enumerate(replay_survivors)
    }
    replay_normalized = tuple((category, identifier, tuple(
        (1 if letter > 0 else -1) * replay_number[abs(letter)]
        for letter in word
    )) for category, identifier, word in replay_reduced)
    replay_ok = (
        replay_normalized == normalized and replay_survivors == survivors
    )

    reduced_words = tuple(row[2] for row in normalized)
    kind_profile = Counter(entry[6] for entry in trace)
    category_profile = Counter(entry[3] for entry in trace)
    identity_count = sum(
        uf.find(index)[0] == 0 for index in range(1, generator_count + 1)
    )
    result = AlternativeTietzeAudit(
        initial_generator_count=generator_count,
        initial_relator_count=len(words),
        initial_word_profile=_length_profile(words),
        initial_old_singleton_count=len(old_singletons),
        initial_old_length_two_count=len(old_twos),
        initial_inverse_singleton_count=len(inverse_singletons),
        initial_inverse_length_two_count=len(inverse_twos),
        singleton_pivot_count=kind_profile["singleton"],
        two_generator_pivot_count=kind_profile["two-generator"],
        total_generator_elimination_count=len(trace),
        trace_round_count=rounds,
        trace_category_profile=tuple(sorted(category_profile.items())),
        identity_generator_count=identity_count,
        surviving_generator_count=len(survivors),
        pivot_relator_count=len(pivoted),
        trivial_nonpivot_relator_count=trivial_nonpivots,
        surviving_relator_count=len(normalized),
        reduced_word_profile=_length_profile(reduced_words),
        shortest_surviving_word_length=(
            min(map(len, reduced_words)) if reduced_words else 0
        ),
        maximum_surviving_word_length=(
            max(map(len, reduced_words)) if reduced_words else 0
        ),
        trace_replay_succeeded=replay_ok,
        presentation_reduced_to_empty=(not survivors and not normalized),
        simple_connectivity_proved=(not survivors and not normalized),
        trace_digest=_digest(tuple(trace)),
        reduced_presentation_digest=_digest(normalized), digest="pending",
    )
    if (
        len(trace) + len(survivors) != generator_count
        or len(trace) != len(pivoted) or not replay_ok
        or result.initial_relator_count != 91_161
        or result.initial_old_singleton_count != 900
        or result.initial_old_length_two_count != 12_732
        or result.initial_inverse_singleton_count != 279
        or result.initial_inverse_length_two_count != 36
        or result.singleton_pivot_count != 49_212
        or result.two_generator_pivot_count != 32_670
        or result.total_generator_elimination_count != 81_882
        or result.trace_round_count != 3
        or result.trace_category_profile
        != (("inverse", 315), ("old", 81_567))
        or result.identity_generator_count != 81_882
        or result.surviving_generator_count
        or result.pivot_relator_count != 81_882
        or result.trivial_nonpivot_relator_count != 9_279
        or result.surviving_relator_count or result.reduced_word_profile
        or not result.presentation_reduced_to_empty
        or not result.simple_connectivity_proved
        or result.trace_digest
        != "5e8a76f2014ee72035d170f324166ad32a019df55d6ff026293a136c237eaaf6"
        or result.reduced_presentation_digest
        != "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945"
    ):
        raise GradedInverseLawTietzeError(
            "the alternative rooted Tietze arithmetic failed"
        )
    return replace(result, digest=_digest(result._payload())), normalized


@dataclass(frozen=True)
class InverseLocalStarType:
    index: int
    representative_pair_index: int
    pair_multiplicity: int
    selected_pair_multiplicity: int
    move_kind_pair: tuple[str, str]
    descriptor_kind_pair: tuple[str, str]
    defect_pair: tuple[tuple, tuple]
    evaluation_support_profile: tuple
    torus_image_count: int
    local_schema_digest: str
    digest: str

    def _payload(self):
        return tuple(
            getattr(self, name)
            for name in self.__dataclass_fields__ if name != "digest"
        )


@dataclass(frozen=True)
class InverseLocalStarAudit:
    inverse_pair_count: int
    exact_local_star_type_count: int
    local_star_type_multiplicity_profile: tuple
    move_kind_pair_profile: tuple
    descriptor_kind_pair_profile: tuple
    defect_pair_profile: tuple
    evaluation_support_profile: tuple
    selected_pair_count: int
    selected_local_star_type_count: int
    selected_type_multiplicity_profile: tuple
    torus_automorphism_count: int
    torus_representative_image_check_count: int
    torus_exact_reverse_image_count: int
    torus_local_star_invariant_image_count: int
    torus_image_count_profile: tuple
    exact_finite_inverse_taxonomy_exhausted: bool
    torus_type_closure: bool
    generic_law_separated_from_basis_selection: bool
    type_representatives: tuple[InverseLocalStarType, ...]
    pair_type_stream_digest: str
    torus_closure_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.inverse_pair_count, self.exact_local_star_type_count,
            self.local_star_type_multiplicity_profile,
            self.move_kind_pair_profile, self.descriptor_kind_pair_profile,
            self.defect_pair_profile, self.evaluation_support_profile,
            self.selected_pair_count, self.selected_local_star_type_count,
            self.selected_type_multiplicity_profile,
            self.torus_automorphism_count,
            self.torus_representative_image_check_count,
            self.torus_exact_reverse_image_count,
            self.torus_local_star_invariant_image_count,
            self.torus_image_count_profile,
            self.exact_finite_inverse_taxonomy_exhausted,
            self.torus_type_closure,
            self.generic_law_separated_from_basis_selection,
            tuple(row.digest for row in self.type_representatives),
            self.pair_type_stream_digest,
            self.torus_closure_stream_digest,
        )


def _inverse_local_star_audit(details, internals, progress=None):
    edge_order = details["edge_order"]
    pairs = internals["pairs"]
    evaluations = internals["evaluations"]
    selected = set(internals["selected"])

    schema_rows = []
    by_schema = defaultdict(list)
    for pair_index, (left, right) in enumerate(pairs):
        edges = (edge_order[left], edge_order[right])
        if not uc._exact_reverse(*edges):
            raise GradedInverseLawTietzeError(
                "the exact inverse registry changed before classification"
            )
        schema = uc._local_loop_schema(edges)
        schema_rows.append(schema)
        by_schema[schema].append(pair_index)
        if progress and pair_index and pair_index % 2_500 == 0:
            progress(f"classified {pair_index:,} / {len(pairs):,} inverse pairs")

    ordered_schemas = tuple(sorted(by_schema, key=repr))
    schema_index = {schema: index for index, schema in enumerate(ordered_schemas)}
    pair_type_hasher = sha256()
    for pair_index, schema in enumerate(schema_rows):
        pair_type_hasher.update(json.dumps((
            pair_index, pairs[pair_index], schema_index[schema],
            tuple(_bits(evaluations[pair_index])), pair_index in selected,
        )).encode("utf-8"))

    automorphisms = od.torus_unlabelled_automorphisms()
    closure_hasher = sha256()
    exact_images = invariant_images = image_checks = 0
    representatives = []
    image_counts = []
    for type_index, schema in enumerate(ordered_schemas):
        members = tuple(by_schema[schema])
        representative_index = members[0]
        left, right = pairs[representative_index]
        edges = (edge_order[left], edge_order[right])
        images = set()
        for mapping_index, mapping in enumerate(automorphisms):
            transported = tuple(uc._transport_edge(edge, mapping) for edge in edges)
            reverse = uc._exact_reverse(*transported)
            transformed_schema = uc._local_loop_schema(transported)
            invariant = transformed_schema == schema
            exact_images += int(reverse)
            invariant_images += int(invariant)
            image_checks += 1
            image_key = uc._loop_rotation_key(transported)
            images.add(image_key)
            closure_hasher.update(json.dumps((
                type_index, mapping_index, reverse, invariant,
                _digest(image_key), _digest(transformed_schema),
            ), default=list).encode("utf-8"))
        image_counts.append(len(images))

        move_kinds = tuple(sorted(
            (ro._edge_kind(edges[0]), ro._edge_kind(edges[1]))
        ))
        descriptor_kinds = tuple(sorted(
            (edges[0][2][2][0], edges[1][2][2][0])
        ))
        defects = tuple(sorted((
            ro._edge_defect(edges[0]), ro._edge_defect(edges[1])
        )))
        support_profile = tuple(sorted(Counter(
            evaluations[index].bit_count() for index in members
        ).items()))
        row = InverseLocalStarType(
            index=type_index,
            representative_pair_index=representative_index,
            pair_multiplicity=len(members),
            selected_pair_multiplicity=sum(index in selected for index in members),
            move_kind_pair=move_kinds,
            descriptor_kind_pair=descriptor_kinds,
            defect_pair=defects,
            evaluation_support_profile=support_profile,
            torus_image_count=len(images),
            local_schema_digest=_digest(schema), digest="pending",
        )
        representatives.append(replace(row, digest=_digest(row._payload())))
        if progress and type_index and type_index % 250 == 0:
            progress(
                f"checked torus closure for {type_index:,} / "
                f"{len(ordered_schemas):,} local-star types"
            )

    move_profile = Counter()
    descriptor_profile = Counter()
    defect_profile = Counter()
    for left, right in pairs:
        edges = (edge_order[left], edge_order[right])
        move_profile[tuple(sorted(map(ro._edge_kind, edges)))] += 1
        descriptor_profile[tuple(sorted(
            (edges[0][2][2][0], edges[1][2][2][0])
        ))] += 1
        defect_profile[tuple(sorted(map(ro._edge_defect, edges)))] += 1

    selected_type_counts = Counter(
        schema_index[schema_rows[index]] for index in selected
    )
    result = InverseLocalStarAudit(
        inverse_pair_count=len(pairs),
        exact_local_star_type_count=len(ordered_schemas),
        local_star_type_multiplicity_profile=tuple(sorted(Counter(
            len(members) for members in by_schema.values()
        ).items())),
        move_kind_pair_profile=tuple(sorted(move_profile.items())),
        descriptor_kind_pair_profile=tuple(sorted(descriptor_profile.items())),
        defect_pair_profile=tuple(sorted(defect_profile.items())),
        evaluation_support_profile=tuple(sorted(Counter(
            value.bit_count() for value in evaluations
        ).items())),
        selected_pair_count=len(selected),
        selected_local_star_type_count=len(selected_type_counts),
        selected_type_multiplicity_profile=tuple(sorted(Counter(
            selected_type_counts.values()
        ).items())),
        torus_automorphism_count=len(automorphisms),
        torus_representative_image_check_count=image_checks,
        torus_exact_reverse_image_count=exact_images,
        torus_local_star_invariant_image_count=invariant_images,
        torus_image_count_profile=tuple(sorted(Counter(image_counts).items())),
        exact_finite_inverse_taxonomy_exhausted=(
            sum(map(len, by_schema.values())) == len(pairs)
            and len(schema_rows) == len(pairs)
        ),
        torus_type_closure=(
            exact_images == image_checks == invariant_images
        ),
        generic_law_separated_from_basis_selection=(
            len(pairs) == 16_956 and len(selected) == 315
        ),
        type_representatives=tuple(representatives),
        pair_type_stream_digest=pair_type_hasher.hexdigest(),
        torus_closure_stream_digest=closure_hasher.hexdigest(),
        digest="pending",
    )
    if (
        result.inverse_pair_count != 16_956
        or result.exact_local_star_type_count != 16_119
        or result.local_star_type_multiplicity_profile
        != ((1, 16_092), (32, 27))
        or result.move_kind_pair_profile != ((('2-2', '2-2'), 16_956),)
        or result.descriptor_kind_pair_profile
        != ((('2-2', '2-2'), 16_956),)
        or result.defect_pair_profile != (
            (((0, 0, 0, 0), (0, 0, 0, 0)), 3_378),
            (((0, 0, 0, 1), (0, 0, 0, 1)), 3_542),
            (((0, 0, 1, 0), (0, 0, 1, 0)), 846),
            (((0, 0, 1, 1), (0, 0, 1, 1)), 862),
            (((0, 1, 0, 0), (0, 1, 0, 0)), 822),
            (((0, 1, 0, 1), (0, 1, 0, 1)), 798),
            (((0, 1, 1, 0), (0, 1, 1, 0)), 1_074),
            (((0, 1, 1, 1), (0, 1, 1, 1)), 1_918),
            (((1, 0, 0, 0), (1, 0, 0, 0)), 294),
            (((1, 0, 0, 1), (1, 0, 0, 1)), 294),
            (((1, 0, 1, 0), (1, 0, 1, 0)), 294),
            (((1, 0, 1, 1), (1, 0, 1, 1)), 554),
            (((1, 1, 0, 0), (1, 1, 0, 0)), 310),
            (((1, 1, 0, 1), (1, 1, 0, 1)), 562),
            (((1, 1, 1, 0), (1, 1, 1, 0)), 562),
            (((1, 1, 1, 1), (1, 1, 1, 1)), 846),
        )
        or result.evaluation_support_profile
        != ((0, 9_504), (1, 6_604), (3, 848))
        or result.selected_pair_count != 315
        or result.selected_local_star_type_count != 284
        or result.selected_type_multiplicity_profile
        != ((1, 283), (32, 1))
        or result.torus_automorphism_count != 108
        or result.torus_representative_image_check_count != 1_740_852
        or result.torus_exact_reverse_image_count != 1_740_852
        or result.torus_local_star_invariant_image_count != 1_740_852
        or result.torus_image_count_profile != ((108, 16_119),)
        or result.pair_type_stream_digest
        != "9a6dbe6164fd2e7ac9dd075fef040dfcb06a5429aab094222fbe6bb3be461293"
        or result.torus_closure_stream_digest
        != "dd2bac1103d568c9e00ee5cf32e4b6b5fc6d994fe8213ea42dc663200ad0100a"
        or not result.exact_finite_inverse_taxonomy_exhausted
        or not result.torus_type_closure
        or not result.generic_law_separated_from_basis_selection
    ):
        raise GradedInverseLawTietzeError(
            "the exact inverse local-star taxonomy drifted"
        )
    return replace(result, digest=_digest(result._payload()))


@dataclass(frozen=True)
class GradedInverseLawTietzeCertificate:
    parent_work45_digest: str
    parent_h1_digest: str
    parent_inverse_registry_digest: str
    alternative_words: AlternativeWordAudit
    alternative_tietze: AlternativeTietzeAudit
    inverse_local_stars: InverseLocalStarAudit
    finite_alternative_simple_connectivity: bool
    exact_finite_inverse_taxonomy: bool
    torus_type_closure: bool
    finite_descendant_critical_taxonomy_exhausted: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_work45_digest, self.parent_h1_digest,
            self.parent_inverse_registry_digest,
            self.alternative_words.digest, self.alternative_tietze.digest,
            self.inverse_local_stars.digest,
            self.finite_alternative_simple_connectivity,
            self.exact_finite_inverse_taxonomy,
            self.torus_type_closure,
            self.finite_descendant_critical_taxonomy_exhausted,
            self.finite_descendant_reduction, self.global_theorem,
            self.conditional_statement,
        )

    def verifies(self):
        try:
            return (
                self.digest == _digest(self._payload())
                and self.parent_work45_digest == WORK45_DIGEST
                and self.parent_h1_digest == H1_DIGEST
                and self.parent_inverse_registry_digest
                == INVERSE_REGISTRY_DIGEST
                and self.alternative_words.digest
                == _digest(self.alternative_words._payload())
                and self.alternative_tietze.digest
                == _digest(self.alternative_tietze._payload())
                and self.inverse_local_stars.digest
                == _digest(self.inverse_local_stars._payload())
                and all(
                    row.digest == _digest(row._payload())
                    for row in self.inverse_local_stars.type_representatives
                )
                and self.finite_alternative_simple_connectivity
                == self.alternative_tietze.simple_connectivity_proved
                and self.exact_finite_inverse_taxonomy
                == self.inverse_local_stars.exact_finite_inverse_taxonomy_exhausted
                and self.torus_type_closure
                == self.inverse_local_stars.torus_type_closure
                and not self.finite_descendant_critical_taxonomy_exhausted
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError, GradedInverseLawTietzeError):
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
        progress("extracting the complete rooted H1 quotient")
    h1 = oc._extract_h1(interface, parent, rooted, polygons, details)
    if h1.digest != H1_DIGEST:
        raise GradedInverseLawTietzeError("the rooted H1 parent drifted")
    edge_values = _old_edge_values(h1, details["edge_order"])
    if progress:
        progress("reconstructing the Work-2-45 inverse registry and basis")
    registry, internals = rs._guarded_inverse_registry(
        rooted, polygons, details, edge_values
    )
    if registry.digest != INVERSE_REGISTRY_DIGEST:
        raise GradedInverseLawTietzeError(
            "the Work-2-45 inverse registry parent drifted"
        )
    if progress:
        progress("constructing the alternative 91,161 signed rooted words")
    words, rooted_rows = _alternative_rooted_words(
        h1, polygons, details, internals
    )
    if progress:
        progress("replaying the alternative elementary Tietze contraction")
    tietze, _reduced = _alternative_tietze_reduce(rooted_rows)
    if progress:
        progress("classifying all 16,956 exact inverse local stars")
    local_stars = _inverse_local_star_audit(details, internals, progress)
    statement = (
        "The deterministic 315-cell inverse basis is tested nonabelianly by "
        "a complete signed maximal-tree presentation and a replayed elementary "
        "Tietze trace.  All 16,956 finite rooted inverse instances are also "
        "classified by exact carrier-, provenance-, label- and defect-preserving "
        "local stars, with every type checked under all 108 torus automorphisms. "
        "This does not exhaust the other arbitrary-descendant critical-pair "
        "families or prove a global coherence theorem."
    )
    certificate = GradedInverseLawTietzeCertificate(
        parent_work45_digest=WORK45_DIGEST,
        parent_h1_digest=H1_DIGEST,
        parent_inverse_registry_digest=registry.digest,
        alternative_words=words, alternative_tietze=tietze,
        inverse_local_stars=local_stars,
        finite_alternative_simple_connectivity=tietze.simple_connectivity_proved,
        exact_finite_inverse_taxonomy=(
            local_stars.exact_finite_inverse_taxonomy_exhausted
        ),
        torus_type_closure=local_stars.torus_type_closure,
        finite_descendant_critical_taxonomy_exhausted=False,
        finite_descendant_reduction=False, global_theorem=False,
        conditional_statement=statement, digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if not certificate.verifies():
        raise GradedInverseLawTietzeError(
            "the Work-2-46 certificate failed verification"
        )
    return certificate


@lru_cache(maxsize=1)
def certify_graded_inverse_law_tietze():
    return _build_certificate()


def graded_inverse_law_tietze_table():
    certificate = certify_graded_inverse_law_tietze()
    return {
        "parent_work45_digest": certificate.parent_work45_digest,
        "parent_h1_digest": certificate.parent_h1_digest,
        "parent_inverse_registry_digest": certificate.parent_inverse_registry_digest,
        "alternative_words": certificate.alternative_words._payload()
        + (certificate.alternative_words.digest,),
        "alternative_tietze": certificate.alternative_tietze._payload()
        + (certificate.alternative_tietze.digest,),
        "inverse_local_stars": certificate.inverse_local_stars._payload()
        + (certificate.inverse_local_stars.digest,),
        "finite_alternative_simple_connectivity": (
            certificate.finite_alternative_simple_connectivity
        ),
        "exact_finite_inverse_taxonomy": certificate.exact_finite_inverse_taxonomy,
        "torus_type_closure": certificate.torus_type_closure,
        "finite_descendant_critical_taxonomy_exhausted": (
            certificate.finite_descendant_critical_taxonomy_exhausted
        ),
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "digest": certificate.digest,
    }


def verifies_graded_inverse_law_tietze_table(table=None):
    expected = graded_inverse_law_tietze_table()
    return expected == (expected if table is None else table)
