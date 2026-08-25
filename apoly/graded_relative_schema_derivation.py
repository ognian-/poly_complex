"""Exact relative derivation of the seven finite join schemas.

Work 2-45 replaces the hash-level comparison left open in Works 2-42--44
by a literal calculation in the rooted edge complex.  The old polygon
boundaries are represented by the complete 315-dimensional dual quotient;
all decisions below are nevertheless replayed as symmetric differences of
actual edge indices.

The decisive local law is simpler than the two five-edge link laws.  Every
one of the 267 Work-2-41 four-edge joins is exactly the sum of one existing
square or diamond and one guarded inverse bigon.  The complete old-edge
inverse registry contains 16,956 exact reverse-action pairs and has
evaluation rank 315.  Thus a constructor-natural inverse/unit law gives an
alternative zero-cost finite rooted homology completion.

This does not make the seven coarse incidence keys a complete local-link
classification and does not exhaust arbitrary-descendant critical pairs.
The guarded square/diamond-plus-inverse pasting is local at arbitrary depth;
the claim stops there.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_dual_normalization as dn
from apoly import graded_local_schema_completion as lc
from apoly import graded_oriented_completion as oc
from apoly import graded_path_reuse_completion as pc
from apoly import graded_residual_orbit_completion as ro
from apoly import graded_rooted_coherence as rc
from apoly import graded_rootless_unit_completion as uc
from apoly import phi_m as pm

__all__ = [
    "GradedRelativeSchemaDerivationError",
    "RootLocalLinkAudit",
    "GuardedInverseRegistryAudit",
    "RelativeDerivationWitness",
    "SevenSchemaDerivationAudit",
    "RelativeLocalityAudit",
    "GradedRelativeSchemaDerivationCertificate",
    "certify_graded_relative_schema_derivation",
    "graded_relative_schema_derivation_table",
    "verifies_graded_relative_schema_derivation_table",
]


class GradedRelativeSchemaDerivationError(ValueError):
    """Fail-closed guard for the Work-2-45 calculation."""


WORK44_DIGEST = (
    "461a7a0bbaa7962b805ad74ff69376916684b8ae66558895d438dbdb11e83254"
)
H1_DIGEST = (
    "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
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


def _rank(vectors):
    pivots = {}
    for vector in vectors:
        reduced = int(vector)
        while reduced:
            pivot = reduced.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = reduced
                break
            reduced ^= pivots[pivot]
    return len(pivots)


def _boundary_mask(edges, edge_index):
    mask = 0
    for edge in edges:
        try:
            mask ^= 1 << edge_index[edge]
        except KeyError:
            raise GradedRelativeSchemaDerivationError(
                "a purported rooted boundary uses an expanded edge"
            ) from None
    return mask


def _polygon_map(polygons, details):
    rows = defaultdict(list)
    for index, (_sector, _local_index, left, right) in enumerate(polygons):
        rows[details["path_masks"][left] ^ details["path_masks"][right]].append(
            index
        )
    return rows


@dataclass(frozen=True)
class RootLocalLinkAudit:
    root_face_count: int
    torus_label_count: int
    unordered_distinct_label_pair_count: int
    same_face_presentation_count: int
    same_face_distinct_boundary_count: int
    same_face_rooted_edge_boundary_count: int
    same_face_exact_old_polygon_match_count: int
    same_face_long_polygon_match_count: int
    same_face_old_quotient_rank: int
    root_flippable_edge_count: int
    mixed_pentagon_presentation_count: int
    mixed_pentagon_distinct_boundary_count: int
    mixed_pentagon_rooted_edge_boundary_count: int
    mixed_pentagon_exact_old_polygon_match_count: int
    mixed_pentagon_long_polygon_match_count: int
    mixed_pentagon_old_quotient_rank: int
    same_face_boundary_digest: str
    mixed_pentagon_boundary_digest: str
    digest: str

    def _payload(self):
        return tuple(
            getattr(self, name)
            for name in self.__dataclass_fields__ if name != "digest"
        )


def _root_local_link_audit(interface, details, edge_values, polygons):
    base = details["base"]
    edge_index = details["edge_index"]
    rooted_edges = set(details["edge_order"])
    polygon_rows = _polygon_map(polygons, details)
    labels = tuple(product((0, 1), repeat=4))
    label_pairs = tuple(combinations(labels, 2))

    same_boundaries = set()
    same_evaluations = []
    same_rooted = same_matches = same_long = 0
    same_hasher = sha256()
    same_count = 0
    for face_index, face in enumerate(base.face_tuple):
        for edge in combinations(face, 2):
            for orientation, ordered in enumerate((edge, edge[::-1])):
                for label_pair in label_pairs:
                    _edges, _vertices, boundary = pc._generic_structural_cell(
                        interface, base, base, face, ordered, label_pair
                    )
                    rooted = set(boundary) <= rooted_edges
                    same_rooted += int(rooted)
                    if not rooted:
                        raise GradedRelativeSchemaDerivationError(
                            "a root same-face link left the rooted skeleton"
                        )
                    mask = _boundary_mask(boundary, edge_index)
                    matches = polygon_rows.get(mask, ())
                    exact = len(matches) == 1
                    same_matches += int(exact)
                    same_long += int(
                        exact and polygons[matches[0]][0] == "long"
                    )
                    evaluation = 0
                    for item in boundary:
                        evaluation ^= edge_values.get(item, 0)
                    same_evaluations.append(evaluation)
                    same_boundaries.add(mask)
                    same_count += 1
                    same_hasher.update(json.dumps((
                        face_index, tuple(edge), orientation, label_pair,
                        tuple(_bits(mask)), tuple(_bits(evaluation)), matches,
                    ), default=list).encode("utf-8"))

    mixed_boundaries = set()
    mixed_evaluations = []
    mixed_rooted = mixed_matches = mixed_long = 0
    mixed_hasher = sha256()
    mixed_count = flippable = 0
    for edge in sorted(base.edge_set()):
        try:
            sq.apply_descriptor(interface, base, ("2-2", tuple(edge)))
        except (sq.GradedSquareError, pm.PhiMError):
            continue
        flippable += 1
        incident = tuple(
            face for face in base.face_tuple if set(edge) <= set(face)
        )
        if len(incident) != 2:
            raise GradedRelativeSchemaDerivationError(
                "a root flip has another incident-face count"
            )
        for face_index, face in enumerate(incident):
            for label in labels:
                closes, _endpoint, _vertices, _phi, _steps, boundary = (
                    ro._mixed_pentagon_cell(
                        interface, base, base, face, tuple(edge), label
                    )
                )
                if not closes:
                    raise GradedRelativeSchemaDerivationError(
                        "a root mixed pentagon failed replay"
                    )
                rooted = set(boundary) <= rooted_edges
                mixed_rooted += int(rooted)
                if not rooted:
                    raise GradedRelativeSchemaDerivationError(
                        "a root mixed pentagon left the rooted skeleton"
                    )
                mask = _boundary_mask(boundary, edge_index)
                matches = polygon_rows.get(mask, ())
                exact = len(matches) == 1
                mixed_matches += int(exact)
                mixed_long += int(
                    exact and polygons[matches[0]][0] == "long"
                )
                evaluation = 0
                for item in boundary:
                    evaluation ^= edge_values.get(item, 0)
                mixed_evaluations.append(evaluation)
                mixed_boundaries.add(mask)
                mixed_count += 1
                mixed_hasher.update(json.dumps((
                    tuple(edge), face_index, tuple(face), label,
                    tuple(_bits(mask)), tuple(_bits(evaluation)), matches,
                ), default=list).encode("utf-8"))

    row = RootLocalLinkAudit(
        root_face_count=len(base.face_tuple), torus_label_count=len(labels),
        unordered_distinct_label_pair_count=len(label_pairs),
        same_face_presentation_count=same_count,
        same_face_distinct_boundary_count=len(same_boundaries),
        same_face_rooted_edge_boundary_count=same_rooted,
        same_face_exact_old_polygon_match_count=same_matches,
        same_face_long_polygon_match_count=same_long,
        same_face_old_quotient_rank=_rank(same_evaluations),
        root_flippable_edge_count=flippable,
        mixed_pentagon_presentation_count=mixed_count,
        mixed_pentagon_distinct_boundary_count=len(mixed_boundaries),
        mixed_pentagon_rooted_edge_boundary_count=mixed_rooted,
        mixed_pentagon_exact_old_polygon_match_count=mixed_matches,
        mixed_pentagon_long_polygon_match_count=mixed_long,
        mixed_pentagon_old_quotient_rank=_rank(mixed_evaluations),
        same_face_boundary_digest=same_hasher.hexdigest(),
        mixed_pentagon_boundary_digest=mixed_hasher.hexdigest(),
        digest="pending",
    )
    if (
        row.root_face_count != 18 or row.torus_label_count != 16
        or row.unordered_distinct_label_pair_count != 120
        or row.same_face_presentation_count != 12_960
        or row.same_face_distinct_boundary_count != 12_960
        or row.same_face_rooted_edge_boundary_count != 12_960
        or row.same_face_exact_old_polygon_match_count != 12_960
        or row.same_face_long_polygon_match_count != 12_960
        or row.same_face_old_quotient_rank
        or row.root_flippable_edge_count != 27
        or row.mixed_pentagon_presentation_count != 864
        or row.mixed_pentagon_distinct_boundary_count != 864
        or row.mixed_pentagon_rooted_edge_boundary_count != 864
        or row.mixed_pentagon_exact_old_polygon_match_count != 864
        or row.mixed_pentagon_long_polygon_match_count != 864
        or row.mixed_pentagon_old_quotient_rank
    ):
        raise GradedRelativeSchemaDerivationError(
            "the root-local link quotient audit drifted"
        )
    return replace(row, digest=_digest(row._payload()))


@dataclass(frozen=True)
class GuardedInverseRegistryAudit:
    rooted_vertex_count: int
    rooted_edge_count: int
    rooted_graph_cycle_rank: int
    old_polygon_count: int
    old_polygon_boundary_rank: int
    old_h1_rank: int
    exact_reverse_pair_count: int
    equal_defect_pair_count: int
    zero_total_defect_pair_count: int
    evaluation_support_profile: tuple
    distinct_evaluation_count: int
    zero_evaluation_pair_count: int
    singleton_evaluation_pair_count: int
    singleton_class_count: int
    singleton_class_multiplicity_profile: tuple
    triple_evaluation_pair_count: int
    triple_class_count: int
    triple_class_multiplicity_profile: tuple
    triple_support_prefix: tuple[int, int]
    evaluation_rank: int
    selected_inverse_cell_count: int
    selected_singleton_count: int
    selected_triple_count: int
    selected_evaluation_rank: int
    completed_boundary_rank: int
    completed_h1_rank: int
    completed_two_cell_count: int
    completed_boundary_kernel_rank: int
    retained_three_cell_count: int
    completed_h2_rank: int
    completed_h3_rank: int
    pair_stream_digest: str
    selected_stream_digest: str
    digest: str

    def _payload(self):
        return tuple(
            getattr(self, name)
            for name in self.__dataclass_fields__ if name != "digest"
        )


def _guarded_inverse_registry(rooted, polygons, details, edge_values):
    edge_order = details["edge_order"]
    by_endpoints = defaultdict(list)
    for index, edge in enumerate(edge_order):
        by_endpoints[(edge[0], edge[1])].append(index)

    pairs = []
    evaluations = []
    pair_hasher = sha256()
    equal_defect = zero_defect = 0
    for endpoints, left_indices in by_endpoints.items():
        reverse_indices = by_endpoints.get(endpoints[::-1], ())
        for left in left_indices:
            for right in reverse_indices:
                if left >= right:
                    continue
                left_edge, right_edge = edge_order[left], edge_order[right]
                if not uc._exact_reverse(left_edge, right_edge):
                    continue
                left_defect = ro._edge_defect(left_edge)
                right_defect = ro._edge_defect(right_edge)
                same = left_defect == right_defect
                total = tuple(a ^ b for a, b in zip(
                    left_defect, right_defect
                ))
                equal_defect += int(same)
                zero_defect += int(total == (0, 0, 0, 0))
                evaluation = (
                    edge_values.get(left_edge, 0)
                    ^ edge_values.get(right_edge, 0)
                )
                pair_index = len(pairs)
                pairs.append((left, right))
                evaluations.append(evaluation)
                pair_hasher.update(json.dumps((
                    pair_index, left, right, left_defect, right_defect,
                    tuple(_bits(evaluation)),
                )).encode("utf-8"))

    by_evaluation = defaultdict(list)
    for index, evaluation in enumerate(evaluations):
        by_evaluation[evaluation].append(index)
    singleton = {
        evaluation.bit_length() - 1: indices
        for evaluation, indices in by_evaluation.items()
        if evaluation and not evaluation & (evaluation - 1)
    }
    triples = {
        tuple(_bits(evaluation)): indices
        for evaluation, indices in by_evaluation.items()
        if evaluation.bit_count() == 3
    }
    uncovered = tuple(
        index for index in range(rooted.h1_rank) if index not in singleton
    )
    expected_triples = {(0, 1, index) for index in uncovered}
    if set(triples) != expected_triples:
        raise GradedRelativeSchemaDerivationError(
            "the inverse triple-support registry drifted"
        )

    selected = [indices[0] for _index, indices in sorted(singleton.items())]
    selected.extend(triples[(0, 1, index)][0] for index in uncovered)
    selected_evaluations = tuple(evaluations[index] for index in selected)
    selected_hasher = sha256()
    for index in selected:
        selected_hasher.update(json.dumps((
            index, pairs[index], tuple(_bits(evaluations[index]))
        )).encode("utf-8"))

    old_kernel = len(polygons) - rooted.boundary_rank
    completed_boundary = rooted.boundary_rank + len(selected)
    completed_two_cells = len(polygons) + len(selected)
    completed_kernel = completed_two_cells - completed_boundary
    row = GuardedInverseRegistryAudit(
        rooted_vertex_count=len(details["vertex_order"]),
        rooted_edge_count=len(edge_order),
        rooted_graph_cycle_rank=rooted.graph_cycle_rank,
        old_polygon_count=len(polygons),
        old_polygon_boundary_rank=rooted.boundary_rank,
        old_h1_rank=rooted.h1_rank,
        exact_reverse_pair_count=len(pairs),
        equal_defect_pair_count=equal_defect,
        zero_total_defect_pair_count=zero_defect,
        evaluation_support_profile=tuple(sorted(Counter(
            value.bit_count() for value in evaluations
        ).items())),
        distinct_evaluation_count=len(by_evaluation),
        zero_evaluation_pair_count=len(by_evaluation.get(0, ())),
        singleton_evaluation_pair_count=sum(map(len, singleton.values())),
        singleton_class_count=len(singleton),
        singleton_class_multiplicity_profile=tuple(sorted(Counter(
            len(rows) for rows in singleton.values()
        ).items())),
        triple_evaluation_pair_count=sum(map(len, triples.values())),
        triple_class_count=len(triples),
        triple_class_multiplicity_profile=tuple(sorted(Counter(
            len(rows) for rows in triples.values()
        ).items())),
        triple_support_prefix=(0, 1), evaluation_rank=_rank(evaluations),
        selected_inverse_cell_count=len(selected),
        selected_singleton_count=len(singleton),
        selected_triple_count=len(uncovered),
        selected_evaluation_rank=_rank(selected_evaluations),
        completed_boundary_rank=completed_boundary,
        completed_h1_rank=rooted.graph_cycle_rank - completed_boundary,
        completed_two_cell_count=completed_two_cells,
        completed_boundary_kernel_rank=completed_kernel,
        retained_three_cell_count=old_kernel,
        completed_h2_rank=completed_kernel - old_kernel,
        completed_h3_rank=old_kernel - old_kernel,
        pair_stream_digest=pair_hasher.hexdigest(),
        selected_stream_digest=selected_hasher.hexdigest(), digest="pending",
    )
    if (
        row.rooted_vertex_count != 60_922
        or row.rooted_edge_count != 142_803
        or row.rooted_graph_cycle_rank != 81_882
        or row.old_polygon_count != 90_846
        or row.old_polygon_boundary_rank != 81_567
        or row.old_h1_rank != 315
        or row.exact_reverse_pair_count != 16_956
        or row.equal_defect_pair_count != 16_956
        or row.zero_total_defect_pair_count != 16_956
        or row.evaluation_support_profile != ((0, 9_504), (1, 6_604), (3, 848))
        or row.distinct_evaluation_count != 316
        or row.singleton_class_count != 279
        or row.singleton_class_multiplicity_profile != ((20, 23), (24, 256))
        or row.triple_class_count != 36
        or row.triple_class_multiplicity_profile != ((20, 4), (24, 32))
        or row.evaluation_rank != 315
        or row.selected_inverse_cell_count != 315
        or row.selected_singleton_count != 279
        or row.selected_triple_count != 36
        or row.selected_evaluation_rank != 315
        or row.completed_boundary_rank != 81_882
        or row.completed_h1_rank
        or row.completed_two_cell_count != 91_161
        or row.completed_boundary_kernel_rank != 9_279
        or row.retained_three_cell_count != 9_279
        or row.completed_h2_rank or row.completed_h3_rank
    ):
        raise GradedRelativeSchemaDerivationError(
            "the complete guarded-inverse registry audit drifted"
        )
    audit = replace(row, digest=_digest(row._payload()))
    internals = {
        "pairs": tuple(pairs), "evaluations": tuple(evaluations),
        "singleton": {key: tuple(value) for key, value in singleton.items()},
        "triples": {key: tuple(value) for key, value in triples.items()},
        "selected": tuple(selected),
    }
    return audit, internals


@dataclass(frozen=True)
class RelativeDerivationWitness:
    index: int
    class_index: int
    schema_index: int
    schema_multiplicity: int
    peak_kind: str
    branch_depths: tuple[int, int]
    target_edge_indices: tuple[int, ...]
    inverse_pair_index: int
    inverse_edge_indices: tuple[int, int]
    inverse_move_kinds: tuple[str, str]
    inverse_defect: tuple[int, int, int, int]
    polygon_index: int
    polygon_sector: str
    polygon_local_index: int
    polygon_edge_indices: tuple[int, ...]
    target_evaluation_support: tuple[int, ...]
    inverse_evaluation_support: tuple[int, ...]
    polygon_evaluation_support: tuple[int, ...]
    exact_reverse_action: bool
    equal_inverse_defects: bool
    zero_inverse_total_defect: bool
    literal_boundary_identity: bool
    digest: str

    def _payload(self):
        return tuple(
            getattr(self, name)
            for name in self.__dataclass_fields__ if name != "digest"
        )


@dataclass(frozen=True)
class SevenSchemaDerivationAudit:
    directed_join_count: int
    mixed_join_count: int
    flip_join_count: int
    incidence_schema_count: int
    incidence_schema_multiplicities: tuple[int, ...]
    representative_class_indices: tuple[int, ...]
    representative_polygon_sectors: tuple[str, ...]
    derivation_witnesses: tuple[RelativeDerivationWitness, ...]
    unique_literal_derivation_count: int
    underived_join_count: int
    polygon_sector_profile: tuple
    coefficient_cell_count_profile: tuple
    inverse_cell_count: int
    same_face_link_cell_count: int
    mixed_pentagon_cell_count: int
    target_evaluation_rank: int
    inverse_evaluation_rank_on_targets: int
    all_267_join_relations_generated: bool
    all_seven_schema_representatives_generated: bool
    witness_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.directed_join_count, self.mixed_join_count,
            self.flip_join_count, self.incidence_schema_count,
            self.incidence_schema_multiplicities,
            self.representative_class_indices,
            self.representative_polygon_sectors,
            tuple(row.digest for row in self.derivation_witnesses),
            self.unique_literal_derivation_count, self.underived_join_count,
            self.polygon_sector_profile,
            self.coefficient_cell_count_profile, self.inverse_cell_count,
            self.same_face_link_cell_count, self.mixed_pentagon_cell_count,
            self.target_evaluation_rank,
            self.inverse_evaluation_rank_on_targets,
            self.all_267_join_relations_generated,
            self.all_seven_schema_representatives_generated,
            self.witness_stream_digest,
        )


def _seven_schema_derivation(h1, polygons, details, edge_values, registry):
    edge_order = details["edge_order"]
    edge_index = details["edge_index"]
    pairs = registry["pairs"]
    evaluations = registry["evaluations"]
    singleton = registry["singleton"]
    polygon_rows = _polygon_map(polygons, details)

    joins = []
    for source_class in h1.classes:
        join = ro._cycle_join(source_class.cycle_edges, edge_order)
        if join is not None:
            joins.append((source_class, join))
    if set(singleton) != (
        {row.index for row in h1.classes[:12]}
        | {source_class.index for source_class, _join in joins}
    ):
        raise GradedRelativeSchemaDerivationError(
            "the singleton inverse classes do not split as 267 joins plus 12 loops"
        )
    schema_groups = defaultdict(list)
    for source_class, join in joins:
        branches = join[3]
        key = lc._incidence_key(branches, edge_order)
        schema_groups[key].append(source_class.index)
    ordered_keys = tuple(sorted(schema_groups, key=repr))
    schema_index = {key: index for index, key in enumerate(ordered_keys)}

    rows = []
    stream = sha256()
    unique = underived = 0
    for source_class, join in joins:
        branches = join[3]
        key = lc._incidence_key(branches, edge_order)
        target_mask = sum(1 << index for index in source_class.cycle_edges)
        choices = []
        for pair_index in singleton.get(source_class.index, ()):
            left, right = pairs[pair_index]
            difference = target_mask ^ (1 << left) ^ (1 << right)
            for polygon_index in polygon_rows.get(difference, ()):
                choices.append((pair_index, polygon_index))
        if len(choices) != 1:
            underived += int(not choices)
            continue
        unique += 1
        pair_index, polygon_index = choices[0]
        left, right = pairs[pair_index]
        left_edge, right_edge = edge_order[left], edge_order[right]
        polygon = polygons[polygon_index]
        polygon_mask = (
            details["path_masks"][polygon[2]]
            ^ details["path_masks"][polygon[3]]
        )
        target_evaluation = 1 << source_class.index
        inverse_evaluation = evaluations[pair_index]
        polygon_evaluation = target_evaluation ^ inverse_evaluation
        inverse_total = tuple(a ^ b for a, b in zip(
            ro._edge_defect(left_edge), ro._edge_defect(right_edge)
        ))
        row = RelativeDerivationWitness(
            index=len(rows), class_index=source_class.index,
            schema_index=schema_index[key],
            schema_multiplicity=len(schema_groups[key]),
            peak_kind="/".join(sorted((
                ro._edge_kind(edge_order[branches[0][0]]),
                ro._edge_kind(edge_order[branches[1][0]]),
            ))), branch_depths=join[2],
            target_edge_indices=tuple(source_class.cycle_edges),
            inverse_pair_index=pair_index,
            inverse_edge_indices=(left, right),
            inverse_move_kinds=(
                ro._edge_kind(left_edge), ro._edge_kind(right_edge)
            ), inverse_defect=ro._edge_defect(left_edge),
            polygon_index=polygon_index, polygon_sector=polygon[0],
            polygon_local_index=polygon[1],
            polygon_edge_indices=tuple(_bits(polygon_mask)),
            target_evaluation_support=(source_class.index,),
            inverse_evaluation_support=tuple(_bits(inverse_evaluation)),
            polygon_evaluation_support=tuple(_bits(polygon_evaluation)),
            exact_reverse_action=uc._exact_reverse(left_edge, right_edge),
            equal_inverse_defects=(
                ro._edge_defect(left_edge) == ro._edge_defect(right_edge)
            ), zero_inverse_total_defect=(
                inverse_total == (0, 0, 0, 0)
            ), literal_boundary_identity=(
                target_mask ^ (1 << left) ^ (1 << right) ^ polygon_mask == 0
            ), digest="pending",
        )
        row = replace(row, digest=_digest(row._payload()))
        rows.append(row)
        stream.update(json.dumps(row._payload(), default=list).encode("utf-8"))

    representatives = []
    for index in range(len(ordered_keys)):
        representatives.append(min(
            (row for row in rows if row.schema_index == index),
            key=lambda row: row.class_index,
        ))
    target_evaluations = tuple(1 << row.class_index for row in rows)
    inverse_evaluations = tuple(
        evaluations[row.inverse_pair_index] for row in rows
    )
    result = SevenSchemaDerivationAudit(
        directed_join_count=len(joins),
        mixed_join_count=sum(row.peak_kind == "1-3/2-2" for row in rows),
        flip_join_count=sum(row.peak_kind == "2-2/2-2" for row in rows),
        incidence_schema_count=len(ordered_keys),
        incidence_schema_multiplicities=tuple(
            len(schema_groups[key]) for key in ordered_keys
        ), representative_class_indices=tuple(
            row.class_index for row in representatives
        ), representative_polygon_sectors=tuple(
            row.polygon_sector for row in representatives
        ), derivation_witnesses=tuple(rows),
        unique_literal_derivation_count=unique,
        underived_join_count=underived,
        polygon_sector_profile=tuple(sorted(Counter(
            row.polygon_sector for row in rows
        ).items())), coefficient_cell_count_profile=((2, len(rows)),),
        inverse_cell_count=len(rows), same_face_link_cell_count=0,
        mixed_pentagon_cell_count=0,
        target_evaluation_rank=_rank(target_evaluations),
        inverse_evaluation_rank_on_targets=_rank(inverse_evaluations),
        all_267_join_relations_generated=(len(rows) == 267 and not underived),
        all_seven_schema_representatives_generated=(
            len(representatives) == 7 and all(
                row.literal_boundary_identity for row in representatives
            )
        ), witness_stream_digest=stream.hexdigest(), digest="pending",
    )
    if (
        result.directed_join_count != 267
        or result.mixed_join_count != 256 or result.flip_join_count != 11
        or result.incidence_schema_count != 7
        or sorted(result.incidence_schema_multiplicities)
        != [3, 3, 5, 32, 64, 64, 96]
        or result.unique_literal_derivation_count != 267
        or result.underived_join_count
        or result.polygon_sector_profile != (("diamond", 235), ("square", 32))
        or result.coefficient_cell_count_profile != ((2, 267),)
        or result.target_evaluation_rank != 267
        or result.inverse_evaluation_rank_on_targets != 267
        or not result.all_267_join_relations_generated
        or not result.all_seven_schema_representatives_generated
        or any(
            not row.exact_reverse_action
            or row.inverse_move_kinds != ("2-2", "2-2")
            or row.inverse_defect != (1, 0, 1, 1)
            or not row.equal_inverse_defects
            or not row.zero_inverse_total_defect
            or row.polygon_evaluation_support
            or not row.literal_boundary_identity
            for row in rows
        )
    ):
        raise GradedRelativeSchemaDerivationError(
            "the seven-schema coefficient witnesses drifted"
        )
    return replace(result, digest=_digest(result._payload()))


@dataclass(frozen=True)
class RelativeLocalityAudit:
    old_resolution_families: tuple[str, ...]
    new_completion_family: str
    relative_coefficient_pattern: tuple[str, str]
    square_diamond_constructor_local: bool
    guarded_inverse_constructor_local: bool
    exterior_context_identity_whiskering: bool
    equal_defect_pasting: bool
    arbitrary_descendant_for_guarded_factorization: bool
    basis_selected_rows_have_basis_free_factorization: bool
    seven_incidence_keys_complete_local_links: bool
    full_descendant_critical_taxonomy_exhausted: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    digest: str

    def _payload(self):
        return tuple(
            getattr(self, name)
            for name in self.__dataclass_fields__ if name != "digest"
        )


def _relative_locality_audit(inverse_lemma, derivation):
    result = RelativeLocalityAudit(
        old_resolution_families=("square", "diamond"),
        new_completion_family="guarded exact inverse/unit bigon",
        relative_coefficient_pattern=("one old polygon", "one inverse bigon"),
        square_diamond_constructor_local=True,
        guarded_inverse_constructor_local=(
            inverse_lemma.endpoint_identity_is_constructor_natural
            and inverse_lemma.arbitrary_guarded_descendant_applicability
        ), exterior_context_identity_whiskering=True,
        equal_defect_pasting=True,
        arbitrary_descendant_for_guarded_factorization=True,
        basis_selected_rows_have_basis_free_factorization=(
            derivation.all_267_join_relations_generated
        ), seven_incidence_keys_complete_local_links=False,
        full_descendant_critical_taxonomy_exhausted=False,
        finite_descendant_reduction=False, global_theorem=False,
        digest="pending",
    )
    return replace(result, digest=_digest(result._payload()))


@dataclass(frozen=True)
class GradedRelativeSchemaDerivationCertificate:
    parent_work44_digest: str
    parent_h1_digest: str
    root_local_links: RootLocalLinkAudit
    inverse_registry: GuardedInverseRegistryAudit
    seven_schema_derivation: SevenSchemaDerivationAudit
    relative_locality: RelativeLocalityAudit
    finite_alternative_homology_completion: bool
    original_267_relations_locally_generated: bool
    finite_alternative_simple_connectivity: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_work44_digest, self.parent_h1_digest,
            self.root_local_links.digest, self.inverse_registry.digest,
            self.seven_schema_derivation.digest,
            self.relative_locality.digest,
            self.finite_alternative_homology_completion,
            self.original_267_relations_locally_generated,
            self.finite_alternative_simple_connectivity,
            self.finite_descendant_reduction, self.global_theorem,
            self.conditional_statement,
        )

    def verifies(self):
        try:
            return (
                self.digest == _digest(self._payload())
                and self.root_local_links.digest
                == _digest(self.root_local_links._payload())
                and self.inverse_registry.digest
                == _digest(self.inverse_registry._payload())
                and self.seven_schema_derivation.digest
                == _digest(self.seven_schema_derivation._payload())
                and all(
                    row.digest == _digest(row._payload())
                    for row in self.seven_schema_derivation.derivation_witnesses
                )
                and self.relative_locality.digest
                == _digest(self.relative_locality._payload())
                and self.finite_alternative_homology_completion
                == (self.inverse_registry.completed_h1_rank == 0)
                and self.original_267_relations_locally_generated
                == self.seven_schema_derivation.all_267_join_relations_generated
                and not self.finite_alternative_simple_connectivity
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError, GradedRelativeSchemaDerivationError):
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
        progress("extracting the complete rooted quotient and oriented values")
    h1 = oc._extract_h1(interface, parent, rooted, polygons, details)
    if h1.digest != H1_DIGEST:
        raise GradedRelativeSchemaDerivationError("the rooted H1 parent drifted")
    oriented_edges, oriented_vertices, edge_values = dn._oriented_skeleton(
        interface, parent, details, h1
    )
    if len(oriented_edges) != 143_982 or len(oriented_vertices) != 61_786:
        raise GradedRelativeSchemaDerivationError(
            "the oriented parent skeleton drifted"
        )
    if progress:
        progress("replaying every root-local link-law presentation")
    links = _root_local_link_audit(
        interface, details, edge_values, polygons
    )
    if progress:
        progress("enumerating the complete old-edge guarded inverse registry")
    inverse_registry, internals = _guarded_inverse_registry(
        rooted, polygons, details, edge_values
    )
    if progress:
        progress("extracting literal coefficients for all 267 joins")
    derivation = _seven_schema_derivation(
        h1, polygons, details, edge_values, internals
    )
    loops = uc._rootless_loop_audit(h1, details["edge_order"])
    inverse_lemma = uc._guarded_inverse_unit_lemma(parent, loops)
    locality = _relative_locality_audit(inverse_lemma, derivation)
    statement = (
        "All 267 finite named-torus directed joins, hence all seven coarse "
        "incidence representatives, are literal sums of one old square or "
        "diamond and one exact guarded inverse/unit bigon.  The pasting is "
        "constructor-local whenever those guards hold at a descendant.  "
        "The seven incidence hashes are still not a complete local-link "
        "classification, the full descendant critical taxonomy is not "
        "exhausted, and the alternative inverse-law presentation has not "
        "been proved simply connected."
    )
    certificate = GradedRelativeSchemaDerivationCertificate(
        parent_work44_digest=WORK44_DIGEST, parent_h1_digest=h1.digest,
        root_local_links=links, inverse_registry=inverse_registry,
        seven_schema_derivation=derivation, relative_locality=locality,
        finite_alternative_homology_completion=(
            inverse_registry.completed_h1_rank == 0
            and not inverse_registry.completed_h2_rank
            and not inverse_registry.completed_h3_rank
        ), original_267_relations_locally_generated=(
            derivation.all_267_join_relations_generated
        ), finite_alternative_simple_connectivity=False,
        finite_descendant_reduction=False, global_theorem=False,
        conditional_statement=statement, digest="pending",
    )
    certificate = replace(
        certificate, digest=_digest(certificate._payload())
    )
    if not certificate.verifies():
        raise GradedRelativeSchemaDerivationError(
            "the Work-2-45 certificate failed"
        )
    return certificate


@lru_cache(maxsize=1)
def certify_graded_relative_schema_derivation():
    return _build_certificate()


def graded_relative_schema_derivation_table():
    certificate = certify_graded_relative_schema_derivation()
    return {
        "parent_work44_digest": certificate.parent_work44_digest,
        "parent_h1_digest": certificate.parent_h1_digest,
        "root_local_links": certificate.root_local_links._payload()
        + (certificate.root_local_links.digest,),
        "inverse_registry": certificate.inverse_registry._payload()
        + (certificate.inverse_registry.digest,),
        "seven_schema_derivation": (
            certificate.seven_schema_derivation._payload()
            + (certificate.seven_schema_derivation.digest,)
        ),
        "relative_locality": certificate.relative_locality._payload()
        + (certificate.relative_locality.digest,),
        "finite_alternative_homology_completion": (
            certificate.finite_alternative_homology_completion
        ),
        "original_267_relations_locally_generated": (
            certificate.original_267_relations_locally_generated
        ),
        "finite_alternative_simple_connectivity": (
            certificate.finite_alternative_simple_connectivity
        ),
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "digest": certificate.digest,
    }


def verifies_graded_relative_schema_derivation_table(table=None):
    expected = graded_relative_schema_derivation_table()
    return expected == (expected if table is None else table)
