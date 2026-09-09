#!/usr/bin/env python3
"""Work 2258: close and audit the valuation--coset residual campaign."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2258-valuation-coset-campaign-capstone/v1"
ARCHIVE = "evidence/Valuation-coset-campaign-capstone-v1.json"
CAPSTONE = "valuation-coset-residual-geometry-capstone.md"
CAPSTONE_SHA = "787da4d9043660664121bee3e6796e81607c3147c467733bdf6c491470d6447f"
LEDGER = "valuation-coset-residual-geometry-campaign-ledger.md"
LEDGER_SHA = "9f7648a1492cf5d9ba614bb03e70ea7d07e6ab2a55a7a93d0226dad702b17185"
CAMPAIGN = "valuation-coset-residual-geometry-frontier.md"
CAMPAIGN_SHA = "67a92d7f10a2854ca72a4fcc53ebcc4de2139fd33d289bd0d415ec936a3a5b3e"
PRIMARY = {
    2217: ("evidence/Valuation-coset-campaign-charter-v1.json", "7099cdb433817b7d84340e8fd2621272a96962a28fa275be5f16c3b8238ba97c"),
    2218: ("evidence/Valuation-coset-source-freeze-v1.json", "91a86d3d61d1e5a77dab3e6f1079fd01c0cac6e70c55f2723461d8547f23d2f9"),
    2219: ("evidence/Finite-partial-coordinate-coset-v1.json", "b0a4504838151b31f76ecc47954b100b088b87830deade8f17098d4130d616d0"),
    2220: ("evidence/Finite-coset-dimension-two-v1.json", "6f1de6987cf1ddff6f5fe6bf7adf44889b9afe9862c17ea66532888b7a4ac696"),
    2221: ("evidence/Finite-coset-dimension-three-v1.json", "2f08d21ea49012c78a4f64b220e53cdfeb5ecbca98ca39b4a0626a73a8a86c6a"),
    2222: ("evidence/Coset-action-stabilizer-groupoid-v1.json", "8f771aece3601d481c00f33e848648814305a04d402086a8f2d1bbc6c13810e5"),
    2223: ("evidence/Object-per-rank-coset-incidence-v1.json", "09962d84e1681d3f48385bc6aa45db7256af3ce3aa78ee21b0c3a8395d80a303"),
    2224: ("evidence/Valuation-tropical-cancellation-v1.json", "09378e38257fd754ff15939898835de24d80f19a9e022f1fb968583305f73865"),
    2225: ("evidence/Rational-log-apartment-chambers-v1.json", "80357eb6e8a47346e7e2ac7a31e1abc95988fd557b5b66f6eb235d25d8a18318"),
    2226: ("evidence/Apartment-intersection-fixed-cone-v1.json", "e5c0a38a2325f05faa4ba67026fe598a732a9ad9c3285edf19dc1470a05b6b5f"),
    2227: ("evidence/Logarithmic-apartment-metric-v1.json", "6d73b0bc5d7c5133eac6d7b5dc423fd7e01b93d4d9646162f8ba89824881bead"),
    2228: ("evidence/Valuation-to-coset-clipping-fold-v1.json", "b7eaac3cde431749e7c0c5676151e8c6db7b2ba792288408cd20b005bfa7c3ad"),
    2229: ("evidence/Addressed-apartment-metric-excess-v1.json", "d9bb9621cfbfda86227b8f89fe233c15b559bbac4ad97200dd189fd479b299a9"),
    2230: ("evidence/Global-apartment-fibre-obstruction-v1.json", "2bb1ba4f9ed16a899c3ef2525f5e6e4b3b0c21025de4a6c520728bf26c65e3c3"),
    2231: ("evidence/Nested-nonabelian-quotient-residual-v1.json", "22b7a8df8df50ca2616ec121eff4582d245b48633a96b3254c05682118e91d46"),
    2232: ("evidence/Typed-triangle-angle-laboratory-v1.json", "866991111ae30d23ce63eeb54c0e4d07b74e11b7c8624431ea6e522f433591be"),
    2233: ("evidence/Corrected-curvature-incidence-flow-v1.json", "1b79835851bd8fef47e39fa4ac9cb034544b1af5168062ecfd45c271fac5ce8c"),
    2234: ("evidence/Curvature-stokes-transgression-v1.json", "59b2b0ec72e0ce2ae9a7ecbec55a17c0c65d560594057efeda89826adda56367"),
    2235: ("evidence/Square-link-curvature-controls-v1.json", "d0362327427657268359565c9a010403ff76d0b96b549b74072e8ca73b04479f"),
    2236: ("evidence/Fold-metric-survival-distortion-v1.json", "4aa9b97cfa3d67c87a8f691a51a42b04da2f34cddd928132cfb32ad41787054d"),
    2237: ("evidence/Tame-factorization-relation-disk-v1.json", "f479c9fec1793dca8ef2c2c510a0e6984d551709b442861e5ec92877e2d43dab"),
    2238: ("evidence/Tame-relation-ETP-proof-cell-v1.json", "df6ccf73bd8a1c170d0d3e66a3dc09d5da9fa1dd40e7e460eb1686e1d468267b"),
    2239: ("evidence/Tame-degree-reduction-Lyapunov-v1.json", "ac97b3cba069d2d893beb07c298953bcb837eefa1d382ffe022219929224af9e"),
    2240: ("evidence/Algebraic-stability-tropical-degree-v1.json", "75f5b65adc6b1fc97dd5830e530be1607aba31d9dd103ff5ad196883d724dfe0"),
    2241: ("evidence/Tame-wild-component-boundary-v1.json", "2ff6353c7854e35c7dbd4bfeb01f7f9ee8cd128277b3bfd1195cd28c51eed7fb"),
    2242: ("evidence/Polynomial-factorization-valuation-synthesis-v1.json", "1cd3e714866e77bc91a06fbc4898139df75b08d0266a051cf203b5abdb05ce7c"),
    2243: ("evidence/Newton-toric-hyperfield-valuation-v1.json", "86b5302a81272484d9b4740f67558c463c14faf44797ea7e4e11f6d34781611b"),
    2244: ("evidence/HN-building-valuation-flag-adapter-v1.json", "45da35be514956986867991d6f10d109bfd61fd96bc05b8c99c019741c2eb4a5"),
    2245: ("evidence/Comparison-nerve-Coxeter-chamber-link-v1.json", "e162d56216c27c5ada4f7e41431476c3625e0f71e13250c38e3771a1d5aea075"),
    2246: ("evidence/Work2-partial-completion-coset-probe-v1.json", "3208837514f0c3bf7d4709be3c012c0cf8781989402ac382ab992fb97a485210"),
    2247: ("evidence/BGP-component-changing-ambient-span-v1.json", "29ed431afb7ca11fef322a0f5a1cef7f6b62baae8699bca0097ab0fbe1ace708"),
    2248: ("evidence/EML-positive-log-weight-wall-jet-v1.json", "386ad2026385da671c82a16a449bf59a965385d6534b2ef2da1344c6249ea523"),
    2249: ("evidence/Valuation-coset-geometric-meta-grammar-v1.json", "4522ed9584b5f49720415941d2a330559472efcd384d4acdeba7df8fdcf66555"),
    2250: ("evidence/Valuation-coset-native-coherence-synthesis-v1.json", "c7bd970dac4046ba1a9ebe4f882cc45301a510d63ea882a72275296fa8cdfeee"),
    2251: ("evidence/Finite-valuation-coset-residual-coherence-v1.json", "94ab4d65ae0ef65da07176bd30348c22e7c82c8282ca36569c432ec1711dea8c"),
    2252: ("evidence/Valuation-coset-prospective-queries-v1.json", "84a2266f560c683cdc6ef178a4c6bd157245778d0728f65e0bac778337d50a11"),
    2253: ("evidence/Valuation-coset-answer-blind-search-v1.json", "77a4c86cba34965e82a03359781bedc1cc41ff94ea666c0fb1c53b19e0feaad4"),
    2254: ("evidence/Valuation-coset-independent-reconstruction-v1.json", "9c50d58cfc8f032a6b181e991407001d2e53d9d606f09412ee36d8682f34b954"),
    2255: ("evidence/Valuation-coset-formal-gate-v1.json", "cf84561c3b9e4423256c85de4b809c52a1dd401bf4437ff86b28a9c0b7379fff"),
    2256: ("evidence/Valuation-coset-promoted-grammar-v1.json", "247c831a442bc988eaf3622513543a83afe65fcf8d14c1e22c66b0bc67d0339f"),
    2257: ("evidence/Valuation-coset-theory103-v1.json", "10e6ec631550ad3aacd0614de620b4c1fe39c8d321c1bfb61f841e750f6189aa"),
}
ATLAS = "evidence/Valuation-coset-promoted-atlas-v1.json"
ATLAS_SHA = "a199f6e0e81fa5986c4242e4b0b5a8b7e3b433e36b8f254ef6b7308a7e9eab41"


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def load(path): return json.loads((ROOT / path).read_text())


def build(write: bool = False):
    receipts = {work: load(path) for work, (path, _) in PRIMARY.items()}
    atlas = load(ATLAS); capstone = (ROOT / CAPSTONE).read_text(); ledger = (ROOT / LEDGER).read_text()
    campaign = (ROOT / CAMPAIGN).read_text()
    subjects = subprocess.run(("git", "log", "--format=%s"), cwd=ROOT, text=True,
                              capture_output=True, check=True).stdout.splitlines()
    commit_counts = {work: subjects.count(f"Work {work}") for work in range(2217, 2259)}
    work_documents = tuple(ROOT / f"work-{work}.md" for work in range(2217, 2259))
    total_checks = sum(r["check_count"] for r in receipts.values()) + atlas["check_count"]
    review, formal, grammar, publication = receipts[2254], receipts[2255], receipts[2256], receipts[2257]
    checks = {
        "forty_one_primary_receipts_content_pinned_and_passing": len(PRIMARY) == 41 and all(sha(path) == digest and receipts[work]["failures"] == 0 for work, (path, digest) in PRIMARY.items()),
        "companion_atlas_content_pinned_and_passing": sha(ATLAS) == ATLAS_SHA and atlas["failures"] == 0,
        "all_forty_two_work_documents_complete": len(work_documents) == 42 and all(p.exists() and "Status: complete" in p.read_text() for p in work_documents),
        "all_forty_two_works_have_one_distinct_commit": all(count == 1 for count in commit_counts.values()),
        "campaign_document_closed": sha(CAMPAIGN) == CAMPAIGN_SHA and "Status: complete at Work 2258" in campaign,
        "capstone_digest_and_sections_exact": sha(CAPSTONE) == CAPSTONE_SHA and all(token in capstone for token in ("Strongest discoveries", "Reflective discovery outcome", "Authority boundary", "Completion audit", "Successor")),
        "ledger_digest_and_all_rows_exact": sha(LEDGER) == LEDGER_SHA and all(f"| {work} |" in ledger for work in range(2217, 2259)),
        "ledger_separates_authority_classes": all(token in ledger for token in ("search only", "proof-backed negative", "source theorem", "score-free review", "machine formalized")),
        "theorem_and_fourteen_promotions_retained": receipts[2251]["theorem"] == "FiniteAddressedValuationCosetResidualCoherence" and len(review["promotions"]) == 14,
        "search_review_counts_and_no_full_solve": receipts[2253]["total_routes"] == review["route_count"] == 1863 and review["remaining_open_count"] == 18 and "solved" not in review["query_dispositions"].values(),
        "formal_spine_38_warning_free": len(formal["theorem_names"]) == 38 and formal["checks"]["Lean_compiles_warning_free"] and formal["checks"]["no_sorry_admit_or_axiom"],
        "grammar_1175_append_only": len(grammar["productions"]) == 1175 and grammar["checks"]["parent_1122_retained_as_prefix"],
        "atlas_counts_exact": atlas["global_counts"] == {"edges": 2914, "higher_cells": 2882, "nodes": 1741, "proof_routes": 37384, "residual_signatures": 1505},
        "all_search_review_negative_and_formal_routes_retained": atlas["route_counts"] == {"formal": 38, "heuristic": 1863, "promotions": 14, "rejections": 8, "reviews": 1863},
        "Theory103_and_successor_published": publication["theory"] == "theory-103.md" and publication["successor"]["name"] == "Valued Apartment Cocycle and Relative Fibre Frontier",
        "all_historical_replays_zero": all(r.get("historical_work_replays") == 0 for r in receipts.values()) and atlas.get("historical_work_replays") == 0,
        "native_check_total_exact": total_checks == 359,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "campaign closure over content-addressed receipts, distinct commits, and separated authority classes",
        "works": (2217, 2258), "work_count": 42, "campaign_commit_count": 42,
        "primary_receipt_count": len(PRIMARY), "native_check_total": total_checks,
        "source_pins": tuple({"work": work, "path": path, "sha256": digest,
                              "archive_digest": receipts[work]["archive_digest"], "check_count": receipts[work]["check_count"]}
                             for work, (path, digest) in PRIMARY.items()),
        "companion_atlas_pin": {"path": ATLAS, "sha256": ATLAS_SHA, "archive_digest": atlas["archive_digest"]},
        "outcome": {"theorem": "FiniteAddressedValuationCosetResidualCoherence",
                    "promotions": len(review["promotions"]), "formal_theorems": len(formal["theorem_names"]),
                    "grammar_productions": len(grammar["productions"]), "global_atlas": atlas["global_counts"]},
        "strongest_positive": "addressed clip-excess reconstructs projective log weights",
        "strongest_negative": "address-free reconstruction fails across standard and shear apartments",
        "successor": publication["successor"],
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
