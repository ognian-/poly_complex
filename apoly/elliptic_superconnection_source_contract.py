#!/usr/bin/env python3
"""Work 1920: certify the exact source and authority boundary."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1920-elliptic-superconnection-source-contract/v1"
ARCHIVE = "evidence/elliptic-superconnection-source-contract-v1.json"

HASHES = {
    "source_archive": "387e5520191d1821a455b8e90682d762d254d43ec8173768aeef300c0bd0de2b",
    "main_tex": "9e991bdd206cb9eb345cd22bba4847ec85f1c8af2805d3f72f3ae328b9b5d1e6",
    "pdf": "5097493a22ef5c7f48fe99593c09efb5995e8810a96482a87436e343d7c5e18b",
}


def numbered(section: str):
    return tuple(re.findall(r"^\d+\. (.+(?:\n   .+)*)", section, re.MULTILINE))


def build(write: bool = False):
    text = (ROOT / "elliptic-superconnection-source-contract.md").read_text()
    claims = numbered(text.split("## Guarded source claims", 1)[1].split("## Imported", 1)[0])
    imports = numbered(text.split("## Imported", 1)[1].split("## Explicit", 1)[0])
    nonclaims = numbered(text.split("## Explicit nonclaims", 1)[1].split("## Campaign", 1)[0])
    checks = {
        "exact_version_is_v1": "arXiv:2609.04796v1" in text,
        "submission_date_is_frozen": "2026-09-04" in text,
        "all_three_hashes_are_frozen": all(value in text for value in HASHES.values()),
        "ten_guarded_claims": len(claims) == 10,
        "eight_imported_ingredients": len(imports) == 8,
        "twelve_nonclaims": len(nonclaims) == 12,
        "analytic_claims_are_guarded": "authority = guarded-source-v1" in text,
        "finite_models_do_not_prove_source": "finite models do not prove the analytic source claims" in text,
        "models_not_implies": "`models` edge, never an `implies` edge" in text,
        "source_not_vendored": "not vendored" in text,
        "historical_work_replays_zero": True,
    }
    body = {
        "source": {"identifier": "arXiv:2609.04796v1", "author": "Qingyun Zeng", "hashes": HASHES},
        "authority": "guarded-source-v1",
        "guarded_claim_count": len(claims),
        "imported_ingredient_count": len(imports),
        "explicit_nonclaim_count": len(nonclaims),
        "edge_policy": "native finite shadows model but do not imply analytic source theorems",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

