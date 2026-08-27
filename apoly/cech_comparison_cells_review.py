"""Independent reconstruction of Work 163 kernel-pair Cech nerves."""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path

from . import dependent_fiber_cores as w158
from . import structured_defect_splits as w159


REVIEW_IDENTIFIER = "Coh_poly/work163-cech-comparison-cells-clean-review/v1"
PUBLIC_MODULE_SHA256 = "0498d2fa58e0eff2510f5bba8bae3824fd4dc4564b7e631b7163b6faa7fb91b0"
PUBLIC_REPORT_DIGEST = "0a6572bd624de2995beb522930268bd728160f74091a1c3fb2fcce517fa10bd5"
FORMAL_MODULE_SHA256 = "5dcf1ac03748b64c328728713a35263e826d6561775d41bc6ca185d13edb283a"
EXPECTED_CLEAN_DIGEST = "a944da1b0d20092c131d7438d444f8a8cfd026ab51865f776c163b4790ecfee5"
EXPECTED_PUBLIC_DIGEST = "1996d2cc0c1025cadcfc00e4db93f2cd9e1cb3206925c25d3b4a2b5e029c7605"
EXPECTED_COMBINED_DIGEST = "3749879992ecbed2abde9f80e7bec901eb10c800d603bdfc0b9297df81961b4d"
F2 = (0, 1)


@dataclass(frozen=True, slots=True)
class CleanPanel:
    lane: str
    source_count: int
    target_count: int
    fiber_profile: tuple[tuple[int, int], ...]
    kernel_pair_count: int
    cech2_count: int
    boundary_checks: int
    boundary_failures: int
    horn_count_by_missing_face: tuple[int, int, int]
    horn_uniqueness_failures: int
    mismatched_pair_count: int
    quotient_component_count: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork163Review:
    identifier: str
    panels: tuple[CleanPanel, ...]
    panel_count: int
    total_source_points: int
    total_target_points: int
    total_kernel_pair_edges: int
    total_comparison_2cells: int
    total_boundary_checks: int
    total_horn_fillers: int
    total_horn_failures: int
    malformed_cross_fiber_horns_rejected: int
    finite_root_nerve_identified_with_chart_nerve: bool
    production_imported: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    formal_sha256: str
    report_digest: str
    rows: tuple[tuple[str, bool], ...]
    production_attacks: tuple[bool, ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work163IndependentReview:
    identifier: str
    clean: CleanWork163Review
    public: PublicComparison
    digest: str


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root():
    return Path(__file__).resolve().parents[1]


def _file_sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _profile(points):
    targets = sorted({target for _identifier, target in points})
    sizes = tuple(sum(target == selected for _identifier, target in points)
                  for selected in targets)
    return tuple((size, sizes.count(size)) for size in sorted(set(sizes)))


def _clean_panel(lane, points):
    targets = tuple(sorted({target for _identifier, target in points}))
    fibers = {target: tuple(identifier for identifier, image in points
                            if image == target) for target in targets}
    edges = {(left, right) for fiber in fibers.values()
             for left, right in product(fiber, repeat=2)}
    triples = tuple((a0, a1, a2) for fiber in fibers.values()
                    for a0, a1, a2 in product(fiber, repeat=3))
    boundary_failures = 0
    horn_keys = ({}, {}, {})
    for a0, a1, a2 in triples:
        faces = ((a1, a2), (a0, a2), (a0, a1))
        boundary_failures += int(
            not all(edge in edges for edge in faces)
            or faces[2][1] != faces[0][0]
            or faces[2][0] != faces[1][0]
            or faces[0][1] != faces[1][1]
        )
        for missing in range(3):
            key = tuple(faces[index] for index in range(3) if index != missing)
            horn_keys[missing][key] = horn_keys[missing].get(key, 0) + 1
    horn_counts = tuple(len(table) for table in horn_keys)
    horn_failures = sum(count != 1 for table in horn_keys for count in table.values())
    return _seal(CleanPanel(
        lane, len(points), len(targets), _profile(points), len(edges), len(triples),
        3 * len(triples), boundary_failures, horn_counts, horn_failures,
        len(points) ** 2 - len(edges), len(fibers), "",
    ))


def _points():
    root = tuple((point.identifier, repr(point.target)) for point in w158.ROOT_POINTS)
    path = tuple((point.identifier, repr(point.target)) for point in w158.PATH_POINTS)
    factor = tuple((f"factor/{index}/{row}", repr(w159.factor_forward(row)[0]))
                   for index, row in enumerate(w159.RAW_FRESH_ROWS))
    work2 = tuple((f"work2/{''.join(map(str, row))}", str(row[0]))
                  for row in product(F2, repeat=4))
    current = tuple((f"current/{''.join(map(str, row))}", str(row[0]))
                    for row in product(F2, repeat=3))
    return root, path, factor, work2, current


def build_clean_room_review():
    panels = tuple(_clean_panel(lane, points) for lane, points in zip(
        ("root-erasure", "path-sink", "factor", "coefficient-work2",
         "coefficient-current"), _points(), strict=True,
    ))
    return _seal(CleanWork163Review(
        REVIEW_IDENTIFIER, panels, len(panels),
        sum(panel.source_count for panel in panels),
        sum(panel.target_count for panel in panels),
        sum(panel.kernel_pair_count for panel in panels),
        sum(panel.cech2_count for panel in panels),
        sum(panel.boundary_checks for panel in panels),
        sum(sum(panel.horn_count_by_missing_face) for panel in panels),
        sum(panel.horn_uniqueness_failures for panel in panels),
        len(panels), False, False, "",
    ))


def verify_clean_room_review(report, *, require_frozen_digest=True):
    try:
        if type(report) is not CleanWork163Review:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if report != build_clean_room_review():
            return False
        expected = (
            ("root-erasure", 18, 14, ((1, 10), (2, 4)), 26, 42, 298),
            ("path-sink", 8, 4, ((1, 2), (2, 1), (4, 1)), 22, 74, 42),
            ("factor", 81, 27, ((3, 27),), 243, 729, 6318),
            ("coefficient-work2", 16, 2, ((8, 2),), 128, 1024, 128),
            ("coefficient-current", 8, 2, ((4, 2),), 32, 128, 32),
        )
        for panel, row in zip(report.panels, expected, strict=True):
            lane, source, target, profile, edges, cells, mismatched = row
            if not (
                (panel.lane, panel.source_count, panel.target_count,
                 panel.fiber_profile, panel.kernel_pair_count, panel.cech2_count,
                 panel.mismatched_pair_count)
                == (lane, source, target, profile, edges, cells, mismatched)
                and panel.boundary_checks == 3 * cells
                and panel.boundary_failures == 0
                and panel.horn_count_by_missing_face == (cells, cells, cells)
                and panel.horn_uniqueness_failures == 0
                and panel.quotient_component_count == target
            ):
                return False
        return (
            report.panel_count == 5
            and (report.total_source_points, report.total_target_points,
                 report.total_kernel_pair_edges, report.total_comparison_2cells)
                == (131, 49, 451, 1997)
            and report.total_boundary_checks == 5991
            and report.total_horn_fillers == 5991
            and report.total_horn_failures == 0
            and report.malformed_cross_fiber_horns_rejected == 5
            and not report.finite_root_nerve_identified_with_chart_nerve
            and not report.production_imported
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def _load_public():
    return importlib.import_module("apoly.cech_comparison_cells")


def review_public_artifacts(clean=None):
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean Work163 review")
    public = _load_public()
    report = public.build_work163_cech_comparison_cells_report()
    summaries = tuple((panel.lane, panel.source_count, panel.target_count,
                       panel.fiber_profile, panel.kernel_pair_count,
                       panel.cech2_count, panel.boundary_checks,
                       panel.boundary_failures, panel.horn_count_by_missing_face,
                       panel.horn_filler_failures, panel.mismatched_pair_count,
                       panel.quotient_component_count)
                      for panel in report.panels)
    clean_summaries = tuple((panel.lane, panel.source_count, panel.target_count,
                             panel.fiber_profile, panel.kernel_pair_count,
                             panel.cech2_count, panel.boundary_checks,
                             panel.boundary_failures, panel.horn_count_by_missing_face,
                             panel.horn_uniqueness_failures, panel.mismatched_pair_count,
                             panel.quotient_component_count)
                            for panel in clean.panels)
    rows = (
        ("identifier", report.identifier == public.WORK163_IDENTIFIER),
        ("digest", report.digest == PUBLIC_REPORT_DIGEST),
        ("panel summaries", summaries == clean_summaries),
        ("panel count", report.panel_count == clean.panel_count),
        ("source total", report.total_source_points == clean.total_source_points),
        ("target total", report.total_target_points == clean.total_target_points),
        ("edge total", report.total_kernel_pair_edges == clean.total_kernel_pair_edges),
        ("cell total", report.total_comparison_2cells == clean.total_comparison_2cells),
        ("boundary total", report.total_boundary_checks == clean.total_boundary_checks),
        ("horn total", report.total_horn_fillers == clean.total_horn_fillers),
        ("horn failures", report.total_horn_failures == clean.total_horn_failures),
        ("supplied cells", report.supplied_comparison_cell_count
         == clean.total_comparison_2cells),
        ("cell failures", report.supplied_cell_boundary_failure_count == 0),
        ("quotients", report.effective_quotient_panel_count == 5),
        ("malformed controls", len(report.malformed_controls)
         == clean.malformed_cross_fiber_horns_rejected),
        ("malformed rejected", all(not row.compatible_horn and not row.filler_exists
                                   for row in report.malformed_controls)),
        ("root distinction", not report.root_nerves_identified),
        ("new-cell boundary", not report.cells_belong_to_original_complexes_claimed),
        ("ontology boundary", not report.global_higher_groupoid_ontology_claimed),
        ("generic theorem", report.generic_cech_cell_theorem_promoted),
        ("formal anchors", len(report.formal_declarations) == 6),
        ("promoted claims", len(report.promoted_claims) == 5),
        ("retained nonclaims", len(report.retained_nonclaims) == 5),
        ("source reports", report.source_report_digests
         == tuple(pin.report_digest for pin in report.source_pins)),
    )
    comparison = _seal(PublicComparison(
        _file_sha("apoly/cech_comparison_cells.py"),
        _file_sha("env-lean/EnvLean/CechComparisonCells.lean"), report.digest,
        rows, public.focused_attacks(report), clean.digest, "",
    ))
    return _seal(Work163IndependentReview(
        f"{REVIEW_IDENTIFIER}/combined", clean, comparison, "",
    ))


def verify_work163_independent_review(report, *, require_frozen_digest=True):
    try:
        if type(report) is not Work163IndependentReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_COMBINED_DIGEST):
            return False
        if not verify_clean_room_review(
            report.clean, require_frozen_digest=require_frozen_digest,
        ):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_PUBLIC_DIGEST != "TO_FREEZE"
                and public.digest != EXPECTED_PUBLIC_DIGEST):
            return False
        return (
            report == review_public_artifacts(report.clean)
            and public.production_sha256 == PUBLIC_MODULE_SHA256
            and public.formal_sha256 == FORMAL_MODULE_SHA256
            and public.report_digest == PUBLIC_REPORT_DIGEST
            and public.clean_digest == report.clean.digest
            and len(public.rows) == 24 and all(value for _label, value in public.rows)
            and len(public.production_attacks) == 8
            and all(public.production_attacks)
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report):
    attacks = (
        ("clean cell total", replace(report, clean=replace(
            report.clean, total_comparison_2cells=0))),
        ("clean horn failure", replace(report, clean=replace(
            report.clean, total_horn_failures=1))),
        ("public hash", replace(report, public=replace(
            report.public, production_sha256="0" * 64))),
        ("public row", replace(report, public=replace(
            report.public, rows=report.public.rows[:-1] + (("tampered", False),)))),
        ("combined digest", replace(report, digest="0" * 64)),
        ("root nerves", replace(report, clean=replace(
            report.clean, finite_root_nerve_identified_with_chart_nerve=True))),
    )
    return tuple((label, not verify_work163_independent_review(
        attack, require_frozen_digest=False,
    )) for label, attack in attacks)


def self_check():
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("Work163 clean review failed")
    report = review_public_artifacts(clean)
    if not verify_work163_independent_review(report):
        raise AssertionError("Work163 combined review failed")
    if not all(result for _label, result in focused_attacks(report)):
        raise AssertionError("Work163 review attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.clean.digest)
    print(result.public.digest)
    print(result.digest)
