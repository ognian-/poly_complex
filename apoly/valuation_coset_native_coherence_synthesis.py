#!/usr/bin/env python3
"""Work 2250: audit the cross-lineage valuation--coset synthesis."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2250-valuation-coset-native-coherence-synthesis/v1"
ARCHIVE = "evidence/Valuation-coset-native-coherence-synthesis-v1.json"
DOCUMENT = "valuation-coset-native-coherence-synthesis.md"
PINS = {
    "evidence/Finite-partial-coordinate-coset-v1.json": "b0a4504838151b31f76ecc47954b100b088b87830deade8f17098d4130d616d0",
    "evidence/Object-per-rank-coset-incidence-v1.json": "09962d84e1681d3f48385bc6aa45db7256af3ce3aa78ee21b0c3a8395d80a303",
    "evidence/Valuation-tropical-cancellation-v1.json": "09378e38257fd754ff15939898835de24d80f19a9e022f1fb968583305f73865",
    "evidence/Logarithmic-apartment-metric-v1.json": "6d73b0bc5d7c5133eac6d7b5dc423fd7e01b93d4d9646162f8ba89824881bead",
    "evidence/Addressed-apartment-metric-excess-v1.json": "d9bb9621cfbfda86227b8f89fe233c15b559bbac4ad97200dd189fd479b299a9",
    "evidence/Global-apartment-fibre-obstruction-v1.json": "2bb1ba4f9ed16a899c3ef2525f5e6e4b3b0c21025de4a6c520728bf26c65e3c3",
    "evidence/Nested-nonabelian-quotient-residual-v1.json": "22b7a8df8df50ca2616ec121eff4582d245b48633a96b3254c05682118e91d46",
    "evidence/Curvature-stokes-transgression-v1.json": "59b2b0ec72e0ce2ae9a7ecbec55a17c0c65d560594057efeda89826adda56367",
    "evidence/Fold-metric-survival-distortion-v1.json": "4aa9b97cfa3d67c87a8f691a51a42b04da2f34cddd928132cfb32ad41787054d",
    "evidence/Tame-relation-ETP-proof-cell-v1.json": "df6ccf73bd8a1c170d0d3e66a3dc09d5da9fa1dd40e7e460eb1686e1d468267b",
    "evidence/Algebraic-stability-tropical-degree-v1.json": "75f5b65adc6b1fc97dd5830e530be1607aba31d9dd103ff5ad196883d724dfe0",
    "evidence/Tame-wild-component-boundary-v1.json": "2ff6353c7854e35c7dbd4bfeb01f7f9ee8cd128277b3bfd1195cd28c51eed7fb",
    "evidence/Newton-toric-hyperfield-valuation-v1.json": "86b5302a81272484d9b4740f67558c463c14faf44797ea7e4e11f6d34781611b",
    "evidence/HN-building-valuation-flag-adapter-v1.json": "45da35be514956986867991d6f10d109bfd61fd96bc05b8c99c019741c2eb4a5",
    "evidence/Comparison-nerve-Coxeter-chamber-link-v1.json": "e162d56216c27c5ada4f7e41431476c3625e0f71e13250c38e3771a1d5aea075",
    "evidence/Work2-partial-completion-coset-probe-v1.json": "3208837514f0c3bf7d4709be3c012c0cf8781989402ac382ab992fb97a485210",
    "evidence/BGP-component-changing-ambient-span-v1.json": "29ed431afb7ca11fef322a0f5a1cef7f6b62baae8699bca0097ab0fbe1ace708",
    "evidence/EML-positive-log-weight-wall-jet-v1.json": "386ad2026385da671c82a16a449bf59a965385d6534b2ef2da1344c6249ea523",
    "evidence/Valuation-coset-geometric-meta-grammar-v1.json": "4522ed9584b5f49720415941d2a330559472efcd384d4acdeba7df8fdcf66555",
}


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    receipts = {p: json.loads((ROOT / p).read_text()) for p in PINS}
    text = (ROOT / DOCUMENT).read_text()
    checks = {
        "nineteen_inputs_content_pinned_and_passing": len(PINS) == 19 and all(sha(p) == d and receipts[p]["failures"] == 0 for p, d in PINS.items()),
        "eight_coordinate_common_packet": all(token in text for token in ("(K,\\tau,\\mathcal A,\\nu,d,q,R,\\mathcal P)", "ranked incidence", "transition groupoids")),
        "local_theorem_and_global_obstruction_both_retained": all(token in text for token in ("Inside one addressed", "Globally, the standard and shear")),
        "curvature_is_relative_Stokes_not_metric": "attachment-relative" in text and "transgression" in text,
        "fourteen_lineage_rows": sum(line.startswith("| ") for line in text.split("## 4.", 1)[1].split("## 5.", 1)[0].splitlines()) == 15,
        "six_historical_frontiers_reopened": sum(line[:2].rstrip(".").isdigit() for line in text.split("## 5.", 1)[1].split("## 6.", 1)[0].splitlines()) == 6,
        "nine_open_boundaries_retained": sum(line.startswith("- ") for line in text.split("## 6.", 1)[1].split("## 7.", 1)[0].splitlines()) == 9,
        "Work2_negative_and_BGP_positive_separated": "current native quadratic fibre is empty" in text and "component-changing spans" in text,
        "search_explicitly_nonauthoritative": "does not promote a theorem" in text,
        "no_all_lineage_ontology_claim": "smaller than a universal ontology" in text and "all-lineage same-carrier theorem" in text,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "synthesis": DOCUMENT,
        "common_packet": ("ranked complex", "types", "apartment atlas", "valuation", "metric", "fold", "residual", "proof complex"),
        "local_theorem": "addressed clip-excess reconstruction",
        "global_obstruction": "same coset/clip/excess, different valuation across shear apartment",
        "reopened_frontiers": 6, "remaining_frontiers": 9,
        "input_receipts": tuple({"path": p, "sha256": d} for p, d in PINS.items()),
        "authority": "exact finite and guarded cross-lineage synthesis",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
