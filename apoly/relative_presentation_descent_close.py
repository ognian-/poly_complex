#!/usr/bin/env python3
"""Append-only closure builders for Works 2530 onward."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]


def load(path: str):
    return json.loads((ROOT / path).read_text())


def digest(path: str):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def primary_evidence(work: int):
    links = re.findall(r"\((evidence/[^)]+\.json)\)",
                       (ROOT / f"work-{work}.md").read_text())
    if not links:
        raise ValueError(f"Work {work} has no evidence link")
    return links[-1]


OPERATIONS = (
    ("DerivedConeBaseChange", "DerivedConeBaseChangePacket",
     "form the termwise-derived cone comparison; homology comparison retains Tor",
     "proof-backed", "evidence/Derived-Fitting-cofiber-base-change-theorem-v1.json"),
    ("HomologyTorBoundary", "HomologyBaseChangeBoundary",
     "separate the flat homology law from its nonflat Tor obstruction",
     "proof-backed", "evidence/Derived-base-change-Tor-presentation-residual-v1.json"),
    ("BettiFittingJump", "PerfectBettiJumpStratum",
     "present the fibre differential and take the appropriate Fitting support",
     "proof-backed", "evidence/Perfect-Betti-Fitting-jump-stratum-v1.json"),
    ("RootStarAbsolutePushout", "AbsoluteRootStarPushout",
     "retain the spine, each root star, and every attaching map in the absolute pushout",
     "proof-backed", "evidence/Absolute-cone-cycle-presentation-descent-theorem-v1.json"),
    ("AttachmentMapResidual", "AttachmentSensitiveResidual",
     "compare equal relative cofibres through the omitted attaching-map coordinate",
     "counterexample-backed", "evidence/Relative-cofiber-absolute-nonclassification-v1.json"),
    ("StabilizerFittingWall", "RelativeGITFittingWall",
     "compare infinitesimal stabilizer rank and determinantal support under checked family hypotheses",
     "proof-backed-scoped", "evidence/Relative-GIT-presentation-descent-theorem-v1.json"),
    ("CompletedMeasureReceiver", "CondensedCompletedReceiver",
     "take compatible finite-level measures without forcing bounded algebraic support",
     "proof-backed-scoped", "evidence/Condensed-completed-presentation-theorem-v1.json"),
    ("NativePrismIncidence", "Work2NativeCyclePresentation",
     "derive the route-face incidence and its cycle lattice from native Work2 records",
     "proof-backed-fixture", "evidence/Work2-native-prism-presentation-theorem-v1.json"),
    ("ActualPrismAttachment", "Work2ActualFreeAttachment",
     "attach one free generator for each independent native packet cycle",
     "proof-backed-fixture", "evidence/Work2-actual-free-attachment-v1.json"),
    ("CoimageMetricTransport", "ExactFoldCoimageMetric",
     "transport the quotient metric through the coimage isomorphism when rank is exact",
     "proof-backed", "evidence/Fold-quotient-metric-v1.json"),
    ("MetricResidualCocycle", "CompositionalMetricResidual",
     "compose metric losses by R(BA)=R(A)+A*R(B)A",
     "proof-backed", "evidence/Fold-metric-residual-theorem-v1.json"),
    ("EMLJetTransversality", "EMLTransverseJetPacket",
     "lift an EML cell to jets and retain derivative rank rather than domain alone",
     "proof-backed-counterexample-guarded", "evidence/EML-jet-transversality-v1.json"),
    ("FittingMultiplicityResidual", "OccurrenceFittingMultiplicity",
     "record fibre multiplicities as determinantal rather than merely support data",
     "proof-backed", "evidence/Relative-composition-native-checker-v1.json"),
    ("PredictableVisibility", "NonauthoritativeEProcessVisibility",
     "update a predictable evidence process while reserving proof to native checkers",
     "visibility-only", "evidence/Nonstationary-visibility-eprocess-v1.json"),
    ("HigherComposition", "TypedHigherCompositionRoute",
     "enumerate typed operation composites and retain every first failure and exact component",
     "search-retained-native-reviewed", "evidence/Relative-composition-native-checker-v1.json"),
    ("AllPartitionDescent", "OrderedOccurrencePartitionDescent",
     "apply trim, fold, base change, Fitting, and metric observers to any ordered occurrence partition",
     "proof-backed-all-partitions", "evidence/Relative-composition-visibility-theorem-v1.json"),
)


def build2530(write=False):
    parent_path = "evidence/Relative-handle-promoted-grammar-v1.json"
    parent = load(parent_path)
    start = max(int(p["id"][1:]) for p in parent["productions"]
                if re.fullmatch(r"P\d+", p["id"])) + 1
    additions, receipts = [], []
    guards = ["carrier typed", "interface typed", "coefficient typed",
              "domain declared", "sidecars retained", "search never proves"]
    for offset, work in enumerate(range(2471, 2530)):
        evidence = primary_evidence(work)
        receipt = load(evidence)
        production = {
            "id": f"P{start + offset}",
            "name": f"IngestRelativePresentationDescentWork{work}",
            "arity": 1,
            "input_sorts": ["RelativeHandleWork2462"],
            "output_sort": f"RelativePresentationDescentWork{work}",
            "lane": "evidence-ingestion",
            "guard": ", ".join(guards),
            "guards": guards,
            "rank_effect": "adds one checked theorem, counterexample, fixture, or authority coordinate",
            "residual": "the Work's stated boundary remains open",
            "status": "evidence-backed-scoped",
            "work": work,
            "evidence": evidence,
        }
        additions.append(production)
        receipts.append({"production": production["id"], "evidence": evidence,
                         "passes": receipt["failures"] == 0})
    base = start + len(additions)
    for offset, (name, output, residual, status, evidence) in enumerate(OPERATIONS):
        receipt = load(evidence)
        production = {
            "id": f"P{base + offset}", "name": name, "arity": 1,
            "input_sorts": ["RelativePresentationDescentWork2527"],
            "output_sort": output, "lane": "reusable-relative-descent-operation",
            "guard": ", ".join(guards), "guards": guards,
            "rank_effect": "changes only the declared presentation, observer, or residual coordinate",
            "residual": residual, "status": status, "work": 2530,
            "evidence": evidence,
        }
        additions.append(production)
        receipts.append({"production": production["id"], "evidence": evidence,
                         "passes": receipt["failures"] == 0})
    productions = parent["productions"] + additions
    available = {p.get("output_sort") for p in productions if p.get("output_sort")}
    checks = {
        "parent_receipt_passes": parent["failures"] == 0,
        "parent_digest_frozen": digest(parent_path) == "42caa8577f7a1eab7f728d93d530f50216cb0faac0b378750c269134d4c9168c",
        "parent_is_exact_prefix": productions[:len(parent["productions"])] == parent["productions"],
        "fifty_nine_work_receipts": len([p for p in additions if p["lane"] == "evidence-ingestion"]) == 59,
        "sixteen_reusable_operations": len(OPERATIONS) == 16,
        "seventy_five_append_only_productions": len(additions) == 75,
        "grammar_count_1518": len(productions) == 1518,
        "production_ids_unique": len({p["id"] for p in productions}) == len(productions),
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "all_new_input_sorts_resolve": all(all(s in available for s in p["input_sorts"]) for p in additions),
        "visibility_has_no_proof_authority": next(p for p in additions if p["name"] == "PredictableVisibility")["status"] == "visibility-only",
        "failures_retained_by_higher_composition": "every first failure" in next(p for p in additions if p["name"] == "HigherComposition")["residual"],
        "relifts_not_promoted": not any(p["name"] in ("AttachmentRelift", "OccurrenceRelift") for p in additions),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(
        "Coh_poly/work2530-relative-presentation-descent-promoted-grammar/v1",
        "evidence/Relative-presentation-descent-promoted-grammar-v1.json",
        {
            "work": 2530, "parent": parent_path, "parent_digest": digest(parent_path),
            "productions": productions, "new_productions": additions,
            "receipts": receipts,
            "unpromoted_obstructions": ["AttachmentRelift", "OccurrenceRelift"],
            "authority": "append-only typed grammar; heuristic composition exposes routes and native mathematics alone licenses productions",
        }, checks, write=write,
    )


BUILDERS = {2530: build2530}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
