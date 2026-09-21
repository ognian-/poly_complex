#!/usr/bin/env python3
"""Bounded Wave-30 primary-source and orthogonal-surprise intake."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from theory224_common import ROOT, file_digest, finalize_panel, seal, write_json


ASSIST = ROOT.parent / "poly-assist"

CARDS = (
    {
        "id": "W30-C001", "arxiv": "2609.07728v1",
        "title": "The Loopy Polynomial: from Tutte's Universal V-Function to Bizonotopal Geometry",
        "source": ASSIST / "sources/arxiv/2609.07728v1/source/Loopy_upload.tex",
        "anchor": "forest expansion and Boolean-lattice interval decomposition",
        "role": "method-probe",
        "contact": ["factorization", "fold", "deletion-contraction"],
        "proposal": (
            "Use the choice-independent Boolean-interval proof shape as a hostile check for "
            "forest/fold expansions; first construct an explicit variable adapter before comparing invariants."),
        "debt": ["epsilon/external-activity to existing weight-variable adapter"],
        "disposition": "bounded follow-up",
    },
    {
        "id": "W30-C004", "arxiv": "2609.17481v1",
        "title": "Kemeny's constant via matrix compression and eigenvalue interlacing",
        "source": ASSIST / "sources/arxiv/2609.17481v1/source/main.tex",
        "anchor": "trace pinching inequality with equality iff the off-diagonal block vanishes",
        "role": "separator-probe",
        "contact": ["spectral", "fold", "relative-boundary"],
        "proposal": (
            "Test whether boundary-state compression admits an analogous nonnegative excess "
            "whose zero locus is exact block decoupling. No transfer is claimed without a matching operator."),
        "debt": ["self-adjoint positive contraction", "identified block compression"],
        "disposition": "probe after relative receiver",
    },
    {
        "id": "W30-C007", "arxiv": "2609.17623v1",
        "title": "Uniform High-Frequency Localization on Quantum Graphs",
        "source": ASSIST / "sources/arxiv/2609.17623v1/source/main.tex",
        "anchor": "fixed-metric singular-completion breakdown with an exact separator",
        "role": "hostile-design",
        "contact": ["metric", "spectral", "completion"],
        "proposal": (
            "Adopt fixed-data completion failure as a counterexample template: exact local "
            "completion cones must be tested against a global regular state outside the cone."),
        "debt": ["quantum-graph observation receiver", "high-frequency limit client"],
        "disposition": "retain as orthogonal hostile pattern",
    },
    {
        "id": "W30-C006", "arxiv": "2609.11174v1",
        "title": "A Four-Valued Graph Model for Conflict Resolution",
        "source": ASSIST / "sources/arxiv/2609.11174v1/source/qcw_gmcr_arxiv__7_.tex",
        "anchor": "meet-valued path entailment decay and two independent barriers",
        "role": "orthogonal-meta-probe",
        "contact": ["guard composition", "history automaton", "search"],
        "proposal": (
            "A lattice-valued guard history could expose monotone loss along search paths, "
            "but the domain-specific four-valued semantics must not be imported as atlas truth."),
        "debt": ["typed invariant lattice", "receiver-independent path semantics"],
        "disposition": "defer; useful grammar-design question",
    },
)


def build(write=False):
    wave = ASSIST / "wave-30.md"
    rows = []
    for card in CARDS:
        path = Path(card["source"])
        rows.append({**{key: value for key, value in card.items() if key != "source"},
                     "source_path": str(path.relative_to(ROOT.parent)),
                     "source_sha256": file_digest(path),
                     "source_scope": "local mirrored arXiv TeX inspected; theorem hypotheses remain source-scoped",
                     "automatic_promotion": False})
    result = seal({
        "schema": "Theory224-Wave30-literature-wildcard-intake-v1",
        "wave_source": {"path": str(wave.relative_to(ROOT.parent)),
                        "sha256": file_digest(wave)},
        "cards": rows,
        "selection_policy": (
            "Prefer transferable proof/hostile shapes over lexical proximity. Keep papers with "
            "missing receivers as source-scoped proposals rather than growing ontology first."),
        "immediate_grammar_changes": [],
        "recommended_experiments": [
            "Boolean-interval choice-independence test on a frozen forest client",
            "pinching-excess question for an exact relative-boundary block decomposition",
            "completion-cone hostile patterned on a fixed-data global separator",
        ],
        "authority": "primary-source-scoped literature intake; no theorem transfer",
        "automatic_promotions": 0,
    })
    checks = {
        "four_cards": len(rows) == 4,
        "all_sources_present": all(Path(card["source"]).is_file() for card in CARDS),
        "all_source_hashes": all(len(row["source_sha256"]) == 64 for row in rows),
        "method_and_orthogonal_lanes": {row["role"] for row in rows}
            >= {"method-probe", "orthogonal-meta-probe", "hostile-design"},
        "every_card_names_debt": all(row["debt"] for row in rows),
        "no_direct_grammar_ingestion": not result["immediate_grammar_changes"],
        "no_automatic_promotions": result["automatic_promotions"] == 0
            and not any(row["automatic_promotion"] for row in rows),
    }
    panel = finalize_panel({"schema": "Theory224-literature-intake-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-literature.json", result)
        write_json(ROOT / "theory224-literature-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "cards": [(row["id"], row["disposition"]) for row in result["cards"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
