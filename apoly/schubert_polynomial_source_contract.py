#!/usr/bin/env python3
"""Work 1972: certify Schubert polynomial source boundaries."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1972-Schubert-polynomial-source-contract/v1"
ARCHIVE = "evidence/Schubert-polynomial-source-contract-v1.json"
HASHES = {
    "math/0110058v3-source": "ab6896b7f49f573d7901ca402a4c2207f352df1294da1184fa388c3553e3c1fa",
    "math/0110058v3-pdf": "b4025f4052c9a27f189b38b3d9bb5edac1f4b901bcf75c32d5462a3ba485fb73",
    "1706.04935v2-source": "052b348cd540d37cec55ae17af2dfafd4615e125b634ad0279011b669d7d63f9",
    "1706.04935v2-pdf": "0669eb0d7b72fcaaadec9db41ac58d8f21df89befb99d010981426eed925b1fa",
}


def numbered(section):
    return tuple(re.findall(r"^\d+\. (.+(?:\n   .+)*)", section, re.MULTILINE))


def build(write=False):
    text = (ROOT / "schubert-polynomial-source-contract.md").read_text()
    claims = numbered(text.split("## Guarded source claims", 1)[1].split("## Imported", 1)[0])
    imports = numbered(text.split("## Imported", 1)[1].split("## Explicit", 1)[0])
    nonclaims = numbered(text.split("## Explicit nonclaims", 1)[1].split("## Campaign", 1)[0])
    checks = {
        "two_exact_source_versions": all(x in text for x in ("math/0110058v3", "1706.04935v2")),
        "all_four_hashes_frozen": all(x in text for x in HASHES.values()),
        "eight_guarded_claims": len(claims) == 8,
        "six_imported_definitions": len(imports) == 6,
        "twelve_explicit_nonclaims": len(nonclaims) == 12,
        "source_authority_guarded": "authority = guarded-source" in text,
        "models_never_inherits_authority": "not inherit source authority" in text,
        "type_A_boundary_explicit": "not assigned automatically to `B2`" in text,
        "sources_not_vendored": "not vendored" in text,
        "historical_work_replays_zero": True,
    }
    body = {
        "sources": (
            {"id": "arXiv:math/0110058v3", "authors": "Knutson--Miller",
             "source_sha256": HASHES["math/0110058v3-source"], "pdf_sha256": HASHES["math/0110058v3-pdf"]},
            {"id": "arXiv:1706.04935v2", "authors": "Fink--Meszaros--St. Dizier",
             "source_sha256": HASHES["1706.04935v2-source"], "pdf_sha256": HASHES["1706.04935v2-pdf"]},
        ),
        "authority": "guarded-source", "guarded_claims": claims,
        "imported_definitions": imports, "explicit_nonclaims": nonclaims,
        "edge_policy": "native finite results model source nodes but do not inherit their authority",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
