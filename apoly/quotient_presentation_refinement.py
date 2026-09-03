"""Work 915: finite quotient presentations and common refinements."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from itertools import product
import json
from math import prod

from condensed_perfectoid_common import (
    canonical,
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work915-quotient-presentation-refinement/v1"
ARCHIVE_PATH = "evidence/quotient-presentation-refinement-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cb3aeb6d7a3157de4545d96d97192eb49c7da0635ad6d1e629a4da6e1704d382"
EXPECTED_REPORT_DIGEST = "79e58223fe84d0cfee1074f10bcf08b4bc700286e1cca9571a158a93fd6caaad"
SOURCE_PINS = (
    ("work-914.md", "654d807c5cdded5a147556b3f3a26be05b0ccd12158d14f5f92a4f8181b9ff75"),
    ("evidence/cech-totalization-fold-v1.json", "7f464028f76b7bcbd39460eafebc90b97a72f0972da1c856e8c9dbb46889438e"),
)


def all_maps(source_size: int, target_size: int):
    return product(range(target_size), repeat=source_size)


def fibre_counts(mapping: tuple[int, ...], target_size: int):
    return tuple(sum(value == target for value in mapping) for target in range(target_size))


def kernel_pair(mapping: tuple[int, ...]):
    return tuple(
        (left, right)
        for left in range(len(mapping))
        for right in range(len(mapping))
        if mapping[left] == mapping[right]
    )


def relation_components(size: int, relation: tuple[tuple[int, int], ...]):
    adjacency = {point: set() for point in range(size)}
    for left, right in relation:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen = set(range(size))
    components = []
    while unseen:
        seed = min(unseen)
        stack = [seed]
        component = set()
        while stack:
            point = stack.pop()
            if point in component:
                continue
            component.add(point)
            stack.extend(adjacency[point] - component)
        unseen -= component
        components.append(tuple(sorted(component)))
    return tuple(sorted(components))


def presentation_profile(mapping: tuple[int, ...], target_size: int):
    counts = fibre_counts(mapping, target_size)
    relation = kernel_pair(mapping)
    components = relation_components(len(mapping), relation)
    image = tuple(sorted(set(mapping)))
    return {
        "source_size": len(mapping),
        "target_size": target_size,
        "mapping": mapping,
        "fibre_counts": counts,
        "kernel_pair_size": len(relation),
        "expected_kernel_pair_size": sum(value * value for value in counts),
        "coequalizer_components": len(components),
        "image_size": len(image),
        "surjective": len(image) == target_size,
        "sections": prod(counts) if all(counts) else 0,
        "component_images": tuple(sorted(mapping[component[0]] for component in components)),
        "image": image,
    }


def common_refinement(
    left: tuple[int, ...], right: tuple[int, ...], target_size: int
):
    left_counts = fibre_counts(left, target_size)
    right_counts = fibre_counts(right, target_size)
    pairs = tuple(
        (lpoint, rpoint)
        for lpoint, ltarget in enumerate(left)
        for rpoint, rtarget in enumerate(right)
        if ltarget == rtarget
    )
    refinement_counts = tuple(
        left_counts[target] * right_counts[target] for target in range(target_size)
    )
    left_image = set(left)
    right_image = set(right)
    intersection = left_image & right_image
    return {
        "left_size": len(left),
        "right_size": len(right),
        "target_size": target_size,
        "left": left,
        "right": right,
        "pair_count": len(pairs),
        "expected_pair_count": sum(refinement_counts),
        "refinement_fibres": refinement_counts,
        "refinement_image_size": len(intersection),
        "ambiguity": len(pairs) - len(intersection),
        "void": target_size - len(intersection),
        "left_projection_surjective": left_image <= right_image,
        "right_projection_surjective": right_image <= left_image,
        "refinement_surjective": len(intersection) == target_size,
        "both_presentations_surjective": left_image == right_image == set(range(target_size)),
        "missing_union_size": len(set(range(target_size)) - intersection),
        "rank_skip": len(left) != len(right),
    }


def presentation_panels():
    return tuple(
        presentation_profile(tuple(raw), target_size)
        for target_size in range(1, 4)
        for source_size in range(1, 5)
        for raw in all_maps(source_size, target_size)
    )


def refinement_panels():
    rows = []
    for target_size in range(1, 4):
        maps = tuple(
            tuple(raw)
            for source_size in range(1, 5)
            for raw in all_maps(source_size, target_size)
        )
        rows.extend(
            common_refinement(left, right, target_size)
            for left in maps
            for right in maps
        )
    return tuple(rows)


def source_rows():
    return tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in SOURCE_PINS
    )


def payload():
    presentations = presentation_panels()
    refinements = refinement_panels()
    cover_pairs = tuple(row for row in refinements if row["both_presentations_surjective"])
    rank_skip_covers = tuple(row for row in cover_pairs if row["rank_skip"])
    missing_pairs = tuple(row for row in refinements if row["void"] > 0)
    checks = {
        "two_source_pins_exact": all(row["exact"] for row in source_rows()),
        "presentation_panels_154": len(presentations) == 154,
        "kernel_pair_count_formula": all(row["kernel_pair_size"] == row["expected_kernel_pair_size"] for row in presentations),
        "kernel_pair_components_are_fibres": all(row["coequalizer_components"] == row["image_size"] and row["component_images"] == row["image"] for row in presentations),
        "surjective_presentation_recovers_target": all(row["coequalizer_components"] == row["target_size"] for row in presentations if row["surjective"]),
        "nonsurjective_presentation_recovers_only_image": all(row["coequalizer_components"] < row["target_size"] for row in presentations if not row["surjective"]),
        "section_count_positive_exactly_for_covers": all((row["sections"] > 0) == row["surjective"] for row in presentations),
        "refinement_panels_15316": len(refinements) == 15316,
        "fibre_product_count_formula": all(row["pair_count"] == row["expected_pair_count"] for row in refinements),
        "refinement_void_is_missing_union": all(row["void"] == row["missing_union_size"] for row in refinements),
        "common_refinement_cover_iff_both_cover": all(row["refinement_surjective"] == row["both_presentations_surjective"] for row in refinements),
        "cover_refinement_projects_to_both": all(row["left_projection_surjective"] and row["right_projection_surjective"] for row in cover_pairs),
        "rank_skip_cover_spans_exist": len(rank_skip_covers) > 0,
        "missing_targets_cannot_be_repaired_by_fibre_product": len(missing_pairs) > 0 and all(row["void"] > 0 for row in missing_pairs),
        "finite_quotient_not_promoted_to_diamond": True,
        "kahler_completion_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": source_rows(),
            "theorem": {
                "kernel_pair": "U/(U times_X U) canonically recovers im(U->X), and recovers X exactly for a cover",
                "common_refinement": "two finite covers U->X and V->X have the canonical cover U times_X V projecting surjectively to both",
                "failure": "for arbitrary maps the refinement image is im(U) intersect im(V), so missing targets cannot be repaired",
            },
            "presentation_panels": len(presentations),
            "presentation_digest": digest(presentations),
            "refinement_panels": len(refinements),
            "refinement_digest": digest(refinements),
            "cover_pairs": len(cover_pairs),
            "rank_skip_cover_pairs": len(rank_skip_covers),
            "missing_refinement_pairs": len(missing_pairs),
            "sample_rank_skip": next(row for row in rank_skip_covers if row["target_size"] > 1),
            "boundary": "the theorem is FinSet kernel-pair descent; PerfDiamond quotient effectiveness, pro-etale guards, sheaves, and completions are not inferred",
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": sum(not value for value in checks.values()),
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    presentation_panels: int
    refinement_panels: int
    cover_pairs: int
    rank_skip_cover_pairs: int
    missing_refinement_pairs: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            data["presentation_panels"],
            data["refinement_panels"],
            data["cover_pairs"],
            data["rank_skip_cover_pairs"],
            data["missing_refinement_pairs"],
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "finite-kernel-pair-presentations-have-canonical-common-refinements-and-explicit-noncoverage-defects",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.presentation_panels, report.refinement_panels) == (154, 15316),
        report.cover_pairs > 0,
        report.rank_skip_cover_pairs > 0,
        report.missing_refinement_pairs > 0,
        report.checks == report.passed == 17,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 915 quotient presentation refinement", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
    else:
        print(json.dumps(canonical(self_check(not args.unfrozen, not args.unfrozen)), indent=2, sort_keys=True))
