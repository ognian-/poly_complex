#!/usr/bin/env python3
"""Theory 182, Claims 1--16: combined campaign governance."""
from __future__ import annotations

import argparse

from theory182_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory182-governance-panel.json"
CHARTER = ROOT / "theory182-campaign-charter.json"
SOURCE = ROOT / "theory182-source-ledger.json"
AUTHORITY = ROOT / "theory182-authority-contract.json"
BASELINE = ROOT / "theory182-baseline-commitment.json"

ROWS = (
    (12785, "campaign-charter", "Theory 182 campaign charter", "The campaign combines Chow detection, a solid tensor-limit decision, sixth transfer, broader curvature, and a foundational RDIC homology programme."),
    (12786, "baseline-freeze", "Theory 182 baseline freeze", "Theory 181 and its inherited-search amendment remain an immutable append-only parent."),
    (12787, "motivic-source-scope", "Motivic source scope", "The selected Fermat cycle, localization class, regulator current, and Abel--Jacobi blindness are inherited with their exact scopes."),
    (12788, "solid-perfectoid-source-scope", "Solid-perfectoid source scope", "Free solidification, adic completion, integral perfectoidness, and v-descent remain separately typed constructions."),
    (12789, "curved-source-scope", "Curved source scope", "Curved Hochschild--de Rham comparison is invoked only on displayed smooth characteristic-zero clients."),
    (12790, "persistence-source-scope", "Persistence source scope", "Real-indexed persistence and persistent Laplacians supply comparison machinery but do not define RDIC attachment."),
    (12791, "RDIC-input-freeze", "RDIC input freeze", "Radial germs, projection modules, interval--Cantor incidence, and spectral ranks remain evidence charts rather than a frozen ontology."),
    (12792, "RDIC-two-level-plan", "RDIC two-level plan", "A strict integer-graded filtered control is followed by a q-free parity-retaining multi-rank core."),
    (12793, "rank-vector-firewall", "RDIC rank-vector firewall", "Incidence, trace, volume, spectral, and categorical ranks may be compared only through named adapters."),
    (12794, "Chow-success-gate", "Selected-cycle success gate", "Nontriviality requires a genuine detector; structural blindness or a missing pairing remains an explicit obstruction."),
    (12795, "solid-success-gate", "Solid comparison success gate", "The completed tensor/product map must be proved or rejected on an explicit integral-perfectoid client."),
    (12796, "arity-six-success-gate", "Arity-six success gate", "Every admissible sextuple must satisfy the complete exact R6 and F6 identities over Q[t]."),
    (12797, "RDIC-novelty-gate", "RDIC novelty gate", "Promotion requires a pair invisible to ordinary homology and scalar rank multisets but separated by native filtered attachment data."),
    (12798, "search-authority-firewall", "Theory 182 search authority firewall", "Reflection proposes typed adapters while receiver-local checks alone grant mathematical authority."),
    (12799, "phase-plan", "Theory 182 phase plan", "Two hundred fifty-six works are partitioned into ten construction, integration, publication, and assurance phases."),
    (12800, "governance-synthesis", "Theory 182 governance synthesis", "Exact theorems and exact obstructions count as success; no benchmark is promoted by resemblance or search score."),
)

PHASES = (
    ("governance", 12785, 12800, 16),
    ("selected-cycle-detector", 12801, 12832, 32),
    ("solid-tensor-limit", 12833, 12856, 24),
    ("arity-six-transfer", 12857, 12896, 40),
    ("broader-curved", 12897, 12920, 24),
    ("RDIC-homology", 12921, 12984, 64),
    ("recursive-integration", 12985, 13008, 24),
    ("benchmark-audit", 13009, 13016, 8),
    ("publication", 13017, 13024, 8),
    ("independent-closure", 13025, 13040, 16),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    baseline = seal({
        "schema": "Theory182-baseline-commitment-v1", "parent_theory": 181,
        "parent_work_range": [12529, 12784], "parent_claims": 256,
        "parent_head": "2fdafb5d5",
        "parent_closure_digest": "8fedc26aa52d5be6f96ba50ae3fb1ce95860c9ebb3205de11783356fc5ccf725",
        "historical_work_replays": 0, "append_only": True,
    })
    sources = [
        {"id": "alg-geom/9601010", "title": "The intrinsic normal cone", "authors": ["K. Behrend", "B. Fantechi"], "url": "https://arxiv.org/abs/alg-geom/9601010", "authorized": ["perfect obstruction theories", "virtual fundamental classes"]},
        {"id": "2609.18454v1", "title": "Virtual classes: An introduction with exercises", "authors": ["Xuanchun Lu", "Rachel Webb"], "url": "https://arxiv.org/abs/2609.18454v1", "authorized": ["virtual pullback", "compatible POT triples", "localized top Chern classes"]},
        {"id": "2408.13334", "title": "On the Hochschild Homology of Curved Algebras", "authors": ["Benjamin Briggs", "Mark E. Walker"], "url": "https://arxiv.org/abs/2408.13334", "authorized": ["curved Hochschild de Rham models under source hypotheses"]},
        {"id": "Analytic-Geometry", "title": "Lectures on Analytic Geometry", "authors": ["Dustin Clausen", "Peter Scholze"], "url": "https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf", "authorized": ["free solid modules", "solid closure properties"]},
        {"id": "2403.01951", "title": "Descent for solid quasi-coherent sheaves on perfectoid spaces", "authors": ["Johannes Anschuetz", "Lucas Mann"], "url": "https://arxiv.org/abs/2403.01951", "authorized": ["v-descent under its stated perfectoid hypotheses"]},
        {"id": "1705.00955", "title": "Persistent homology and microlocal sheaf theory", "authors": ["Masaki Kashiwara", "Pierre Schapira"], "url": "https://arxiv.org/abs/1705.00955", "authorized": ["real-vector-space indexed sheaf and convolution persistence machinery"]},
        {"id": "1711.00802", "title": "Magnitude homology of enriched categories and metric spaces", "authors": ["Tom Leinster", "Michael Shulman"], "url": "https://arxiv.org/abs/1711.00802", "authorized": ["metric enrichment and real-length graded magnitude homology"]},
        {"id": "dg-ga/9707011", "title": "Dimension theory of arbitrary modules over finite von Neumann algebras", "authors": ["Wolfgang Lueck"], "url": "https://arxiv.org/abs/dg-ga/9707011", "authorized": ["additive real-valued von Neumann dimension"]},
        {"id": "1502.07928", "title": "Persistent homology and Floer-Novikov theory", "authors": ["Michael Usher", "Jun Zhang"], "url": "https://arxiv.org/abs/1502.07928", "authorized": ["real action filtrations and filtered chain-homotopy barcodes"]},
        {"id": "2012.02808", "title": "Persistent Laplacians: properties, algorithms and implications", "authors": ["Facundo Memoli", "Zhengchao Wan", "Yusu Wang"], "url": "https://arxiv.org/abs/2012.02808", "authorized": ["persistent Laplacian and persistent Betti nullity comparison"]},
    ]
    source = seal({
        "schema": "Theory182-source-ledger-v1", "sources": sources,
        "not_claimed": [
            "rho is rationally nonzero or zero", "classic Hodge follows from one cycle",
            "completed tensor commutes with arbitrary products", "perfectoid descent repairs a failed algebraic comparison",
            "arity six follows formally from arity five", "one curved client globalizes",
            "persistence supplies a native RDIC boundary", "trace dimension is incidence dimension",
            "real labels are real suspension objects", "spectral equality identifies RDIC attachments",
        ],
    })
    authority = seal({
        "schema": "Theory182-authority-contract-v1",
        "levels": ["native-exact", "native-exact-scoped", "source-authorized", "checker-promoted", "conditional", "heuristic-only", "open"],
        "promotion_rule": "typed proposal plus receiver-local exact checker plus explicit scope",
        "RDIC_required_fields": ["attachment carrier", "parity or sign line", "rank vector", "square-zero coherence", "classical comparison", "residual"],
        "automatic_promotions": 0,
        "forbidden": ["cohomology-zero-is-Chow-zero", "finite-stage-is-limit", "completion-is-solidification", "rank-scalar-is-geometry", "formal-real-shift-is-suspension", "spectrum-is-incidence", "search-score-is-proof"],
    })
    charter = seal({
        "schema": "Theory182-campaign-charter-v1", "theory": 182,
        "work_range": [12785, 13040], "claim_range": [1, 256],
        "governing_rule": "freeze evidence, not ontology",
        "fronts": ["selected cycle detector", "solid tensor limit", "arity-six transfer", "broader curvature", "strict RDIC homology", "q-free RDIC core", "recursive reflection", "external benchmarks", "global atlas"],
        "primary_decision": "determine which successor horns close and turn every failure into a typed residual",
        "success_includes": "a sharp theorem, counterexample, or obstruction with a concrete next adapter",
        "phases": [{"name": name, "work_range": [first, last], "claims": count}
                   for name, first, last, count in PHASES],
    })
    checks = {
        "parent_closed": baseline["parent_work_range"] == [12529, 12784],
        "parent_digest_pinned": len(baseline["parent_closure_digest"]) == 64,
        "work_range_256": charter["work_range"][1] - charter["work_range"][0] + 1 == 256,
        "claim_total_256": sum(count for _, _, _, count in PHASES) == 256,
        "ten_phases": len(PHASES) == 10,
        "nine_fronts": len(charter["fronts"]) == 9,
        "ten_sources": len(source["sources"]) == 10,
        "ten_nonclaims": len(source["not_claimed"]) == 10,
        "seven_authority_levels": len(authority["levels"]) == 7,
        "six_RDIC_fields": len(authority["RDIC_required_fields"]) == 6,
        "seven_forbidden_promotions": len(authority["forbidden"]) == 7,
        "q_free_named": "q-free RDIC core" in charter["fronts"],
        "sharp_obstruction_counts": "obstruction" in charter["success_includes"],
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory182-governance-panel-v1", "theory": 182,
        "claim_range": [1, 16], "work_range": [12785, 13040],
        "charter": {"path": CHARTER.name, "digest": charter["digest"]},
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, charter, baseline, source, authority


def write_outputs(values):
    panel, charter, baseline, source, authority = values
    for path, value in ((PANEL, panel), (CHARTER, charter), (BASELINE, baseline),
                        (SOURCE, source), (AUTHORITY, authority)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
