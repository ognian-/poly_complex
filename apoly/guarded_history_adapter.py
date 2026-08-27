"""Work 145: a narrow guarded-history adapter across two lineages.

The frozen Work2 branch contributes only three sealed aggregate relation
projections.  Its large witness rows were generated in memory and were not
serialized, so this module neither imports nor executes any Work2 Python.
Optional provenance replay reads pinned Git blobs directly and parses the
three canonical theorem-ledger records.

The current integral lineage contributes a much smaller object: both exact
length-two v4 histories from ``K0`` to ``G(empty)``.  Those four occurrences
are reconstructed freshly.  Literal lineage identity and equality after
forgetting only ``semantic_name`` are recorded separately.  A one-object
carrier projection collapses the four operation states, but supplies neither
an inverse metric section nor a two-cell filling the parallel histories.

This is an evidence adapter, not an ontology merger.  In particular the
``F2^4/XOR`` and ``Z^3/addition`` coefficients, Work2 torus and v4 tetrahedral
carriers, and their move languages remain disjoint until an explicit arrow is
constructed.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import subprocess
from typing import Callable

from . import carrier_metric_controls as cm
from . import face_word_generator_screen as f
from . import post_audit4_contracts as pc
from . import representation_distortion as rd
from . import shielded_relabel_promotion as s


__all__ = [
    "WORK145_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "CoefficientTag",
    "FrozenGitBlobPin", "CurrentSourcePin", "FrozenAncestry",
    "FrozenLedgerClaim", "ResidualJoinProjection",
    "GuardedInverseProjection", "CompatibleChoiceProjection",
    "SnapshotRef", "V4OccurrenceStep", "V4GroundHistory",
    "CarrierOperationDiamond", "AbsentArrow", "AdapterPolicy",
    "Work145GuardedHistoryAdapterReport",
    "build_work145_guarded_history_adapter_report",
    "verify_work145_guarded_history_adapter_report", "focused_attacks",
    "self_check",
]


WORK145_IDENTIFIER = "Coh_poly/work145-guarded-history-adapter/v1"
FROZEN_COMMIT = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
FROZEN_SOURCE_REF = "origin/main"
CURRENT_AUDIT_ANCHOR = "ec8e8447f47e54efe0d000b2a81c4a746bb88e71"
COMMON_ANCESTOR = "49d0fb7b9d5bbc2ebd1d881386c6fbb46560f143"

# Frozen after the final formal compile and executable self-check.
EXPECTED_REPORT_DIGEST = (
    "3e4628e8cb47c85386a00143ae0ef921c1baa0785ac771771c98d1be1bc57817"
)


class CoefficientTag(str, Enum):
    WORK2_XOR = "F2^4/XOR"
    V4_FACE_WORD = "Z^3/addition"


_FROZEN_BLOB_ROWS: tuple[tuple[str, str, int, str], ...] = (
    (
        "theorem-ledger.json",
        "bf362aa97453202d15fccde96f13134c53c96ce1",
        490253,
        "c7a3d962ee71d776f872564a2a262f898fb8887e048d5f94027d096c0c7c8be7",
    ),
    (
        "apoly/graded_residual_orbit_completion.py",
        "676a63122f98d5f08b72a5279975ea679a17aac6",
        42135,
        "cad66ab868e3b04826cffcfbaec0b795b800e1a6d4cc480254114f125bddfcd7",
    ),
    (
        "work2-41.md",
        "018f12f3a0202ef7a213533729f9ececcb745de0",
        17139,
        "408e16e4a1233ae6ee080fb2a0a8150f3939d4a46d96b0bbc73458881f8b2cda",
    ),
    (
        "experiments/review240_probe.py",
        "e375157c84287baac5c0d83f7981dddc66a5d741",
        11750,
        "0883ad05c15ab695d83d89657702b9c755b2308032bc0de6b59807fbe5d8f8d8",
    ),
    (
        "apoly/graded_inverse_law_tietze.py",
        "bbe073a2707c81c6a064865e7028acea8397d0f2",
        35652,
        "6d84f27c6ded6d4cb676a51530ac1ad52cc4bcf7a349566e2ab5840a6aaa4499",
    ),
    (
        "work2-46.md",
        "e58669494fde4b8712d5b6abf6ab9c5ccaee4a82",
        19554,
        "5e470d9e0b9bb646aff971ad7fb57d3211e3f9da9cdd3a13a74e5bf9a1e558cf",
    ),
    (
        "experiments/review245_probe.py",
        "193204a6fc0c0dd4511f5f1e3f775f1bc0379e9b",
        3213,
        "649b109e38b637c34dbb9c308d16954ef7592b47f59c7494a7f5e68d79deb0a1",
    ),
    (
        "apoly/graded_endpoint_gap_completion.py",
        "8864601d3a21561ba51c2bb220964cd80e0ee377",
        43157,
        "b7d4126b7dbb69bb03e40cb0a0f4b66973e8fda0dd99d0754362a4429fdcfb89",
    ),
    (
        "work2-50.md",
        "3cec83a0465f2373d7666befe2341aabcd445441",
        19664,
        "a60415bc2a6cb4e6fa2076b8fba150bab4af8de4a66a8b2a33e29bf4fd5cbbc5",
    ),
    (
        "experiments/review249_probe.py",
        "46e66d39641acf0686000222b01d8ecf78476d86",
        4275,
        "dad87dbb791dfb08bb68a0699853e01d1192db1d21c11dc7e58fd19b57b80ca9",
    ),
)


_CURRENT_SOURCE_ROWS: tuple[tuple[str, str, str], ...] = (
    (
        "apoly/face_word_generator_screen.py",
        "3c7bc700766257d7ae7cca59cbcd23df3b0a3464",
        "4f0bc621503cd9ea76c0565cc4bfccff618a75933a5d541f468d3c68622e80e8",
    ),
    (
        "apoly/shielded_relabel_promotion.py",
        "8ff0ed8031db20123dc4496e528395d656af1df5",
        "a9df1b5c3288ea85efc2d86644dd7fbf6543710d83bc684e309709c9df1589d8",
    ),
    (
        "apoly/carrier_metric_controls.py",
        "0ac815e1a10efd8a547a6dfc7f251da86e316af0",
        "e949f5a7408b15251f2312ae719e4c1ae041f122ebe8accd058b37faa9cdb8d8",
    ),
    (
        "apoly/representation_distortion.py",
        "41a56c95ef0e0ecebf626b72d23a479d0ce4757d",
        "f0bc351919b2b12de7ec57fde31e241572cc124f67214c221b357be250c6ca6f",
    ),
    (
        "env-lean/EnvLean/GuardedHistoryAdapter.lean",
        "working-tree/formal-source",
        "0159b00e54e1b4280f54078f33653cc87dcfe4bb8fb61f75e4ebdd5aefedba81",
    ),
)


_LEDGER_ROWS: tuple[
    tuple[str, str, str, tuple[str, ...]], ...
] = (
    (
        "homology.graded-residual-orbit-completion",
        "computed",
        "fe360c4c65ae3708242415111d67d5c301272e6218722eb6fd4e60fd7f1d445d",
        (
            "apoly/graded_residual_orbit_completion.py",
            "experiments/exp240_graded_residual_orbit_completion.py",
            "experiments/review240_probe.py",
            "work2-41.md",
        ),
    ),
    (
        "topology.graded-inverse-law-simple-connectivity",
        "proved",
        "9eef2bc7834e8b494c45e4670d061c94ca24bcc24a4ac1c2ebdb01229578a5a1",
        (
            "apoly/graded_inverse_law_tietze.py",
            "experiments/exp245_graded_inverse_law_tietze.py",
            "experiments/review245_probe.py",
            "work2-46.md",
        ),
    ),
    (
        "coherence.graded-endpoint-gap-completion",
        "computed",
        "a5c6d512ee1ecb42889c65c522138f099a0cebb7f2f7c2e424239bb0bf57292d",
        (
            "apoly/graded_endpoint_gap_completion.py",
            "experiments/exp249_graded_endpoint_gap_completion.py",
            "experiments/review249_probe.py",
            "work2-50.md",
        ),
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _typed(value: object) -> object:
    if value is None:
        return ["none"]
    if type(value) is bool:
        return ["bool", value]
    if type(value) is int:
        return ["int", str(value)]
    if type(value) is str:
        return ["str", value]
    if isinstance(value, Enum):
        return [
            "enum", f"{type(value).__module__}.{type(value).__qualname__}",
            _typed(value.value),
        ]
    if is_dataclass(value):
        return [
            "dataclass", f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))]
             for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    raise TypeError(f"unsupported canonical adapter payload: {type(value)!r}")


def _sha256(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _typed(value), sort_keys=True, separators=(",", ":"), ensure_ascii=False,
    ).encode("utf-8")).hexdigest()


def _seal(value: object) -> object:
    provisional = replace(value, digest="")
    return replace(provisional, digest=_sha256(provisional))


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _seal_valid(value: object, expected: type) -> bool:
    return (
        type(value) is expected and _is_sha256(value.digest)
        and value.digest == _sha256(replace(value, digest=""))
    )


def _sealed_tree(value: object) -> bool:
    if is_dataclass(value):
        return (
            hasattr(value, "digest") and _seal_valid(value, type(value))
            and all(
                field.name == "digest" or _sealed_tree(getattr(value, field.name))
                for field in fields(value)
            )
        )
    if type(value) is tuple:
        return all(_sealed_tree(item) for item in value)
    return True


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RuntimeError, subprocess.SubprocessError, TypeError, ValueError,
    ):
        return False


def _canonical_ledger_digest(record: object) -> str:
    return hashlib.sha256(json.dumps(
        record, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
    ).encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class FrozenGitBlobPin:
    path: str
    blob_oid: str
    byte_count: int
    sha256: str
    digest: str


@dataclass(frozen=True, slots=True)
class CurrentSourcePin:
    path: str
    blob_oid: str
    sha256: str
    digest: str


@dataclass(frozen=True, slots=True)
class FrozenAncestry:
    frozen_commit: str
    frozen_source_ref: str
    current_audit_anchor: str
    common_ancestor: str
    frozen_commits_after_ancestor: int
    current_commits_after_ancestor: int
    frozen_blob_count: int
    frozen_checkout_performed: bool
    frozen_modules_imported: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FrozenLedgerClaim:
    claim_identifier: str
    status: str
    canonical_record_sha256: str
    evidence_paths: tuple[str, ...]
    coefficient_tag: CoefficientTag
    record_parsed_only_in_replay_mode: bool
    work2_reexecuted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ResidualJoinProjection:
    claim_digest: str
    coefficient_tag: CoefficientTag
    certificate_digest: str
    parent_work40_digest: str
    parent_h1_digest: str
    basis_cycle_count: int
    directed_join_count: int
    unresolved_cycle_count: int
    accepted_cycle_length_profile: tuple[tuple[int, int], ...]
    branch_depth_profile: tuple[tuple[tuple[int, int], int], ...]
    peak_profile: tuple[tuple[str, int], ...]
    post240_rank: int
    post240_resolved_rank: int
    post240_unresolved_rank: int
    root_signature_orbit_count: int
    covered_orbit_count: int
    uncovered_orbit_count: int
    old_vertex_count: int
    old_edge_count: int
    graph_cycle_rank: int
    boundary_rank_before: int
    boundary_rank_after: int
    h1_rank_before: int
    h1_rank_after: int
    new_vertex_count: int
    new_edge_count: int
    c2_before: int
    c2_after: int
    boundary_kernel_rank: int
    retained_c3_count: int
    h2_rank: int
    h3_rank: int
    boundary_stream_digest: str
    witness_stream_digest: str
    audit_digest: str
    row_field_schema: tuple[str, ...]
    bulk_rows_serialized: bool
    finite_h1_killed: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    digest: str


@dataclass(frozen=True, slots=True)
class GuardedInverseProjection:
    claim_digest: str
    coefficient_tag: CoefficientTag
    certificate_digest: str
    parent_work45_digest: str
    parent_h1_digest: str
    inverse_registry_digest: str
    rooted_vertex_count: int
    rooted_edge_count: int
    spanning_tree_edge_count: int
    generator_count: int
    old_polygon_count: int
    inverse_bigon_count: int
    total_relator_count: int
    old_word_length_profile: tuple[tuple[int, int], ...]
    inverse_word_length_profile: tuple[tuple[int, int], ...]
    evaluation_support_size_profile: tuple[tuple[int, int], ...]
    selected_evaluation_rank: int
    singleton_pivot_count: int
    two_generator_pivot_count: int
    old_pivot_count: int
    inverse_pivot_count: int
    surviving_generator_count: int
    surviving_relator_count: int
    inverse_pair_count: int
    exact_local_star_type_count: int
    type_multiplicity_profile: tuple[tuple[int, int], ...]
    selected_local_star_type_count: int
    selected_type_multiplicity_profile: tuple[tuple[int, int], ...]
    torus_image_check_count: int
    selected_composable_count: int
    selected_exact_reverse_count: int
    selected_equal_defect_count: int
    selected_zero_total_defect_count: int
    old_word_stream_digest: str
    inverse_word_stream_digest: str
    full_word_stream_digest: str
    tietze_trace_digest: str
    reduced_presentation_digest: str
    tietze_audit_digest: str
    pair_type_stream_digest: str
    torus_closure_stream_digest: str
    local_audit_digest: str
    selected_pair_row_schema: tuple[str, ...]
    bulk_rows_serialized: bool
    finite_named_torus_pi1_trivial: bool
    arbitrary_descendant_simple_connectivity: bool
    global_theorem: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CompatibleChoiceProjection:
    claim_digest: str
    coefficient_tag: CoefficientTag
    certificate_digest: str
    parent_work49_digest: str
    selected_slide_miss_count: int
    alternate_nonunit_slide_count: int
    unit_slide_count: int
    bounded_slide_miss_count: int
    transported_child_descriptor_count: int
    alternate_tier_depth_profile: tuple[tuple[str, tuple[int, int], int], ...]
    open_frame_count: int
    selected_carrier_equal_count: int
    selected_phi_equal_count: int
    selected_defect_equal_count: int
    common_extension_count: int
    exact_support_extension_count: int
    connector_depth_profile: tuple[tuple[tuple[int, int], int], ...]
    endpoint_map_count: int
    identity_endpoint_map_count: int
    nonidentity_endpoint_map_count: int
    complete_paths_per_frame: int
    complete_path_count: int
    critical_shape_profile: tuple[tuple[str, int], ...]
    productive_bucket_count: int
    coherent_three_cell_count: int
    coherent_cube_count: int
    graph_vertex_count: int
    old_disjoint_edge_count: int
    new_history_edge_count: int
    graph_component_count: int
    generation_two_vertex_count: int
    generation_two_reaching_count: int
    generation_two_remaining_count: int
    alternate_search_visit_count: int
    connector_search_visit_count: int
    alternate_slide_stream_digest: str
    connector_stream_digest: str
    schema_stream_digest: str
    alternate_row_field_schema: tuple[str, ...]
    connector_row_field_schema: tuple[str, ...]
    bulk_rows_serialized: bool
    move_slide_saturation: bool
    endpoint_gap_saturation: bool
    all_593_survivors_reduced: bool
    critical_boundaries_closed: bool
    critical_triple_coherence: bool
    compatible_choice_lemma: bool
    arbitrary_descendant_locality: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SnapshotRef:
    typed_snapshot_digest: str
    intrinsic_snapshot_digest: str
    structure_without_name_digest: str
    carrier_semantic_structure_digest: str
    semantic_name: str
    digest: str


@dataclass(frozen=True, slots=True)
class V4OccurrenceStep:
    path_index: int
    step_index: int
    coefficient_tag: CoefficientTag
    generator_identifier: str
    source_bits: tuple[int, int, int, int]
    target_bits: tuple[int, int, int, int]
    column_kind: str
    face_word_column: tuple[int, int, int]
    direction: str
    variant: str
    center: int
    occurrence_identifier: str
    schema_digest: str
    composed_occurrence_digest: str
    fresh_occurrence_digest: str
    structure_without_name_digest: str
    composed_source: SnapshotRef
    composed_target: SnapshotRef
    fresh_source: SnapshotRef
    fresh_target: SnapshotRef
    incident_face_ids: tuple[int, int, int]
    link_cycle: tuple[int, int, int]
    collar_edges: tuple[tuple[int, int], tuple[int, int], tuple[int, int]]
    neighbor_bits: tuple[int, int, int]
    complement_face_ids: tuple[int, ...]
    complement_digest: str
    topology_digest: str
    common_carrier_digest: str
    changed_decoration_codes: tuple[int, ...]
    source_phi_srepr: str
    target_phi_srepr: str
    carrier_equal: bool
    oriented_tetrahedra_equal: bool
    boundary_chain_equal: bool
    exact_inverse_replay: bool
    uses_requested_target: bool
    uses_phi_oracle: bool
    literal_occurrence_equal_to_fresh: bool
    structural_occurrence_equal_to_fresh: bool
    digest: str


@dataclass(frozen=True, slots=True)
class V4GroundHistory:
    identifier: str
    path_index: int
    coefficient_tag: CoefficientTag
    state_bits: tuple[tuple[int, int, int, int], ...]
    generator_identifiers: tuple[str, str]
    steps: tuple[V4OccurrenceStep, V4OccurrenceStep]
    source: SnapshotRef
    intermediate: SnapshotRef
    sink: SnapshotRef
    total_face_word: tuple[int, int, int]
    target_face_word: tuple[int, int, int]
    path_length: int
    composable: bool
    reaches_target_bits: bool
    every_step_carrier_equal: bool
    every_step_phi_equal: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CarrierOperationDiamond:
    identifier: str
    coefficient_tag: CoefficientTag
    state_bits: tuple[tuple[int, int, int, int], ...]
    forward_edges: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...]
    typed_reverse_edge_count: int
    length_two_path_count: int
    operation_distance_source_to_sink: int
    undirected_operation_diameter: int
    declared_two_cell_count: int
    open_parallel_boundary_candidate_count: int
    constant_carrier_object_count: int
    identified_unordered_state_pair_count: int
    maximum_state_fiber_diameter: int
    contracted_forward_edge_count: int
    carrier_distance_source_to_sink: int
    inverse_metric_section_exists: bool
    positive_colipschitz_lower_bound_exists: bool
    safe_shared_endpoint_state_count: int
    safe_shared_operation_occurrence_count: int
    composed_fresh_literal_match_count: int
    composed_fresh_structural_match_count: int
    lineage_name_mismatch_count: int
    canonical_target_literal_equal_to_composed_sink: bool
    canonical_target_structural_equal_to_composed_sink: bool
    work142_report_digest: str
    work142_operation_comparison_digest: str
    work143_report_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class AbsentArrow:
    source: str
    target: str
    missing_evidence: str
    digest: str


@dataclass(frozen=True, slots=True)
class AdapterPolicy:
    identifier: str
    relation_valued_work2: bool
    function_valued_work2: bool
    work2_bulk_rows_serialized: bool
    work2_reexecuted: bool
    frozen_sources_read_by_default: bool
    current_v4_occurrences_materialized: bool
    coefficient_tags_merged: bool
    carrier_ontologies_merged: bool
    equality_levels: tuple[str, ...]
    precise_absent_arrows: tuple[AbsentArrow, ...]
    declared_native_two_cells: int
    declared_native_three_cells: int
    retained_nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class Work145GuardedHistoryAdapterReport:
    identifier: str
    ancestry: FrozenAncestry
    frozen_blob_pins: tuple[FrozenGitBlobPin, ...]
    current_source_pins: tuple[CurrentSourcePin, ...]
    ledger_claims: tuple[FrozenLedgerClaim, ...]
    residual_joins: ResidualJoinProjection
    guarded_inverse: GuardedInverseProjection
    compatible_choice: CompatibleChoiceProjection
    v4_histories: tuple[V4GroundHistory, V4GroundHistory]
    operation_diamond: CarrierOperationDiamond
    policy: AdapterPolicy
    focused_attack_count: int
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _frozen_blob_pins() -> tuple[FrozenGitBlobPin, ...]:
    return tuple(_seal(FrozenGitBlobPin(*row, "")) for row in _FROZEN_BLOB_ROWS)


def _current_source_pins() -> tuple[CurrentSourcePin, ...]:
    return tuple(_seal(CurrentSourcePin(*row, "")) for row in _CURRENT_SOURCE_ROWS)


def _ancestry() -> FrozenAncestry:
    return _seal(FrozenAncestry(
        FROZEN_COMMIT, FROZEN_SOURCE_REF, CURRENT_AUDIT_ANCHOR,
        COMMON_ANCESTOR, 50, 49, len(_FROZEN_BLOB_ROWS), False, False, "",
    ))


def _ledger_claims() -> tuple[FrozenLedgerClaim, ...]:
    return tuple(_seal(FrozenLedgerClaim(
        identifier, status, record_digest, evidence,
        CoefficientTag.WORK2_XOR, True, False, "",
    )) for identifier, status, record_digest, evidence in _LEDGER_ROWS)


def _residual_projection(claim: FrozenLedgerClaim) -> ResidualJoinProjection:
    return _seal(ResidualJoinProjection(
        claim.digest,
        CoefficientTag.WORK2_XOR,
        "fcf260812231846f8db54fb402e2ea71e4492e2c2cf4ced33b65f792322b2003",
        "c3bf1d8a5f4bc0b24e8065ada188d7c59a7199cddaafd8b0173460351de47cc7",
        "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80",
        315, 267, 48, ((4, 267),), (((3, 1), 267),),
        (("1-3/2-2", 256), ("2-2/2-2", 11)),
        75, 42, 33, 44, 25, 19,
        61786, 143982, 82197, 81882, 82149, 315, 48,
        0, 0, 199413, 199680, 117531, 117531, 0, 0,
        "90fe9ff4eeb12978a2355b7fcce49cf15dcbb2d7f649ef92e5593dbd06fb8ebe",
        "df6a72ab7ef881fd50506f70269a6b020ae68f1c03306149ba1991c293cc8991",
        "9411ef95b7e70ae5eb6c6a259a647051331e0c834f7acfa4d9afeefad111268e",
        (
            "index", "class_index", "residual_position", "cycle_length",
            "branch_depths", "branch_edge_indices", "peak_kind",
            "source_digest", "endpoint_digest", "total_defect",
            "evaluation_support", "root_indices", "root_kind_profile",
            "sector", "residual_root_orbit_digest",
            "existing_skeleton_only", "nonempty_branches",
            "distinct_initial_moves", "equal_endpoint",
            "equal_total_defect", "boundary_equals_basis_cycle", "digest",
        ),
        False, False, False, False, "",
    ))


def _inverse_projection(claim: FrozenLedgerClaim) -> GuardedInverseProjection:
    return _seal(GuardedInverseProjection(
        claim.digest,
        CoefficientTag.WORK2_XOR,
        "f78ebbf8359d33e1d07754464e5331ebd8bd8634de68145898189950b93fec35",
        "dfe37a054fe81be7e4c62431e69815926590119fbb3aa92990dcb688fa323425",
        "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80",
        "571856d575071177868086ebd9d7ce31302207385118ba25aa8ff6de284a7785",
        60922, 142803, 60921, 81882, 90846, 315, 91161,
        ((1, 900), (2, 12732), (3, 42510), (4, 19986), (5, 13463), (6, 1255)),
        ((1, 279), (2, 36)), ((1, 279), (3, 36)), 315,
        49212, 32670, 81567, 315, 0, 0,
        16956, 16119, ((1, 16092), (32, 27)), 284,
        ((1, 283), (32, 1)), 1740852, 315, 315, 315, 315,
        "d94ef2478862a0c11b51ce013ffaa4070127be91346af1632f15f5e2fc0f38a1",
        "f39d6463ed2ca2ce457b86078b0377412e3b10a530a259677913b604ad95c125",
        "5f5d926a346f146e4c201c53ab172477942e5440ebf40a07ef790b58a121c3c2",
        "5e8a76f2014ee72035d170f324166ad32a019df55d6ff026293a136c237eaaf6",
        "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
        "109e5c7fdf50a10e689b3bf6eeaa259fea9bdca9d150c1fd9c01f9016b50fff8",
        "9a6dbe6164fd2e7ac9dd075fef040dfcb06a5429aab094222fbe6bb3be461293",
        "dd2bac1103d568c9e00ee5cf32e4b6b5fc6d994fe8213ea42dc663200ad0100a",
        "6f0d6fa7b170c401b2f9cd5af8ad28c49e852bf2c59dc05c41a4d88dd86ce7ea",
        (
            "selected_index", "registry_pair_index", "left_edge_index",
            "right_edge_index", "evaluation_support",
            "composable", "exact_reverse", "equal_defect",
            "zero_total_defect",
        ),
        False, True, False, False, "",
    ))


def _choice_projection(claim: FrozenLedgerClaim) -> CompatibleChoiceProjection:
    return _seal(CompatibleChoiceProjection(
        claim.digest,
        CoefficientTag.WORK2_XOR,
        "b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b",
        "a77c40421c6ed4c4dfe0374506beafabb4d429601847b2c2788842712ae25cd1",
        7, 6, 1, 0, 59,
        (
            ("exact-support", (2, 1), 1),
            ("source-one-ring", (2, 2), 5),
            ("unit", (1, 0), 1),
        ),
        436, 0, 426, 426, 436, 436,
        (((0, 1), 393), ((1, 1), 26), ((1, 2), 16), ((2, 0), 1)),
        436, 148, 288, 4, 1744,
        (("square", 70), ("mixed", 15), ("long", 346),
         ("same-face-stellar-prism", 5), ("six-square-cube", 0)),
        16, 0, 0, 900, 72, 436, 392, 656, 499, 157,
        15888254, 1985504,
        "eaf5240fc08f2728461a4d7ef05003b5da9e689cda36f82cf0081202b7099d87",
        "41fe29641e013e68628f56c2c366eedae36d290184431e1fdff96fe8a245d467",
        "ada744f4d6e51c7264ba5b4abcf6e88fb1bbf89624e2440d18395da9ae97cac2",
        (
            "index", "child_descriptor", "status", "parent_descriptor",
            "stellar_tail", "parent_tail", "tier", "allowed_old",
            "depth_pair", "candidate_parent_count", "generated_profile",
            "endpoint_map", "endpoint_map_identity", "total_defect",
            "final_phi", "branch_defects", "branch_move_digests", "closes",
            "digest",
        ),
        (
            "index", "history_witness_index", "schema_key",
            "selected_carrier_equal", "selected_phi_equal",
            "selected_defect_equal", "tier", "allowed_old", "depth_pair",
            "connector_steps", "generated_profile", "endpoint_map",
            "endpoint_map_identity", "total_defect", "final_phi",
            "branch_defects", "branch_move_digests", "closes",
            "critical_shape", "coherent_cube", "graph_edge_retained", "digest",
        ),
        False, True, True, False, True, False, False, False, False, False, "",
    ))


def _snapshot_ref(snapshot: object) -> SnapshotRef:
    if type(snapshot).__name__ != "MacroballSnapshot":
        raise TypeError("the v4 adapter requires one exact MacroballSnapshot")
    normalized = replace(snapshot, semantic_name="")
    return _seal(SnapshotRef(
        _sha256(snapshot), snapshot.digest, _sha256(normalized),
        _sha256((
            snapshot.semantic_vertices, snapshot.semantic_faces,
            snapshot.boundary_vertices, snapshot.interior_vertices,
            snapshot.oriented_tetrahedra,
        )),
        snapshot.semantic_name, "",
    ))


def _normalized_occurrence_digest(occurrence: s.ShieldedRelabelOccurrence) -> str:
    normalized = replace(
        occurrence,
        source=replace(occurrence.source, semantic_name=""),
        target=replace(occurrence.target, semantic_name=""),
        digest="",
    )
    return _sha256(normalized)


def _occurrence_structurally_equal(
    left: s.ShieldedRelabelOccurrence,
    right: s.ShieldedRelabelOccurrence,
) -> bool:
    return _normalized_occurrence_digest(left) == _normalized_occurrence_digest(right)


@lru_cache(maxsize=1)
def _build_v4_histories() -> tuple[V4GroundHistory, V4GroundHistory]:
    ground = f.build_ground_path_certificate()
    candidates = {row.generator_identifier: row for row in f.build_candidate_columns()}
    histories = []
    for path_index, states in enumerate(ground.state_paths):
        current = pc.tetra_macroball(states[0])
        step_rows = []
        for step_index, (source_bits, target_bits) in enumerate(
            zip(states, states[1:])
        ):
            changed = tuple(
                index for index, (left, right) in enumerate(
                    zip(source_bits, target_bits, strict=True)
                ) if left != right
            )
            if len(changed) != 1:
                raise AssertionError("a v4 history step must change one bit")
            center = changed[0]
            generator_identifier = ground.generator_paths[path_index][step_index]
            candidate = candidates[generator_identifier]
            composed = s.instantiate_shielded_relabel(current, center)
            fresh = s.instantiate_shielded_relabel(
                pc.tetra_macroball(source_bits), center,
            )
            structural_equal = _occurrence_structurally_equal(composed, fresh)
            if not structural_equal:
                raise AssertionError("a composed occurrence changed beyond lineage name")
            row = _seal(V4OccurrenceStep(
                path_index,
                step_index,
                CoefficientTag.V4_FACE_WORD,
                generator_identifier,
                source_bits,
                target_bits,
                candidate.kind.value,
                candidate.vector,
                composed.direction.value,
                composed.variant.value,
                center,
                composed.identifier,
                composed.schema_digest,
                composed.digest,
                fresh.digest,
                _normalized_occurrence_digest(composed),
                _snapshot_ref(composed.source),
                _snapshot_ref(composed.target),
                _snapshot_ref(fresh.source),
                _snapshot_ref(fresh.target),
                composed.incident_face_ids,
                composed.link_cycle,
                composed.collar_edges,
                composed.neighbor_bits,
                composed.complement_face_ids,
                composed.complement_digest,
                composed.topology_digest,
                composed.common_carrier_digest,
                composed.changed_decoration_codes,
                composed.source_phi_srepr,
                composed.target_phi_srepr,
                composed.carrier_equal,
                composed.oriented_tetrahedra_equal,
                composed.boundary_chain_equal,
                composed.exact_inverse_replay,
                composed.uses_requested_target,
                composed.uses_phi_oracle,
                composed == fresh,
                structural_equal,
                "",
            ))
            step_rows.append(row)
            current = composed.target.rebuild()
        first, second = step_rows
        total = tuple(
            first.face_word_column[index] + second.face_word_column[index]
            for index in range(3)
        )
        history = _seal(V4GroundHistory(
            f"{WORK145_IDENTIFIER}/v4-history/{path_index}",
            path_index,
            CoefficientTag.V4_FACE_WORD,
            states,
            ground.generator_paths[path_index],
            (first, second),
            first.composed_source,
            first.composed_target,
            second.composed_target,
            total,
            ground.target_vector,
            2,
            first.composed_target == second.composed_source,
            states[-1] == pc.G_EMPTY_BITS,
            all(row.carrier_equal for row in step_rows),
            all(row.source_phi_srepr == row.target_phi_srepr for row in step_rows),
            "",
        ))
        histories.append(history)
    result = tuple(histories)
    if len(result) != 2:
        raise AssertionError("the exact ground certificate needs two histories")
    return result


def _diamond(
    histories: tuple[V4GroundHistory, V4GroundHistory],
) -> CarrierOperationDiamond:
    left, right = histories
    canonical_target = _snapshot_ref(
        s.MacroballSnapshot.from_macroball(pc.tetra_macroball(pc.G_EMPTY_BITS))
    )
    operation142 = cm.build_work142_carrier_metric_controls_report(
    ).work134.operation_comparison
    if left.source != right.source or left.sink != right.sink:
        raise AssertionError("the two composed histories lost their literal endpoints")
    steps = left.steps + right.steps
    state_bits = (
        pc.K0_BITS, left.state_bits[1], right.state_bits[1], pc.G_EMPTY_BITS,
    )
    forward = tuple(
        (row.source_bits, row.target_bits) for row in steps
    )
    return _seal(CarrierOperationDiamond(
        f"{WORK145_IDENTIFIER}/constant-carrier-diamond",
        CoefficientTag.V4_FACE_WORD,
        state_bits,
        forward,
        4,
        2,
        2,
        2,
        0,
        1,
        1,
        6,
        2,
        4,
        0,
        False,
        False,
        2,
        0,
        sum(row.literal_occurrence_equal_to_fresh for row in steps),
        sum(row.structural_occurrence_equal_to_fresh for row in steps),
        sum(not row.literal_occurrence_equal_to_fresh for row in steps),
        canonical_target == left.sink,
        canonical_target.carrier_semantic_structure_digest
            == left.sink.carrier_semantic_structure_digest,
        cm.EXPECTED_REPORT_DIGEST,
        operation142.digest,
        rd.EXPECTED_REPORT_DIGEST,
        "",
    ))


def _policy() -> AdapterPolicy:
    absent = tuple(_seal(AbsentArrow(*row, "")) for row in (
        (
            "Work2 named-torus carrier",
            "v4 tetrahedral macroball carrier",
            "no carrier realization or comparison map",
        ),
        (
            "Work2 guarded presentation",
            "v4 shielded presentation",
            "no presentation morphism",
        ),
        (
            CoefficientTag.WORK2_XOR.value,
            CoefficientTag.V4_FACE_WORD.value,
            "no coefficient homomorphism or weight comparison",
        ),
        (
            "Work2 Pachner move occurrence",
            "v4 shielded relabel occurrence",
            "no move identity or operation adapter",
        ),
        (
            "Work2 simple connectivity/coherence evidence",
            "v4 operation diamond",
            "no theorem-transport functor",
        ),
        (
            "sixteen Work2 productive boundary buckets",
            "coherent three-cells",
            "zero coherent three-cells were declared",
        ),
        (
            "v4 parallel length-two boundary",
            "v4 two-cell",
            "the common sink is boundary data, not a filler",
        ),
        (
            "bounded Work2 compatible extensions",
            "unique or contractible resolution choice",
            "bounded existence does not prove uniqueness or contractibility",
        ),
        (
            "finite canonical Work2 chain",
            "arbitrary descendant",
            "no descendant-locality or reduction theorem",
        ),
        (
            "guarded-history adapter",
            "ETP/EML representation layer",
            "no ETP/EML semantic or geometric arrow is constructed here",
        ),
    ))
    return _seal(AdapterPolicy(
        f"{WORK145_IDENTIFIER}/policy",
        True,
        False,
        False,
        False,
        False,
        True,
        False,
        False,
        (
            "literal occurrence equality retains semantic lineage name",
            "structural occurrence equality forgets semantic_name only",
            "endpoint equality does not identify operation occurrences",
            "carrier equality does not identify decorated operation states",
        ),
        absent,
        0,
        0,
        (
            "no Work2 witness row is reconstructed from an aggregate digest",
            "no relation is promoted to a deterministic selected function",
            "no cross-coefficient arithmetic is performed",
            "no common sink is promoted to a two- or three-cell",
            "no finite named-carrier result is transported globally",
        ),
        "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work145GuardedHistoryAdapterReport:
    claims = _ledger_claims()
    histories = _build_v4_histories()
    report = Work145GuardedHistoryAdapterReport(
        WORK145_IDENTIFIER,
        _ancestry(),
        _frozen_blob_pins(),
        _current_source_pins(),
        claims,
        _residual_projection(claims[0]),
        _inverse_projection(claims[1]),
        _choice_projection(claims[2]),
        histories,
        _diamond(histories),
        _policy(),
        24,
        (
            "three canonical frozen Work2 claims are exposed as sealed aggregate relation projections without module execution",
            "the four current v4 occurrences form two exact composable length-two Z^3 histories with a literal common source and sink",
            "all four composed occurrences equal fresh occurrences after forgetting only semantic_name; exactly the two first steps are literal lineage matches",
            "the one-object carrier projection has distance zero while the operation diamond has source-to-sink distance and diameter two",
            "the shared mathematics is weighted guarded history, common sinks, inverse cancellation, and explicit filler obstruction",
        ),
        (
            "the Work2 aggregate rows are not serialized and are not reexecuted",
            "F2^4/XOR and Z^3/addition remain different coefficient systems",
            "the Work2 torus and v4 tetrahedral carriers have no comparison arrow",
            "parallel histories and equal endpoints do not declare a two-cell",
            "no coherent three-cell, compatible-choice theorem, arbitrary-descendant theorem, or ETP/EML arrow is supplied",
        ),
        "",
    )
    return _seal(report)


def _git_bytes(*arguments: str) -> bytes:
    return subprocess.run(
        ("git", *arguments), cwd=_root(), check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout


def _validate_ledger_blob(
    ledger_bytes: bytes, claims: tuple[FrozenLedgerClaim, ...],
) -> bool:
    payload = json.loads(ledger_bytes.decode("utf-8"))
    records = payload.get("records")
    if type(records) is not list:
        return False
    by_identifier = {
        record.get("id"): record
        for record in records
        if type(record) is dict and type(record.get("id")) is str
    }
    if len(claims) != 3:
        return False
    for claim in claims:
        record = by_identifier.get(claim.claim_identifier)
        if not (
            type(record) is dict
            and record.get("status") == claim.status
            and tuple(record.get("evidence", ())) == claim.evidence_paths
            and _canonical_ledger_digest(record) == claim.canonical_record_sha256
        ):
            return False
    return True


def _replay_frozen_provenance(
    pins: tuple[FrozenGitBlobPin, ...],
    claims: tuple[FrozenLedgerClaim, ...],
) -> bool:
    """Read only pinned Git objects; never checkout, import, or execute them."""

    if _git_bytes(
        "show", "--no-patch", "--format=%H", FROZEN_COMMIT,
    ).strip().decode("ascii") != FROZEN_COMMIT:
        return False
    by_path: dict[str, bytes] = {}
    for pin in pins:
        path_bytes = _git_bytes("show", f"{FROZEN_COMMIT}:{pin.path}")
        oid_bytes = _git_bytes("cat-file", "blob", pin.blob_oid)
        if not (
            path_bytes == oid_bytes
            and len(path_bytes) == pin.byte_count
            and hashlib.sha256(path_bytes).hexdigest() == pin.sha256
        ):
            return False
        by_path[pin.path] = path_bytes
    return _validate_ledger_blob(by_path["theorem-ledger.json"], claims)


def _replay_current_sources(pins: tuple[CurrentSourcePin, ...]) -> bool:
    for pin in pins:
        data = (_root() / pin.path).read_bytes()
        if hashlib.sha256(data).hexdigest() != pin.sha256:
            return False
        if pin.blob_oid != "working-tree/formal-source":
            if _git_bytes("cat-file", "blob", pin.blob_oid) != data:
                return False
    return (
        _git_bytes(
            "show", "--no-patch", "--format=%H", CURRENT_AUDIT_ANCHOR,
        ).strip().decode("ascii") == CURRENT_AUDIT_ANCHOR
        and _git_bytes(
            "merge-base", CURRENT_AUDIT_ANCHOR, FROZEN_COMMIT,
        ).strip().decode("ascii") == COMMON_ANCESTOR
        and int(_git_bytes(
            "rev-list", "--count", f"{COMMON_ANCESTOR}..{FROZEN_COMMIT}",
        )) == 50
        and int(_git_bytes(
            "rev-list", "--count", f"{COMMON_ANCESTOR}..{CURRENT_AUDIT_ANCHOR}",
        )) == 49
    )


def _exact_expected_facts(report: Work145GuardedHistoryAdapterReport) -> bool:
    residual = report.residual_joins
    inverse = report.guarded_inverse
    choice = report.compatible_choice
    left, right = report.v4_histories
    steps = left.steps + right.steps
    diamond = report.operation_diamond
    return (
        report.identifier == WORK145_IDENTIFIER
        and report.ancestry.frozen_commit == FROZEN_COMMIT
        and report.ancestry.common_ancestor == COMMON_ANCESTOR
        and len(report.frozen_blob_pins) == 10
        and len(report.current_source_pins) == 5
        and len(report.ledger_claims) == 3
        and all(claim.coefficient_tag is CoefficientTag.WORK2_XOR
                and not claim.work2_reexecuted for claim in report.ledger_claims)
        and (
            residual.basis_cycle_count, residual.directed_join_count,
            residual.unresolved_cycle_count, residual.post240_unresolved_rank,
            residual.h1_rank_before, residual.h1_rank_after,
        ) == (315, 267, 48, 33, 315, 48)
        and (
            residual.old_vertex_count, residual.old_edge_count,
            residual.graph_cycle_rank, residual.boundary_rank_before,
            residual.boundary_rank_after, residual.c2_before,
            residual.c2_after, residual.boundary_kernel_rank,
        ) == (61786, 143982, 82197, 81882, 82149, 199413, 199680, 117531)
        and not residual.bulk_rows_serialized
        and not residual.finite_h1_killed
        and (
            inverse.generator_count, inverse.old_polygon_count,
            inverse.inverse_bigon_count, inverse.total_relator_count,
            inverse.singleton_pivot_count, inverse.two_generator_pivot_count,
            inverse.old_pivot_count, inverse.inverse_pivot_count,
        ) == (81882, 90846, 315, 91161, 49212, 32670, 81567, 315)
        and inverse.surviving_generator_count == inverse.surviving_relator_count == 0
        and inverse.finite_named_torus_pi1_trivial
        and not inverse.arbitrary_descendant_simple_connectivity
        and not inverse.bulk_rows_serialized
        and (
            choice.selected_slide_miss_count, choice.bounded_slide_miss_count,
            choice.transported_child_descriptor_count, choice.open_frame_count,
            choice.common_extension_count, choice.identity_endpoint_map_count,
            choice.nonidentity_endpoint_map_count, choice.complete_path_count,
        ) == (7, 0, 59, 436, 436, 148, 288, 1744)
        and (
            choice.graph_vertex_count, choice.old_disjoint_edge_count,
            choice.new_history_edge_count, choice.graph_component_count,
            choice.generation_two_reaching_count,
            choice.generation_two_remaining_count,
        ) == (900, 72, 436, 392, 499, 157)
        and choice.move_slide_saturation and choice.endpoint_gap_saturation
        and choice.critical_boundaries_closed
        and not choice.compatible_choice_lemma
        and choice.coherent_three_cell_count == choice.coherent_cube_count == 0
        and not choice.bulk_rows_serialized
        and tuple(row.composed_occurrence_digest for row in steps) == (
            "afe6e31919b3656aa8b4b4e2c79aa6794ce1c046aa3761a543657e9791e46df6",
            "cf8df8058300be5ad422e90649e32a2bb4147feef8f3a9c5d1a5dd91f550aa66",
            "35d09e270f2b42c6ebdd6192599f21d092b8146b4f65d954d7a06a3895414cd4",
            "b702562c89d17a3dbd224c823750710780f5e4274e575e073f5aeaff6cd28ddb",
        )
        and tuple(row.fresh_occurrence_digest for row in steps) == (
            "afe6e31919b3656aa8b4b4e2c79aa6794ce1c046aa3761a543657e9791e46df6",
            "c6e5b90deab2bafe89f5e0be9e1dbebe4e30bcccee31148076e05aee0f29f7cb",
            "35d09e270f2b42c6ebdd6192599f21d092b8146b4f65d954d7a06a3895414cd4",
            "fe630f9f1a876975f6a31c042002a32b5acccfdffc5e29218a18cc3c663c0798",
        )
        and tuple(row.face_word_column for row in steps) == (
            (-3, 3, 0), (-1, -1, 2), (-3, 3, 0), (-1, -1, 2),
        )
        and tuple(row.variant for row in steps) == (
            "A/link-000", "B/link-010", "A/link-000", "B/link-001",
        )
        and tuple(row.center for row in steps) == (3, 2, 2, 3)
        and tuple(row.complement_digest for row in steps) == (
            "745eb48fc61a7ab06a86d8addf4d0daca46a9a5ce0ea40d9431e821303bba756",
            "3d4f1000af12993a277ef1857fbf0fd9f48ea4078219ec271f2ba32a93133d65",
            "b537a92a72bc896eb3cecb107ef148e8986c86a126dab8b51cb9d370b8019988",
            "51e96e1b91b2a12935b2dfd86218653aa52a78ce288c5e266bca2bb32ce47749",
        )
        and all(row.topology_digest
                == "60e28471e49327fefdb9ecbc1305be5a04719e5da40ec93b5d2f20cc17314d47"
                and row.common_carrier_digest
                == "f5116c7b9d7279c9521431fb91999521c15dd4178af7275e0671c8cfc803ab70"
                and row.source_phi_srepr == row.target_phi_srepr == "Integer(0)"
                and row.carrier_equal and row.oriented_tetrahedra_equal
                and row.boundary_chain_equal and row.exact_inverse_replay
                and not row.uses_requested_target and not row.uses_phi_oracle
                and row.structural_occurrence_equal_to_fresh
                for row in steps)
        and tuple(row.literal_occurrence_equal_to_fresh for row in steps)
            == (True, False, True, False)
        and tuple(row.total_face_word for row in report.v4_histories)
            == ((-4, 2, 2), (-4, 2, 2))
        and left.source == right.source and left.sink == right.sink
        and diamond.constant_carrier_object_count == 1
        and diamond.identified_unordered_state_pair_count == 6
        and diamond.maximum_state_fiber_diameter == 2
        and diamond.contracted_forward_edge_count == 4
        and diamond.operation_distance_source_to_sink == 2
        and diamond.undirected_operation_diameter == 2
        and diamond.carrier_distance_source_to_sink == 0
        and not diamond.inverse_metric_section_exists
        and not diamond.positive_colipschitz_lower_bound_exists
        and diamond.declared_two_cell_count == 0
        and diamond.open_parallel_boundary_candidate_count == 1
        and diamond.composed_fresh_literal_match_count == 2
        and diamond.composed_fresh_structural_match_count == 4
        and diamond.lineage_name_mismatch_count == 2
        and not diamond.canonical_target_literal_equal_to_composed_sink
        and diamond.canonical_target_structural_equal_to_composed_sink
        and report.policy.relation_valued_work2
        and not report.policy.function_valued_work2
        and not report.policy.work2_bulk_rows_serialized
        and not report.policy.work2_reexecuted
        and not report.policy.frozen_sources_read_by_default
        and report.policy.current_v4_occurrences_materialized
        and not report.policy.coefficient_tags_merged
        and not report.policy.carrier_ontologies_merged
        and len(report.policy.precise_absent_arrows) == 10
        and report.policy.declared_native_two_cells == 0
        and report.policy.declared_native_three_cells == 0
        and report.focused_attack_count == 24
    )


def build_work145_guarded_history_adapter_report(
) -> Work145GuardedHistoryAdapterReport:
    report = _assemble()
    if not verify_work145_guarded_history_adapter_report(report):
        raise AssertionError("invalid Work145 guarded-history adapter report")
    return report


def verify_work145_guarded_history_adapter_report(
    report: object,
    *,
    replay_frozen: bool = False,
    replay_current_sources: bool = False,
    enforce_release_digest: bool = True,
) -> bool:
    def check() -> bool:
        if not (
            type(report) is Work145GuardedHistoryAdapterReport
            and _sealed_tree(report)
            and report == _assemble()
            and _exact_expected_facts(report)
            and (
                not enforce_release_digest or not EXPECTED_REPORT_DIGEST
                or report.digest == EXPECTED_REPORT_DIGEST
            )
        ):
            return False
        if replay_frozen and not _replay_frozen_provenance(
            report.frozen_blob_pins, report.ledger_claims,
        ):
            return False
        if replay_current_sources and not _replay_current_sources(
            report.current_source_pins,
        ):
            return False
        return True
    return _fails_closed(check)


def _reject(
    report: Work145GuardedHistoryAdapterReport, **changes: object,
) -> bool:
    forged = _seal(replace(report, **changes, digest=""))
    return not verify_work145_guarded_history_adapter_report(
        forged, enforce_release_digest=False,
    )


def focused_attacks(
    report: Work145GuardedHistoryAdapterReport,
) -> tuple[tuple[str, bool], ...]:
    residual = report.residual_joins
    inverse = report.guarded_inverse
    choice = report.compatible_choice
    left, right = report.v4_histories
    left0, left1 = left.steps
    right0, _right1 = right.steps
    diamond = report.operation_diamond
    policy = report.policy

    bad_claim0 = _seal(replace(
        report.ledger_claims[0], canonical_record_sha256="0" * 64, digest="",
    ))
    bad_residual_coefficient = _seal(replace(
        residual, coefficient_tag=CoefficientTag.V4_FACE_WORD, digest="",
    ))
    bad_left1_column = _seal(replace(
        left1, face_word_column=(-3, 3, 0), digest="",
    ))
    bad_left1_variant = _seal(replace(
        left1, variant="B/link-001", digest="",
    ))
    bad_left0_collar = _seal(replace(
        left0, collar_edges=((0, 2), (2, 1), (1, 0)), digest="",
    ))
    bad_left_lineage = _seal(replace(
        left1, literal_occurrence_equal_to_fresh=True, digest="",
    ))
    bad_right_structural = _seal(replace(
        right0, structural_occurrence_equal_to_fresh=False, digest="",
    ))

    attacks: tuple[tuple[str, dict[str, object]], ...] = (
        (
            "frozen commit substitution",
            {"ancestry": _seal(replace(
                report.ancestry, frozen_commit="0" * 40, digest="",
            ))},
        ),
        (
            "dropped frozen blob pin",
            {"frozen_blob_pins": report.frozen_blob_pins[:-1]},
        ),
        (
            "canonical ledger-record digest forgery",
            {"ledger_claims": (bad_claim0, *report.ledger_claims[1:])},
        ),
        (
            "residual join count forgery",
            {"residual_joins": _seal(replace(
                residual, directed_join_count=268, digest="",
            ))},
        ),
        (
            "Work2 and v4 coefficients merged",
            {"residual_joins": bad_residual_coefficient},
        ),
        (
            "aggregate relation promoted to function",
            {"policy": _seal(replace(
                policy, function_valued_work2=True, digest="",
            ))},
        ),
        (
            "selected Work2 sinks declared equal",
            {"compatible_choice": _seal(replace(
                choice, selected_carrier_equal_count=436, digest="",
            ))},
        ),
        (
            "endpoint-map identity census forged",
            {"compatible_choice": _seal(replace(
                choice, identity_endpoint_map_count=436,
                nonidentity_endpoint_map_count=0, digest="",
            ))},
        ),
        (
            "productive buckets promoted to coherent cells",
            {"compatible_choice": _seal(replace(
                choice, coherent_three_cell_count=16, digest="",
            ))},
        ),
        (
            "157 composite laws erased",
            {"compatible_choice": _seal(replace(
                choice, generation_two_remaining_count=0,
                all_593_survivors_reduced=True, digest="",
            ))},
        ),
        (
            "one exact v4 path dropped",
            {"v4_histories": (left,)},
        ),
        (
            "A and B face-word columns swapped",
            {"v4_histories": (
                _seal(replace(left, steps=(left0, bad_left1_column), digest="")),
                right,
            )},
        ),
        (
            "B link variant changed",
            {"v4_histories": (
                _seal(replace(left, steps=(left0, bad_left1_variant), digest="")),
                right,
            )},
        ),
        (
            "full collar orientation corrupted",
            {"v4_histories": (
                _seal(replace(left, steps=(bad_left0_collar, left1), digest="")),
                right,
            )},
        ),
        (
            "lineage equality invented for composed second step",
            {"v4_histories": (
                _seal(replace(left, steps=(left0, bad_left_lineage), digest="")),
                right,
            )},
        ),
        (
            "structural equality erased",
            {"v4_histories": (
                left,
                _seal(replace(
                    right, steps=(bad_right_structural, right.steps[1]), digest="",
                )),
            )},
        ),
        (
            "constant-carrier distance changed",
            {"operation_diamond": _seal(replace(
                diamond, carrier_distance_source_to_sink=2, digest="",
            ))},
        ),
        (
            "operation distance collapsed with carrier distance",
            {"operation_diamond": _seal(replace(
                diamond, operation_distance_source_to_sink=0, digest="",
            ))},
        ),
        (
            "v4 filler manufactured from parallel paths",
            {"operation_diamond": _seal(replace(
                diamond, declared_two_cell_count=1, digest="",
            ))},
        ),
        (
            "canonical G(empty) declared literal composed sink",
            {"operation_diamond": _seal(replace(
                diamond, canonical_target_literal_equal_to_composed_sink=True,
                digest="",
            ))},
        ),
        (
            "precise absent-arrow inventory shortened",
            {"policy": _seal(replace(
                policy, precise_absent_arrows=policy.precise_absent_arrows[:-1],
                digest="",
            ))},
        ),
        (
            "transient Work2 bulk rows claimed serialized",
            {"residual_joins": _seal(replace(
                residual, bulk_rows_serialized=True, digest="",
            ))},
        ),
        (
            "frozen Work2 module claimed reexecuted",
            {"policy": _seal(replace(
                policy, work2_reexecuted=True, digest="",
            ))},
        ),
        (
            "operation occurrences shared from equal schemas",
            {"operation_diamond": _seal(replace(
                diamond, safe_shared_operation_occurrence_count=2, digest="",
            ))},
        ),
    )
    return tuple((label, _reject(report, **changes))
                 for label, changes in attacks)


def self_check(
    *, replay_sources: bool = False,
) -> Work145GuardedHistoryAdapterReport:
    """Run the narrow certificate; Git provenance replay is explicit opt-in."""

    report = build_work145_guarded_history_adapter_report()
    if not verify_work145_guarded_history_adapter_report(
        report,
        replay_frozen=replay_sources,
        replay_current_sources=replay_sources,
    ):
        raise AssertionError("Work145 guarded-history adapter self-check failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.focused_attack_count or not all(
        accepted for _label, accepted in attacks
    ):
        raise AssertionError("a Work145 focused mutation attack was accepted")
    return report
