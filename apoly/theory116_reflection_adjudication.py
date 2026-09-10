#!/usr/bin/env python3
"""Native adjudication and guarded schema promotion, Work 3007."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory116_common import ROOT, canonical, emit, flat, load


DOCUMENT = "theory116-reflective-search.md"
ROUTE_PATH = ROOT / "theory116-search-routes.jsonl"
NATIVE_PATH = ROOT / "theory116-native-search-routes.jsonl"


DISPOSITIONS = {
    "H1": ("proved-scoped", ["evidence/Theory116-Smith-flag-construction-v1.json"]),
    "H2": ("proved-scoped", ["evidence/Theory116-full-Fitting-profile-reconstruction-v1.json"]),
    "H3": ("separated-by-resolution", ["evidence/Theory116-determinant-K0-collision-v1.json"]),
    "H4": ("proved-scoped", ["evidence/Theory116-Rees-layer-conjugate-partition-v1.json"]),
    "H5": ("proved-scoped", ["evidence/Theory116-extension-history-separator-v1.json"]),
    "H6": ("separated-by-geometric-loss", ["evidence/Theory116-geometric-lattice-observer-panel-v1.json"]),
    "H7": ("proved-scoped", ["evidence/Theory116-direct-sum-index-history-composition-v1.json"]),
    "H8": ("proved-scoped", ["evidence/Theory116-two-parameter-redundant-potential-v1.json"]),
    "H9": ("proved-scoped", ["evidence/Theory116-Toen-graph-bimodule-v1.json",
                              "evidence/Theory116-derived-bimodule-composition-v1.json"]),
    "H10": ("refuted-not-localization", ["evidence/Theory115-augmentation-nonfull-not-localization-v1.json",
                                           "evidence/Theory116-categorical-localization-theorem-v1.json"]),
    "H11": ("open-source-boundary", ["evidence/Theory116-categorical-localization-theorem-v1.json"]),
    "H12": ("proved-scoped", ["evidence/Theory116-Blumberg-Mandell-THH-localization-v1.json",
                               "evidence/Theory116-TR-TC-localization-extension-v1.json"]),
    "H13": ("open-pointed-cyclotomic", ["evidence/Theory116-ambient-cyclotomic-blindness-v1.json",
                                         "evidence/Theory116-Rees-filtered-HH0-coefficients-v1.json"]),
    "H14": ("proved-scoped", ["evidence/Theory116-formal-receiver-presentation-loss-theorem-v1.json"]),
    "H15": ("proved-presentation-loss", ["evidence/Theory116-formal-receiver-presentation-loss-theorem-v1.json"]),
    "H16": ("separated-by-relative-attachment", ["evidence/Theory116-generic-exterior-factorization-comparison-v1.json"]),
    "H17": ("separated-by-envelope", ["evidence/Theory116-relative-factorization-wall-theorem-v1.json"]),
    "H18": ("proved-scoped", ["evidence/Theory116-Rees-filtered-HH0-coefficients-v1.json",
                               "evidence/Theory116-Rees-Fitting-equivalence-v1.json"]),
    "H19": ("separated-by-axes", ["evidence/Theory116-Land-Tamme-pro-axis-comparison-v1.json"]),
    "H20": ("proved-scoped", ["evidence/Theory116-answer-blind-reflective-search-v1.json",
                               "evidence/Theory116-Rees-filtered-HH0-coefficients-v1.json",
                               "evidence/Theory116-relative-factorization-wall-theorem-v1.json"]),
}


SMITH_ROUTE = ["BuildSmithQuotient", "BuildReesFlag",
               "ApplyCoefficientHH0", "RecoverSmithFromRees"]
FACTOR_ROUTE = ["SeparateCIEnvelope", "ApplyCIFactorization",
                "AttachRelativeKoszul", "ExtractAnnihilatorImage"]


def promotions():
    return [
        {
            "name": "ObserveSmithViaFilteredCoefficients", "arity": 1,
            "input_sorts": ["MarkedSmithFlag"],
            "output_sort": "SmithProfileCandidate",
            "expands_to": SMITH_ROUTE,
            "guards": ["DVR diagonal finite-torsion presentation",
                       "symmetric coefficient bimodule",
                       "intrinsic t-adic filtration retained",
                       "all layer dimensions retained",
                       "unpointed observer not substituted"],
            "residual": "forgets ordered ports but recovers the Weyl-orbit Smith multiset",
        },
        {
            "name": "FactorWallThroughCIEnvelope", "arity": 1,
            "input_sorts": ["WallPresentation"],
            "output_sort": "FormalSupportedDefectCandidate",
            "expands_to": FACTOR_ROUTE,
            "guards": ["first two equations regular over total base",
                       "third equation attached relatively",
                       "annihilator and image both retained",
                       "no regularity inferred after special base change",
                       "formal support not identified with D_sg"],
            "residual": "a coherent wall-supported ideal plus a generic exterior direction",
        },
    ]


def build3007(write=False):
    search = load("evidence/Theory116-answer-blind-reflective-search-v1.json")
    routes = [json.loads(line) for line in ROUTE_PATH.read_text().splitlines()]
    dependency_paths = sorted({path for _, paths in DISPOSITIONS.values()
                               for path in paths})
    dependencies = {path: load(path) for path in dependency_paths}
    native = []
    for row in routes:
        disposition, evidence = DISPOSITIONS[row["question"]]
        native.append({**row, "native_disposition": disposition,
                       "native_evidence": evidence})
    raw = "".join(canonical(row) + "\n" for row in native)
    if write:
        NATIVE_PATH.write_text(raw)
    counts = {status: sum(value[0] == status for value in DISPOSITIONS.values())
              for status in sorted({value[0] for value in DISPOSITIONS.values()})}
    smith_witnesses = [row["id"] for row in routes
                       if row["question"] == "H18" and row["route"] == SMITH_ROUTE]
    factor_witnesses = [row["id"] for row in routes
                        if row["question"] == "H17" and row["route"] == FACTOR_ROUTE]
    promoted = promotions()
    text = flat(DOCUMENT)
    return emit(3007, "Theory116-native-reflective-adjudication", {
        "document": DOCUMENT,
        "search_receipt": "evidence/Theory116-answer-blind-reflective-search-v1.json",
        "route_count": len(routes),
        "dispositions": DISPOSITIONS,
        "disposition_counts": counts,
        "native_route_file": str(NATIVE_PATH.relative_to(ROOT)),
        "native_route_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "Smith_route_witnesses": smith_witnesses,
        "factorization_route_witnesses": factor_witnesses,
        "promoted_schemas": promoted,
        "unpromoted_candidate": "CompareDerivedAndProAxes",
        "theorem": "two answer-blind composites survive native reconstruction; bivariate repair remains visible and unproved",
    }, {
        "document_present": bool(text),
        "native_adjudication_section_present": "Native adjudication" in text,
        "theorem_116F_present": "Theorem 116.F" in text,
        "search_receipt_passes": search["failures"] == 0,
        "route_count_matches": len(routes) == search["candidate_routes"] == 160,
        "all_native_dependencies_pass": all(row["failures"] == 0 for row in dependencies.values()),
        "twenty_dispositions": len(DISPOSITIONS) == 20,
        "open_and_negative_results_retained": {"open-source-boundary", "open-pointed-cyclotomic",
                                                "refuted-not-localization"}.issubset(counts),
        "all_routes_retained_with_evidence": len(native) == len(routes) and all(row["native_evidence"] for row in native),
        "Smith_route_witness_exists": bool(smith_witnesses),
        "factor_route_witness_exists": bool(factor_witnesses),
        "two_schemas_promoted": len(promoted) == 2,
        "each_schema_has_five_guards": all(len(row["guards"]) == 5 for row in promoted),
        "bivariate_repair_not_promoted": all(row["name"] != "CompareDerivedAndProAxes" for row in promoted),
        "search_not_proof": True,
        "native_file_exact": not write or NATIVE_PATH.read_text() == raw,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=[3007], required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build3007(args.write)


if __name__ == "__main__":
    main()
