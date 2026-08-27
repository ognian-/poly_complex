"""Independent Work-145 clean review of the guarded history adapter.

The clean phase never imports or executes any Work-2 implementation.  It
reads three frozen Python blobs and their contemporaneous theorem ledgers as
Git objects, parses the Python blobs as syntax, and projects the exact ledger
records by identifier.  The live geometric check uses only the public
Work-133/134 construction APIs (plus the public Work-99 tetrahedron factory
needed to materialize Work-133's bit states).

``review_public_artifacts`` is the sole entry point which imports the Work-145
production module.  In particular, structural equality after canonical name
forgetting is kept separate from literal state and occurrence lineages, and a
constant carrier distance is never substituted for the four-vertex operation
metric.
"""

from __future__ import annotations

import ast
from collections import Counter, deque
from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import subprocess
from typing import Callable, TypeVar

from . import face_word_generator_screen as work133
from . import post_audit4_contracts as work99
from . import shielded_relabel_promotion as work134


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256",
    "EXPECTED_PUBLIC_REPORT_DIGEST", "EXPECTED_CLEAN_DIGEST",
    "EXPECTED_PUBLIC_COMPARISON_DIGEST", "EXPECTED_COMBINED_DIGEST",
    "AncestryReview", "FrozenGitBlobReview", "LedgerProjectionReview",
    "DiamondVertexReview", "DiamondEdgeReview", "HistoryRouteReview",
    "TwoHistoryDiamondReview", "MetricSeparationReview", "AbsentArrow",
    "CleanRoomGuardedHistoryAdapterReview", "PublicArtifactComparison",
    "GuardedHistoryAdapterReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_guarded_history_adapter_review", "focused_attack_check",
    "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work145-guarded-history-adapter-clean-room-review/v1"

# Production-dependent values were filled only after the clean report was
# frozen.  Keeping all three review layers explicit prevents a production
# digest from masquerading as an independent reconstruction seal.
PUBLIC_MODULE_SHA256 = (
    "d11dba9fa28e29103126caa44d44c06e5db04949c4cb7483b9a7fca37e9a703c"
)
EXPECTED_PUBLIC_REPORT_DIGEST = (
    "3e4628e8cb47c85386a00143ae0ef921c1baa0785ac771771c98d1be1bc57817"
)
EXPECTED_CLEAN_DIGEST = (
    "38e9618e97a0b90ae91104f43bcbe180b5d2235c6e5849046824eaba6bdaac77"
)
EXPECTED_PUBLIC_COMPARISON_DIGEST = (
    "a147e03b524ae3c5c36a0b33e61b5755f54179adb76b37238c422639d3290be5"
)
EXPECTED_COMBINED_DIGEST = (
    "5be7fde9f99e56896f2f1eb697ee0978175b0ea359a699c38d0fdd1379a4f9fb"
)


SOURCE_PINS: tuple[tuple[str, str], ...] = (
    (
        "apoly/face_word_generator_screen.py",
        "4f0bc621503cd9ea76c0565cc4bfccff618a75933a5d541f468d3c68622e80e8",
    ),
    (
        "apoly/shielded_relabel_promotion.py",
        "a9df1b5c3288ea85efc2d86644dd7fbf6543710d83bc684e309709c9df1589d8",
    ),
    (
        "apoly/carrier_metric_controls.py",
        "e949f5a7408b15251f2312ae719e4c1ae041f122ebe8accd058b37faa9cdb8d8",
    ),
    (
        "apoly/representation_distortion.py",
        "f0bc351919b2b12de7ec57fde31e241572cc124f67214c221b357be250c6ca6f",
    ),
    (
        "env-lean/EnvLean/GuardedHistoryAdapter.lean",
        "0159b00e54e1b4280f54078f33653cc87dcfe4bb8fb61f75e4ebdd5aefedba81",
    ),
)


FROZEN_COMMIT = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
FROZEN_LEDGER_OID = "bf362aa97453202d15fccde96f13134c53c96ce1"
FROZEN_LEDGER_SHA256 = (
    "c7a3d962ee71d776f872564a2a262f898fb8887e048d5f94027d096c0c7c8be7"
)


# path, Git blob OID, byte count, SHA-256, content kind.  Every entry is read
# directly from the Work2-50 commit; no checkout is created.
_FROZEN_BLOB_SPECS: tuple[tuple[str, str, int, str, str], ...] = (
    (
        "theorem-ledger.json", FROZEN_LEDGER_OID, 490253,
        FROZEN_LEDGER_SHA256, "json",
    ),
    (
        "apoly/graded_residual_orbit_completion.py",
        "676a63122f98d5f08b72a5279975ea679a17aac6", 42135,
        "cad66ab868e3b04826cffcfbaec0b795b800e1a6d4cc480254114f125bddfcd7",
        "python",
    ),
    (
        "work2-41.md", "018f12f3a0202ef7a213533729f9ececcb745de0",
        17139,
        "408e16e4a1233ae6ee080fb2a0a8150f3939d4a46d96b0bbc73458881f8b2cda",
        "markdown",
    ),
    (
        "experiments/review240_probe.py",
        "e375157c84287baac5c0d83f7981dddc66a5d741", 11750,
        "0883ad05c15ab695d83d89657702b9c755b2308032bc0de6b59807fbe5d8f8d8",
        "python",
    ),
    (
        "apoly/graded_inverse_law_tietze.py",
        "bbe073a2707c81c6a064865e7028acea8397d0f2", 35652,
        "6d84f27c6ded6d4cb676a51530ac1ad52cc4bcf7a349566e2ab5840a6aaa4499",
        "python",
    ),
    (
        "work2-46.md", "e58669494fde4b8712d5b6abf6ab9c5ccaee4a82",
        19554,
        "5e470d9e0b9bb646aff971ad7fb57d3211e3f9da9cdd3a13a74e5bf9a1e558cf",
        "markdown",
    ),
    (
        "experiments/review245_probe.py",
        "193204a6fc0c0dd4511f5f1e3f775f1bc0379e9b", 3213,
        "649b109e38b637c34dbb9c308d16954ef7592b47f59c7494a7f5e68d79deb0a1",
        "python",
    ),
    (
        "apoly/graded_endpoint_gap_completion.py",
        "8864601d3a21561ba51c2bb220964cd80e0ee377", 43157,
        "b7d4126b7dbb69bb03e40cb0a0f4b66973e8fda0dd99d0754362a4429fdcfb89",
        "python",
    ),
    (
        "work2-50.md", "3cec83a0465f2373d7666befe2341aabcd445441",
        19664,
        "a60415bc2a6cb4e6fa2076b8fba150bab4af8de4a66a8b2a33e29bf4fd5cbbc5",
        "markdown",
    ),
    (
        "experiments/review249_probe.py",
        "46e66d39641acf0686000222b01d8ecf78476d86", 4275,
        "dad87dbb791dfb08bb68a0699853e01d1192db1d21c11dc7e58fd19b57b80ca9",
        "python",
    ),
)


# work, projection kind, ledger id/status, canonical record hash/bytes,
# evidence paths, exact aggregate facts, and required literal ledger fragments.
_LEDGER_SPECS: tuple[tuple[object, ...], ...] = (
    (
        41, "residual-joins", "homology.graded-residual-orbit-completion",
        "computed",
        "fe360c4c65ae3708242415111d67d5c301272e6218722eb6fd4e60fd7f1d445d",
        6583,
        (
            "apoly/graded_residual_orbit_completion.py",
            "experiments/exp240_graded_residual_orbit_completion.py",
            "experiments/review240_probe.py", "work2-41.md",
        ),
        (
            ("basis_cycle_count", 315), ("directed_join_count", 267),
            ("unresolved_cycle_count", 48), ("post240_rank", 75),
            ("post240_resolved_rank", 42), ("post240_unresolved_rank", 33),
            ("root_signature_orbit_count", 44), ("covered_orbit_count", 25),
            ("uncovered_orbit_count", 19), ("graph_cycle_rank", 82197),
            ("boundary_rank_before", 81882), ("boundary_rank_after", 82149),
            ("h1_rank_before", 315), ("h1_rank_after", 48),
            ("new_vertex_count", 0), ("new_edge_count", 0),
            ("h2_rank", 0), ("h3_rank", 0),
            ("finite_h1_killed", False), ("global_theorem", False),
        ),
        (
            "Exactly 267 pass", "The 48 unresolved classes",
            "boundary rank rises from 81882 to 82149",
            "finite H1 falls from 315 to 48", "H2=H3=0",
        ),
    ),
    (
        46, "guarded-inverse", "topology.graded-inverse-law-simple-connectivity",
        "proved",
        "9eef2bc7834e8b494c45e4670d061c94ca24bcc24a4ac1c2ebdb01229578a5a1",
        6632,
        (
            "apoly/graded_inverse_law_tietze.py",
            "experiments/exp245_graded_inverse_law_tietze.py",
            "experiments/review245_probe.py", "work2-46.md",
        ),
        (
            ("rooted_vertex_count", 60922), ("rooted_edge_count", 142803),
            ("generator_count", 81882), ("old_polygon_count", 90846),
            ("inverse_bigon_count", 315), ("total_relator_count", 91161),
            ("selected_evaluation_rank", 315),
            ("singleton_pivot_count", 49212),
            ("two_generator_pivot_count", 32670),
            ("surviving_generator_count", 0),
            ("surviving_relator_count", 0), ("inverse_pair_count", 16956),
            ("exact_local_star_type_count", 16119),
            ("torus_image_check_count", 1740852),
            ("finite_named_torus_pi1_trivial", True),
            ("arbitrary_descendant_simple_connectivity", False),
            ("global_theorem", False),
        ),
        (
            "81882 generators", "315 guarded inverse-bigon words",
            "Every generator becomes identity", "leaving the empty presentation",
            "all 16956 old-edge exact inverse pairs",
        ),
    ),
    (
        50, "compatible-choice", "coherence.graded-endpoint-gap-completion",
        "computed",
        "a5c6d512ee1ecb42889c65c522138f099a0cebb7f2f7c2e424239bb0bf57292d",
        6494,
        (
            "apoly/graded_endpoint_gap_completion.py",
            "experiments/exp249_graded_endpoint_gap_completion.py",
            "experiments/review249_probe.py", "work2-50.md",
        ),
        (
            ("selected_slide_miss_count", 7),
            ("alternate_nonunit_slide_count", 6), ("unit_slide_count", 1),
            ("bounded_slide_miss_count", 0),
            ("transported_child_descriptor_count", 59),
            ("open_frame_count", 436), ("selected_carrier_equal_count", 0),
            ("common_extension_count", 436),
            ("exact_support_extension_count", 436),
            ("complete_path_count", 1744), ("productive_bucket_count", 16),
            ("coherent_three_cell_count", 0), ("coherent_cube_count", 0),
            ("graph_vertex_count", 900), ("old_disjoint_edge_count", 72),
            ("new_history_edge_count", 436), ("graph_component_count", 392),
            ("generation_two_vertex_count", 656),
            ("generation_two_reaching_count", 499),
            ("generation_two_remaining_count", 157),
            ("move_slide_saturation", True),
            ("endpoint_gap_saturation", True),
            ("all_593_survivors_reduced", False),
            ("critical_triple_coherence", False),
            ("compatible_choice_lemma", False), ("global_theorem", False),
        ),
        (
            "close all 436 gaps on exact support",
            "436 exact frames add strict overlapping-history edges",
            "reducing 828 components to 392",
            "499 of 656",
            "remaining 157 laws",
            "not coherent 3-cells",
        ),
    ),
)


T = TypeVar("T")
Bits = tuple[int, int, int, int]


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _digest(value: object) -> str:
    if hasattr(value, "__dataclass_fields__"):
        value = asdict(value)
    return hashlib.sha256(json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(row: T) -> T:
    blank = replace(row, digest="")
    return replace(blank, digest=_digest((type(row).__name__, asdict(blank))))


def _sealed(row: object, expected: type) -> bool:
    return (
        type(row) is expected
        and type(row.digest) is str
        and len(row.digest) == 64
        and all(character in "0123456789abcdef" for character in row.digest)
        and row.digest
        == _digest((expected.__name__, asdict(replace(row, digest=""))))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, ImportError,
        IndexError, KeyError, OSError, RuntimeError, subprocess.SubprocessError,
        TypeError, ValueError,
    ):
        return False


def _source_pin_rows() -> tuple[tuple[str, str, str, bool], ...]:
    return tuple(
        (relative, expected, observed, expected == observed)
        for relative, expected in SOURCE_PINS
        for observed in (
            hashlib.sha256((_root() / relative).read_bytes()).hexdigest(),
        )
    )


def _git_blob(oid: str) -> bytes:
    return subprocess.check_output(
        ("git", "cat-file", "blob", oid), cwd=_root(), timeout=10,
    )


def _tree_oid(commit: str, path: str) -> str:
    output = subprocess.check_output(
        ("git", "ls-tree", commit, "--", path), cwd=_root(), timeout=10,
        text=True,
    ).strip()
    fields = output.split()
    if len(fields) != 4 or fields[0] != "100644" or fields[1] != "blob":
        raise ValueError("the frozen commit does not bind the requested blob")
    return fields[2]


def _reconstructed_git_oid(payload: bytes) -> str:
    header = f"blob {len(payload)}\0".encode("ascii")
    return hashlib.sha1(header + payload).hexdigest()  # noqa: S324 -- Git SHA-1


def _literal_assignments(payload: bytes) -> dict[str, object]:
    tree = ast.parse(payload, filename="<frozen-git-blob>")
    result: dict[str, object] = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            targets = node.targets
            value = node.value
        elif isinstance(node, ast.AnnAssign):
            targets = (node.target,)
            value = node.value
        else:
            continue
        for target in targets:
            if not isinstance(target, ast.Name):
                continue
            try:
                result[target.id] = ast.literal_eval(value)
            except (TypeError, ValueError):
                pass
    return result


@dataclass(frozen=True, slots=True)
class AncestryReview:
    frozen_commit: str
    current_audit_anchor: str
    common_ancestor: str
    frozen_commits_after_ancestor: int
    current_commits_after_ancestor: int
    frozen_checkout_performed: bool
    frozen_modules_imported: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FrozenGitBlobReview:
    commit: str
    relative_path: str
    blob_oid: str
    reconstructed_blob_oid: str
    sha256: str
    byte_count: int
    commit_tree_binding_exact: bool
    content_kind: str
    syntax_checked: bool
    accessed_as_git_bytes_only: bool
    module_imported: bool
    module_executed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class LedgerProjectionReview:
    work: int
    projection_kind: str
    commit: str
    ledger_blob_oid: str
    reconstructed_blob_oid: str
    ledger_sha256: str
    ledger_byte_count: int
    commit_tree_binding_exact: bool
    schema_version: int
    updated_after_work: int
    record_count: int
    artifact_index_count: int
    record_identifier: str
    record_status: str
    record_fields: tuple[str, ...]
    evidence: tuple[str, ...]
    hypothesis_count: int
    record_sha256: str
    record_byte_count: int
    required_fragments: tuple[str, ...]
    required_fragments_present: bool
    coefficient_tag: str
    parsed_only_in_replay_mode: bool
    work2_reexecuted: bool
    aggregate_facts: tuple[tuple[str, int | bool | str], ...]
    digest: str


@dataclass(frozen=True, slots=True)
class DiamondVertexReview:
    identifier: str
    bits: Bits
    literal_snapshot_digest: str
    name_forgotten_literal_digest: str
    oriented_isomorphism_digest: str
    semantic_name: str
    evidence_digest: str
    common_carrier_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class DiamondEdgeReview:
    source: Bits
    target: Bits
    center: int
    direction: str
    variant: str
    occurrence_identifier: str
    occurrence_digest: str
    fresh_occurrence_digest: str
    schema_digest: str
    source_snapshot_digest: str
    target_snapshot_digest: str
    common_carrier_digest: str
    changed_decoration_codes: tuple[int, ...]
    carrier_equal: bool
    oriented_tetrahedra_equal: bool
    boundary_chain_equal: bool
    exact_inverse_replay: bool
    public_inverse_round_trip: bool
    source_matcher_exact: bool
    literal_occurrence_equal_to_fresh: bool
    structural_occurrence_equal_to_fresh: bool
    requested_target_used: bool
    phi_oracle_used: bool
    digest: str


@dataclass(frozen=True, slots=True)
class HistoryRouteReview:
    identifier: str
    states: tuple[Bits, Bits, Bits]
    centers: tuple[int, int]
    work133_generator_identifiers: tuple[str, str]
    work133_face_word_vectors: tuple[tuple[int, int, int], ...]
    work133_face_word_sum: tuple[int, int, int]
    occurrence_identifiers: tuple[str, str]
    occurrence_digests: tuple[str, str]
    variants: tuple[str, str]
    literal_snapshot_digests: tuple[str, str, str]
    name_forgotten_literal_digests: tuple[str, str, str]
    oriented_isomorphism_digests: tuple[str, str, str]
    composable: bool
    operation_length: int
    digest: str


@dataclass(frozen=True, slots=True)
class TwoHistoryDiamondReview:
    work133_identifier: str
    work133_report_digest: str
    work133_path_digest: str
    work134_identifier: str
    work134_report_digest: str
    v4_presentation_identifier: str
    v4_presentation_digest: str
    v4_schema_digests: tuple[str, ...]
    vertices: tuple[DiamondVertexReview, ...]
    edges: tuple[DiamondEdgeReview, ...]
    routes: tuple[HistoryRouteReview, HistoryRouteReview]
    source: Bits
    sink: Bits
    literal_vertex_count: int
    structural_name_forgotten_class_count: int
    oriented_isomorphism_class_count: int
    carrier_class_count: int
    exact_common_source: bool
    exact_common_target: bool
    structural_history_projections_equal: bool
    oriented_isomorphism_history_projections_equal: bool
    name_forgotten_literal_histories_equal: bool
    literal_state_histories_equal: bool
    literal_occurrence_lineages_equal: bool
    center_multisets_equal: bool
    face_word_sums_equal: bool
    face_word_projection_faithful: bool
    composed_fresh_literal_match_count: int
    composed_fresh_structural_match_count: int
    lineage_name_mismatch_count: int
    canonical_target_literal_equal_to_composed_sink: bool
    canonical_target_structural_equal_to_composed_sink: bool
    comparison_two_cell_count: int
    comparison_three_cell_count: int
    literal_lineage_equality_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MetricSeparationReview:
    vertices: tuple[Bits, ...]
    operation_edges: tuple[tuple[Bits, Bits], ...]
    carrier_distance_rows: tuple[tuple[Bits, Bits, int], ...]
    operation_distance_rows: tuple[tuple[Bits, Bits, int], ...]
    carrier_distance_census: tuple[tuple[int, int], ...]
    operation_distance_census: tuple[tuple[int, int], ...]
    operation_diameter: int
    source_sink_carrier_distance: int
    source_sink_operation_distance: int
    intermediate_carrier_distance: int
    intermediate_operation_distance: int
    literal_state_count: int
    structural_state_count: int
    oriented_isomorphism_state_count: int
    carrier_point_count: int
    carrier_projection_injective: bool
    carrier_projection_has_inverse_metric_section: bool
    carrier_zero_implies_operation_zero: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AbsentArrow:
    source: str
    target: str
    reason: str
    exists: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRoomGuardedHistoryAdapterReview:
    identifier: str
    implementation_boundary: str
    production_module_imported_by_clean_phase: bool
    work2_modules_imported: bool
    work2_modules_executed: bool
    ancestry: AncestryReview
    source_pins: tuple[tuple[str, str, str, bool], ...]
    frozen_blobs: tuple[FrozenGitBlobReview, ...]
    ledger_projections: tuple[LedgerProjectionReview, ...]
    v4_diamond: TwoHistoryDiamondReview
    metric_separation: MetricSeparationReview
    absent_arrows: tuple[AbsentArrow, ...]
    bounded_history_evidence_is_realization: bool
    structural_equality_is_literal_lineage_equality: bool
    carrier_metric_is_operation_metric: bool
    automatic_theorem_transport: bool
    global_coherence_claimed: bool
    retained_nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicArtifactComparison:
    production_identifier: str
    production_sha256: str
    production_report_digest: str
    production_source_exact: bool
    production_report_digest_exact: bool
    ancestry_exact: bool
    frozen_blob_pins_exact: bool
    current_source_pins_exact: bool
    ledger_claims_exact: bool
    residual_joins_exact: bool
    guarded_inverse_exact: bool
    compatible_choice_exact: bool
    v4_histories_exact: bool
    operation_diamond_exact: bool
    policy_and_absent_arrows_exact: bool
    promoted_claims_exact: bool
    retained_nonclaims_exact: bool
    production_attack_count: int
    all_public_artifacts_match: bool
    digest: str


@dataclass(frozen=True, slots=True)
class GuardedHistoryAdapterReview:
    identifier: str
    clean_room: CleanRoomGuardedHistoryAdapterReview
    public_comparison: PublicArtifactComparison
    digest: str


def _git_text(*arguments: str) -> str:
    return subprocess.check_output(
        ("git", *arguments), cwd=_root(), timeout=10, text=True,
    ).strip()


def _build_ancestry() -> AncestryReview:
    current_anchor = "ec8e8447f47e54efe0d000b2a81c4a746bb88e71"
    common = _git_text("merge-base", FROZEN_COMMIT, current_anchor)
    return _seal(AncestryReview(
        FROZEN_COMMIT, current_anchor, common,
        int(_git_text("rev-list", "--count", f"{common}..{FROZEN_COMMIT}")),
        int(_git_text("rev-list", "--count", f"{common}..{current_anchor}")),
        False, False, "",
    ))


def _build_blob(spec: tuple[object, ...]) -> FrozenGitBlobReview:
    path, oid, _expected_bytes, _expected_sha, kind = spec
    payload = _git_blob(str(oid))
    if kind == "python":
        ast.parse(payload, filename=f"<{path}>")
    elif kind == "json":
        json.loads(payload)
    elif kind == "markdown":
        payload.decode("utf-8")
    else:
        raise ValueError("unknown frozen-blob content kind")
    return _seal(FrozenGitBlobReview(
        FROZEN_COMMIT, str(path), str(oid),
        _reconstructed_git_oid(payload), hashlib.sha256(payload).hexdigest(),
        len(payload), _tree_oid(FROZEN_COMMIT, str(path)) == oid,
        str(kind), True, True, False, False, "",
    ))


def _build_ledger(spec: tuple[object, ...]) -> LedgerProjectionReview:
    (
        work, projection_kind, record_identifier, _status,
        _expected_record_sha, _expected_record_bytes, _evidence,
        aggregate_facts, fragments,
    ) = spec
    payload = _git_blob(FROZEN_LEDGER_OID)
    ledger = json.loads(payload)
    record = next(
        row for row in ledger["records"] if row["id"] == record_identifier
    )
    canonical = json.dumps(
        record, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")
    text = "\n".join(str(record[field]) for field in sorted(record))
    return _seal(LedgerProjectionReview(
        int(work), str(projection_kind), FROZEN_COMMIT, FROZEN_LEDGER_OID,
        _reconstructed_git_oid(payload), hashlib.sha256(payload).hexdigest(),
        len(payload),
        _tree_oid(FROZEN_COMMIT, "theorem-ledger.json") == FROZEN_LEDGER_OID,
        int(ledger["schema_version"]), int(ledger["updated_after_work"]),
        len(ledger["records"]), len(ledger["artifact_index"]),
        str(record["id"]), str(record["status"]),
        tuple(sorted(record)), tuple(record["evidence"]),
        len(record["hypotheses"]), hashlib.sha256(canonical).hexdigest(),
        len(canonical), tuple(str(row) for row in fragments),
        all(str(row) in text for row in fragments),
        "F2^4/XOR", True, False, aggregate_facts, "",
    ))


def _snapshot_bits(snapshot: object) -> Bits:
    rows = tuple(sorted(snapshot.semantic_vertices))
    if tuple(row[0] for row in rows) != (0, 1, 2, 3):
        raise ValueError("the Work-133 tetrahedron lost its literal bit indexing")
    bits = []
    for _identifier, kind, atom_code in rows:
        if kind == "zero" and atom_code is None:
            bits.append(0)
        elif kind == "one" and atom_code is None:
            bits.append(1)
        else:
            raise ValueError("the v4 diamond is no longer binary-labelled")
    return tuple(bits)  # type: ignore[return-value]


def _name_forgotten_literal_digest(snapshot: object) -> str:
    payload = asdict(snapshot)
    payload.pop("semantic_name")
    # Constructor origin/algorithm are lineage provenance, not part of the
    # semantic/carrier structure compared by the adapter.
    payload.pop("evidence_origin")
    payload.pop("evidence_algorithm")
    return _digest(("literal-snapshot-with-semantic-name-forgotten", payload))


def _occurrence_without_name(occurrence: object) -> object:
    payload = asdict(occurrence)
    payload.pop("digest")
    payload["source"].pop("semantic_name")
    payload["target"].pop("semantic_name")
    return payload


def _vertex(
    bits: Bits, snapshot: object, carrier_digest: str,
) -> DiamondVertexReview:
    rebuilt = snapshot.rebuild()
    return _seal(DiamondVertexReview(
        "".join(str(bit) for bit in bits), bits, snapshot.digest,
        _name_forgotten_literal_digest(snapshot), rebuilt.canonical_digest(),
        snapshot.semantic_name, snapshot.evidence_digest, carrier_digest, "",
    ))


def _changed_center(source: Bits, target: Bits) -> int:
    changed = tuple(
        index for index, (left, right) in enumerate(zip(source, target, strict=True))
        if left != right
    )
    if len(changed) != 1 or source[changed[0]] != 0 or target[changed[0]] != 1:
        raise ValueError("a Work-133 path step is not one forward bit relabel")
    return changed[0]


def _operation_distances(
    vertices: tuple[Bits, ...], edges: tuple[tuple[Bits, Bits], ...],
) -> tuple[tuple[Bits, Bits, int], ...]:
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    rows = []
    for source_index, source in enumerate(vertices):
        distances = {source: 0}
        queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target in sorted(adjacency[current]):
                if target not in distances:
                    distances[target] = distances[current] + 1
                    queue.append(target)
        for target in vertices[source_index + 1:]:
            if target not in distances:
                raise ValueError("the v4 operation diamond disconnected")
            rows.append((source, target, distances[target]))
    return tuple(rows)


@lru_cache(maxsize=1)
def _build_v4_diamond() -> TwoHistoryDiamondReview:
    path_certificate = work133.build_ground_path_certificate()
    report133 = work133.build_face_word_generator_report()
    report134 = work134.build_work134_promotion_report()
    presentation = work134.build_shielded_v4_presentation()
    paths = path_certificate.state_paths
    if paths != (
        ((0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 1)),
        ((0, 0, 0, 0), (0, 0, 1, 0), (0, 0, 1, 1)),
    ):
        raise ValueError("the public Work-133 two-history fixture changed")

    source = work99.tetra_macroball(paths[0][0])
    route_rows = []
    edge_rows: dict[tuple[Bits, Bits], DiamondEdgeReview] = {}
    snapshots: dict[Bits, object] = {}
    common_carriers: set[str] = set()
    for route_index, states in enumerate(paths):
        current = source
        occurrences = []
        composable = True
        for source_bits, target_bits in zip(states, states[1:]):
            center = _changed_center(source_bits, target_bits)
            matched = work134.match_shielded_source(
                current, center, work134.ShieldDirection.FORWARD,
            )
            occurrence = work134.instantiate_shielded_relabel(
                current, center, work134.ShieldDirection.FORWARD,
            )
            fresh = work134.instantiate_shielded_relabel(
                work99.tetra_macroball(source_bits), center,
                work134.ShieldDirection.FORWARD,
            )
            inverse = work134.instantiate_inverse(occurrence)
            composable = composable and (
                _snapshot_bits(occurrence.source) == source_bits
                and _snapshot_bits(occurrence.target) == target_bits
                and occurrence.source.rebuild() == current
            )
            public_inverse_round_trip = inverse.target == occurrence.source
            source_matcher_exact = (
                matched[0] is occurrence.variant
                and matched[1] == occurrence.incident_face_ids
                and matched[2] == occurrence.link_cycle
                and matched[3] == occurrence.collar_edges
                and matched[4] == occurrence.complement_face_ids
            )
            row = _seal(DiamondEdgeReview(
                source_bits, target_bits, center, occurrence.direction.value,
                occurrence.variant.value, occurrence.identifier,
                occurrence.digest, fresh.digest, occurrence.schema_digest,
                occurrence.source.digest, occurrence.target.digest,
                occurrence.common_carrier_digest,
                occurrence.changed_decoration_codes, occurrence.carrier_equal,
                occurrence.oriented_tetrahedra_equal,
                occurrence.boundary_chain_equal,
                occurrence.exact_inverse_replay, public_inverse_round_trip,
                source_matcher_exact, occurrence == fresh,
                _occurrence_without_name(occurrence)
                    == _occurrence_without_name(fresh),
                occurrence.uses_requested_target,
                occurrence.uses_phi_oracle, "",
            ))
            if (source_bits, target_bits) in edge_rows:
                raise ValueError("the two Work-133 routes repeated a directed edge")
            edge_rows[(source_bits, target_bits)] = row
            snapshots.setdefault(source_bits, occurrence.source)
            snapshots.setdefault(target_bits, occurrence.target)
            common_carriers.add(occurrence.common_carrier_digest)
            occurrences.append(occurrence)
            current = occurrence.target.rebuild()

        state_snapshots = (occurrences[0].source,) + tuple(
            row.target for row in occurrences
        )
        route_rows.append(_seal(HistoryRouteReview(
            ("center-3-then-2" if route_index == 0 else "center-2-then-3"),
            states,
            tuple(row.center for row in occurrences),
            path_certificate.generator_paths[route_index],
            path_certificate.path_column_vectors[route_index],
            path_certificate.path_sums[route_index],
            tuple(row.identifier for row in occurrences),
            tuple(row.digest for row in occurrences),
            tuple(row.variant.value for row in occurrences),
            tuple(row.digest for row in state_snapshots),
            tuple(_name_forgotten_literal_digest(row) for row in state_snapshots),
            tuple(row.rebuild().canonical_digest() for row in state_snapshots),
            composable, len(occurrences), "",
        )))

    if len(common_carriers) != 1:
        raise ValueError("the public shield occurrences lost their common carrier")
    carrier_digest = next(iter(common_carriers))
    ordered_bits = tuple(sorted(snapshots))
    vertices = tuple(_vertex(bits, snapshots[bits], carrier_digest)
                     for bits in ordered_bits)
    routes = tuple(route_rows)
    canonical_target = work99.tetra_macroball(paths[0][-1])
    canonical_target_snapshot = work134.instantiate_shielded_relabel(
        canonical_target, 2, work134.ShieldDirection.REVERSE,
    ).source
    composed_sink = snapshots[paths[0][-1]]
    return _seal(TwoHistoryDiamondReview(
        work133.WORK133_IDENTIFIER, report133.digest, path_certificate.digest,
        work134.WORK134_IDENTIFIER, report134.digest,
        presentation.identifier, presentation.presentation_digest,
        tuple(row.digest for row in work134.build_shield_schema_cells()),
        vertices, tuple(edge_rows.values()), routes,
        paths[0][0], paths[0][-1], len(vertices),
        len({row.name_forgotten_literal_digest for row in vertices}),
        len({row.oriented_isomorphism_digest for row in vertices}),
        len({row.common_carrier_digest for row in vertices}),
        routes[0].literal_snapshot_digests[0]
            == routes[1].literal_snapshot_digests[0],
        routes[0].literal_snapshot_digests[-1]
            == routes[1].literal_snapshot_digests[-1],
        routes[0].name_forgotten_literal_digests
            == routes[1].name_forgotten_literal_digests,
        routes[0].oriented_isomorphism_digests
            == routes[1].oriented_isomorphism_digests,
        routes[0].name_forgotten_literal_digests
            == routes[1].name_forgotten_literal_digests,
        routes[0].literal_snapshot_digests
            == routes[1].literal_snapshot_digests,
        routes[0].occurrence_digests == routes[1].occurrence_digests,
        tuple(sorted(routes[0].centers)) == tuple(sorted(routes[1].centers)),
        routes[0].work133_face_word_sum == routes[1].work133_face_word_sum,
        path_certificate.kappa_distinguishes_paths,
        sum(row.literal_occurrence_equal_to_fresh for row in edge_rows.values()),
        sum(row.structural_occurrence_equal_to_fresh for row in edge_rows.values()),
        sum(not row.literal_occurrence_equal_to_fresh
            and row.structural_occurrence_equal_to_fresh
            for row in edge_rows.values()),
        canonical_target_snapshot == composed_sink,
        _name_forgotten_literal_digest(canonical_target_snapshot)
            == _name_forgotten_literal_digest(composed_sink),
        0, 0, False, "",
    ))


def _build_metric(diamond: TwoHistoryDiamondReview) -> MetricSeparationReview:
    vertices = tuple(row.bits for row in diamond.vertices)
    edges = tuple((row.source, row.target) for row in diamond.edges)
    operation_rows = _operation_distances(vertices, edges)
    carrier_rows = tuple((left, right, 0)
                         for left, right, _distance in operation_rows)
    operation_lookup = {(left, right): distance
                        for left, right, distance in operation_rows}
    source_sink = (diamond.source, diamond.sink)
    middle = tuple(row for row in vertices
                   if row not in (diamond.source, diamond.sink))
    middle_pair = tuple(sorted(middle))
    return _seal(MetricSeparationReview(
        vertices, edges, carrier_rows, operation_rows,
        tuple(sorted(Counter(row[2] for row in carrier_rows).items())),
        tuple(sorted(Counter(row[2] for row in operation_rows).items())),
        max(row[2] for row in operation_rows), 0,
        operation_lookup[tuple(sorted(source_sink))], 0,
        operation_lookup[middle_pair], len(vertices),
        diamond.structural_name_forgotten_class_count,
        diamond.oriented_isomorphism_class_count,
        diamond.carrier_class_count, False, False, False, "",
    ))


def _build_absent_arrows() -> tuple[AbsentArrow, ...]:
    rows = (
        (
            "Work2 named-torus carrier", "v4 tetrahedral macroball carrier",
            "no carrier realization or comparison map",
        ),
        (
            "Work2 guarded presentation", "v4 shielded presentation",
            "no presentation morphism",
        ),
        (
            "F2^4/XOR", "Z^3/addition",
            "no coefficient homomorphism or weight comparison",
        ),
        (
            "Work2 Pachner move occurrence", "v4 shielded relabel occurrence",
            "no move identity or operation adapter",
        ),
        (
            "Work2 simple connectivity/coherence evidence", "v4 operation diamond",
            "no theorem-transport functor",
        ),
        (
            "sixteen Work2 productive boundary buckets", "coherent three-cells",
            "zero coherent three-cells were declared",
        ),
        (
            "v4 parallel length-two boundary", "v4 two-cell",
            "the common sink is boundary data, not a filler",
        ),
        (
            "bounded Work2 compatible extensions",
            "unique or contractible resolution choice",
            "bounded existence does not prove uniqueness or contractibility",
        ),
        (
            "finite canonical Work2 chain", "arbitrary descendant",
            "no descendant-locality or reduction theorem",
        ),
        (
            "guarded-history adapter", "ETP/EML representation layer",
            "no ETP/EML semantic or geometric arrow is constructed here",
        ),
    )
    return tuple(_seal(AbsentArrow(source, target, reason, False, ""))
                 for source, target, reason in rows)


@lru_cache(maxsize=1)
def _make_clean() -> CleanRoomGuardedHistoryAdapterReview:
    blobs = tuple(_build_blob(spec) for spec in _FROZEN_BLOB_SPECS)
    ledgers = tuple(_build_ledger(spec) for spec in _LEDGER_SPECS)
    diamond = _build_v4_diamond()
    metric = _build_metric(diamond)
    return _seal(CleanRoomGuardedHistoryAdapterReview(
        REVIEW_IDENTIFIER,
        "Git-object/JSON/AST evidence for Work2; public Work133/134 replay for v4; production import deferred",
        False, False, False, _build_ancestry(), _source_pin_rows(), blobs,
        ledgers, diamond,
        metric, _build_absent_arrows(), False, False, False, False, False,
        (
            "Frozen Work2 blobs are documentary evidence and are never imported or executed.",
            "The three ledger rows remain scoped to the named torus canonical chain.",
            "Work2-50 closes 436 productive gaps but leaves 157 composite-side laws.",
            "No Work2 history vertex, edge, bucket, or boundary is realized as a v4 cell.",
            "Structural name-forgetting equality does not identify literal state or occurrence lineages.",
            "A common carrier gives zero carrier distance, not zero operation distance.",
            "The v4 diamond supplies two paths with a common endpoint but no comparison two- or three-cell.",
            "No automatic theorem transport, global pseudonaturality, confluence, termination, or normal-form theorem is claimed.",
        ),
        "",
    ))


def _historical_expected(
    blobs: tuple[FrozenGitBlobReview, ...],
    ledgers: tuple[LedgerProjectionReview, ...],
) -> bool:
    if len(blobs) != 10 or len(ledgers) != 3:
        return False
    for blob, spec in zip(blobs, _FROZEN_BLOB_SPECS, strict=True):
        path, oid, byte_count, sha256, content_kind = spec
        if not (
            _sealed(blob, FrozenGitBlobReview)
            and (blob.commit, blob.relative_path, blob.blob_oid,
                 blob.reconstructed_blob_oid, blob.sha256, blob.byte_count)
            == (FROZEN_COMMIT, path, oid, oid, sha256, byte_count)
            and blob.commit_tree_binding_exact
            and (blob.content_kind, blob.syntax_checked)
                == (content_kind, True)
            and blob.accessed_as_git_bytes_only
            and not blob.module_imported and not blob.module_executed
        ):
            return False
    for ledger, spec in zip(ledgers, _LEDGER_SPECS, strict=True):
        (
            work, projection_kind, record_identifier, status, record_sha,
            record_bytes, evidence, aggregate_facts, fragments,
        ) = spec
        if not (
            _sealed(ledger, LedgerProjectionReview)
            and (ledger.work, ledger.projection_kind, ledger.commit,
                 ledger.ledger_blob_oid,
                 ledger.reconstructed_blob_oid, ledger.ledger_sha256,
                 ledger.ledger_byte_count)
                == (work, projection_kind, FROZEN_COMMIT, FROZEN_LEDGER_OID,
                    FROZEN_LEDGER_OID, FROZEN_LEDGER_SHA256, 490253)
            and ledger.commit_tree_binding_exact
            and (ledger.schema_version, ledger.updated_after_work,
                 ledger.record_count, ledger.artifact_index_count)
                == (1, 95, 155, 142)
            and ledger.record_identifier == record_identifier
            and ledger.record_status == status
            and ledger.record_fields == (
                "evidence", "forbidden_wording", "hypotheses", "id", "object",
                "permitted_wording", "quantifiers", "scope", "status",
            )
            and ledger.evidence == evidence and ledger.hypothesis_count == 4
            and (ledger.record_sha256, ledger.record_byte_count)
                == (record_sha, record_bytes)
            and ledger.required_fragments == fragments
            and ledger.required_fragments_present
            and ledger.coefficient_tag == "F2^4/XOR"
            and ledger.parsed_only_in_replay_mode
            and not ledger.work2_reexecuted
            and ledger.aggregate_facts == aggregate_facts
        ):
            return False
    return True


def _diamond_expected(diamond: TwoHistoryDiamondReview) -> bool:
    if not _sealed(diamond, TwoHistoryDiamondReview):
        return False
    expected_bits = (
        (0, 0, 0, 0), (0, 0, 0, 1),
        (0, 0, 1, 0), (0, 0, 1, 1),
    )
    expected_literal = (
        "52fa1755a0a5d87b43c0d0b365ce913091bb9c3aec130c0b2a56e1ea11e56251",
        "a17fa4a96cbd8eafe6c820a819badbe11e4a3026824d207fc12b0edfc675fc0e",
        "4f4c455eca0433588c324b8dea78ed51c4003196c8caaa52f70cac0097ec826a",
        "d0a4f8052b184ecb4043d9662775f3722946fbb684c232f86542a7dc5b53d08c",
    )
    expected_structural = (
        "09b4d3e2e656f0fff5f67efd24fa3ee0a7fcbc3942d073ffb8ad59abaaada51c",
        "1c9708fec1884ecc85cc4242b5a2a1544c18b8968dee81023a93d87ef062d3ba",
        "1c9708fec1884ecc85cc4242b5a2a1544c18b8968dee81023a93d87ef062d3ba",
        "178ae594e0ef0695f8cf53f88011bb71c17ded03ba963845c342743826d85632",
    )
    expected_edges = (
        (
            (0, 0, 0, 0), (0, 0, 0, 1), 3, "A/link-000",
            "afe6e31919b3656aa8b4b4e2c79aa6794ce1c046aa3761a543657e9791e46df6",
        ),
        (
            (0, 0, 0, 1), (0, 0, 1, 1), 2, "B/link-010",
            "cf8df8058300be5ad422e90649e32a2bb4147feef8f3a9c5d1a5dd91f550aa66",
        ),
        (
            (0, 0, 0, 0), (0, 0, 1, 0), 2, "A/link-000",
            "35d09e270f2b42c6ebdd6192599f21d092b8146b4f65d954d7a06a3895414cd4",
        ),
        (
            (0, 0, 1, 0), (0, 0, 1, 1), 3, "B/link-001",
            "b702562c89d17a3dbd224c823750710780f5e4274e575e073f5aeaff6cd28ddb",
        ),
    )
    expected_fresh = (
        "afe6e31919b3656aa8b4b4e2c79aa6794ce1c046aa3761a543657e9791e46df6",
        "c6e5b90deab2bafe89f5e0be9e1dbebe4e30bcccee31148076e05aee0f29f7cb",
        "35d09e270f2b42c6ebdd6192599f21d092b8146b4f65d954d7a06a3895414cd4",
        "fe630f9f1a876975f6a31c042002a32b5acccfdffc5e29218a18cc3c663c0798",
    )
    routes = diamond.routes
    return (
        diamond.work133_identifier == work133.WORK133_IDENTIFIER
        and diamond.work133_report_digest == work133.EXPECTED_REPORT_DIGEST
        and diamond.work133_path_digest
            == "8bfc1b932cf00252586f54780777cd12d4cd2155a4d98cdd8f8dda12672ca8af"
        and diamond.work134_identifier == work134.WORK134_IDENTIFIER
        and diamond.work134_report_digest == work134.EXPECTED_REPORT_DIGEST
        and diamond.v4_presentation_identifier == work134.V4_PRESENTATION_IDENTIFIER
        and diamond.v4_presentation_digest
            == "e381cbab18e81da818d02f8ef4b93009e76c7a80636f0306c53b92dfcf9bcb08"
        and diamond.v4_schema_digests == (
            "7defd2c9b79bd0952388c903b29722ced02ff36afdc74dce00c92a75ad8b31b8",
            "ac9be9899e97bd68a4fe7a486d7050617442b64aceab595f48b96971d9d4e4a2",
            "acd2b8091b7cee3a4e51b3f1cf7aba8f845d998886ea65dfed2c3656a68cc6d1",
            "9b279c43df6c6cc25a4f906c2874d6b3f1abc35f9e221b91f55e7d733c20427d",
        )
        and len(diamond.vertices) == 4
        and all(_sealed(row, DiamondVertexReview) for row in diamond.vertices)
        and tuple(row.bits for row in diamond.vertices) == expected_bits
        and tuple(row.literal_snapshot_digest for row in diamond.vertices)
            == expected_literal
        and tuple(row.oriented_isomorphism_digest for row in diamond.vertices)
            == expected_structural
        and len({row.common_carrier_digest for row in diamond.vertices}) == 1
        and next(iter({row.common_carrier_digest for row in diamond.vertices}))
            == "f5116c7b9d7279c9521431fb91999521c15dd4178af7275e0671c8cfc803ab70"
        and len(diamond.edges) == 4
        and all(_sealed(row, DiamondEdgeReview) for row in diamond.edges)
        and tuple((row.source, row.target, row.center, row.variant,
                   row.occurrence_digest) for row in diamond.edges)
            == expected_edges
        and tuple(row.fresh_occurrence_digest for row in diamond.edges)
            == expected_fresh
        and tuple(row.literal_occurrence_equal_to_fresh for row in diamond.edges)
            == (True, False, True, False)
        and all(row.structural_occurrence_equal_to_fresh for row in diamond.edges)
        and all(
            row.direction == "zero-to-one" and row.carrier_equal
            and row.oriented_tetrahedra_equal and row.boundary_chain_equal
            and row.exact_inverse_replay and row.public_inverse_round_trip
            and row.source_matcher_exact and len(row.changed_decoration_codes) == 1
            and not row.requested_target_used and not row.phi_oracle_used
            for row in diamond.edges
        )
        and len(routes) == 2
        and all(_sealed(row, HistoryRouteReview) and row.composable
                and row.operation_length == 2 for row in routes)
        and tuple(row.centers for row in routes) == ((3, 2), (2, 3))
        and tuple(row.work133_face_word_sum for row in routes)
            == ((-4, 2, 2), (-4, 2, 2))
        and (diamond.source, diamond.sink) == (expected_bits[0], expected_bits[-1])
        and (diamond.literal_vertex_count,
             diamond.structural_name_forgotten_class_count,
             diamond.oriented_isomorphism_class_count,
             diamond.carrier_class_count) == (4, 4, 3, 1)
        and diamond.exact_common_source and diamond.exact_common_target
        and not diamond.structural_history_projections_equal
        and diamond.oriented_isomorphism_history_projections_equal
        and not diamond.name_forgotten_literal_histories_equal
        and not diamond.literal_state_histories_equal
        and not diamond.literal_occurrence_lineages_equal
        and diamond.center_multisets_equal and diamond.face_word_sums_equal
        and not diamond.face_word_projection_faithful
        and (diamond.composed_fresh_literal_match_count,
             diamond.composed_fresh_structural_match_count,
             diamond.lineage_name_mismatch_count) == (2, 4, 2)
        and not diamond.canonical_target_literal_equal_to_composed_sink
        and diamond.canonical_target_structural_equal_to_composed_sink
        and (diamond.comparison_two_cell_count,
             diamond.comparison_three_cell_count) == (0, 0)
        and not diamond.literal_lineage_equality_claimed
    )


def _metric_expected(metric: MetricSeparationReview) -> bool:
    return (
        _sealed(metric, MetricSeparationReview)
        and len(metric.vertices) == 4 and len(metric.operation_edges) == 4
        and len(metric.carrier_distance_rows) == 6
        and len(metric.operation_distance_rows) == 6
        and metric.carrier_distance_census == ((0, 6),)
        and metric.operation_distance_census == ((1, 4), (2, 2))
        and metric.operation_diameter == 2
        and (metric.source_sink_carrier_distance,
             metric.source_sink_operation_distance) == (0, 2)
        and (metric.intermediate_carrier_distance,
             metric.intermediate_operation_distance) == (0, 2)
        and (metric.literal_state_count, metric.structural_state_count,
             metric.oriented_isomorphism_state_count,
             metric.carrier_point_count) == (4, 4, 3, 1)
        and not metric.carrier_projection_injective
        and not metric.carrier_projection_has_inverse_metric_section
        and not metric.carrier_zero_implies_operation_zero
    )


def _clean_expected(report: CleanRoomGuardedHistoryAdapterReview) -> bool:
    return (
        report.identifier == REVIEW_IDENTIFIER
        and not report.production_module_imported_by_clean_phase
        and not report.work2_modules_imported
        and not report.work2_modules_executed
        and _sealed(report.ancestry, AncestryReview)
        and (report.ancestry.frozen_commit,
             report.ancestry.current_audit_anchor,
             report.ancestry.common_ancestor,
             report.ancestry.frozen_commits_after_ancestor,
             report.ancestry.current_commits_after_ancestor)
            == (FROZEN_COMMIT,
                "ec8e8447f47e54efe0d000b2a81c4a746bb88e71",
                "49d0fb7b9d5bbc2ebd1d881386c6fbb46560f143", 50, 49)
        and not report.ancestry.frozen_checkout_performed
        and not report.ancestry.frozen_modules_imported
        and report.source_pins == _source_pin_rows()
        and all(row[3] for row in report.source_pins)
        and _historical_expected(report.frozen_blobs, report.ledger_projections)
        and _diamond_expected(report.v4_diamond)
        and _metric_expected(report.metric_separation)
        and len(report.absent_arrows) == 10
        and all(_sealed(row, AbsentArrow) and not row.exists
                for row in report.absent_arrows)
        and not report.bounded_history_evidence_is_realization
        and not report.structural_equality_is_literal_lineage_equality
        and not report.carrier_metric_is_operation_metric
        and not report.automatic_theorem_transport
        and not report.global_coherence_claimed
        and len(report.retained_nonclaims) == 8
    )


def verify_clean_room_review(report: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, CleanRoomGuardedHistoryAdapterReview)
        and report == _make_clean()
        and _clean_expected(report)
    ))


def build_clean_room_review() -> CleanRoomGuardedHistoryAdapterReview:
    report = _make_clean()
    if not verify_clean_room_review(report):
        raise AssertionError("invalid Work-145 clean-room reconstruction")
    return report


# The production import deliberately lives below the complete clean builder.
@lru_cache(maxsize=1)
def review_public_artifacts() -> GuardedHistoryAdapterReview:
    clean = build_clean_room_review()
    from . import guarded_history_adapter as public

    report = public.build_work145_guarded_history_adapter_report()
    production_sha = hashlib.sha256(
        (_root() / "apoly/guarded_history_adapter.py").read_bytes()
    ).hexdigest()

    ancestry = report.ancestry
    ancestry_exact = (
        (ancestry.frozen_commit, ancestry.frozen_source_ref,
         ancestry.current_audit_anchor, ancestry.common_ancestor,
         ancestry.frozen_commits_after_ancestor,
         ancestry.current_commits_after_ancestor, ancestry.frozen_blob_count)
        == (clean.ancestry.frozen_commit, "origin/main",
            clean.ancestry.current_audit_anchor, clean.ancestry.common_ancestor,
            clean.ancestry.frozen_commits_after_ancestor,
            clean.ancestry.current_commits_after_ancestor, 10)
        and not ancestry.frozen_checkout_performed
        and not ancestry.frozen_modules_imported
    )

    frozen_blob_pins_exact = tuple(
        (row.path, row.blob_oid, row.byte_count, row.sha256)
        for row in report.frozen_blob_pins
    ) == tuple(
        (row.relative_path, row.blob_oid, row.byte_count, row.sha256)
        for row in clean.frozen_blobs
    )
    expected_current_oids = (
        "3c7bc700766257d7ae7cca59cbcd23df3b0a3464",
        "8ff0ed8031db20123dc4496e528395d656af1df5",
        "0ac815e1a10efd8a547a6dfc7f251da86e316af0",
        "41a56c95ef0e0ecebf626b72d23a479d0ce4757d",
        "working-tree/formal-source",
    )
    current_source_pins_exact = (
        tuple((row.path, row.sha256) for row in report.current_source_pins)
            == SOURCE_PINS
        and tuple(row.blob_oid for row in report.current_source_pins)
            == expected_current_oids
    )

    ledger_claims_exact = tuple(
        (
            row.claim_identifier, row.status, row.canonical_record_sha256,
            row.evidence_paths, row.coefficient_tag.value,
            row.record_parsed_only_in_replay_mode, row.work2_reexecuted,
        )
        for row in report.ledger_claims
    ) == tuple(
        (
            row.record_identifier, row.record_status, row.record_sha256,
            row.evidence, row.coefficient_tag,
            row.parsed_only_in_replay_mode, row.work2_reexecuted,
        )
        for row in clean.ledger_projections
    )

    def projection_facts_exact(public_row: object, index: int) -> bool:
        return all(
            getattr(public_row, name) == value
            for name, value in clean.ledger_projections[index].aggregate_facts
        )

    residual = report.residual_joins
    residual_joins_exact = (
        projection_facts_exact(residual, 0)
        and residual.claim_digest == report.ledger_claims[0].digest
        and residual.coefficient_tag.value == "F2^4/XOR"
        and residual.certificate_digest
            == "fcf260812231846f8db54fb402e2ea71e4492e2c2cf4ced33b65f792322b2003"
        and residual.parent_work40_digest
            == "c3bf1d8a5f4bc0b24e8065ada188d7c59a7199cddaafd8b0173460351de47cc7"
        and residual.parent_h1_digest
            == "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
        and residual.accepted_cycle_length_profile == ((4, 267),)
        and residual.branch_depth_profile == (((3, 1), 267),)
        and residual.peak_profile == (("1-3/2-2", 256), ("2-2/2-2", 11))
        and not residual.bulk_rows_serialized
        and not residual.finite_h1_killed
        and not residual.finite_descendant_reduction
        and not residual.global_theorem
    )

    inverse = report.guarded_inverse
    guarded_inverse_exact = (
        projection_facts_exact(inverse, 1)
        and inverse.claim_digest == report.ledger_claims[1].digest
        and inverse.coefficient_tag.value == "F2^4/XOR"
        and inverse.certificate_digest
            == "f78ebbf8359d33e1d07754464e5331ebd8bd8634de68145898189950b93fec35"
        and inverse.parent_work45_digest
            == "dfe37a054fe81be7e4c62431e69815926590119fbb3aa92990dcb688fa323425"
        and inverse.inverse_word_length_profile == ((1, 279), (2, 36))
        and inverse.evaluation_support_size_profile == ((1, 279), (3, 36))
        and inverse.selected_composable_count == 315
        and inverse.selected_exact_reverse_count == 315
        and inverse.selected_equal_defect_count == 315
        and inverse.selected_zero_total_defect_count == 315
        and not inverse.bulk_rows_serialized
        and inverse.finite_named_torus_pi1_trivial
        and not inverse.arbitrary_descendant_simple_connectivity
        and not inverse.global_theorem
    )

    choice = report.compatible_choice
    compatible_choice_exact = (
        projection_facts_exact(choice, 2)
        and choice.claim_digest == report.ledger_claims[2].digest
        and choice.coefficient_tag.value == "F2^4/XOR"
        and choice.certificate_digest
            == "b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b"
        and choice.parent_work49_digest
            == "a77c40421c6ed4c4dfe0374506beafabb4d429601847b2c2788842712ae25cd1"
        and choice.connector_depth_profile
            == (((0, 1), 393), ((1, 1), 26), ((1, 2), 16), ((2, 0), 1))
        and choice.critical_shape_profile
            == (("square", 70), ("mixed", 15), ("long", 346),
                ("same-face-stellar-prism", 5), ("six-square-cube", 0))
        and not choice.bulk_rows_serialized
        and choice.move_slide_saturation and choice.endpoint_gap_saturation
        and not choice.all_593_survivors_reduced
        and choice.critical_boundaries_closed
        and not choice.critical_triple_coherence
        and not choice.compatible_choice_lemma
        and not choice.arbitrary_descendant_locality
        and not choice.finite_descendant_reduction
        and not choice.global_theorem
    )

    edge_lookup = {
        (row.source, row.target): row for row in clean.v4_diamond.edges
    }
    histories_exact = len(report.v4_histories) == len(clean.v4_diamond.routes) == 2
    if histories_exact:
        for public_history, route in zip(
            report.v4_histories, clean.v4_diamond.routes, strict=True,
        ):
            histories_exact = histories_exact and (
                public_history.coefficient_tag.value == "Z^3/addition"
                and public_history.state_bits == route.states
                and public_history.generator_identifiers
                    == route.work133_generator_identifiers
                and public_history.total_face_word
                    == public_history.target_face_word
                    == route.work133_face_word_sum
                and public_history.path_length == route.operation_length == 2
                and public_history.composable and public_history.reaches_target_bits
                and public_history.every_step_carrier_equal
                and public_history.every_step_phi_equal
                and (
                    public_history.source.intrinsic_snapshot_digest,
                    public_history.intermediate.intrinsic_snapshot_digest,
                    public_history.sink.intrinsic_snapshot_digest,
                ) == route.literal_snapshot_digests
                and len(public_history.steps) == 2
            )
            for public_step in public_history.steps:
                clean_edge = edge_lookup[
                    (public_step.source_bits, public_step.target_bits)
                ]
                histories_exact = histories_exact and (
                    public_step.coefficient_tag.value == "Z^3/addition"
                    and public_step.face_word_column
                        == route.work133_face_word_vectors[public_step.step_index]
                    and (public_step.center, public_step.direction,
                         public_step.variant, public_step.occurrence_identifier,
                         public_step.schema_digest,
                         public_step.composed_occurrence_digest,
                         public_step.fresh_occurrence_digest)
                        == (clean_edge.center, clean_edge.direction,
                            clean_edge.variant, clean_edge.occurrence_identifier,
                            clean_edge.schema_digest, clean_edge.occurrence_digest,
                            clean_edge.fresh_occurrence_digest)
                    and public_step.common_carrier_digest
                        == clean_edge.common_carrier_digest
                    and public_step.changed_decoration_codes
                        == clean_edge.changed_decoration_codes
                    and public_step.carrier_equal
                    and public_step.oriented_tetrahedra_equal
                    and public_step.boundary_chain_equal
                    and public_step.exact_inverse_replay
                    and not public_step.uses_requested_target
                    and not public_step.uses_phi_oracle
                    and public_step.literal_occurrence_equal_to_fresh
                        == clean_edge.literal_occurrence_equal_to_fresh
                    and public_step.structural_occurrence_equal_to_fresh
                        == clean_edge.structural_occurrence_equal_to_fresh
                )

    diamond = report.operation_diamond
    metric = clean.metric_separation
    operation_diamond_exact = (
        diamond.coefficient_tag.value == "Z^3/addition"
        and diamond.state_bits == metric.vertices
        and diamond.forward_edges == metric.operation_edges
        and (diamond.typed_reverse_edge_count, diamond.length_two_path_count,
             diamond.operation_distance_source_to_sink,
             diamond.undirected_operation_diameter,
             diamond.declared_two_cell_count,
             diamond.open_parallel_boundary_candidate_count)
            == (4, 2, metric.source_sink_operation_distance,
                metric.operation_diameter, 0, 1)
        and (diamond.constant_carrier_object_count,
             diamond.identified_unordered_state_pair_count,
             diamond.maximum_state_fiber_diameter,
             diamond.contracted_forward_edge_count,
             diamond.carrier_distance_source_to_sink)
            == (metric.carrier_point_count, 6, 2, 4,
                metric.source_sink_carrier_distance)
        and not diamond.inverse_metric_section_exists
        and not diamond.positive_colipschitz_lower_bound_exists
        and (diamond.safe_shared_endpoint_state_count,
             diamond.safe_shared_operation_occurrence_count,
             diamond.composed_fresh_literal_match_count,
             diamond.composed_fresh_structural_match_count,
             diamond.lineage_name_mismatch_count)
            == (2, 0, clean.v4_diamond.composed_fresh_literal_match_count,
                clean.v4_diamond.composed_fresh_structural_match_count,
                clean.v4_diamond.lineage_name_mismatch_count)
        and diamond.canonical_target_literal_equal_to_composed_sink
            == clean.v4_diamond.canonical_target_literal_equal_to_composed_sink
        and diamond.canonical_target_structural_equal_to_composed_sink
            == clean.v4_diamond.canonical_target_structural_equal_to_composed_sink
        and diamond.work142_report_digest
            == "acf02a9a555fbc546301b6adb2336494569fad9896598c81261c82547f554b11"
        and diamond.work143_report_digest
            == "da1ee22a86259432f57721f1b5d2a0ca44d3f7ce0f37aa303826efdd95425fd3"
    )

    policy = report.policy
    policy_and_absent_arrows_exact = (
        policy.relation_valued_work2 and not policy.function_valued_work2
        and not policy.work2_bulk_rows_serialized and not policy.work2_reexecuted
        and not policy.frozen_sources_read_by_default
        and policy.current_v4_occurrences_materialized
        and not policy.coefficient_tags_merged
        and not policy.carrier_ontologies_merged
        and policy.equality_levels == (
            "literal occurrence equality retains semantic lineage name",
            "structural occurrence equality forgets semantic_name only",
            "endpoint equality does not identify operation occurrences",
            "carrier equality does not identify decorated operation states",
        )
        and tuple((row.source, row.target, row.missing_evidence)
                  for row in policy.precise_absent_arrows)
            == tuple((row.source, row.target, row.reason)
                     for row in clean.absent_arrows)
        and (policy.declared_native_two_cells,
             policy.declared_native_three_cells) == (0, 0)
        and policy.retained_nonclaims == (
            "no Work2 witness row is reconstructed from an aggregate digest",
            "no relation is promoted to a deterministic selected function",
            "no cross-coefficient arithmetic is performed",
            "no common sink is promoted to a two- or three-cell",
            "no finite named-carrier result is transported globally",
        )
    )
    promoted_claims_exact = report.promoted_claims == (
        "three canonical frozen Work2 claims are exposed as sealed aggregate relation projections without module execution",
        "the four current v4 occurrences form two exact composable length-two Z^3 histories with a literal common source and sink",
        "all four composed occurrences equal fresh occurrences after forgetting only semantic_name; exactly the two first steps are literal lineage matches",
        "the one-object carrier projection has distance zero while the operation diamond has source-to-sink distance and diameter two",
        "the shared mathematics is weighted guarded history, common sinks, inverse cancellation, and explicit filler obstruction",
    )
    retained_nonclaims_exact = report.retained_nonclaims == (
        "the Work2 aggregate rows are not serialized and are not reexecuted",
        "F2^4/XOR and Z^3/addition remain different coefficient systems",
        "the Work2 torus and v4 tetrahedral carriers have no comparison arrow",
        "parallel histories and equal endpoints do not declare a two-cell",
        "no coherent three-cell, compatible-choice theorem, arbitrary-descendant theorem, or ETP/EML arrow is supplied",
    )

    attacks = public.focused_attacks(report)
    source_exact = production_sha == PUBLIC_MODULE_SHA256
    report_exact = (
        report.digest == EXPECTED_PUBLIC_REPORT_DIGEST
        and public.verify_work145_guarded_history_adapter_report(report)
    )
    flags = (
        source_exact, report_exact, ancestry_exact, frozen_blob_pins_exact,
        current_source_pins_exact, ledger_claims_exact, residual_joins_exact,
        guarded_inverse_exact, compatible_choice_exact, histories_exact,
        operation_diamond_exact, policy_and_absent_arrows_exact,
        promoted_claims_exact, retained_nonclaims_exact,
        report.focused_attack_count == len(attacks) == 24
            and all(passed for _name, passed in attacks),
    )
    comparison = _seal(PublicArtifactComparison(
        report.identifier, production_sha, report.digest,
        source_exact, report_exact, ancestry_exact, frozen_blob_pins_exact,
        current_source_pins_exact, ledger_claims_exact, residual_joins_exact,
        guarded_inverse_exact, compatible_choice_exact, histories_exact,
        operation_diamond_exact, policy_and_absent_arrows_exact,
        promoted_claims_exact, retained_nonclaims_exact, len(attacks),
        all(flags), "",
    ))
    result = _seal(GuardedHistoryAdapterReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))
    if not verify_guarded_history_adapter_review(result):
        raise AssertionError("Work-145 public artifacts diverge from clean evidence")
    return result


def verify_guarded_history_adapter_review(report: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, GuardedHistoryAdapterReview)
        and report.identifier == REVIEW_IDENTIFIER
        and (not EXPECTED_COMBINED_DIGEST
             or report.digest == EXPECTED_COMBINED_DIGEST)
        and verify_clean_room_review(report.clean_room)
        and _sealed(report.public_comparison, PublicArtifactComparison)
        and (not EXPECTED_PUBLIC_COMPARISON_DIGEST
             or report.public_comparison.digest
                == EXPECTED_PUBLIC_COMPARISON_DIGEST)
        and report.public_comparison.all_public_artifacts_match
        and report.public_comparison.production_attack_count == 24
    ))


def _mutate_clean(
    base: CleanRoomGuardedHistoryAdapterReview, **changes: object,
) -> CleanRoomGuardedHistoryAdapterReview:
    return _seal(replace(base, **changes, digest=""))


def focused_attack_check() -> tuple[tuple[str, bool], ...]:
    base = build_clean_room_review()

    def changed_fact(
        row: LedgerProjectionReview, name: str, value: int | bool | str,
    ) -> LedgerProjectionReview:
        facts = tuple((key, value if key == name else old)
                      for key, old in row.aggregate_facts)
        return _seal(replace(row, aggregate_facts=facts, digest=""))

    first_blob = base.frozen_blobs[0]
    bad_blob = _seal(replace(first_blob, module_imported=True, digest=""))
    first_ledger = base.ledger_projections[0]
    bad_ledger = changed_fact(first_ledger, "finite_h1_killed", True)
    second_ledger = base.ledger_projections[1]
    bad_selected = changed_fact(
        second_ledger, "arbitrary_descendant_simple_connectivity", True,
    )
    third_ledger = base.ledger_projections[2]
    bad_three_cell = changed_fact(third_ledger, "coherent_three_cell_count", 436)
    diamond = base.v4_diamond
    bad_lineage = _seal(replace(
        diamond, literal_occurrence_lineages_equal=True, digest="",
    ))
    bad_structural = _seal(replace(
        diamond, structural_history_projections_equal=True, digest="",
    ))
    bad_face_word = _seal(replace(
        diamond, face_word_projection_faithful=True, digest="",
    ))
    bad_two_cell = _seal(replace(
        diamond, comparison_two_cell_count=1, digest="",
    ))
    metric = base.metric_separation
    bad_metric = _seal(replace(
        metric, source_sink_operation_distance=0, digest="",
    ))
    bad_inverse = _seal(replace(
        metric, carrier_projection_has_inverse_metric_section=True, digest="",
    ))
    first_arrow = base.absent_arrows[0]
    bad_arrow = _seal(replace(first_arrow, exists=True, digest=""))
    attacks = (
        (
            "claim a Work2 implementation import",
            _mutate_clean(base, work2_modules_imported=True),
        ),
        (
            "claim a Work2 implementation execution",
            _mutate_clean(base, work2_modules_executed=True),
        ),
        (
            "mutate a frozen module blob",
            _mutate_clean(base, frozen_blobs=(bad_blob,) + base.frozen_blobs[1:]),
        ),
        (
            "claim Work2-41 kills all finite H1",
            _mutate_clean(base, ledger_projections=(bad_ledger,)
                          + base.ledger_projections[1:]),
        ),
        (
            "globalize Work2-46 simple connectivity",
            _mutate_clean(base, ledger_projections=(base.ledger_projections[0],
                          bad_selected, base.ledger_projections[2])),
        ),
        (
            "promote Work2-50 boundaries to three-cells",
            _mutate_clean(base, ledger_projections=base.ledger_projections[:2]
                          + (bad_three_cell,)),
        ),
        (
            "identify literal occurrence lineages",
            _mutate_clean(base, v4_diamond=bad_lineage),
        ),
        (
            "identify the two distinct name-forgotten histories",
            _mutate_clean(base, v4_diamond=bad_structural),
        ),
        (
            "make the face-word projection faithful",
            _mutate_clean(base, v4_diamond=bad_face_word),
        ),
        (
            "invent a comparison two-cell",
            _mutate_clean(base, v4_diamond=bad_two_cell),
        ),
        (
            "collapse operation distance into carrier distance",
            _mutate_clean(base, metric_separation=bad_metric),
        ),
        (
            "invent an inverse metric section",
            _mutate_clean(base, metric_separation=bad_inverse),
        ),
        (
            "turn an absent arrow into a map",
            _mutate_clean(base, absent_arrows=(bad_arrow,) + base.absent_arrows[1:]),
        ),
        (
            "erase an absent-arrow boundary",
            _mutate_clean(base, absent_arrows=base.absent_arrows[:-1]),
        ),
        (
            "promote documentary evidence to realization",
            _mutate_clean(base, bounded_history_evidence_is_realization=True),
        ),
        (
            "identify structural and literal equality",
            _mutate_clean(base, structural_equality_is_literal_lineage_equality=True),
        ),
        (
            "identify carrier and operation metrics",
            _mutate_clean(base, carrier_metric_is_operation_metric=True),
        ),
        (
            "invent automatic theorem transport",
            _mutate_clean(base, automatic_theorem_transport=True),
        ),
        (
            "invent global coherence",
            _mutate_clean(base, global_coherence_claimed=True),
        ),
    )
    return tuple((name, not verify_clean_room_review(row))
                 for name, row in attacks)


def self_check(*, compare_public: bool = True) -> bool:
    clean = build_clean_room_review()
    return (
        verify_clean_room_review(clean)
        and (not EXPECTED_CLEAN_DIGEST or clean.digest == EXPECTED_CLEAN_DIGEST)
        and all(passed for _name, passed in focused_attack_check())
        and (
            not compare_public
            or verify_guarded_history_adapter_review(review_public_artifacts())
        )
    )


if __name__ == "__main__":
    clean_room = build_clean_room_review()
    print("clean-room", clean_room.digest)
    print("attacks", focused_attack_check())
    combined = review_public_artifacts()
    print("public", combined.public_comparison.digest)
    print("combined", combined.digest)
