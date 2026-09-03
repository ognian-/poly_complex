"""Work 918: anonymous condensed/perfectoid relation corpus and attacks."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from itertools import product
import json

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


IDENTIFIER = "Coh_poly/work918-condensed-reflection-corpus/v1"
CORPUS_PATH = "evidence/condensed-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/condensed-reflection-attacks-v1.json"
EXPECTED_CORPUS_SHA256 = "4b442efe7058f1c51da9464b7b6f191157d6a916d6c2fd3b8644f60703357867"
EXPECTED_ATTACK_SHA256 = "30a22eda85c6c46451e652318245c71fc61f66394646d63bc16e5d1c052ac594"
EXPECTED_REPORT_DIGEST = "f83523ffc9509b54ee211037e7df2d45f93e5e01b2742dd512103dac7476e31d"
SOURCE_PINS = (
    ("evidence/profinite-witness-tower-v1.json", "0de1805d8bc9f75272c789c5eb7cf216d3593579a5d0e060d5ffd0bd6c00ebf5"),
    ("evidence/almost-completion-receipts-v1.json", "c16e0e864bca458bf2b77d977ba5c0a894207906042e10167d025f8cf91506d4"),
    ("evidence/tilting-observer-atlas-v1.json", "c65778092fc048ca2707ba83cdc9a3763a155ee9512c9a40c234c91b52213503"),
    ("evidence/cech-totalization-fold-v1.json", "7f464028f76b7bcbd39460eafebc90b97a72f0972da1c856e8c9dbb46889438e"),
    ("evidence/quotient-presentation-refinement-v1.json", "cb3aeb6d7a3157de4545d96d97192eb49c7da0635ad6d1e629a4da6e1704d382"),
    ("evidence/hn-polygon-fold-v1.json", "7629a4bc287667b95fa855d58d66ce943c04243525fb0ede12f1d5afad5d8194"),
    ("evidence/spherical-completion-descent-v1.json", "96f07345201578f7ea4a579fdace6c6938553218129595aea1fe1aaf63d66dcd"),
)

GRAMMAR = (
    "StagePower",
    "LimitObject",
    "KernelCokernel",
    "ComposeReceipt",
    "ObserverPacket",
    "ReconstructLostObserver",
    "Augment",
    "AddOverlapDegree",
    "Totalize",
    "RefinePresentation",
    "BalanceFibre",
    "Complete",
    "AdjoinBoundary",
    "DescentToOriginal",
    "PreserveProofForest",
    "RequestNativeMap",
)


def internal_archive_exact(path: str) -> bool:
    data = json.loads((root() / path).read_text())
    expected = data.get("archive_digest")
    if expected is None:
        return False
    data["archive_digest"] = ""
    return digest(data) == expected


def source_rows():
    return tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "hash_exact": sha256_path(path) == expected,
            "archive_exact": internal_archive_exact(path),
        }
        for path, expected in SOURCE_PINS
    )


def discovery_rows():
    rows = []
    serial = 0

    def add(family, sort, guard, values):
        nonlocal serial
        serial += 1
        rows.append(
            {
                "id": f"Q{serial:03d}",
                "family": family,
                "sort": sort,
                "guard": guard,
                "values": values,
            }
        )

    # A: stagewise basis defects under a power construction.
    for source, target, image, depth in (
        (2, 3, 1, 1), (2, 3, 1, 3), (3, 2, 2, 2), (4, 4, 3, 2),
        (3, 5, 2, 3), (4, 3, 1, 2), (5, 4, 4, 2), (2, 2, 2, 5),
    ):
        ambiguity = source**depth - image**depth
        void = target**depth - image**depth
        add("A", "two-degree-stage-packet", "finite-basis-map", {
            "source": source**depth, "target": target**depth,
            "image": image**depth, "degree_one": ambiguity,
            "degree_zero": void, "Euler": ambiguity - void,
            "depth": depth,
        })

    # B: a compositional nonzero receipt.
    for cap, left, right in (
        (3, 1, 1), (5, 1, 2), (4, 2, 2), (6, 0, 3),
        (7, 4, 1), (2, 2, 2), (8, 3, 4), (5, 5, 0),
    ):
        add("B", "composable-receipt", "fixed-principal-filtration", {
            "cap": cap, "left": min(cap, left), "right": min(cap, right),
            "composite": min(cap, left + right),
            "product_bound": min(cap, min(cap, left) + min(cap, right)),
            "strict_growth": min(cap, left + right) > max(min(cap, left), min(cap, right)),
        })

    # C: transport is observer-specific.
    for preserved, lost, reconstructible in (
        (6, 4, 3), (5, 3, 2), (7, 2, 1), (4, 5, 4),
        (8, 1, 1), (3, 6, 5), (6, 2, 0), (5, 4, 1),
    ):
        add("C", "observer-transport", "typed-source-and-target", {
            "preserved": preserved, "lost": lost,
            "reconstructible_with_receipt": reconstructible,
            "unreconstructed": lost - reconstructible,
            "full_equivalence": lost == 0,
        })

    # D: adding one comparison degree kills witness ambiguity but not void.
    for multiplicities in (
        (1,), (2,), (3,), (0, 2), (1, 3), (0, 0, 2), (2, 2, 1), (4, 0, 1),
    ):
        ambiguity = sum(max(value - 1, 0) for value in multiplicities)
        void = sum(value == 0 for value in multiplicities)
        add("D", "augmented-overlap-complex", "finite-fibres", {
            "fibre_multiplicities": multiplicities,
            "ambiguity_before_overlap": ambiguity,
            "overlap_boundary_rank": ambiguity,
            "ambiguity_after_overlap": 0,
            "augmentation_void": void,
        })

    # E: common refinement is conjunction, never union-repair.
    for left_image, right_image, target in (
        (1, 1, 1), (2, 2, 2), (2, 3, 3), (3, 2, 3),
        (2, 2, 3), (3, 3, 4), (4, 4, 4), (1, 3, 4),
    ):
        intersection = min(left_image, right_image)
        left_cover = left_image == target
        right_cover = right_image == target
        add("E", "two-presentation-span", "aligned-image-model", {
            "target": target, "left_image": left_image,
            "right_image": right_image, "refinement_image": intersection,
            "left_cover": left_cover, "right_cover": right_cover,
            "refinement_cover": left_cover and right_cover,
            "void": target - intersection,
        })

    # F: a monotone fold retains endpoint and lowers a quadratic potential.
    for source, target in (
        ((3, -3), (2, -2)), ((4, 0), (3, 1)), ((3, 1, -2), (2, 1, -1)),
        ((3, 0, -3), (2, 0, -2)), ((2, 2, -2, -2), (2, 1, -1, -2)),
        ((3, 1, 0, -2), (2, 1, 0, -1)), ((3, 2, -1, -2), (2, 2, -1, -1)),
        ((3, 1, 0, -1, -3), (2, 1, 0, -1, -2)),
    ):
        add("F", "ordered-endpoint-fold", "same-length-and-sum", {
            "length": len(source), "source": source, "target": target,
            "sum_source": sum(source), "sum_target": sum(target),
            "energy_source": sum(value * value for value in source),
            "energy_target": sum(value * value for value in target),
            "reachable": True,
        })

    # G: stage witnesses can escape; completion and an ambient boundary differ.
    for horizon, completion_adds, boundary_adds in (
        (2, True, False), (4, True, False), (8, True, False), (16, True, False),
        (3, False, True), (5, False, True), (9, False, True), (17, False, True),
    ):
        add("G", "nested-choice-family", "declared-ambient-map", {
            "horizon": horizon, "stage_nonempty": True,
            "finite_last_witness": horizon, "limit_in_original": False,
            "completion_adds_witness": completion_adds,
            "ambient_boundary_adds_witness": boundary_adds,
            "descent_to_original": False,
        })

    # H: fixed-center feasibility is contraction of separation.
    for center, source_sep, target_sep in (
        (0, 4, 3), (0, 4, 1), (2, 5, 2), (-1, 3, 0),
        (3, 2, 2), (1, 1, 0), (-2, 5, 4), (4, 6, 1),
    ):
        add("H", "center-separation-coordinate", "fixed-center-nonnegative-separation", {
            "center": center, "source_separation": source_sep,
            "target_separation": target_sep,
            "feasible": target_sep <= source_sep,
            "energy_drop": 2 * (source_sep * source_sep - target_sep * target_sep),
        })

    return tuple(rows)


def attack_rows():
    failures = (
        "finite-stage-ambiguity-called-limit-point-ambiguity",
        "inverse-limit-points-called-solid-free-object",
        "almost-zero-called-zero",
        "annihilator-receipt-discarded-under-composition",
        "localization-called-completion",
        "solidification-called-completion",
        "multiplicative-transport-called-additive-ring-map",
        "observer-subset-called-total-equivalence",
        "finite-overlap-contraction-called-v-hyperdescent",
        "truncated-top-cycle-called-obstruction",
        "two-term-ambiguity-called-permanent-after-overlaps",
        "finite-kernel-pair-quotient-called-diamond",
        "noncovers-called-common-cover",
        "fibre-product-called-union-repair",
        "shared-center-separation-called-moduli-identification",
        "bounded-majorization-called-source-realization-theorem",
        "energy-decrease-called-convergence-in-moduli",
        "completion-witness-called-original-witness",
        "complete-called-spherically-complete",
        "spherical-extension-called-metric-completion",
        "finite-horizon-witness-called-limit-witness",
        "same-Euler-called-same-defect-complex",
        "matching-endpoints-delete-alternative-proof-paths",
        "rank-skip-called-missing-target-repair",
        "heuristic-candidate-self-promoted",
        "source-open-question-imported-as-training-label",
        "complex-analytic-generator-called-p-adic-analytic-map",
        "prismatic-satellite-promoted-without-native-adapter",
    )
    return tuple(
        {
            "id": f"Z{index:03d}",
            "failure_class": failure,
            "withheld_from_work919": True,
        }
        for index, failure in enumerate(failures, start=1)
    )


def corpus_payload():
    rows = discovery_rows()
    family_counts = {
        family: sum(row["family"] == family for row in rows)
        for family in "ABCDEFGH"
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-corpus/v1"),
            "source_pins": source_rows(),
            "blinding": {
                "removed": (
                    "work numbers",
                    "lineage names",
                    "paper terminology",
                    "source theorem names",
                    "intended cross-links",
                    "promotion labels",
                ),
                "retained": (
                    "sorts",
                    "guards",
                    "degrees",
                    "maps",
                    "residuals",
                    "observer counts",
                    "exact coordinates",
                ),
            },
            "grammar": GRAMMAR,
            "rows": rows,
            "family_counts": family_counts,
            "promotion_policy": "search emits review requests only",
            "path_policy": "all derivations retain stable addresses; shortest paths are views",
            "historical_work_replays": 0,
        },
        key="corpus_digest",
    )


def attack_payload():
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"),
            "rows": attack_rows(),
            "visible_to_work919": False,
            "release_stage": "Work 920 independent reconstruction",
            "historical_work_replays": 0,
        },
        key="attack_digest",
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    corpus_path: str
    corpus_sha256: str
    attack_path: str
    attack_sha256: str
    source_pins: int
    rows: int
    families: int
    grammar_productions: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    corpus = corpus_payload()
    attacks = attack_payload()
    corpus_raw = payload_bytes(corpus)
    attack_raw = payload_bytes(attacks)
    corpus_target = root() / CORPUS_PATH
    attack_target = root() / ATTACK_PATH
    committed = not check_committed or (
        corpus_target.exists()
        and corpus_target.read_bytes() == corpus_raw
        and attack_target.exists()
        and attack_target.read_bytes() == attack_raw
    )
    checks = (
        len(corpus["source_pins"]) == 7,
        all(row["hash_exact"] and row["archive_exact"] for row in corpus["source_pins"]),
        len(corpus["rows"]) == 64,
        len(corpus["family_counts"]) == 8,
        set(corpus["family_counts"].values()) == {8},
        len(corpus["grammar"]) == 16,
        len({row["id"] for row in corpus["rows"]}) == 64,
        all(row["sort"] and row["guard"] for row in corpus["rows"]),
        len(attacks["rows"]) == 28,
        len({row["id"] for row in attacks["rows"]}) == 28,
        all(row["withheld_from_work919"] for row in attacks["rows"]),
        not attacks["visible_to_work919"],
        corpus["historical_work_replays"] == attacks["historical_work_replays"] == 0,
        committed,
    )
    return seal_report(
        Report(
            IDENTIFIER,
            CORPUS_PATH,
            sha256_bytes(corpus_raw),
            ATTACK_PATH,
            sha256_bytes(attack_raw),
            len(corpus["source_pins"]),
            len(corpus["rows"]),
            len(corpus["family_counts"]),
            len(corpus["grammar"]),
            len(attacks["rows"]),
            len(checks),
            sum(checks),
            sum(not value for value in checks),
            0,
            "an-anonymous-eight-family-corpus-supports-guarded-reflection-with-sealed-attacks-and-no-promotions",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.source_pins, report.rows, report.families) == (7, 64, 8),
        (report.grammar_productions, report.attacks) == (16, 28),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.corpus_sha256 == EXPECTED_CORPUS_SHA256,
        not freeze or report.attack_sha256 == EXPECTED_ATTACK_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 918 condensed reflection corpus", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-corpus", action="store_true")
    parser.add_argument("--emit-attacks", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_corpus:
        print(payload_bytes(corpus_payload()).decode("ascii"), end="")
    elif args.emit_attacks:
        print(payload_bytes(attack_payload()).decode("ascii"), end="")
    else:
        print(
            json.dumps(
                canonical(self_check(not args.unfrozen, not args.unfrozen)),
                indent=2,
                sort_keys=True,
            )
        )
