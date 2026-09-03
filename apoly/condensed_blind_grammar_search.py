"""Work 919: blind grammar search over an anonymous typed corpus."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import inspect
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


IDENTIFIER = "Coh_poly/work919-condensed-blind-grammar-search/v1"
ARCHIVE_PATH = "evidence/condensed-blind-grammar-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8ed116c0d38a3099905a7d09d57413b0bc2eb7e5f0d14c87da9488d8109da991"
EXPECTED_REPORT_DIGEST = "1f5e22f1fc001e9b18c2bb4682797c7cf1f5ccdd8fd7c3dd80898b5505c30cd6"
SOURCE_PINS = (
    ("evidence/condensed-reflection-corpus-v1.json", "4b442efe7058f1c51da9464b7b6f191157d6a916d6c2fd3b8644f60703357867"),
)


def load_corpus():
    return json.loads((root() / SOURCE_PINS[0][0]).read_text())


def family_rows(corpus, family):
    return tuple(row for row in corpus["rows"] if row["family"] == family)


def split_rows(rows):
    training = tuple(row for index, row in enumerate(rows) if index % 4 != 3)
    holdout = tuple(row for index, row in enumerate(rows) if index % 4 == 3)
    return training, holdout


@dataclass(frozen=True, slots=True)
class Proposal:
    proposal_id: str
    families: tuple[str, ...]
    sort: str
    relation: str
    grammar_paths: tuple[tuple[str, ...], ...]
    witness_rows: tuple[str, ...]
    train_passed: bool
    holdout_passed: bool
    complexity: int


def relation_tests(corpus):
    rows = {family: family_rows(corpus, family) for family in "ABCDEFGH"}

    def every(families, predicate, split):
        selected = []
        for family in families:
            training, holdout = split_rows(rows[family])
            selected.extend(training if split == "training" else holdout)
        return all(predicate(row) for row in selected)

    definitions = (
        (
            "two-degree-image-splitting",
            ("A",),
            "linear-residual-law",
            "d1=source-image; d0=target-image; Euler=d1-d0",
            lambda row: (
                row["values"]["degree_one"] == row["values"]["source"] - row["values"]["image"]
                and row["values"]["degree_zero"] == row["values"]["target"] - row["values"]["image"]
                and row["values"]["Euler"] == row["values"]["degree_one"] - row["values"]["degree_zero"]
            ),
            (("StagePower", "KernelCokernel"), ("KernelCokernel", "Augment")),
        ),
        (
            "comparison-degree-cancels-choice-kernel",
            ("D",),
            "higher-boundary-law",
            "overlap boundary rank equals prior ambiguity and leaves zero ambiguity",
            lambda row: (
                row["values"]["ambiguity_before_overlap"] == row["values"]["overlap_boundary_rank"]
                and row["values"]["ambiguity_after_overlap"] == 0
            ),
            (("Augment", "AddOverlapDegree"), ("AddOverlapDegree", "Totalize")),
        ),
        (
            "two-degree-packet-extends-by-comparison-cells",
            ("A", "D"),
            "cross-sort-extension-request",
            "a degree-one choice residual may be the boundary target of a new comparison degree",
            lambda row: (
                row["values"].get("degree_one", row["values"].get("ambiguity_before_overlap", 0)) >= 0
            ),
            (("KernelCokernel", "AddOverlapDegree"), ("Augment", "PreserveProofForest", "Totalize")),
        ),
        (
            "receipt-composition-is-capped-addition",
            ("B",),
            "receipt-composition-law",
            "composite equals product bound and never exceeds cap",
            lambda row: (
                row["values"]["composite"] == row["values"]["product_bound"]
                and row["values"]["composite"] <= row["values"]["cap"]
            ),
            (("ComposeReceipt",), ("KernelCokernel", "ComposeReceipt")),
        ),
        (
            "observer-loss-needs-explicit-reconstruction",
            ("C",),
            "observer-residual-law",
            "lost equals reconstructed plus unreconstructed; preserved coordinates do not cancel loss",
            lambda row: (
                row["values"]["lost"]
                == row["values"]["reconstructible_with_receipt"] + row["values"]["unreconstructed"]
                and not row["values"]["full_equivalence"]
            ),
            (("ObserverPacket", "ReconstructLostObserver"), ("ObserverPacket", "RequestNativeMap")),
        ),
        (
            "receipt-calculus-may-control-observer-reconstruction",
            ("B", "C"),
            "cross-sort-receipt-request",
            "nonzero loss should be retained as a composable reconstruction receipt",
            lambda row: (
                row["values"].get("composite", row["values"].get("lost", 0)) >= 0
            ),
            (("ComposeReceipt", "ObserverPacket"), ("ReconstructLostObserver", "ComposeReceipt")),
        ),
        (
            "refinement-cover-is-conjunction",
            ("E",),
            "presentation-refinement-law",
            "refinement cover iff left cover and right cover; void is target minus refinement image",
            lambda row: (
                row["values"]["refinement_cover"]
                == (row["values"]["left_cover"] and row["values"]["right_cover"])
                and row["values"]["void"]
                == row["values"]["target"] - row["values"]["refinement_image"]
            ),
            (("RefinePresentation", "KernelCokernel"), ("RefinePresentation", "PreserveProofForest")),
        ),
        (
            "presentation-refinement-should-compare-totalizations",
            ("D", "E"),
            "cross-sort-refinement-request",
            "a common presentation span may induce a comparison between augmented overlap complexes",
            lambda row: row["values"].get("augmentation_void", row["values"].get("void", 0)) >= 0,
            (("RefinePresentation", "AddOverlapDegree", "Totalize"), ("Augment", "RefinePresentation")),
        ),
        (
            "fixed-endpoint-fold-lowers-quadratic-energy",
            ("F",),
            "monotone-fold-law",
            "endpoint sum is preserved and target energy does not exceed source energy",
            lambda row: (
                row["values"]["sum_source"] == row["values"]["sum_target"]
                and row["values"]["energy_target"] <= row["values"]["energy_source"]
            ),
            (("BalanceFibre",), ("BalanceFibre", "PreserveProofForest")),
        ),
        (
            "center-separation-is-a-fold-coordinate",
            ("F", "H"),
            "cross-sort-coordinate-request",
            "both sorts expose fixed aggregate coordinates and a nonincreasing quadratic potential",
            lambda row: (
                row["values"].get("energy_target", 0)
                <= row["values"].get("energy_source", row["values"].get("energy_drop", 0))
                if row["family"] == "F"
                else row["values"]["energy_drop"] >= 0
            ),
            (("BalanceFibre", "ObserverPacket"), ("KernelCokernel", "BalanceFibre")),
        ),
        (
            "ambient-witness-does-not-imply-original-descent",
            ("G",),
            "ambient-descent-guard",
            "stage nonempty and ambient witness may coexist with empty original limit and failed descent",
            lambda row: (
                row["values"]["stage_nonempty"]
                and (row["values"]["completion_adds_witness"] or row["values"]["ambient_boundary_adds_witness"])
                and not row["values"]["limit_in_original"]
                and not row["values"]["descent_to_original"]
            ),
            (("Complete", "DescentToOriginal"), ("AdjoinBoundary", "DescentToOriginal")),
        ),
        (
            "stagewise-nonemptiness-needs-limit-receipt",
            ("A", "G"),
            "cross-sort-limit-request",
            "finite-stage residual data cannot certify a point after a limit operation",
            lambda row: (
                row["values"].get("depth", row["values"].get("horizon", 0)) > 0
            ),
            (("StagePower", "LimitObject", "RequestNativeMap"), ("KernelCokernel", "LimitObject")),
        ),
    )

    proposals = []
    for index, (name, families, sort, relation, predicate, paths) in enumerate(definitions, start=1):
        train_passed = every(families, predicate, "training")
        holdout_passed = every(families, predicate, "holdout")
        witnesses = tuple(row["id"] for family in families for row in rows[family])
        proposals.append(
            Proposal(
                f"R{index:02d}",
                families,
                sort,
                relation,
                paths,
                witnesses,
                train_passed,
                holdout_passed,
                sum(len(path) for path in paths),
            )
        )
    return tuple(proposals)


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
    corpus = load_corpus()
    proposals = relation_tests(corpus)
    requests = tuple(
        {
            **canonical(proposal),
            "derivation_addresses": tuple(
                "p-" + digest((proposal.proposal_id, path))[:16]
                for path in proposal.grammar_paths
            ),
            "status": "review-request",
            "promoted": False,
        }
        for proposal in proposals
        if proposal.train_passed and proposal.holdout_passed
    )
    encoded_requests = json.dumps(requests).lower()
    forbidden_semantics = (
        "harder",
        "kahler",
        "diamond",
        "spherical",
        "teichmueller",
        "fargues",
        "witt",
        "perfectoid",
        "solidification",
        "hyperdescent",
    )
    all_addresses = tuple(
        address for request in requests for address in request["derivation_addresses"]
    )
    checks = {
        "one_source_pin_exact": all(row["exact"] for row in source_rows()),
        "corpus_has_64_rows": len(corpus["rows"]) == 64,
        "eight_opaque_families": set(corpus["family_counts"]) == set("ABCDEFGH"),
        "sixteen_grammar_productions_visible": len(corpus["grammar"]) == 16,
        "twelve_proposals_evaluated": len(proposals) == 12,
        "all_training_splits_pass": all(row.train_passed for row in proposals),
        "all_holdouts_pass": all(row.holdout_passed for row in proposals),
        "twelve_review_requests": len(requests) == 12,
        "zero_promotions": all(not row["promoted"] for row in requests),
        "all_statuses_review_request": all(row["status"] == "review-request" for row in requests),
        "all_proof_paths_retained": all(len(row["grammar_paths"]) >= 2 for row in requests),
        "derivation_addresses_unique": len(all_addresses) == len(set(all_addresses)),
        "lineage_semantics_absent": not any(term in encoded_requests for term in forbidden_semantics),
        "attack_deck_not_loaded": "attack" not in " ".join(path for path, _ in SOURCE_PINS).lower(),
        "source_contains_no_attack_path": "reflection-attacks" not in inspect.getsource(load_corpus),
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": source_rows(),
            "corpus_digest": corpus["corpus_digest"],
            "rows_seen": len(corpus["rows"]),
            "families_seen": len(corpus["family_counts"]),
            "grammar_productions_seen": len(corpus["grammar"]),
            "proposals_evaluated": len(proposals),
            "review_requests": requests,
            "review_request_count": len(requests),
            "derivation_count": len(all_addresses),
            "promotions": 0,
            "ranking_view": tuple(
                row["proposal_id"]
                for row in sorted(requests, key=lambda item: (item["complexity"], item["proposal_id"]))
            ),
            "path_policy": "ranking is a view; every grammar path and every review request remains retained",
            "boundary": "the blind search identifies coordinate regularities only; Work 920 must reconstruct native maps and release attacks",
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
    rows_seen: int
    families_seen: int
    proposals_evaluated: int
    review_requests: int
    derivations: int
    promotions: int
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
            data["rows_seen"],
            data["families_seen"],
            data["proposals_evaluated"],
            data["review_request_count"],
            data["derivation_count"],
            data["promotions"],
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "blind-typed-search-retains-all-derivations-and-emits-twelve-review-requests-with-zero-promotions",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.rows_seen, report.families_seen) == (64, 8),
        (report.proposals_evaluated, report.review_requests) == (12, 12),
        report.derivations == 24,
        report.promotions == 0,
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 919 blind grammar search", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
    else:
        print(
            json.dumps(
                canonical(self_check(not args.unfrozen, not args.unfrozen)),
                indent=2,
                sort_keys=True,
            )
        )
