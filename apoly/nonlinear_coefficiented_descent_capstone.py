#!/usr/bin/env python3
"""Work 2216: close and audit the nonlinear coefficiented-descent campaign."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2216-nonlinear-coefficiented-descent-capstone/v1"
ARCHIVE = "evidence/Nonlinear-coefficiented-descent-capstone-v1.json"
CAPSTONE = "nonlinear-coefficiented-descent-capstone.md"
CAPSTONE_SHA = "b97a13834c5ea926a29b710ceb5a92f54d6df98b002c2ee445658c386bf9412a"
LEDGER = "nonlinear-coefficiented-descent-campaign-ledger.md"
LEDGER_SHA = "a53827799b36c571c22a9277c87f28ee0c7c54dd6884dee14c3b95f1d6f59dbc"
CAMPAIGN = "nonlinear-coefficiented-descent-deformation-frontier.md"
CAMPAIGN_SHA = "523eb90efbeae5db840b00f1679e2283fdb9beb075ca8bd155d8324c2348ec7e"
PRIMARY = {
    2183: ("evidence/Nonlinear-coefficiented-descent-charter-v1.json", "4fca32b3e6bf1ecd975f3a310b717477e9c99531f1678450a36506c54e0bee60"),
    2184: ("evidence/Nonlinear-coefficiented-descent-source-freeze-v1.json", "fd36cffe43b7a63d6e43aded5fd6977beb3547cb63dea0034d7fbab72aff7260"),
    2185: ("evidence/Finite-constructible-coefficients-v1.json", "b21ae554345da10b551ab7b5da347671697daad5ff00c13b18bc6e86b9fee889"),
    2186: ("evidence/Finite-derived-sections-v1.json", "38fbf94a1884cb6189da36c9030eee6487e687aaacd9bf9579fe30f4557436de"),
    2187: ("evidence/Exceptional-constructible-realization-v1.json", "43a219b676a41f19031cc5a9980c451c51e6542d55e57be915c6f4f67a423dce"),
    2188: ("evidence/Exit-path-coefficient-criterion-v1.json", "7793b302aab407c5e69e11849e402b6524e56e2840c33c8b49ecc6314aff686c"),
    2189: ("evidence/Finite-deformation-groupoids-v1.json", "2d1ff559a74fada0a04abdfd7e507f0f4a310462e0dd40049064b80bd4428711"),
    2190: ("evidence/Maurer-Cartan-obstruction-tower-v1.json", "cd0cc9b9363a9f16fd43b5c17cb62d092d4a6743215856d52a419eca9a139c0a"),
    2191: ("evidence/Work2-first-order-deformation-v1.json", "749b908b770196be158ce2f519146e365bcca5cacf87f2b17acfdd28273f45f1"),
    2192: ("evidence/Work2-higher-obstruction-envelope-v1.json", "652054f87777399a5a107c9528eca72e09968362b2439cadfe144a230b06e794"),
    2193: ("evidence/BGP-ambient-component-obstruction-v1.json", "a6ab71e53656dbb3d2e153535f01b459d122f02bbbdc50ce46b7532746bcd6da"),
    2194: ("evidence/Nonlinear-native-lift-packet-v1.json", "d0226c5dc951cfd616ff8df7d3deb001c841232fcf4317a1f38809674064a91c"),
    2195: ("evidence/Root-stack-cotangent-inertia-v1.json", "65bae0654a1a151e80337308a5ef07018c444bc029250bb891e54cd5fa33e6d2"),
    2196: ("evidence/Quotient-stack-tangent-complex-v1.json", "53ef3ae6ed0a4a818eb864b66858f438a73f3b270ac1ec2b9da04df671964575"),
    2197: ("evidence/Stacky-logarithmic-deformation-response-v1.json", "b40ceb1da7ea6990df45e2f3974fa305a38674885b990cc86efdaac89bfcc61c"),
    2198: ("evidence/C5-Taylor-DGA-v1.json", "b6e38ab16c85bf845349795115255b4dbbdddc40b1badac355981cb1a0056dc2"),
    2199: ("evidence/C5-homotopy-multiplication-transfer-v1.json", "ee4df1e530a846fd413a3b48c2f1b5005abbbbaf684994d2f57c750ab5db42ce"),
    2200: ("evidence/C5-two-contraction-multiplicative-comparison-v1.json", "e870a7c6dc2f3a71ef250d22c2b63ecc3634b22d389215a516c95399085a0c8b"),
    2201: ("evidence/Multiplicative-ETP-transfer-theorem-v1.json", "4a7746e2d58dd505393b4b9bcf4f2ebd6889ccf8e0fe9f28931c6edf1dc719a0"),
    2202: ("evidence/Derived-base-change-Tor-residual-v1.json", "16f0e512870adb83b8f25dab4678b59d073818fb75d0b862e55dca9af3c6b6ee"),
    2203: ("evidence/Derived-Fubini-spectral-laboratory-v1.json", "f78982eca658cddde6d1e27998c1f9307f042be781762060803dbc9014b42153"),
    2204: ("evidence/Rectangular-prime-Tor-Fitting-strata-v1.json", "6d4d6c8de7a08a7f4c70f92cb697fb15ed6e4b31a629579f415c2f5d14c69759"),
    2205: ("evidence/Coefficiented-EML-branch-descent-v1.json", "a8724769e0702e2a3ecd0fa56d56fb31b8866dca191815f1db44964ce8640b28"),
    2206: ("evidence/EML-jet-monodromy-descent-v1.json", "a4d92bfbf7292eccb3144c9494d53945e73684990565ff862aade8c15adb7083"),
    2207: ("evidence/EML-discrete-differential-integral-v1.json", "fff0e9859524533e9cf8e8ded155af6f26b57bda5ea5598028bb725e590b9869"),
    2208: ("evidence/Nonlinear-coefficiented-descent-synthesis-v1.json", "2efee9fe6842befe96e8734345b27054a736ade514dc114d304393d4d001da4d"),
    2209: ("evidence/Finite-nonlinear-coefficiented-descent-theorem-v1.json", "3a21573fab9236552ff8084f1b1c338220dbf00cc969b6e6c4530843f1565f24"),
    2210: ("evidence/Nonlinear-coefficiented-descent-prospective-queries-v1.json", "5e59012a83c8f4cc3b91cfb527593b7739b9d08bb03f7e47abde638c36ad9c89"),
    2211: ("evidence/Nonlinear-coefficiented-descent-blind-search-v1.json", "9b2b883fba65cf9afd9e50431b2c6eb3da1875a0a4d0540117927096eb6ef529"),
    2212: ("evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json", "f4a285064266050f3addb9636ae585eff149b93e8f46412406b5db7994e19322"),
    2213: ("evidence/Nonlinear-coefficiented-descent-formal-gate-v1.json", "84ffcf97eb4edcd4a8ae7ef5ee8d4692fcb051e52eead8de0addf28bee9da9d9"),
    2214: ("evidence/Nonlinear-coefficiented-descent-promoted-grammar-v1.json", "ba7c623893626f7e6dfb5a0fcb7d37767bd478e59dc8f2f53071615ba28cd1c4"),
    2215: ("evidence/Nonlinear-coefficiented-descent-theory102-v1.json", "99be15fb69f050bd4bc377b58459fdcd0b21e2fcffea42f98638039cd3b15946"),
}
ATLAS = "evidence/Nonlinear-coefficiented-descent-promoted-atlas-v1.json"
ATLAS_SHA = "c849b093b430e0a539e8a228ab71ca5ae72a66b0ccfd53f96b9d178af74200e1"


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def load(path: str):
    return json.loads((ROOT / path).read_text())


def build(write: bool = False):
    receipts = {work: load(path) for work, (path, _) in PRIMARY.items()}
    atlas = load(ATLAS)
    capstone = (ROOT / CAPSTONE).read_text()
    ledger = (ROOT / LEDGER).read_text()
    campaign = (ROOT / CAMPAIGN).read_text()
    work_documents = tuple(ROOT / f"work-{work}.md" for work in range(2183, 2217))
    subjects = subprocess.run(
        ("git", "log", "--format=%s"), cwd=ROOT, text=True,
        capture_output=True, check=True,
    ).stdout.splitlines()
    commit_counts = {
        work: subjects.count(f"Work {work}") for work in range(2183, 2217)
    }
    review = receipts[2212]
    formal = receipts[2213]
    grammar = receipts[2214]
    publication = receipts[2215]
    prior_native_checks = sum(receipt["check_count"] for receipt in receipts.values())
    checks = {
        "thirty_three_primary_receipts_content_pinned_and_passing":
            len(PRIMARY) == 33 and all(
                sha(path) == digest and receipts[work]["failures"] == 0
                for work, (path, digest) in PRIMARY.items()
            ),
        "companion_atlas_content_pinned_and_passing":
            sha(ATLAS) == ATLAS_SHA and atlas["failures"] == 0,
        "prior_native_check_total_393": prior_native_checks == 393,
        "all_thirty_four_work_documents_complete":
            len(work_documents) == 34 and all(
                path.exists() and "Status: complete" in path.read_text()
                for path in work_documents
            ),
        "all_campaign_works_have_one_distinct_commit_each":
            all(count == 1 for count in commit_counts.values()),
        "campaign_commits_are_contiguous_in_reverse_order":
            subjects[:34] == [f"Work {work}" for work in range(2216, 2182, -1)],
        "campaign_document_closed":
            sha(CAMPAIGN) == CAMPAIGN_SHA
            and "Status: complete at Work 2216" in campaign,
        "capstone_digest_and_completion_audit_exact":
            sha(CAPSTONE) == CAPSTONE_SHA
            and all(token in capstone for token in (
                "ordered receivers", "Strongest discoveries",
                "Reflective discovery outcome", "Completion audit",
                "Historical replay count is zero", "Exact remaining frontier",
            )),
        "ledger_digest_and_all_work_rows_exact":
            sha(LEDGER) == LEDGER_SHA
            and all(f"| {work} |" in ledger for work in range(2183, 2217)),
        "ledger_separates_authority_classes": all(
            token in ledger for token in (
                "exact finite", "guarded theorem", "search only",
                "score-free native reconstruction", "Lean formal gate",
                "audited capstone",
            )
        ),
        "finite_theorem_and_eleven_promotions_retained":
            receipts[2209]["theorem"] == "FiniteNonlinearCoefficientedDescent"
            and len(review["promotions"]) == 11,
        "formal_spine_exactly_thirty_four_and_clean":
            len(formal["theorem_names"]) == 34
            and formal["checks"]["Lean_compiles_warning_free"]
            and formal["checks"]["no_sorry_admit_or_axiom"],
        "grammar_parent_and_1122_rules_exact":
            len(grammar["productions"]) == 1122
            and grammar["checks"]["parent_1080_retained"]
            and grammar["checks"]["forty_two_new_productions"],
        "atlas_counts_exact": atlas["global_counts"] == {
            "edges": 2812,
            "higher_cells": 2777,
            "nodes": 1636,
            "proof_routes": 33598,
            "residual_signatures": 1489,
        },
        "all_6330_heuristic_routes_retained_without_authority":
            atlas["checks"]["all_6330_search_routes_retained"]
            and atlas["checks"]["search_routes_nonauthoritative"],
        "theory102_publication_passes_and_bounds_ontology":
            publication["failures"] == 0
            and publication["checks"]["exact_boundary_and_no_universal_ontology_claim"]
            and publication["checks"]["all_eleven_score_free_promotions_published"],
        "all_historical_work_replays_zero":
            all(receipt.get("historical_work_replays") == 0
                for receipt in receipts.values())
            and atlas.get("historical_work_replays") == 0,
        "successor_frontier_is_composition_and_native_coherence":
            "Nonabelian Residual Composition and Native Coherence Frontier" in capstone
            and publication["successor"]["governing_rule"]
                == "freeze evidence, not ontology",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": (
            "campaign closure audit over content-addressed receipts and "
            "distinct Work commits; no historical replay and no authority "
            "upgrade beyond native, formal, or guarded sources"
        ),
        "works": (2183, 2216),
        "work_count": 34,
        "campaign_commit_count": 34,
        "primary_receipt_count": len(PRIMARY),
        "prior_native_check_count": prior_native_checks,
        "source_pins": tuple({
            "work": work,
            "path": path,
            "sha256": digest,
            "archive_digest": receipts[work]["archive_digest"],
            "check_count": receipts[work]["check_count"],
        } for work, (path, digest) in PRIMARY.items()),
        "companion_atlas_pin": {
            "path": ATLAS,
            "sha256": ATLAS_SHA,
            "archive_digest": atlas["archive_digest"],
        },
        "outcome": {
            "theorem": "finite receiver-relative nonlinear coefficiented descent",
            "common_carrier": "residual-annihilator fold",
            "ordered_packet": publication["ordered_packet"],
            "independent_promotions": len(review["promotions"]),
            "formal_theorems": len(formal["theorem_names"]),
            "grammar_productions": len(grammar["productions"]),
            "global_atlas": atlas["global_counts"],
        },
        "authority_classes": (
            "exact-finite", "guarded-theorem", "score-free-reconstruction",
            "machine-formalized-finite", "heuristic-visibility-only",
            "open-frontier",
        ),
        "remaining_frontiers": (
            "native Work2 quadratic bracket or bounded no-go theorem",
            "component-changing ambient BGP correspondence",
            "C5 proof-difference cohomology class and next operation",
            "nested nonlinear residual composition",
            "root-Fitting derived specialization square",
            "arbitrary EML branch coherence and all-arity ETP transfer",
        ),
        "recommended_successor":
            "Nonabelian Residual Composition and Native Coherence Frontier",
        "historical_replay_policy":
            "trust frozen content-addressed receipts; do not replay old Works",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
