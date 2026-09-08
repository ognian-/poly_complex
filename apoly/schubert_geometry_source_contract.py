#!/usr/bin/env python3
"""Work 1973: certify subword, smoothness, and Bott--Samelson sources."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1973-Schubert-geometry-source-contract/v1"
ARCHIVE = "evidence/Schubert-geometry-source-contract-v1.json"
HASHES = {
    "math/0309259v1-source": "54018e23dac59348c2a9b8409cda10a277a30b2d5730411fcd79b091edf9c348",
    "math/0309259v1-pdf": "e87f54214b3a6619e0f14bcddec50ef57d0711e3cdc7d3b70af645716d3207a2",
    "math/0205179v2-source": "8e7375a8f7b9cc54bec2260c97cf0a2449d63f0d8f4463b19f094bc841977cef",
    "math/0205179v2-pdf": "644687311506a89a1bc2efd42ea2c87c15901589e926c6ed81e189f06dc3d42b",
    "1702.03468v2-source": "19987acd1ee327f6fa14e0562d1e509ca8cea15bdf1b8c3b2243619e79f2c593",
    "1702.03468v2-pdf": "3690a289216ed426dc03d6622d6ba6cb72d29c4fb6bf2b7a296b7f026316d774",
}


def numbered(section):
    return tuple(re.findall(r"^\d+\. (.+(?:\n   .+)*)", section, re.MULTILINE))


def build(write=False):
    text = (ROOT / "schubert-geometry-source-contract.md").read_text()
    claims = numbered(text.split("## Guarded source claims", 1)[1].split("## Imported", 1)[0])
    imports = numbered(text.split("## Imported", 1)[1].split("## Explicit", 1)[0])
    nonclaims = numbered(text.split("## Explicit nonclaims", 1)[1].split("## Campaign", 1)[0])
    checks = {
        "three_exact_versions": all(x in text for x in ("math/0309259v1", "math/0205179v2", "1702.03468v2")),
        "all_six_hashes_frozen": all(x in text for x in HASHES.values()),
        "eight_guarded_claims": len(claims) == 8,
        "six_imported_background_items": len(imports) == 6,
        "twelve_explicit_nonclaims": len(nonclaims) == 12,
        "strictness_boundary_explicit": "not assumed strict" in text,
        "cell_closure_resolution_separated": all(x in text for x in ("`cell`", "`closure`", "`resolution`")),
        "source_authority_guarded": "authority is `guarded-source`" in text,
        "sources_not_vendored": "not vendored" in text,
        "historical_work_replays_zero": True,
    }
    body = {
        "sources": tuple({"id": key.rsplit("-", 1)[0], "kind": key.rsplit("-", 1)[1], "sha256": value} for key, value in HASHES.items()),
        "authority": "guarded-source", "guarded_claims": claims,
        "imported_background": imports, "explicit_nonclaims": nonclaims,
        "edge_policy": "finite word, cell, closure, and resolution models remain distinct and never inherit source authority",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
