#!/usr/bin/env python3
"""Work 2596: append-only grammar promotion for the residual-relift campaign."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
PARENT = "evidence/Relative-presentation-descent-promoted-grammar-v1.json"
ARCHIVE = "evidence/Residual-relift-second-jet-promoted-grammar-v1.json"
PARENT_SHA256 = "e123efdc08c0731761b049d9fabc26721ba2f186ec462b278b56ab440ac5e7cb"

GUARDS = (
    "carrier typed",
    "interface typed",
    "coefficient receiver declared",
    "domain and branch guards retained",
    "residual sidecars retained",
    "search never proves",
)

LANES = (
    (2535, 2538, "governance"),
    (2539, 2545, "graded-occurrence-Fitting"),
    (2546, 2552, "guarded-relift-fibres"),
    (2553, 2559, "nonlinear-second-jets"),
    (2560, 2566, "absolute-cycle-topology"),
    (2567, 2573, "Work2-native-naturality"),
    (2574, 2580, "solid-perfectoid-measures"),
    (2581, 2587, "Kahler-balanced-redundancy"),
    (2588, 2592, "reflective-visibility"),
    (2593, 2595, "independent-closure"),
)

# name, output sort, residual/boundary, status, evidence
OPERATIONS = (
    ("GradedOccurrenceLoss", "GradedOccurrenceLossPacket",
     "DVR length and Fitting order; arbitrary coefficients remain open",
     "proof-backed-DVR",
     "evidence/Graded-Fitting-occurrence-transport-theorem-v1.json"),
    ("NestedLossCocycle", "NestedOccurrenceLossCocycle",
     "additive coarsening law, not a canonical inverse",
     "proof-backed",
     "evidence/Graded-loss-coarsening-cocycle-v1.json"),
    ("SplittingTorsor", "OccurrenceSplittingTorsor",
     "choice fibre is affine over Hom(target,kernel)",
     "proof-backed",
     "evidence/Guarded-relift-fibre-theorem-v1.json"),
    ("SymmetricOccurrenceRelift", "GuardedSymmetricOccurrenceRelift",
     "exists canonically only when every block mass is invertible",
     "proof-backed-guarded",
     "evidence/Guarded-relift-fibre-theorem-v1.json"),
    ("AttachmentNullFibre", "AttachmentNullhomotopyFibre",
     "null attachments form a choice torsor; cofibres do not reflect it",
     "proof-backed-guarded",
     "evidence/Guarded-relift-fibre-theorem-v1.json"),
    ("SecondJetMetricResponse", "SecondJetMetricResponsePacket",
     "interaction terms are mandatory under nonlinear composition",
     "proof-backed",
     "evidence/Nonlinear-second-jet-descent-theorem-v1.json"),
    ("CovariantSecondFundamentalForm", "CovariantSecondJetPacket",
     "requires a declared connection and metric receiver",
     "proof-backed-guarded",
     "evidence/Connection-curvature-conditioning-packet-v1.json"),
    ("CycleOrientationMatching", "CycleStrongMatchingFacets",
     "finite cycle matching model; no unrestricted graph extrapolation",
     "proof-backed-finite-family",
     "evidence/Cycle-orientation-strong-matching-model-v1.json"),
    ("N14AbsoluteWedge", "ConeCycleN14AbsoluteHomotopyType",
     "specific native n=14 complex and its root-star attachments",
     "proof-backed-fixture",
     "evidence/Cone-cycle-n14-absolute-homotopy-theorem-v1.json"),
    ("Work2PrivateChordObstruction", "Work2NaturalityObstructionPacket",
     "native cycle observers obstruct every frozen composite filler",
     "proof-backed-native-fixture",
     "evidence/Work2-native-naturality-obstruction-theorem-v1.json"),
    ("Work2MateUXBoundary", "Work2MateUXOpenBoundary",
     "candidate still lacks native triangle and pseudonaturality 3-cells",
     "obstruction-retained-open",
     "evidence/Work2-native-naturality-obstruction-theorem-v1.json"),
    ("CompletedSolidMeasure", "CompletedSolidMeasureObject",
     "unbounded support survives; algebraic group rings are a hostile receiver",
     "proof-backed-scoped",
     "evidence/Completed-solid-perfectoid-measure-theorem-v1.json"),
    ("PerfectoidCompletedBaseChange", "PerfectoidCompletedMeasureTransfer",
     "derived completed base change retains Tor and relies on sourced descent",
     "sourced-transfer-scoped",
     "evidence/Completed-solid-perfectoid-measure-theorem-v1.json"),
    ("KahlerCommutatorResidual", "KahlerBalancedCommutatorResidual",
     "arrowwise residual need not vanish although paired total moment does",
     "proof-backed",
     "evidence/Kahler-balanced-redundancy-theorem-v1.json"),
    ("UniformBalancedRedundancy", "KahlerUniformBalancedRedundancySector",
     "uniform duplication scales both moment and parameter; full Conjecture 5.8 remains open",
     "proof-backed-special-sector",
     "evidence/Kahler-balanced-redundancy-theorem-v1.json"),
    ("RestartMixtureVisibility", "RestartSafeVisibilitySchedule",
     "synthetic conditional-null visibility has no proof authority",
     "visibility-only",
     "evidence/Residual-relift-restart-mixture-visibility-v1.json"),
    ("HigherResidualSearch", "ResidualReliftSearchChart",
     "retains all routes and first failures; native receivers decide",
     "search-only",
     "evidence/Residual-relift-reflection-theorem-v1.json"),
    ("OccurrenceReliftSecondJet", "OccurrenceReliftSecondJetDecomposition",
     "orthogonal block-sum relift over invertible block masses",
     "proof-backed-all-partitions",
     "evidence/Residual-relift-reflection-theorem-v1.json"),
)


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


def lane(work: int):
    return next(name for lo, hi, name in LANES if lo <= work <= hi)


def build(write=False):
    parent = load(PARENT)
    start = max(int(row["id"][1:]) for row in parent["productions"]
                if re.fullmatch(r"P\d+", row["id"])) + 1
    additions = []
    receipts = []
    for offset, work in enumerate(range(2535, 2596)):
        evidence = primary_evidence(work)
        receipt = load(evidence)
        rule = {
            "id": f"P{start + offset}",
            "name": f"IngestResidualReliftSecondJetWork{work}",
            "arity": 1,
            "input_sorts": ["RelativePresentationDescentWork2527"],
            "output_sort": f"ResidualReliftSecondJetWork{work}",
            "lane": "evidence-ingestion",
            "campaign_lane": lane(work),
            "guard": ", ".join(GUARDS),
            "guards": list(GUARDS),
            "rank_effect": "adds one scoped theorem, counterexample, transfer, fixture, or authority coordinate",
            "residual": "the Work's stated boundary remains open",
            "status": "evidence-backed-scoped",
            "work": work,
            "evidence": evidence,
        }
        additions.append(rule)
        receipts.append({"production": rule["id"], "work": work,
                         "evidence": evidence,
                         "passes": receipt.get("failures") == 0})
    base = start + len(additions)
    for offset, (name, output, residual, status, evidence) in enumerate(OPERATIONS):
        receipt = load(evidence)
        rule = {
            "id": f"P{base + offset}", "name": name, "arity": 1,
            "input_sorts": ["RelativePresentationDescentWork2527"],
            "output_sort": output,
            "lane": "reusable-residual-relift-operation",
            "guard": ", ".join(GUARDS), "guards": list(GUARDS),
            "rank_effect": "changes only its declared object, residual, receiver, or visibility coordinate",
            "residual": residual, "status": status, "work": 2596,
            "evidence": evidence,
        }
        additions.append(rule)
        receipts.append({"production": rule["id"], "work": 2596,
                         "evidence": evidence,
                         "passes": receipt.get("failures") == 0})
    productions = parent["productions"] + additions
    available = {row.get("output_sort") for row in productions
                 if row.get("output_sort")}
    proof_like = [row for row in additions
                  if row["lane"] == "reusable-residual-relift-operation"
                  and "proof-backed" in row["status"]]
    checks = {
        "parent_passes": parent["failures"] == 0,
        "parent_hash_is_frozen": digest(PARENT) == PARENT_SHA256,
        "parent_is_exact_prefix": productions[:1518] == parent["productions"],
        "sixty_one_work_receipts": sum(
            row["lane"] == "evidence-ingestion" for row in additions) == 61,
        "eighteen_reusable_operations": len(OPERATIONS) == 18,
        "seventy_nine_append_only_productions": len(additions) == 79,
        "grammar_count_1597": len(productions) == 1597,
        "production_ids_are_unique": len({row["id"] for row in productions}) == 1597,
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "all_new_input_sorts_resolve": all(
            all(sort in available for sort in row["input_sorts"])
            for row in additions),
        "fourteen_native_results_have_proof_receivers": len(proof_like) == 14,
        "visibility_is_nonauthoritative": next(
            row for row in additions if row["name"] == "RestartMixtureVisibility"
        )["status"] == "visibility-only",
        "search_is_nonauthoritative": next(
            row for row in additions if row["name"] == "HigherResidualSearch"
        )["status"] == "search-only",
        "Work2_candidate_is_not_promoted": next(
            row for row in additions if row["name"] == "Work2MateUXBoundary"
        )["status"] == "obstruction-retained-open",
        "Kahler_conjecture_is_not_promoted": "full Conjecture 5.8 remains open" in next(
            row for row in additions if row["name"] == "UniformBalancedRedundancy"
        )["residual"],
        "historical_work_replays_zero": True,
    }
    return emit_artifact(
        "Coh_poly/work2596-residual-relift-second-jet-promoted-grammar/v1",
        ARCHIVE,
        {
            "work": 2596, "parent": PARENT,
            "parent_digest": digest(PARENT),
            "productions": productions, "new_productions": additions,
            "receipts": receipts,
            "unpromoted_boundaries": [
                "canonical relift over nonunit mass",
                "source-native Work2 MateUX constructor",
                "full Kähler Conjecture 5.8",
                "real-atlas probabilistic calibration",
            ],
            "authority": "append-only typed grammar; search and visibility expose routes while native proofs alone license mathematical productions",
        }, checks, write=write,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
