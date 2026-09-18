#!/usr/bin/env python3
"""Theory 187, Claims 1--16: combined successor and benchmark-halo governance."""
from __future__ import annotations

import argparse
import json

from theory187_common import ROOT, file_digest, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory187-governance-panel.json"
CHARTER = ROOT / "theory187-campaign-charter.json"
BASELINE = ROOT / "theory187-baseline-commitment.json"
SOURCE = ROOT / "theory187-source-ledger.json"
AUTHORITY = ROOT / "theory187-authority-contract.json"

ROWS = (
    (14065, "campaign-charter", "Theory 187 campaign charter", "The campaign couples five receiver-local successor fronts to a blind and result-conditioned benchmark halo."),
    (14066, "baseline-freeze", "Theory 187 baseline freeze", "Theory 186 remains the immutable append-only parent and no historical Work is replayed."),
    (14067, "negative-cyclic-source-scope", "Negative-cyclic source scope", "The cusp unit is lifted at class level through the pinned mixed-complex quasi-isomorphism while explicit source coefficients remain separately typed."),
    (14068, "fifth-coherence-source-scope", "Fifth-coherence source scope", "The oriented 5-simplex and displayed Hom clients test one next obstruction stage without asserting arbitrary infinity-coherence."),
    (14069, "novikov-source-scope", "Novikov-incidence source scope", "Real-exponent incidence is extended only to well-ordered or locally finite support with coefficientwise finite convolution."),
    (14070, "solid-receiver-source-scope", "Solid receiver source scope", "The strict-pro tower is compared to the sourced free-solid measure object only for profinite carriers and finite-projective coefficients."),
    (14071, "fold-search-source-scope", "Fold-spectral search source scope", "Fold fibres, metric normalization, curvature, and spectral tension rank proposals but receiver equations alone certify them."),
    (14072, "benchmark-halo-source-scope", "Benchmark-halo source scope", "Blind and result-conditioned searches preserve theorem-defining guards for Hodge, Kähler, discrete-Lie, and condensed-perfectoid targets."),
    (14073, "negative-cyclic-success-gate", "Negative-cyclic success gate", "Success requires explicit Connes support, a sourced existence argument or exact obstruction, and a native-explicit residual."),
    (14074, "fifth-coherence-success-gate", "Fifth-coherence success gate", "Success requires all fifteen ridge cancellations and nonzero fillable and nonfillable H4 clients."),
    (14075, "novikov-success-gate", "Novikov-incidence success gate", "Success requires coefficientwise finite multiplication, square-zero criteria, an infinite client, and invalid-support controls."),
    (14076, "solid-success-gate", "Solid comparison success gate", "Success requires an exact finite-projective free-solid comparison and retention of the unbounded perfectoid obstruction."),
    (14077, "fold-search-success-gate", "Fold-aware search success gate", "Success requires exact and lossy controls, masked ranking, and receiver-local spectral adjudication."),
    (14078, "halo-success-gate", "Benchmark-halo success gate", "Success requires frozen hard guards, two passes, attributed deltas, manual adjudication, and zero automatic promotion."),
    (14079, "phase-plan", "Theory 187 phase plan", "Two hundred fifty-six Works are partitioned into ten mathematical, discovery, publication, and independent-closure phases."),
    (14080, "governance-synthesis", "Theory 187 governance synthesis", "The campaign tests whether exact successor mathematics opens benchmark routes that blind multiscale abduction could not see beforehand."),
)

PHASES = (
    ("governance", 14065, 14080, 16),
    ("cusp-negative-cyclic", 14081, 14112, 32),
    ("five-simplex-coherence", 14113, 14144, 32),
    ("novikov-incidence", 14145, 14176, 32),
    ("condensed-solid-receiver", 14177, 14208, 32),
    ("fold-spectral-search", 14209, 14240, 32),
    ("benchmark-halo", 14241, 14272, 32),
    ("integration", 14273, 14288, 16),
    ("publication", 14289, 14296, 8),
    ("independent-closure", 14297, 14320, 24),
)

# Theory 187 starts immediately after the closed Theory 186 campaign.  This is
# part of the append-only baseline, not a query for the mutable current HEAD.
PARENT_HEAD = "3561e4d9aa97457eae10ff7d906a6d361926bc21"


def build():
    parent = json.loads((ROOT / "theory186-actual-closure-panel.json").read_text())
    baseline = seal({
        "schema": "Theory187-baseline-commitment-v1", "parent_theory": 186,
        "parent_work_range": [13809, 14064], "parent_claims": 256,
        "parent_head": PARENT_HEAD,
        "parent_closure_digest": parent["digest"], "historical_work_replays": 0,
        "append_only": True,
    })
    sources = seal({
        "schema": "Theory187-source-ledger-v1",
        "sources": [
            {"id": "Theory186-positive-cusp", "authority": ["explicit Hochschild unit cycle", "affine connection trace", "negative-cyclic residual"]},
            {"id": "CKK-2109.14372", "title": "A chain-level HKR-type map and a Chern character formula", "url": "https://arxiv.org/abs/2109.14372", "authority": ["mixed Hochschild complex", "negative cyclic complex", "tr_nabla quasi-isomorphism under stated hypotheses"]},
            {"id": "Theory184-186-Hom-coherence", "authority": ["relative Hom obstruction ladder", "native/free/observer distinction"]},
            {"id": "Theory186-weighted-incidence", "authority": ["finite exponent-fibre criterion", "potential flatness", "curvature residual"]},
            {"id": "Novikov-support-contract", "authority": ["locally finite below every energy cutoff", "coefficientwise finite convolution"]},
            {"id": "Clausen-Scholze-Analytic", "title": "Lectures on Analytic Geometry", "url": "https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf", "authority": ["free solid module on a profinite set", "solid tensor structure"]},
            {"id": "Theory181-186-solid-completion", "authority": ["free-solid coordinate client", "finite-projective repair", "strict-pro presentation theorem", "perfectoid counterexample"]},
            {"id": "Theory174-186-search", "authority": ["abductive receiver synthesis", "common multiscale driver", "spectral tension", "foundry adjudication"]},
            {"id": "Theory186-benchmarks", "authority": ["frozen external obligations", "zero solved external conjectures"]},
        ],
        "not_claimed": [
            "a class-level negative-cyclic lift supplies explicit source coefficients",
            "one 5-simplex client proves arbitrary infinity-coherence",
            "arbitrary real support defines a Novikov series",
            "coefficientwise cancellation follows without energy-local finiteness",
            "strict-pro completion equals solidification in general",
            "finite-projective comparison covers the perfectoid limit",
            "spectral proximity is semantic equivalence",
            "relaxed search may discharge a theorem-defining guard",
            "post-result visibility proves causal mathematical dependence",
            "classic Hodge, categorical Kahler, discrete-Lie, or condensed-perfectoid is solved",
        ],
    })
    authority = seal({
        "schema": "Theory187-authority-contract-v1",
        "levels": ["native-exact", "native-exact-scoped", "source-authorized", "checker-promoted", "exact-negative", "inferred-state", "proposal-only", "open"],
        "promotion_rule": "typed proposal plus receiver-local exact checker plus explicit scope",
        "automatic_promotions": 0,
        "hard_guards": {
            "classic-Hodge": ["all rational Hodge classes", "global algebraic-cycle span"],
            "categorical-Kahler": ["native geometric arrow", "same-object comparison"],
            "discrete-Lie": ["discreteness", "finite covolume", "lattice/arithmeticity"],
            "condensed-perfectoid": ["solid receiver", "tensor-limit comparison", "perfectoid hypotheses"],
        },
        "forbidden": ["proposal-is-proof", "class-lift-is-explicit-cycle", "formal-filler-is-native", "arbitrary-support-is-Novikov", "strict-pro-is-solid", "spectrum-is-semantics", "blind-pass-sees-future-results", "relaxed-guard-is-discharged", "benchmark-route-is-theorem", "external-conjecture-is-solved"],
    })
    charter = seal({
        "schema": "Theory187-campaign-charter-v1", "theory": 187,
        "work_range": [14065, 14320], "claim_range": [1, 256],
        "governing_rule": "freeze evidence, not ontology",
        "fronts": ["negative-cyclic cusp class", "5-simplex H4 coherence", "Novikov-supported incidence", "free-solid strict-pro receiver", "fold-aware spectral search", "two-pass benchmark halo", "manual receiver-local adjudication", "append-only global atlas"],
        "phases": [{"name": n, "work_range": [a, b], "claims": c} for n, a, b, c in PHASES],
    })
    checks = {
        "parent_closed": baseline["parent_work_range"] == [13809, 14064],
        "parent_digest_pinned": len(baseline["parent_closure_digest"]) == 64,
        "work_range_256": charter["work_range"][1] - charter["work_range"][0] + 1 == 256,
        "claim_total_256": sum(row[3] for row in PHASES) == 256,
        "ten_phases": len(PHASES) == 10,
        "eight_fronts": len(charter["fronts"]) == 8,
        "nine_sources": len(sources["sources"]) == 9,
        "ten_nonclaims": len(sources["not_claimed"]) == 10,
        "four_benchmarks_guarded": len(authority["hard_guards"]) == 4,
        "ten_forbidden": len(authority["forbidden"]) == 10,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory187-governance-panel-v1", "theory": 187,
        "claim_range": [1, 16], "work_range": [14065, 14080],
        "charter": {"path": CHARTER.name, "digest": charter["digest"]},
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "source": {"path": SOURCE.name, "digest": sources["digest"]},
        "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, charter, baseline, sources, authority


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CHARTER, BASELINE, SOURCE, AUTHORITY), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
