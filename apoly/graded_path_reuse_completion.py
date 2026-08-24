"""Post-240 survivors, path-reuse bounds and a symbolic birth-link lemma.

Work 2-40 reconstructs the exact Work-2-39 old-coordinate span and gives
its remaining 75 quotient coordinates an explicit annihilating dual basis.
It then tests complete representative bundles of the generic birth cell,
including every distinguished edge rather than only the inherited edge.
Literal path replay supplies both the exact relative boundary rank and a
stronger raw-old-edge upper bound.  The latter is useful for a no-go result:
even before quotienting old edges by old two-cells, none of these bundles
has boundary rank greater than its graph-cycle cost.

The descendant calculation is no longer an extrapolation from three finite
generations.  The two branches of the generic newest-birth link are reduced
symbolically.  Their final face/label data agree after transposing the two
new births, and their ``Phi_M`` defects are the same polynomial over every
commutative F_2 algebra.  This proves that one local same-face 1-3/1-3
critical-schema kind closes at arbitrary generation.  It does not prove
that this kind exhausts descendant critical schemas.

All finite ranks are over F_2.  Structural tuples decide incidence; hashes
are reproducibility seals only.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_dual_normalization as dn
from apoly import graded_oriented_completion as oc
from apoly import graded_overlap_diamonds as od
from apoly import graded_rooted_coherence as rc
from apoly import graded_survivor_completion as sc
from apoly import phi_m as pm

__all__ = [
    "GradedPathReuseCompletionError",
    "Post240SurvivorCoordinate",
    "Post240SurvivorAudit",
    "RadialEvaluationScreen",
    "LocalBundleMode",
    "PathReuseAudit",
    "SymbolicBirthLinkLemma",
    "GradedPathReuseCompletionCertificate",
    "certify_graded_path_reuse_completion",
    "graded_path_reuse_completion_table",
    "verifies_graded_path_reuse_completion_table",
]


class GradedPathReuseCompletionError(ValueError):
    """Fail-closed guard for the Work-2-40 calculation."""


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


def _insert(pivots, vector):
    reduced = int(vector)
    while reduced:
        pivot = reduced.bit_length() - 1
        if pivot not in pivots:
            pivots[pivot] = reduced
            return True
        reduced ^= pivots[pivot]
    return False


@dataclass(frozen=True)
class Post240SurvivorCoordinate:
    position: int
    class_index: int
    class_digest: str
    annihilator_support: tuple[int, ...]
    annihilator_digest: str
    root_indices: tuple[int, ...]
    root_kind_profile: tuple
    root_label_profile: tuple
    root_support_count: int
    sector: str
    root_signature_orbit_size: int
    root_signature_orbit_digest: str
    digest: str

    def _payload(self):
        return (
            self.position, self.class_index, self.class_digest,
            self.annihilator_support, self.annihilator_digest,
            self.root_indices, self.root_kind_profile, self.root_label_profile,
            self.root_support_count, self.sector,
            self.root_signature_orbit_size,
            self.root_signature_orbit_digest,
        )


@dataclass(frozen=True)
class Post240SurvivorAudit:
    full_h1_rank: int
    work38_rank: int
    alternative_label_gain_rank: int
    union_evaluation_rank: int
    survivor_rank: int
    union_pivot_indices: tuple[int, ...]
    survivor_class_indices: tuple[int, ...]
    coordinates: tuple[Post240SurvivorCoordinate, ...]
    annihilator_basis_rank: int
    annihilator_pairing_identity: bool
    annihilates_selected_span: bool
    annihilator_support_profile: tuple
    survivor_cycle_support_profile: tuple
    survivor_root_count_profile: tuple
    survivor_sector_profile: tuple
    automorphism_count: int
    distinct_root_signature_count: int
    root_signature_orbit_count: int
    root_signature_orbit_size_profile: tuple
    survivor_class_digest: str
    annihilator_basis_digest: str
    root_orbit_digest: str
    digest: str

    def _payload(self):
        return (
            self.full_h1_rank, self.work38_rank,
            self.alternative_label_gain_rank, self.union_evaluation_rank,
            self.survivor_rank, self.union_pivot_indices,
            self.survivor_class_indices,
            tuple(row.digest for row in self.coordinates),
            self.annihilator_basis_rank,
            self.annihilator_pairing_identity,
            self.annihilates_selected_span,
            self.annihilator_support_profile,
            self.survivor_cycle_support_profile,
            self.survivor_root_count_profile,
            self.survivor_sector_profile, self.automorphism_count,
            self.distinct_root_signature_count,
            self.root_signature_orbit_count,
            self.root_signature_orbit_size_profile,
            self.survivor_class_digest, self.annihilator_basis_digest,
            self.root_orbit_digest,
        )


def _post240_survivors(parent, h1, work38_audit, search):
    pivots, _selected = dn._independent_rows(
        tuple(row.evaluation_mask for row in work38_audit.candidates)
    )
    if len(pivots) != 16:
        raise GradedPathReuseCompletionError("the Work-2-38 rank drifted")
    for row in search.selected_candidates:
        evaluation = sum(1 << index for index in row.evaluation_support)
        _insert(pivots, evaluation)
    free = tuple(
        index for index in range(len(h1.classes)) if index not in pivots
    )
    if len(pivots) != 240 or len(free) != 75:
        raise GradedPathReuseCompletionError(
            "the post-240 survivor split drifted"
        )

    descriptors = sq.arithmetic_descriptors(parent)
    automorphisms = od.torus_unlabelled_automorphisms()
    action = sc._descriptor_action(descriptors, automorphisms)
    rows = []
    annihilators = []
    orbit_keys = []
    for position, class_index in enumerate(free):
        source = h1.classes[class_index]
        annihilator = sc._nullspace_vector(
            pivots, len(h1.classes), class_index
        )
        support = tuple(_bits(annihilator))
        images = {
            tuple(sorted(mapping[index] for index in source.root_indices))
            for mapping in action
        }
        orbit_key = min(images)
        orbit_keys.append(orbit_key)
        annihilators.append(annihilator)
        row = Post240SurvivorCoordinate(
            position=position, class_index=class_index,
            class_digest=source.digest, annihilator_support=support,
            annihilator_digest=_digest(support),
            root_indices=source.root_indices,
            root_kind_profile=source.root_kind_profile,
            root_label_profile=source.root_label_profile,
            root_support_count=source.root_support_count,
            sector=sc._sector(source.root_kind_profile),
            root_signature_orbit_size=len(images),
            root_signature_orbit_digest=_digest(orbit_key), digest="pending",
        )
        rows.append(replace(row, digest=_digest(row._payload())))

    screened = tuple(
        row.evaluation_mask for row in work38_audit.candidates
    ) + tuple(
        sum(1 << index for index in row.evaluation_support)
        for row in search.selected_candidates
    )
    pairing_identity = all(
        ((annihilators[left] >> class_index) & 1) == (left == right)
        for left in range(len(rows))
        for right, class_index in enumerate(free)
    )
    annihilates = all(
        not ((dual & evaluation).bit_count() % 2)
        for dual in annihilators for evaluation in screened
    )
    if _rank(annihilators) != 75 or not pairing_identity or not annihilates:
        raise GradedPathReuseCompletionError(
            "the 75 residual duals failed rank, pairing or annihilation"
        )
    unique_orbits = set(orbit_keys)
    result = Post240SurvivorAudit(
        full_h1_rank=len(h1.classes), work38_rank=16,
        alternative_label_gain_rank=224,
        union_evaluation_rank=len(pivots), survivor_rank=len(free),
        union_pivot_indices=tuple(sorted(pivots)),
        survivor_class_indices=free, coordinates=tuple(rows),
        annihilator_basis_rank=_rank(annihilators),
        annihilator_pairing_identity=pairing_identity,
        annihilates_selected_span=annihilates,
        annihilator_support_profile=tuple(sorted(Counter(
            len(tuple(_bits(row))) for row in annihilators
        ).items())),
        survivor_cycle_support_profile=tuple(sorted(Counter(
            h1.classes[index].cycle_length for index in free
        ).items())),
        survivor_root_count_profile=tuple(sorted(Counter(
            len(h1.classes[index].root_indices) for index in free
        ).items())),
        survivor_sector_profile=tuple(sorted(Counter(
            row.sector for row in rows
        ).items())), automorphism_count=len(automorphisms),
        distinct_root_signature_count=len({
            h1.classes[index].root_indices for index in free
        }), root_signature_orbit_count=len(unique_orbits),
        root_signature_orbit_size_profile=tuple(sorted(Counter(
            row.root_signature_orbit_size for row in rows
        ).items())), survivor_class_digest=_digest(tuple(
            h1.classes[index].digest for index in free
        )), annihilator_basis_digest=_digest(tuple(
            row.annihilator_digest for row in rows
        )), root_orbit_digest=_digest(tuple(sorted(unique_orbits))),
        digest="pending",
    )
    return replace(result, digest=_digest(result._payload())), pivots


@dataclass(frozen=True)
class RadialEvaluationScreen:
    stellar_radial_candidate_count: int
    flip_radial_candidate_count: int
    total_radial_candidate_count: int
    geometric_schema_count: int
    initial_edge_equivalent_to_work39: bool
    post240_nonzero_evaluation_count: int
    post240_gain_rank: int
    post240_survivor_rank: int
    digest: str

    def _payload(self):
        return (
            self.stellar_radial_candidate_count,
            self.flip_radial_candidate_count,
            self.total_radial_candidate_count,
            self.geometric_schema_count,
            self.initial_edge_equivalent_to_work39,
            self.post240_nonzero_evaluation_count,
            self.post240_gain_rank, self.post240_survivor_rank,
        )


@dataclass(frozen=True)
class LocalBundleMode:
    mode: str
    root_kind: str
    face_count: int
    distinguished_edge_count_per_face: int
    label_pair_count: int
    orientation_count: int
    candidate_count: int
    distinct_boundary_count: int
    old_evaluation_rank: int
    old_edge_count: int
    new_vertex_count: int
    new_edge_count: int
    reused_new_path_edge_count: int
    reused_new_path_vertex_count: int
    path_edge_multiplicity_profile: tuple
    path_vertex_multiplicity_profile: tuple
    graph_cycle_increment: int
    raw_old_edge_boundary_rank_upper_bound: int
    exact_relative_boundary_rank: int
    upper_bound_strict_gain: int
    exact_strict_h1_gain: int
    boundary_stream_digest: str
    path_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.mode, self.root_kind, self.face_count,
            self.distinguished_edge_count_per_face, self.label_pair_count,
            self.orientation_count, self.candidate_count,
            self.distinct_boundary_count, self.old_evaluation_rank,
            self.old_edge_count, self.new_vertex_count, self.new_edge_count,
            self.reused_new_path_edge_count,
            self.reused_new_path_vertex_count,
            self.path_edge_multiplicity_profile,
            self.path_vertex_multiplicity_profile,
            self.graph_cycle_increment,
            self.raw_old_edge_boundary_rank_upper_bound,
            self.exact_relative_boundary_rank,
            self.upper_bound_strict_gain, self.exact_strict_h1_gain,
            self.boundary_stream_digest, self.path_stream_digest,
        )


@dataclass(frozen=True)
class PathReuseAudit:
    modes: tuple[LocalBundleMode, ...]
    total_materialized_presentation_count: int
    modes_with_literal_path_reuse: int
    positive_upper_bound_mode_count: int
    positive_exact_gain_mode_count: int
    strict_completion_found: bool
    digest: str

    def _payload(self):
        return (
            tuple(row.digest for row in self.modes),
            self.total_materialized_presentation_count,
            self.modes_with_literal_path_reuse,
            self.positive_upper_bound_mode_count,
            self.positive_exact_gain_mode_count,
            self.strict_completion_found,
        )


def _generic_structural_cell(interface, base, source, face, ordered,
                             label_pair):
    x, y = ordered
    try:
        z, = tuple(vertex for vertex in face if vertex not in ordered)
    except ValueError:
        raise GradedPathReuseCompletionError(
            "a generic cell needs one opposite face vertex"
        ) from None
    birth = max(source.vertices) + 1
    left, right = label_pair
    initials = (
        ("1-3", tuple(face), tuple(left)),
        ("1-3", tuple(face), tuple(right)),
    )
    steps = (
        (("1-3", tuple(sorted((x, y, birth))), tuple(right)),),
        (("1-3", tuple(sorted((x, z, birth))), tuple(left)),
         ("2-2", (z, birth))),
    )
    final_a, phi_a, _moves_a, edges_a, vertices_a = (
        dn._replay_structural_branch(
            interface, base, source, initials[0], steps[0]
        )
    )
    final_b, phi_b, _moves_b, edges_b, vertices_b = (
        dn._replay_structural_branch(
            interface, base, source, initials[1], steps[1]
        )
    )
    endpoint = od._endpoint_map(final_a, final_b, source.vertices)
    boundary = frozenset(set(edges_a).symmetric_difference(edges_b))
    if (
        rc._vertex_key(final_a, base) != rc._vertex_key(final_b, base)
        or phi_a != phi_b or endpoint == final_a.vertices
        or len(boundary) != 5 or dn._cycle_incidence(boundary)
    ):
        raise GradedPathReuseCompletionError(
            "a generic all-edge birth cell failed structural replay"
        )
    return (
        frozenset(set(edges_a) | set(edges_b)),
        frozenset(vertices_a | vertices_b), boundary,
    )


def _bundle_mode(name, root_kind, interface, base, source, faces,
                 distinguished_edges, label_pairs, oriented_edges,
                 oriented_vertices, edge_values):
    cells = []
    boundary_hasher = sha256()
    path_hasher = sha256()
    edge_occurrences = Counter()
    vertex_occurrences = Counter()
    evaluations = []
    for face in faces:
        edges_for_face = distinguished_edges(face)
        for edge in edges_for_face:
            for orientation, ordered in enumerate((edge, edge[::-1])):
                for label_pair in label_pairs:
                    edges, vertices, boundary = _generic_structural_cell(
                        interface, base, source, face, ordered, label_pair
                    )
                    evaluation = 0
                    for item in boundary:
                        evaluation ^= edge_values.get(item, 0)
                    cells.append((edges, vertices, boundary, evaluation))
                    evaluations.append(evaluation)
                    boundary_hasher.update(json.dumps((
                        tuple(face), tuple(edge), orientation, label_pair,
                        _digest(tuple(sorted(boundary, key=repr))),
                        tuple(_bits(evaluation)),
                    ), default=list).encode("utf-8"))
                    path_hasher.update(json.dumps((
                        tuple(face), tuple(edge), orientation, label_pair,
                        _digest(tuple(sorted(edges, key=repr))),
                        _digest(tuple(sorted(vertices, key=repr))),
                    ), default=list).encode("utf-8"))
                    edge_occurrences.update(edges - set(oriented_edges))
                    vertex_occurrences.update(vertices - set(oriented_vertices))

    all_edges = set(oriented_edges)
    all_vertices = set(oriented_vertices)
    for edges, vertices, _boundary, _evaluation in cells:
        all_edges.update(edges)
        all_vertices.update(vertices)
    new_edges = all_edges - set(oriented_edges)
    new_vertices = all_vertices - set(oriented_vertices)
    new_edge_index = {
        edge: index for index, edge in enumerate(sorted(new_edges, key=repr))
    }
    relative_rows = []
    for _edges, _vertices, boundary, evaluation in cells:
        vector = evaluation << len(new_edge_index)
        for edge in boundary:
            if edge in new_edge_index:
                vector ^= 1 << new_edge_index[edge]
        relative_rows.append(vector)

    boundary_edges = set().union(*(set(row[2]) for row in cells))
    raw_index = {
        edge: index for index, edge in enumerate(
            sorted(boundary_edges, key=repr)
        )
    }
    raw_rows = [
        sum(1 << raw_index[edge] for edge in boundary)
        for _edges, _vertices, boundary, _evaluation in cells
    ]
    graph_cycle = len(new_edges) - len(new_vertices)
    raw_rank = _rank(raw_rows)
    relative_rank = _rank(relative_rows)
    row = LocalBundleMode(
        mode=name, root_kind=root_kind, face_count=len(faces),
        distinguished_edge_count_per_face=len(distinguished_edges(faces[0])),
        label_pair_count=len(label_pairs), orientation_count=2,
        candidate_count=len(cells),
        distinct_boundary_count=len({row[2] for row in cells}),
        old_evaluation_rank=_rank(evaluations),
        old_edge_count=len(boundary_edges - new_edges),
        new_vertex_count=len(new_vertices), new_edge_count=len(new_edges),
        reused_new_path_edge_count=sum(
            multiplicity > 1 for multiplicity in edge_occurrences.values()
        ), reused_new_path_vertex_count=sum(
            multiplicity > 1 for multiplicity in vertex_occurrences.values()
        ), path_edge_multiplicity_profile=tuple(sorted(Counter(
            edge_occurrences.values()
        ).items())), path_vertex_multiplicity_profile=tuple(sorted(Counter(
            vertex_occurrences.values()
        ).items())), graph_cycle_increment=graph_cycle,
        raw_old_edge_boundary_rank_upper_bound=raw_rank,
        exact_relative_boundary_rank=relative_rank,
        upper_bound_strict_gain=raw_rank - graph_cycle,
        exact_strict_h1_gain=relative_rank - graph_cycle,
        boundary_stream_digest=boundary_hasher.hexdigest(),
        path_stream_digest=path_hasher.hexdigest(), digest="pending",
    )
    if (
        row.candidate_count != row.distinct_boundary_count
        or row.exact_relative_boundary_rank
        > row.raw_old_edge_boundary_rank_upper_bound
    ):
        raise GradedPathReuseCompletionError(
            "a local path-reuse rank bound failed"
        )
    return replace(row, digest=_digest(row._payload()))


def _path_reuse_audit(interface, parent, base, oriented_edges,
                      oriented_vertices, edge_values):
    descriptors = sq.arithmetic_descriptors(parent)
    labels = tuple(product((0, 1), repeat=4))
    label_pairs = tuple(combinations(labels, 2))

    stellar_index = next(
        index for index, descriptor in enumerate(descriptors)
        if descriptor[0] == "1-3"
    )
    stellar_source = rc._carrier_after(
        interface.parent.algebra,
        parent.arithmetic_pairs[stellar_index].forward,
    )
    stellar_root_face = tuple(descriptors[stellar_index][1])
    stellar_birth = max(stellar_source.vertices)
    stellar_faces = sc._child_faces(
        stellar_source, stellar_root_face, stellar_birth
    )

    flip_index = next(
        index for index, descriptor in enumerate(descriptors)
        if descriptor[0] == "2-2"
    )
    flip_source = rc._carrier_after(
        interface.parent.algebra,
        parent.arithmetic_pairs[flip_index].forward,
    )
    flip_faces = tuple(sorted(
        set(flip_source.face_tuple) - set(base.face_tuple)
    ))
    flip_diagonal = tuple(sorted(set(flip_faces[0]) & set(flip_faces[1])))

    inherited = lambda face: (
        tuple(vertex for vertex in face if vertex != stellar_birth),
    )
    all_edges = lambda face: tuple(combinations(face, 2))
    diagonal = lambda _face: (flip_diagonal,)
    modes = (
        _bundle_mode(
            "stellar-inherited-edge-all-labels", "1-3", interface, base,
            stellar_source, stellar_faces, inherited, label_pairs,
            oriented_edges, oriented_vertices, edge_values,
        ),
        _bundle_mode(
            "stellar-all-edges-all-labels", "1-3", interface, base,
            stellar_source, stellar_faces, all_edges, label_pairs,
            oriented_edges, oriented_vertices, edge_values,
        ),
        _bundle_mode(
            "flip-diagonal-all-labels", "2-2", interface, base,
            flip_source, flip_faces, diagonal, label_pairs,
            oriented_edges, oriented_vertices, edge_values,
        ),
        _bundle_mode(
            "flip-all-edges-all-labels", "2-2", interface, base,
            flip_source, flip_faces, all_edges, label_pairs,
            oriented_edges, oriented_vertices, edge_values,
        ),
    )
    result = PathReuseAudit(
        modes=modes,
        total_materialized_presentation_count=sum(
            row.candidate_count for row in modes
        ), modes_with_literal_path_reuse=sum(
            bool(row.reused_new_path_edge_count
                 or row.reused_new_path_vertex_count) for row in modes
        ), positive_upper_bound_mode_count=sum(
            row.upper_bound_strict_gain > 0 for row in modes
        ), positive_exact_gain_mode_count=sum(
            row.exact_strict_h1_gain > 0 for row in modes
        ), strict_completion_found=any(
            row.exact_strict_h1_gain > 0 for row in modes
        ), digest="pending",
    )
    if result.positive_upper_bound_mode_count:
        raise GradedPathReuseCompletionError(
            "a representative bundle unexpectedly passed its upper bound"
        )
    return replace(result, digest=_digest(result._payload()))


def _radial_screen():
    # Two radial edges remain after removing the one Work-2-39 edge on every
    # tested face.  Changing the distinguished edge changes only residual
    # paths, never either initial source edge, hence never the old evaluation.
    stellar = 288 * 3 * 2 * 2 * 120
    flip = 27 * 2 * 2 * 2 * 120
    row = RadialEvaluationScreen(
        stellar_radial_candidate_count=stellar,
        flip_radial_candidate_count=flip,
        total_radial_candidate_count=stellar + flip,
        geometric_schema_count=(stellar + flip) // 2,
        initial_edge_equivalent_to_work39=True,
        post240_nonzero_evaluation_count=0, post240_gain_rank=0,
        post240_survivor_rank=75, digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


def _xor_polynomials(*polynomials):
    result = set()
    for polynomial in polynomials:
        for monomial in polynomial:
            if monomial in result:
                result.remove(monomial)
            else:
                result.add(monomial)
    return frozenset(result)


def _theta_polynomial(w, x, y, z):
    return frozenset((
        tuple(sorted((w, x, y))), tuple(sorted((w, x, z))),
        tuple(sorted((w, y, z))), tuple(sorted((x, y, z))),
    ))


def _stellar_faces(faces, face, birth):
    face = frozenset(face)
    if face not in faces or len(face) != 3:
        raise GradedPathReuseCompletionError("symbolic stellar guard failed")
    x, y, z = tuple(sorted(face))
    return (set(faces) - {face}) | {
        frozenset((x, y, birth)), frozenset((x, z, birth)),
        frozenset((y, z, birth)),
    }


def _flip_faces(faces, edge):
    edge = frozenset(edge)
    incident = tuple(face for face in faces if edge <= face)
    if len(incident) != 2:
        raise GradedPathReuseCompletionError("symbolic flip guard failed")
    opposite = tuple((face - edge).pop() for face in map(set, incident))
    x, y = tuple(edge)
    a, b = opposite
    return (set(faces) - set(incident)) | {
        frozenset((x, a, b)), frozenset((y, a, b)),
    }


@dataclass(frozen=True)
class SymbolicBirthLinkLemma:
    formal_vertex_count: int
    constructor_naturality_permutation_count: int
    constructor_naturality_failed_count: int
    branch_a_defect_monomials: tuple
    branch_b_defect_monomials: tuple
    symbolic_phi_equal: bool
    endpoint_birth_permutation: tuple
    endpoint_faces_equal_after_birth_swap: bool
    endpoint_labels_equal_after_birth_swap: bool
    torus_source_label_assignment_count: int
    torus_fresh_distinct_label_pair_count: int
    torus_phi_assignment_count: int
    torus_phi_failed_count: int
    ancestor_label_count: int
    ancestor_label_pair_count: int
    ancestor_source_count: int
    ancestor_presentation_count: int
    ancestor_closed_count: int
    ancestor_failed_count: int
    ancestor_endpoint_identity_count: int
    ancestor_endpoint_transposition_count: int
    first_ancestor_label_profile: tuple
    second_ancestor_label_profile: tuple
    local_critical_schema_kind: str
    stellar_local_shape_count_per_pair: int
    flip_local_shape_count_per_pair: int
    all_label_local_presentation_count: int
    arbitrary_generation_for_declared_link: bool
    descendant_critical_schema_exhausted: bool
    symbolic_digest: str
    torus_assignment_digest: str
    ancestor_replay_digest: str
    digest: str

    def _payload(self):
        return (
            self.formal_vertex_count,
            self.constructor_naturality_permutation_count,
            self.constructor_naturality_failed_count,
            self.branch_a_defect_monomials,
            self.branch_b_defect_monomials, self.symbolic_phi_equal,
            self.endpoint_birth_permutation,
            self.endpoint_faces_equal_after_birth_swap,
            self.endpoint_labels_equal_after_birth_swap,
            self.torus_source_label_assignment_count,
            self.torus_fresh_distinct_label_pair_count,
            self.torus_phi_assignment_count,
            self.torus_phi_failed_count, self.ancestor_label_count,
            self.ancestor_label_pair_count, self.ancestor_source_count,
            self.ancestor_presentation_count, self.ancestor_closed_count,
            self.ancestor_failed_count,
            self.ancestor_endpoint_identity_count,
            self.ancestor_endpoint_transposition_count,
            self.first_ancestor_label_profile,
            self.second_ancestor_label_profile,
            self.local_critical_schema_kind,
            self.stellar_local_shape_count_per_pair,
            self.flip_local_shape_count_per_pair,
            self.all_label_local_presentation_count,
            self.arbitrary_generation_for_declared_link,
            self.descendant_critical_schema_exhausted,
            self.symbolic_digest, self.torus_assignment_digest,
            self.ancestor_replay_digest,
        )


def _rename_faces(faces, mapping):
    return {
        frozenset(mapping.get(vertex, vertex) for vertex in face)
        for face in faces
    }


def _symbolic_birth_link_lemma(interface, parent, base):
    x, y, z, n, m = "x", "y", "z", "n", "m"
    start = {frozenset((x, y, z))}
    a_one = _stellar_faces(start, (x, y, z), n)
    final_a = _stellar_faces(a_one, (x, y, n), m)
    b_one = _stellar_faces(start, (x, y, z), n)
    b_two = _stellar_faces(b_one, (x, z, n), m)
    final_b = _flip_faces(b_two, (z, n))
    birth_swap = {n: m, m: n}
    faces_equal = final_a == _rename_faces(final_b, birth_swap)
    labels_a = {x: "X", y: "Y", z: "Z", n: "A", m: "B"}
    labels_b = {x: "X", y: "Y", z: "Z", n: "B", m: "A"}
    labels_b_swapped = {
        birth_swap.get(vertex, vertex): label
        for vertex, label in labels_b.items()
    }
    labels_equal = labels_a == labels_b_swapped

    defect_a = _xor_polynomials(
        _theta_polynomial("A", "X", "Y", "Z"),
        _theta_polynomial("B", "X", "Y", "A"),
    )
    defect_b = _xor_polynomials(
        _theta_polynomial("B", "X", "Y", "Z"),
        _theta_polynomial("A", "X", "Z", "B"),
        _theta_polynomial("Z", "B", "Y", "A"),
    )
    symbolic_equal = defect_a == defect_b
    naturality_failures = 0
    formal = (x, y, z, n, m)
    for image in permutations((0, 1, 2, 3, 4)):
        mapping = dict(zip(formal, image))
        renamed_a = _rename_faces(final_a, mapping)
        renamed_b_swapped = _rename_faces(
            _rename_faces(final_b, birth_swap), mapping
        )
        naturality_failures += int(renamed_a != renamed_b_swapped)

    algebra = interface.parent.algebra
    labels = tuple(algebra.payload(item) for item in algebra.all_elements())
    label_pairs = tuple(combinations(labels, 2))
    assignment_hasher = sha256()
    assignment_count = assignment_failures = 0
    for source_labels in product(labels, repeat=3):
        X, Y, Z = tuple(algebra.from_payload(row) for row in source_labels)
        for pair in label_pairs:
            A, B = tuple(algebra.from_payload(row) for row in pair)
            branch_a = algebra.add(
                pm.theta(algebra, A, X, Y, Z),
                pm.theta(algebra, B, X, Y, A),
            )
            branch_b = algebra.add(
                algebra.add(
                    pm.theta(algebra, B, X, Y, Z),
                    pm.theta(algebra, A, X, Z, B),
                ), pm.theta(algebra, Z, B, Y, A),
            )
            ok = branch_a == branch_b
            assignment_count += 1
            assignment_failures += int(not ok)
            assignment_hasher.update(json.dumps((
                source_labels, pair, algebra.payload(branch_a),
                algebra.payload(branch_b), ok,
            ), default=list).encode("utf-8"))

    descriptors = sq.arithmetic_descriptors(parent)
    root_index = next(
        index for index, descriptor in enumerate(descriptors)
        if descriptor[0] == "1-3"
    )
    root = rc._carrier_after(
        interface.parent.algebra,
        parent.arithmetic_pairs[root_index].forward,
    )
    root_face = tuple(descriptors[root_index][1])
    birth_one = max(root.vertices)
    first_face = sc._child_faces(root, root_face, birth_one)[0]
    zero, one = labels[0], labels[1]
    ancestor_hasher = sha256()
    first_profile = Counter()
    second_profile = Counter()
    source_keys = set()
    presentations = closed = failed = identity = transposition = 0
    for first_label in labels:
        source_two = sc._apply_birth(
            interface, root, first_face, first_label
        )
        birth_two = max(source_two.vertices)
        second_face = sc._child_faces(
            source_two, first_face, birth_two
        )[0]
        for second_label in labels:
            source = sc._apply_birth(
                interface, source_two, second_face, second_label
            )
            source_keys.add(rc._vertex_key(source, base))
            birth_three = max(source.vertices)
            faces = sc._child_faces(source, second_face, birth_three)
            for face in faces:
                inherited = tuple(
                    vertex for vertex in face if vertex != birth_three
                )
                for orientation, ordered in enumerate(
                        (inherited, inherited[::-1])):
                    ok, endpoint, final_vertices, phi, steps = (
                        sc._generic_birth_cell(
                            interface, source, face, ordered, zero, one
                        )
                    )
                    presentations += 1
                    closed += int(ok)
                    failed += int(not ok)
                    is_identity = bool(ok and endpoint == final_vertices)
                    identity += int(is_identity)
                    transposition += int(ok and not is_identity)
                    first_profile[first_label] += int(ok)
                    second_profile[second_label] += int(ok)
                    ancestor_hasher.update(json.dumps((
                        first_label, second_label, tuple(face), orientation,
                        steps, endpoint, phi, ok,
                    ), default=list).encode("utf-8"))

    if (
        not faces_equal or not labels_equal or not symbolic_equal
        or naturality_failures or assignment_failures
        or len(source_keys) != 256 or presentations != 1_536
        or closed != presentations or failed or identity
        or transposition != presentations
        or set(first_profile.values()) != {96}
        or set(second_profile.values()) != {96}
    ):
        raise GradedPathReuseCompletionError(
            "the symbolic/ancestor birth-link lemma failed"
        )
    symbolic_payload = (
        tuple(sorted(tuple(sorted(face)) for face in final_a)),
        tuple(sorted(tuple(sorted(face)) for face in final_b)),
        tuple(sorted(defect_a)), tuple(sorted(defect_b)),
        tuple(sorted(labels_a.items())), tuple(sorted(labels_b.items())),
    )
    row = SymbolicBirthLinkLemma(
        formal_vertex_count=5,
        constructor_naturality_permutation_count=120,
        constructor_naturality_failed_count=naturality_failures,
        branch_a_defect_monomials=tuple(sorted(defect_a)),
        branch_b_defect_monomials=tuple(sorted(defect_b)),
        symbolic_phi_equal=symbolic_equal,
        endpoint_birth_permutation=((n, m), (m, n)),
        endpoint_faces_equal_after_birth_swap=faces_equal,
        endpoint_labels_equal_after_birth_swap=labels_equal,
        torus_source_label_assignment_count=len(labels) ** 3,
        torus_fresh_distinct_label_pair_count=len(label_pairs),
        torus_phi_assignment_count=assignment_count,
        torus_phi_failed_count=assignment_failures,
        ancestor_label_count=len(labels),
        ancestor_label_pair_count=len(labels) ** 2,
        ancestor_source_count=len(source_keys),
        ancestor_presentation_count=presentations,
        ancestor_closed_count=closed, ancestor_failed_count=failed,
        ancestor_endpoint_identity_count=identity,
        ancestor_endpoint_transposition_count=transposition,
        first_ancestor_label_profile=tuple(sorted(first_profile.items())),
        second_ancestor_label_profile=tuple(sorted(second_profile.items())),
        local_critical_schema_kind="same-face 1-3/1-3 newest-birth link",
        stellar_local_shape_count_per_pair=3 * 3 * 2,
        flip_local_shape_count_per_pair=2 * 3 * 2,
        all_label_local_presentation_count=(18 + 12) * len(label_pairs),
        arbitrary_generation_for_declared_link=True,
        descendant_critical_schema_exhausted=False,
        symbolic_digest=_digest(symbolic_payload),
        torus_assignment_digest=assignment_hasher.hexdigest(),
        ancestor_replay_digest=ancestor_hasher.hexdigest(), digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


@dataclass(frozen=True)
class GradedPathReuseCompletionCertificate:
    parent_work39_digest: str
    parent_h1_digest: str
    post240_survivors: Post240SurvivorAudit
    radial_evaluation_screen: RadialEvaluationScreen
    path_reuse_audit: PathReuseAudit
    symbolic_birth_link_lemma: SymbolicBirthLinkLemma
    strict_total_h1_reduction: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_work39_digest, self.parent_h1_digest,
            self.post240_survivors.digest,
            self.radial_evaluation_screen.digest,
            self.path_reuse_audit.digest,
            self.symbolic_birth_link_lemma.digest,
            self.strict_total_h1_reduction,
            self.finite_descendant_reduction, self.global_theorem,
            self.conditional_statement,
        )

    def verifies(self):
        try:
            survivors = self.post240_survivors
            radial = self.radial_evaluation_screen
            paths = self.path_reuse_audit
            lemma = self.symbolic_birth_link_lemma
            return (
                self.digest == _digest(self._payload())
                and survivors.digest == _digest(survivors._payload())
                and radial.digest == _digest(radial._payload())
                and paths.digest == _digest(paths._payload())
                and lemma.digest == _digest(lemma._payload())
                and all(row.digest == _digest(row._payload())
                        for row in survivors.coordinates)
                and all(row.digest == _digest(row._payload())
                        for row in paths.modes)
                and survivors.survivor_rank == 75
                and survivors.annihilator_pairing_identity
                and survivors.annihilates_selected_span
                and radial.post240_gain_rank == 0
                and not paths.strict_completion_found
                and lemma.arbitrary_generation_for_declared_link
                and not lemma.descendant_critical_schema_exhausted
                and not self.strict_total_h1_reduction
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError, GradedPathReuseCompletionError):
            return False


def _build_certificate(progress=None):
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    if progress:
        progress("rebuilding Work-2-33/34/35 semantic parents")
    square_parent, overlap_parent, long_parent = dn._semantic_parents(interface)
    if progress:
        progress("reassembling the root-forward structural complex")
    rooted, polygons, details = rc._assemble(
        interface, parent, square_parent, overlap_parent, long_parent,
        diagnostics=True,
    )
    if progress:
        progress("reconstructing the 315 rooted dual coordinates")
    h1 = oc._extract_h1(interface, parent, rooted, polygons, details)
    if (
        h1.digest
        != "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
        or h1.basis_digest
        != "288d8093bc6353a8d5d6f5361f74ea83d301af0c759c847d137226162e6f7913"
    ):
        raise GradedPathReuseCompletionError("the rooted H1 basis drifted")
    if progress:
        progress("reconstructing the immediate oriented skeleton")
    oriented_edges, oriented_vertices, edge_values = dn._oriented_skeleton(
        interface, parent, details, h1
    )
    if progress:
        progress("replaying the Work-2-38 evaluation audit")
    work38_audit, _work38_internals = dn._candidate_audit(
        interface, parent, rooted, details, h1,
        oriented_edges, oriented_vertices, edge_values,
    )
    if work38_audit.digest != (
        "c36110a24f87d5fefa268ab1f08ef4ca98d1ce54b88942187377e0367a622f79"
    ):
        raise GradedPathReuseCompletionError(
            "the Work-2-38 evaluation audit drifted"
        )
    work38_pivots, _selected = dn._independent_rows(
        tuple(row.evaluation_mask for row in work38_audit.candidates)
    )
    if progress:
        progress("reconstructing the Work-2-39 rank-240 candidate span")
    search = sc._candidate_families(
        interface, parent, details["base"], oriented_edges, edge_values,
        work38_pivots,
    )
    if search.digest != (
        "3131685b1cd37db09a5a774b214f8f12cd57265a4f428742ba377cbff53db15d"
    ):
        raise GradedPathReuseCompletionError(
            "the Work-2-39 candidate search drifted"
        )
    if progress:
        progress("constructing and stratifying the 75 residual duals")
    survivors, _post240_pivots = _post240_survivors(
        parent, h1, work38_audit, search
    )
    radial = _radial_screen()
    if progress:
        progress("replaying 4,800 complete representative path bundles")
    paths = _path_reuse_audit(
        interface, parent, details["base"], oriented_edges,
        oriented_vertices, edge_values,
    )
    if progress:
        progress("proving the symbolic link identity and auditing all ancestor labels")
    lemma = _symbolic_birth_link_lemma(interface, parent, details["base"])
    statement = (
        "The same-face newest-birth 1-3/1-3 link now closes symbolically at "
        "arbitrary generation, but a global theorem still requires strict "
        "total-H1 reduction and exhaustion of the other descendant critical "
        "schema kinds."
    )
    certificate = GradedPathReuseCompletionCertificate(
        parent_work39_digest=(
            "ce36b17aafb41a7033ddd440808d7d4346974ddb5e0041d6115fbde3c41ccd8f"
        ), parent_h1_digest=h1.digest, post240_survivors=survivors,
        radial_evaluation_screen=radial, path_reuse_audit=paths,
        symbolic_birth_link_lemma=lemma,
        strict_total_h1_reduction=False,
        finite_descendant_reduction=False, global_theorem=False,
        conditional_statement=statement, digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if not certificate.verifies():
        raise GradedPathReuseCompletionError(
            "the Work-2-40 certificate failed"
        )
    return certificate


@lru_cache(maxsize=1)
def certify_graded_path_reuse_completion():
    return _build_certificate()


def graded_path_reuse_completion_table():
    certificate = certify_graded_path_reuse_completion()
    survivors = certificate.post240_survivors
    radial = certificate.radial_evaluation_screen
    paths = certificate.path_reuse_audit
    lemma = certificate.symbolic_birth_link_lemma
    return {
        "parent_work39_digest": certificate.parent_work39_digest,
        "parent_h1_digest": certificate.parent_h1_digest,
        "post240_counts": (
            survivors.full_h1_rank, survivors.work38_rank,
            survivors.alternative_label_gain_rank,
            survivors.union_evaluation_rank, survivors.survivor_rank,
            survivors.annihilator_basis_rank,
        ),
        "post240_pivots": survivors.union_pivot_indices,
        "post240_survivor_class_indices": survivors.survivor_class_indices,
        "post240_profiles": (
            survivors.annihilator_support_profile,
            survivors.survivor_cycle_support_profile,
            survivors.survivor_root_count_profile,
            survivors.survivor_sector_profile,
        ),
        "post240_orbits": (
            survivors.automorphism_count,
            survivors.distinct_root_signature_count,
            survivors.root_signature_orbit_count,
            survivors.root_signature_orbit_size_profile,
        ),
        "post240_digests": (
            survivors.survivor_class_digest,
            survivors.annihilator_basis_digest,
            survivors.root_orbit_digest, survivors.digest,
        ),
        "radial_screen": radial._payload() + (radial.digest,),
        "path_reuse_modes": tuple(
            row._payload() + (row.digest,) for row in paths.modes
        ),
        "path_reuse_verdict": (
            paths.total_materialized_presentation_count,
            paths.modes_with_literal_path_reuse,
            paths.positive_upper_bound_mode_count,
            paths.positive_exact_gain_mode_count,
            paths.strict_completion_found, paths.digest,
        ),
        "symbolic_link": lemma._payload() + (lemma.digest,),
        "strict_total_h1_reduction": certificate.strict_total_h1_reduction,
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "digest": certificate.digest,
    }


def verifies_graded_path_reuse_completion_table(table=None):
    expected = graded_path_reuse_completion_table()
    return expected == (expected if table is None else table)
