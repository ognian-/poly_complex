"""Pinned, read-only multi-mechanism source handoff for Theory 253.

The source anchors are deliberately small.  Their successful lexical checks
do not verify the source proofs or transport conclusions to atlas clients.
"""
from __future__ import annotations

from pathlib import Path

from mechanism_source_handoff import (
    event_triggered_contacts, export_research_need, validate_mechanism_library,
)


ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist"
ATLAS_DIGEST = "5b5b048439f02ea1dec006dfc889b83c7c3418ef3380fcf99cd08b46d9544990"
GRAMMAR_DIGEST = "f3ce52a7bbe3b3c5941432cb59fcf627db9b806f9d0b637b9e9e01c811ce380e"


def pins():
    return {
        "gildea-v1": {
            "source_id": "gildea-v1", "paper_id": "2609.24924", "version": "v1",
            "relative_path": "sources/arxiv/2609.24924v1/source/TAGC.tex",
            "sha256": "cde8b5ab71bf86674eb25fce569dfe151488be1e8bf8a299a3cb7e13b324e876",
        },
        "boffo-fiorenza-v1": {
            "source_id": "boffo-fiorenza-v1", "paper_id": "2609.24781", "version": "v1",
            "relative_path": "sources/arxiv/2609.24781v1/source/main.tex",
            "sha256": "a45f479caa9ab6bc4d7baee0c7090cc688e06909cd862c981ad9dc9c0cea7af2",
        },
    }


def packets():
    return [
        {
            "paper_id": "2609.24924", "version": "v1",
            "source_id": "gildea-v1", "anchor_id": "higher-rank-truncation",
            "mechanism_id": "proper-truncation-ambiguity", "kind": "source-theorem",
            "anchor_quote": "Thus all modules \\(M_U\\) have the same complete tower of proper radical truncations.",
            "relation_clause": "modules \\(M_U\\) have the same complete tower of proper radical truncations",
            "subject": "modules \\(M_U\\)", "predicate": "have the same complete tower",
            "hypothesis_quotes": ["For every $U\\in \\operatorname{Gr}_{D_j}(\\ell_{ij}-s,V_{ij})$"],
            "offers": [{"sort": "ProperTruncationAmbiguity", "coefficient": "finite-dimensional-algebra"}],
            "requires": [{"sort": "TerminalQuotientFamily", "native_realization": "projective-cover"}],
            "reopen_conditions": ["construct a native terminal quotient family before analogy to other histories"],
        },
        {
            "paper_id": "2609.24924", "version": "v1",
            "source_id": "gildea-v1", "anchor_id": "split-grassmannian-classification",
            "mechanism_id": "split-terminal-fibre", "kind": "source-theorem",
            "anchor_quote": "Thus the rank-\\(s\\) terminal ambiguity fibre is identified with the",
            "relation_clause": "rank-\\(s\\) terminal ambiguity fibre is identified with the",
            "subject": "rank-\\(s\\) terminal ambiguity fibre", "predicate": "is identified",
            "hypothesis_quotes": ["finite-dimensional basic split \\(k\\)-algebra"],
            "offers": [{"sort": "TerminalAmbiguityFibre", "coefficient": "split-field"}],
            "requires": [{"sort": "TerminalQuotientFamily", "coefficient": "split-field"}],
            "reopen_conditions": ["retain left submodules and right-unit orbit action"],
        },
        {
            "paper_id": "2609.24781", "version": "v1",
            "source_id": "boffo-fiorenza-v1", "anchor_id": "towards-spectral",
            "mechanism_id": "page-survival-zigzag", "kind": "source-theorem",
            "anchor_quote": "the map $\\varepsilon_n$ is a morphism of cochain complexes",
            "relation_clause": "map $\\varepsilon_n$ is a morphism of cochain complexes",
            "subject": "map $\\varepsilon_n$", "predicate": "is a morphism",
            "hypothesis_quotes": ["Let $(M, d_0, d_1,\\pi,K)$ as above."],
            "offers": [{"sort": "PageDifferential", "grading": "bicomplex-page"}],
            "requires": [{"sort": "StrongVerticalRetract", "grading": "bicomplex"}],
            "reopen_conditions": ["construct page-survival and boundary quotient on the target"],
        },
        {
            "paper_id": "2609.24781", "version": "v1",
            "source_id": "boffo-fiorenza-v1", "anchor_id": "in-diff-n",
            "mechanism_id": "page-operator-order", "kind": "source-theorem",
            "anchor_quote": "Then $d_n\\in \\Diff_A^{\\leq n}(E_n,E_n)$",
            "relation_clause": "d_n\\in \\Diff_A^{\\leq n}(E_n,E_n)",
            "subject": "d_n", "predicate": "\\in \\Diff_A",
            "hypothesis_quotes": ["of level $\\geq n$"],
            "offers": [{"sort": "PageOperatorOrder", "grading": "bicomplex-page"}],
            "requires": [{"sort": "SeveraBicomplex", "grading": "bicomplex-page"}],
            "reopen_conditions": ["verify A-module survival on Z_n and B_n, not just a zig-zag"],
        },
    ]


def need(need_id: str, sort: str, coefficient: str | None = None):
    demand = {"sort": sort}
    if coefficient:
        demand["coefficient"] = coefficient
    return export_research_need({
        "id": need_id, "atlas_digest": ATLAS_DIGEST, "grammar_digest": GRAMMAR_DIGEST,
        "question": "What source mechanism may supply this exact typed receiver?",
        "current_diagram": f"named source -> missing {sort}",
        "desired_change": "obtain a guarded native comparison or exact hostile",
        "failed_mechanisms": [], "obstruction_scope": "target native input is not yet constructed",
        "acceptable_variants": ["source-scoped analogy with exact missing-input debt"],
        "cheapest_observation": "check one receiver-local instance and all required axes",
        "demands": [demand],
    })


def receipt():
    source_receipt = validate_mechanism_library(packets(), pins(), MIRROR)
    needs = [need("ambiguity-need", "TerminalAmbiguityFibre", "split-field"),
             need("spectral-need", "PageDifferential")]
    rescan = event_triggered_contacts(
        needs, packets(), {"kind": "need-interface-changed", "need_id": "spectral-need"},
        pins=pins(), mirror_root=MIRROR)
    return {"source_receipt": source_receipt, "need_count": len(needs),
            "event_rescan": {"scanned_mechanisms": rescan["scanned_mechanisms"],
                             "scanned_needs": rescan["scanned_needs"],
                             "contacts": rescan["contacts"]},
            "automatic_promotions": 0}
