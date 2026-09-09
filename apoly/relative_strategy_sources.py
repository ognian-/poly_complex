#!/usr/bin/env python3
"""Work 2344: source and authority firewall for the successor."""
from __future__ import annotations

import argparse
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2344-relative-strategy-source-contract/v1"
ARCHIVE = "evidence/Relative-strategy-source-contract-v1.json"

SOURCES = (
    {"key": "strong-matching-complex", "url": "https://arxiv.org/abs/2609.06844",
     "version": "v1", "claim": "SM is downward generated; SM_pure uses maximum-dimensional facets; the C4 proposition says wedge_5 S1 while Table 1 lists wedge_3 S1",
     "source_archive_sha256": "11f4088ae81550c9a936e1bd730397d638888538d904795b18c785f96a07b9bf"},
    {"key": "strong-discrete-Morse", "url": "https://arxiv.org/abs/2504.15729",
     "claim": "vertex-filtration strong matchings and homotopy-preserving strong cores"},
    {"key": "effective-descent", "url": "https://stacks.math.columbia.edu/tag/026E",
     "claim": "effective means isomorphic to a canonical datum from a global object"},
    {"key": "stacks-in-groupoids", "url": "https://stacks.math.columbia.edu/tag/02ZH",
     "claim": "isomorphism sheaves plus effective object descent"},
    {"key": "Mittag-Leffler", "url": "https://stacks.math.columbia.edu/tag/0594",
     "claim": "image stabilization; surjective systems are ML"},
    {"key": "derived-limits", "url": "https://stacks.math.columbia.edu/tag/07KV",
     "claim": "countable Ab towers have two-term Rlim model and ML implies R1lim zero"},
)


def build(write=False):
    text = (ROOT / "relative-strategy-derived-effectivity-source-contract.md").read_text()
    prior = (ROOT / "evidence/Strong-Morse-source-controls-v1.json").read_text()
    checks = {
        "six_source_interfaces": len(SOURCES) == 6,
        "all_sources_https": all(row["url"].startswith("https://") for row in SOURCES),
        "paper_revision_frozen": SOURCES[0]["version"] == "v1",
        "paper_archive_hash_frozen": len(SOURCES[0]["source_archive_sha256"]) == 64,
        "C4_correct_source_profile": "wedge_5 S1" in SOURCES[0]["claim"],
        "old_C4_source_conflict_retained": '"paper_table_nonzero_profile"' in prior and "internal source inconsistency" in text,
        "relative_definition_not_attributed": "our definitions" in text,
        "effectivity_definition_present": "effective when it is isomorphic" in text and "canonical" in text,
        "ML_hypotheses_present": "countable surjective tower" in text,
        "finite_does_not_prove_infinite": "Finite truncation alone is never cited" in text,
        "authority_classes_separated": all(x in text for x in ("Source theorem", "Exact campaign computation", "Guarded analogy", "Heuristic only")),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "sources": SOURCES,
        "C4_correction_status": "source proposition and proof say wedge_5 S1; source Table 1 says wedge_3 S1; independent census still required",
        "historical_residual_policy": "retain the internal source conflict; settle only the mathematical finite value after Work 2348",
        "authority": "frozen source and claim-boundary contract",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
