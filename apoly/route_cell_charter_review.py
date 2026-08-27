"""Independent Work-169 reconstruction and lazy public comparison.

The clean phase reconstructs the RouteCell charter boundary without importing
the production module.  Only after sealing that result does the public phase
load production and compare its typed projections and mutation rejection.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib.util
import json
from pathlib import Path
import sys


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256", "PUBLIC_REPORT_DIGEST",
    "EXPECTED_CLEAN_DIGEST", "EXPECTED_PUBLIC_DIGEST",
    "EXPECTED_COMBINED_DIGEST", "PinReview", "CleanPrimary",
    "CleanControl", "CleanWork169Review", "PublicComparison",
    "Work169IndependentReview", "build_clean_room_review",
    "verify_clean_room_review", "review_public_artifacts",
    "verify_work169_independent_review", "focused_attacks", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work169-route-cell-charter-clean-review/v1"
PUBLIC_MODULE_SHA256 = "618c7ae4d194bd21d0d7a6aa249d0d9278cd18571b4d52b6b18e4b82a2eee18f"
PUBLIC_REPORT_DIGEST = "662a399b9ebd3da52c53a8a32778c42d8641f0a08d531cada230dbd08a6daa34"
EXPECTED_CLEAN_DIGEST = "5bcdda394eb87a3b2cb0b7a510588f7b94c88bc597b315036c71c57a5a4abe35"
EXPECTED_PUBLIC_DIGEST = "c357cd11146df1c6c316f85d5781e7de3607b10e9e304d07f2d74a2a14f7ccd7"
EXPECTED_COMBINED_DIGEST = "2ff0d1ab4cb52020dd57b807bf666e4d48e843ea61925bf490d9186c2ae7e9e9"


SOURCE_ROWS = (
    (136, "apoly/joint_display_work136.py",
     "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15"),
    (138, "apoly/occurrence_fiber_work138.py",
     "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c"),
    (141, "apoly/unit_operation_geometry.py",
     "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5"),
    (144, "apoly/colored_factorization_fibers.py",
     "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951"),
    (159, "apoly/structured_defect_splits.py",
     "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494"),
    (160, "apoly/chain_split_obstructions.py",
     "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75"),
    (165, "apoly/virtual_indexed_families.py",
     "7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1"),
    (166, "apoly/hdag_typed_transfer.py",
     "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0"),
    (168, "apoly/faithful_core_fiber_synthesis.py",
     "30b1ffa1f5c769ff5cab92f8393258b896e15ef4cf3b6c0cea0dbc982d276f77"),
)


@dataclass(frozen=True, slots=True)
class PinReview:
    work: int
    path: str
    expected_sha256: str
    actual_sha256: str
    exact: bool


@dataclass(frozen=True, slots=True)
class CleanPrimary:
    identifier: str
    sector: str
    axis_bound: int
    chain_ranks: tuple[tuple[int, ...], ...]
    homology: tuple[tuple[str, ...], ...]
    state_cell_status: str
    literal_target_snapshot_count: int
    adjacent_calibration_count: int
    existing_indexed_structure: bool
    completed_future_field_count: int
    next_works: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class CleanControl:
    identifier: str
    kind: str
    source_work: int
    exact_counts: tuple[tuple[str, int], ...]
    boundary: str


@dataclass(frozen=True, slots=True)
class CleanWork169Review:
    identifier: str
    pins: tuple[PinReview, ...]
    primaries: tuple[CleanPrimary, ...]
    controls: tuple[CleanControl, ...]
    priority_order: tuple[int, ...]
    completed_construction_count: int
    known_p4_torsion_target_count: int
    predecessor_full_replay_count: int
    token_policy: str
    production_imported: bool
    candidate_corpus_complete: bool
    global_claim_count: int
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
class Work169IndependentReview:
    identifier: str
    clean: CleanWork169Review
    public: PublicComparison
    digest: str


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


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _file_sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def build_clean_room_review() -> CleanWork169Review:
    pins = tuple(PinReview(
        work, path, expected, _file_sha(path), _file_sha(path) == expected,
    ) for work, path, expected in SOURCE_ROWS)
    primaries = (
        CleanPrimary(
            "work169/factor-normalization-route-cell",
            "indexed-affine-factor-normalization", 4,
            ((16, 32, 24, 8, 1),), (("Z", "0", "0", "0", "0"),),
            "present-only-as-adjacent-calibration", 0, 1, True, 0,
            (170, 172, 177),
        ),
        CleanPrimary(
            "work169/occurrence-partition-route-cell",
            "occurrence-partition-forest", 3,
            ((1,), (2, 1), (5, 6, 3), (15, 31, 33, 16)),
            (("Z",), ("Z", "0"), ("Z", "0", "Z"),
             ("Z", "0", "Z/2", "0")),
            "present-on-frozen-evidence", 4, 0, False, 0,
            (170, 172, 173, 178),
        ),
    )
    controls = (
        CleanControl(
            "work169/checkerboard-joint-control",
            "pairwise-witnesses-not-joint", 136,
            (("histories_per_ensemble", 4), ("quotient_classes", 6),
             ("pair_support", 12), ("triple_support_per_ensemble", 4)),
            "equal pair support and multiplicity do not determine triple support",
        ),
        CleanControl(
            "work169/work44-noncubical-control",
            "noncubical-and-flag-without-cube", 141,
            (("native_2_cells", 83), ("literal_squares", 35),
             ("noncubical_2_cells", 48),
             ("forward_three_flags_without_cube", 1)),
            "a topological 2-cell or pairwise flag is not automatically a Boolean cube",
        ),
        CleanControl(
            "work169/coupled-color-control", "coupled-axes-not-boolean", 144,
            (("candidate_subsets", 8), ("distinct_outcomes", 5),
             ("admitted_3_cells", 0), ("H1_rank", 2)),
            "three named axes with colliding subset outcomes do not supply a 3-cell",
        ),
        CleanControl(
            "work169/colored-p4-chain-control",
            "degreewise-split-not-chain-split", 160,
            (("degreewise_split_arrows", 3), ("chain_split_arrows", 1),
             ("chain_obstructed_arrows", 2), ("obstruction_order", 2)),
            "degreewise route choices cannot be promoted to a chain section",
        ),
    )
    return _seal(CleanWork169Review(
        REVIEW_IDENTIFIER, pins, primaries, controls, tuple(range(170, 181)),
        0, 1, 0,
        "route, face, and simplex occurrences remain distinct when labels or vertex strings coincide",
        False, False, 0,
        (
            "factor Q4 is calibration rather than the target normalization carrier",
            "route fibers and comparison cells remain unbuilt",
            "formal Cech and state topology remain different types",
            "P4 torsion transport remains a target rather than an outcome",
            "no global route-cell ontology is claimed",
        ), "",
    ))


def verify_clean_room_review(
    report: object, *, verify_source_pins: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not CleanWork169Review:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if report != build_clean_room_review() or report.identifier != REVIEW_IDENTIFIER:
            return False
        if verify_source_pins and not all(row.exact for row in report.pins):
            return False
        if not (
            len(report.pins) == 9 and len(report.primaries) == 2
            and len(report.controls) == 4
            and tuple(row.work for row in report.pins)
                == (136, 138, 141, 144, 159, 160, 165, 166, 168)
            and tuple(row.axis_bound for row in report.primaries) == (4, 3)
            and sum(row.literal_target_snapshot_count
                    for row in report.primaries) == 4
            and sum(row.adjacent_calibration_count
                    for row in report.primaries) == 1
            and sum(row.completed_future_field_count
                    for row in report.primaries) == 0
            and report.completed_construction_count == 0
            and report.known_p4_torsion_target_count == 1
            and report.predecessor_full_replay_count == 0
            and "remain distinct" in report.token_policy
            and not report.production_imported
            and not report.candidate_corpus_complete
            and report.global_claim_count == 0
            and len(report.nonclaims) == 5
        ):
            return False
        return True
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, TypeError, ValueError):
        return False


def _load_public():
    path = _root() / "apoly/route_cell_charter.py"
    name = "work169_public_for_review"
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load Work169 production module")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def review_public_artifacts(
    clean: CleanWork169Review | None = None,
) -> Work169IndependentReview:
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean reconstruction")
    public = _load_public()
    report = public.build_work169_route_cell_charter_report()
    rows = (
        ("identifier", report.identifier == public.WORK169_IDENTIFIER),
        ("report digest", report.digest == PUBLIC_REPORT_DIGEST),
        ("source works", tuple(row.work for row in report.source_pins)
         == tuple(row.work for row in clean.pins)),
        ("source hashes", tuple(row.sha256 for row in report.source_pins)
         == tuple(row.expected_sha256 for row in clean.pins)),
        ("primary identifiers", tuple(row.identifier for row in report.primary_probes)
         == tuple(row.identifier for row in clean.primaries)),
        ("primary sectors", tuple(row.sector.value for row in report.primary_probes)
         == tuple(row.sector for row in clean.primaries)),
        ("axis bounds", tuple(row.axis_count_bound for row in report.primary_probes)
         == tuple(row.axis_bound for row in clean.primaries)),
        ("chain ranks", tuple(tuple(snapshot.chain_ranks
                                    for snapshot in row.chain_snapshots)
                              for row in report.primary_probes)
         == tuple(row.chain_ranks for row in clean.primaries)),
        ("homology", tuple(tuple(snapshot.homology
                                 for snapshot in row.chain_snapshots)
                           for row in report.primary_probes)
         == tuple(row.homology for row in clean.primaries)),
        ("state status", tuple(row.state_cell_state.value
                               for row in report.primary_probes)
         == tuple(row.state_cell_status for row in clean.primaries)),
        ("controls", tuple(row.identifier for row in report.control_probes)
         == tuple(row.identifier for row in clean.controls)),
        ("control kinds", tuple(row.kind.value for row in report.control_probes)
         == tuple(row.kind for row in clean.controls)),
        ("control counts", tuple(row.exact_counts for row in report.control_probes)
         == tuple(row.exact_counts for row in clean.controls)),
        ("priority", report.priority_order == clean.priority_order),
        ("zero route enumerations", report.completed_route_enumeration_count
         == clean.completed_construction_count == 0),
        ("zero comparison cells", report.supplied_route_comparison_cell_count == 0),
        ("zero chain bridge", report.completed_chain_bridge_count == 0),
        ("zero replay", report.predecessor_full_replay_count
         == clean.predecessor_full_replay_count == 0),
        ("token policy", report.token_policy == clean.token_policy),
        ("no global claim", not report.candidate_corpus_complete
         and not report.global_path_fibration_claimed
         and not report.cech_state_identification_claimed
         and not report.global_route_cell_ontology_claimed
         and clean.global_claim_count == 0),
    )
    attacks = public.focused_attacks(report)
    comparison = _seal(PublicComparison(
        _file_sha("apoly/route_cell_charter.py"), report.digest,
        rows, attacks, clean.digest, "",
    ))
    return _seal(Work169IndependentReview(
        REVIEW_IDENTIFIER, clean, comparison, "",
    ))


def verify_work169_independent_review(
    report: object, *, verify_source_pins: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work169IndependentReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_COMBINED_DIGEST):
            return False
        if not verify_clean_room_review(
            report.clean, verify_source_pins=verify_source_pins,
            require_frozen_digest=require_frozen_digest,
        ):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_PUBLIC_DIGEST != "TO_FREEZE"
                and public.digest != EXPECTED_PUBLIC_DIGEST):
            return False
        if not (
            public.production_sha256 == PUBLIC_MODULE_SHA256
            and public.production_report_digest == PUBLIC_REPORT_DIGEST
            and public.clean_digest == report.clean.digest
            and len(public.comparison_rows) == 20
            and all(value for _label, value in public.comparison_rows)
            and len(public.production_attack_rows) == 10
            and all(value for _label, value in public.production_attack_rows)
            and report == review_public_artifacts(report.clean)
        ):
            return False
        return True
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work169IndependentReview | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or review_public_artifacts()
    clean = report.clean
    candidates = (
        ("claim production imported cleanly", _seal(replace(
            clean, production_imported=True, digest=""))),
        ("erase a primary", _seal(replace(
            clean, primaries=clean.primaries[:-1], digest=""))),
        ("erase a control", _seal(replace(
            clean, controls=clean.controls[:-1], digest=""))),
        ("invent completed construction", _seal(replace(
            clean, completed_construction_count=1, digest=""))),
        ("erase torsion target", _seal(replace(
            clean, known_p4_torsion_target_count=0, digest=""))),
        ("claim corpus complete", _seal(replace(
            clean, candidate_corpus_complete=True, digest=""))),
        ("claim global structure", _seal(replace(
            clean, global_claim_count=1, digest=""))),
    )
    return tuple((label, not verify_clean_room_review(
        candidate, verify_source_pins=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check() -> Work169IndependentReview:
    report = review_public_artifacts()
    if not verify_work169_independent_review(report):
        raise AssertionError("Work169 independent review failed")
    if not all(rejected for _, rejected in focused_attacks(report)):
        raise AssertionError("Work169 review attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print("clean", built.clean.digest)
    print("public", built.public.digest)
    print("combined", built.digest)
    print("focused-attacks", len(focused_attacks(built)))
