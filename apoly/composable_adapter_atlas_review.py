"""Independent Work-147 review of the composable-adapter experiment screen.

The clean phase reconstructs the six-lane readiness boundary without
importing the production module.  Only after that report is sealed does the
lazy public phase import :mod:`apoly.composable_adapter_atlas` and compare its
typed projections.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
import json
from pathlib import Path
from typing import Callable, TypeVar


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_COMPARISON_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "PinReview", "ObjectBoundary",
    "ProbeBoundary", "SquareBoundary", "CleanAdapterAtlasReview",
    "PublicComparison", "ComposableAdapterAtlasReview",
    "build_clean_room_review", "verify_clean_room_review",
    "review_public_artifacts", "verify_composable_adapter_atlas_review",
    "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work147-composable-adapter-atlas-clean-review/v1"
PUBLIC_MODULE_SHA256 = "9475e53dab69027b0c3496046b8de478df020f95d69aad1487be3c0fd889d3a0"
PUBLIC_REPORT_DIGEST = "defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764"
EXPECTED_CLEAN_DIGEST = "b5ce81e66cd19481132a5ac3f366ca9eae7c671797bc4a3d139e3644380dce23"
EXPECTED_PUBLIC_COMPARISON_DIGEST = "67b3a71a8441b715fbc3e62f4a6068b156e7cb0d27f1add939b1aab167026d31"
EXPECTED_COMBINED_DIGEST = "1187173e260f65278b21b2b7a251ffb0bbd79e25e94f282a7db236bb01cb57cc"


SOURCE_ROWS = (
    (132, "apoly/scalar_jet_kernel.py",
     "799898c20f7babf79ec49ad3405f07c9ad897231d797c9f6dab0add9ae32417f"),
    (137, "apoly/path_self_witness_work137.py",
     "14bc436793fe058021a8b2e25afb65e9d6b415a78f4f02e47850a12275d694cf"),
    (138, "apoly/occurrence_fiber_work138.py",
     "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c"),
    (144, "apoly/colored_factorization_fibers.py",
     "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951"),
    (145, "apoly/guarded_history_adapter.py",
     "d11dba9fa28e29103126caa44d44c06e5db04949c4cb7483b9a7fca37e9a703c"),
    (146, "apoly/typed_defect_ladder.py",
     "6239d7922790487868bcf66b1785f2adf509a0670ac22f7b8d388a187a0c5582"),
)


T = TypeVar("T")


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


def _sealed(value: object, cls: type[object]) -> bool:
    return type(value) is cls and value == _seal(replace(value, digest=""))


def _fails_closed(check: Callable[[], bool]) -> bool:
    try:
        return check() is True
    except (AttributeError, KeyError, OSError, TypeError, ValueError):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True)
class PinReview:
    work: int
    path: str
    expected_sha256: str
    actual_sha256: str
    exact: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ObjectBoundary:
    identifier: str
    coefficients: str
    chain_degrees: tuple[int, ...]
    constructed: bool
    evidence: str
    digest: str


@dataclass(frozen=True, slots=True)
class ProbeBoundary:
    lane: str
    readiness: str
    arrow_state: str
    coefficient_map: str | None
    shared_semantics: bool
    chain_square: bool
    connecting: bool
    branch_map: str | None
    next_work: int
    earned_boundary: str
    digest: str


@dataclass(frozen=True, slots=True)
class SquareBoundary:
    identifier: str
    arrow_states: tuple[str, str, str]
    coefficient_compatible: bool
    commutes: bool | None
    supplied_cells: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanAdapterAtlasReview:
    identifier: str
    source_pins: tuple[PinReview, ...]
    objects: tuple[ObjectBoundary, ...]
    probes: tuple[ProbeBoundary, ...]
    squares: tuple[SquareBoundary, ...]
    priority_order: tuple[str, ...]
    absent_arrow_count: int
    new_literal_arrow_count: int
    supplied_higher_cell_count: int
    protocol_is_global_category: bool
    corpus_complete: bool
    production_imported: bool
    nonclaims: tuple[str, ...]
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
class ComposableAdapterAtlasReview:
    identifier: str
    clean: CleanAdapterAtlasReview
    public: PublicComparison
    digest: str


def _build_pins() -> tuple[PinReview, ...]:
    rows = []
    for work, path, expected in SOURCE_ROWS:
        actual = hashlib.sha256((_root() / path).read_bytes()).hexdigest()
        rows.append(_seal(PinReview(work, path, expected, actual,
                                    actual == expected, "")))
    return tuple(rows)


def _build_clean() -> CleanAdapterAtlasReview:
    objects = tuple(_seal(row) for row in (
        ObjectBoundary("work146-calibration", "Z", (0, 1, 2), True,
                       "literal short exact chain comparison", ""),
        ObjectBoundary("neutral-p4", "Z", (0, 1, 2, 3), True,
                       "exact H2=Z/2 target", ""),
        ObjectBoundary("colored-p4-source", "Z", (0, 1, 2, 3), False,
                       "construction deferred to Work148", ""),
        ObjectBoundary("root-cover", "C", (), False,
                       "shared branch cover absent", ""),
        ObjectBoundary("factor-chain", "Z", (), False,
                       "chain/tensor realization absent", ""),
        ObjectBoundary("common-history-coefficients", "unfixed", (), False,
                       "nontrivial coefficient span absent", ""),
        ObjectBoundary("joint-display", "none", (), False,
                       "restricted reconstruction hypothesis absent", ""),
    ))
    probes = tuple(_seal(row) for row in (
        ProbeBoundary("work146-calibration", "calibrated-existing-adapter",
                      "present", "id_Z", False, True, True, None, 147,
                      "calibration only", ""),
        ProbeBoundary("colored-p4", "chain-ready-source-missing", "unbuilt",
                      "id_Z", False, False, False, None, 148,
                      "first construction priority", ""),
        ProbeBoundary("root-eml", "needs-shared-branch-cover", "unbuilt",
                      "id_C", False, False, False, None, 150,
                      "relation and macro remain separate", ""),
        ProbeBoundary("factorization-chain-tensor",
                      "needs-chain-or-tensor-realization", "unbuilt", None,
                      True, False, False, None, 151,
                      "semantic equality is not a chain map", ""),
        ProbeBoundary("work2-current", "missing-nontrivial-coefficient-map",
                      "absent-on-frozen-evidence", None, False, False, False,
                      None, 152, "zero projection cannot pass", ""),
        ProbeBoundary("branching-reconstruction",
                      "needs-restricted-reconstruction-hypothesis",
                      "absent-on-frozen-evidence", None, False, False, False,
                      None, 153, "common descendants are insufficient", ""),
    ))
    squares = tuple(_seal(row) for row in (
        SquareBoundary("fine-coarse-neutral-p4",
                       ("unbuilt", "unbuilt", "unbuilt"), True, None, 0, ""),
        SquareBoundary("relation-cover-eml-root",
                       ("unbuilt", "unbuilt", "absent-on-frozen-evidence"),
                       True, None, 0, ""),
    ))
    return _seal(CleanAdapterAtlasReview(
        REVIEW_IDENTIFIER, _build_pins(), objects, probes, squares,
        ("colored-p4", "root-eml", "factorization-chain-tensor",
         "work2-current", "branching-reconstruction"),
        9, 0, 0, False, False, False,
        ("unbuilt is not zero", "absence is not permanent",
         "semantic cospan is not carrier map", "unknown square does not commute",
         "boundary does not supply higher cell"), "",
    ))


def verify_clean_room_review(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, CleanAdapterAtlasReview)
        and report == _build_clean()
        and (not require_frozen_digest or not EXPECTED_CLEAN_DIGEST
             or report.digest == EXPECTED_CLEAN_DIGEST)
        and (not replay_sources or all(row.exact for row in report.source_pins))
        and not report.production_imported
        and not report.protocol_is_global_category
        and not report.corpus_complete
        and report.absent_arrow_count == 9
        and report.new_literal_arrow_count == 0
        and report.supplied_higher_cell_count == 0
        and len(report.probes) == 6
        and report.probes[1].readiness == "chain-ready-source-missing"
        and report.probes[4].coefficient_map is None
        and all(row.commutes is None and row.supplied_cells == 0
                for row in report.squares)
    ))


def build_clean_room_review() -> CleanAdapterAtlasReview:
    report = _build_clean()
    if not verify_clean_room_review(report, require_frozen_digest=False):
        raise AssertionError("invalid Work147 clean review")
    return report


def _comparison_rows(clean: CleanAdapterAtlasReview, public: object) -> tuple[tuple[str, bool], ...]:
    probes = {row.lane.value: row for row in public.probes}
    squares = {row.identifier: row for row in public.composition_candidates}
    objects = {row.identifier: row for row in public.objects}
    return (
        ("identifier", public.identifier == "Coh_poly/work147-composable-adapter-atlas/v1"),
        ("source-pin-works", tuple(row.work for row in public.source_pins)
         == tuple(row.work for row in clean.source_pins)),
        ("calibration-present", probes["work146-calibration"].arrow_state.value
         == clean.probes[0].arrow_state),
        ("calibration-chain", probes["work146-calibration"].chain_square_checked
         and probes["work146-calibration"].connecting_computed),
        ("neutral-p4-present", objects["neutral-p4"].constructed
         and objects["neutral-p4"].chain_degrees == (0, 1, 2, 3)),
        ("colored-p4-unbuilt", probes["colored-p4"].readiness.value
         == clean.probes[1].readiness and not probes["colored-p4"].chain_square_checked),
        ("root-cover-missing", probes["root-eml"].readiness.value
         == clean.probes[2].readiness and probes["root-eml"].branch_map is None),
        ("factor-semantic-only", probes["factorization-chain-tensor"].shared_semantic_codomain
         and not probes["factorization-chain-tensor"].chain_square_checked),
        ("history-coefficients-missing", probes["work2-current"].readiness.value
         == clean.probes[4].readiness and probes["work2-current"].coefficient_map is None),
        ("branching-converse-missing", probes["branching-reconstruction"].readiness.value
         == clean.probes[5].readiness and not probes["branching-reconstruction"].preserves_composition),
        ("p4-square-unbuilt", squares["fine-coarse-neutral-p4"].commutes is None
         and squares["fine-coarse-neutral-p4"].supplied_comparison_cell_count == 0),
        ("root-triangle-unbuilt", squares["relation-cover-eml-root"].commutes is None
         and squares["relation-cover-eml-root"].direct_arrow.value
             == "absent-on-frozen-evidence"),
        ("priority", tuple(row.value for row in public.priority_order)
         == clean.priority_order),
        ("absence-count", len(public.absent_arrows) == clean.absent_arrow_count
         and not any(row.permanent_impossibility for row in public.absent_arrows)),
        ("no-new-arrows-or-cells", public.new_literal_arrow_count == 0
         and public.supplied_new_higher_cell_count == 0),
        ("not-global", not public.protocol_is_global_category
         and not public.candidate_corpus_claimed_complete),
    )


def review_public_artifacts(
    clean: CleanAdapterAtlasReview | None = None,
) -> ComposableAdapterAtlasReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("clean review not frozen")
    public_module = importlib.import_module("apoly.composable_adapter_atlas")
    public = public_module.self_check(replay_sources=True)
    production_sha = hashlib.sha256(
        (_root() / "apoly/composable_adapter_atlas.py").read_bytes()
    ).hexdigest()
    comparison = _seal(PublicComparison(
        production_sha, public.digest, _comparison_rows(clean, public),
        tuple(public_module.focused_attacks(public)), clean.digest, "",
    ))
    return _seal(ComposableAdapterAtlasReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))


def verify_composable_adapter_atlas_review(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, ComposableAdapterAtlasReview)
        and report == review_public_artifacts(report.clean)
        and verify_clean_room_review(
            report.clean, replay_sources=replay_sources,
            require_frozen_digest=require_frozen_digest,
        )
        and _sealed(report.public, PublicComparison)
        and report.public.production_sha256 == PUBLIC_MODULE_SHA256
        and report.public.production_report_digest == PUBLIC_REPORT_DIGEST
        and report.public.clean_digest == report.clean.digest
        and all(value for _name, value in report.public.comparison_rows)
        and all(value for _name, value in report.public.production_attack_rows)
        and (not require_frozen_digest or not EXPECTED_PUBLIC_COMPARISON_DIGEST
             or report.public.digest == EXPECTED_PUBLIC_COMPARISON_DIGEST)
        and (not require_frozen_digest or not EXPECTED_COMBINED_DIGEST
             or report.digest == EXPECTED_COMBINED_DIGEST)
    ))


def _mutate(report: CleanAdapterAtlasReview, **updates: object) -> CleanAdapterAtlasReview:
    return _seal(replace(report, **updates, digest=""))


def focused_attacks(
    report: CleanAdapterAtlasReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    base = report or build_clean_room_review()
    p4 = replace(base.probes[1], arrow_state="present", chain_square=True)
    root = replace(base.probes[2], branch_map="principal")
    history = replace(base.probes[4], coefficient_map="zero", earned_boundary="passes")
    square = _seal(replace(base.squares[0], commutes=True, digest=""))
    attacks = (
        ("globalize protocol", _mutate(base, protocol_is_global_category=True)),
        ("complete corpus", _mutate(base, corpus_complete=True)),
        ("invent P4 map", _mutate(base, probes=base.probes[:1] + (_seal(replace(p4, digest="")),) + base.probes[2:])),
        ("select root branch", _mutate(base, probes=base.probes[:2] + (_seal(replace(root, digest="")),) + base.probes[3:])),
        ("accept zero coefficient map", _mutate(base, probes=base.probes[:4] + (_seal(replace(history, digest="")),) + base.probes[5:])),
        ("declare square commuting", _mutate(base, squares=(square,) + base.squares[1:])),
        ("invent higher cell", _mutate(base, supplied_higher_cell_count=1)),
        ("erase absence", _mutate(base, absent_arrow_count=0)),
    )
    return tuple((name, not verify_clean_room_review(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for name, candidate in attacks)


def self_check(*, replay_sources: bool = True, compare_public: bool = True) -> bool:
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean, replay_sources=replay_sources):
        return False
    if not all(value for _name, value in focused_attacks(clean)):
        return False
    if not compare_public:
        return True
    return verify_composable_adapter_atlas_review(
        review_public_artifacts(clean), replay_sources=replay_sources,
    )
