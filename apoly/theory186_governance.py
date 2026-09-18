#!/usr/bin/env python3
"""Theory 186, Claims 1--16: psRDIC and higher-obstruction governance."""
from __future__ import annotations

import argparse

from theory186_common import ROOT, file_digest, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory186-governance-panel.json"
CHARTER = ROOT / "theory186-campaign-charter.json"
BASELINE = ROOT / "theory186-baseline-commitment.json"
SOURCE = ROOT / "theory186-source-ledger.json"
AUTHORITY = ROOT / "theory186-authority-contract.json"

ROWS = (
    (13809, "campaign-charter", "Theory 186 campaign charter", "The campaign couples a piecewise-smooth RDIC chart to weighted incidence, fourth coherence, categorical-source, completion, and fold tests."),
    (13810, "baseline-freeze", "Theory 186 baseline freeze", "Theory 185 remains the immutable append-only parent and no historical Work is replayed."),
    (13811, "psrdic-source-scope", "psRDIC source scope", "Piecewise-smooth RDIC is tested as an occurrence-sensitive geometric chart, not installed as the universal RDIC ontology."),
    (13812, "weighted-incidence-source-scope", "Weighted-incidence source scope", "Real-exponent incidence is interpreted in finite monoid/group algebras, with curvature retained whenever the square-zero law fails."),
    (13813, "fourth-coherence-source-scope", "Fourth-coherence source scope", "The 4-simplex defect is studied in a displayed differential graded Hom complex and not extrapolated to arbitrary infinity-coherence."),
    (13814, "cusp-source-scope", "Cusp categorical-source scope", "Positive Hochschild length and Morita amplification are separated from the target-side Koszul section."),
    (13815, "completion-source-scope", "Completion source scope", "Presentation comparison is restricted to strict pro-finite-dimensional towers and explicit cofinal or levelwise isomorphisms."),
    (13816, "fold-source-scope", "Fold and spectral source scope", "Exact and lossy folds retain occurrence, exponent, curvature, and provenance residuals; curved Dirac squares are not called Hodge Laplacians."),
    (13817, "psrdic-success-gate", "psRDIC success gate", "Success requires occurrence-sensitive incidence, exact classical recovery, filtration defects, and cross-chart boundaries."),
    (13818, "weighted-success-gate", "Weighted-incidence success gate", "Success requires the exponentwise square-zero criterion, a potential theorem, and explicit flat and curved controls."),
    (13819, "coherence-success-gate", "Fourth-coherence success gate", "Success requires oriented 4-simplex cancellation and both nonzero fillable and nonfillable H3 clients."),
    (13820, "cusp-success-gate", "Cusp source success gate", "Success requires an explicit normalized positive-length computation and either a certified lift or an exact scoped obstruction."),
    (13821, "completion-success-gate", "Presentation-completion success gate", "Success requires split, twisted, and cofinal tower comparisons plus a hostile non-strict control."),
    (13822, "search-proof-firewall", "Search/proof firewall", "Foundry and recursive search expose candidates while receiver-local mathematics alone changes authority."),
    (13823, "phase-plan", "Theory 186 phase plan", "Two hundred fifty-six Works are partitioned into ten construction, discovery, publication, and independent-closure phases."),
    (13824, "governance-synthesis", "Theory 186 governance synthesis", "The campaign tests whether real-filtered incidence becomes useful precisely when occurrence, flatness, and categorical provenance are kept visible."),
)

PHASES = (
    ("governance", 13809, 13824, 16),
    ("psrdic-reconciliation", 13825, 13856, 32),
    ("weighted-incidence", 13857, 13888, 32),
    ("four-simplex-coherence", 13889, 13928, 40),
    ("cusp-positive-length", 13929, 13960, 32),
    ("presentation-completion", 13961, 13992, 32),
    ("fold-spectral-realization", 13993, 14016, 24),
    ("foundry-recursive-benchmarks", 14017, 14032, 16),
    ("publication", 14033, 14040, 8),
    ("independent-closure", 14041, 14064, 24),
)


def build():
    baseline = seal({
        "schema": "Theory186-baseline-commitment-v1", "parent_theory": 185,
        "parent_work_range": [13553, 13808], "parent_claims": 256,
        "parent_head": "baac4ce5c1c2055859913f6b7425081714dbcf95",
        "parent_closure_digest": __import__("json").loads((ROOT / "theory185-actual-closure-panel.json").read_text())["digest"],
        "historical_work_replays": 0, "append_only": True,
    })
    direction = "/home/ogi-agent/tmp/rdic_pl_direction.md"
    sources = seal({
        "schema": "Theory186-source-ledger-v1",
        "sources": [
            {"id": "rdic-pl-direction", "digest": file_digest(direction), "authority": ["proposal", "PL and piecewise-smooth intuition", "weighted incidence questions"]},
            {"id": "Theory182-strict-RDIC", "authority": ["addressed cells", "integer homological degree", "real rank", "square-zero attachment"]},
            {"id": "Theory182-q-free-RDIC", "authority": ["two-periodic core", "integer-free sector"]},
            {"id": "Theory178-180-spectral-RDIC", "authority": ["direction object", "Cantor and gasket carriers", "dimension separators"]},
            {"id": "Theory139-fold", "authority": ["quotient", "fibre", "section", "information residual"]},
            {"id": "Theory184-185-Hom-coherence", "authority": ["H1 and H2 obstructions", "native second and third fillers"]},
            {"id": "Theory185-cusp-cotrace", "authority": ["target section", "zero-length source obstruction", "categorical residual"]},
            {"id": "Theory185-coordinate-completion", "authority": ["coordinate inverse limits", "ordinary/completed separator"]},
            {"id": "Theory185-global-atlas", "authority": ["append-only state", "inferred-state firewall", "recursive search"]},
        ],
        "not_claimed": [
            "psRDIC replaces every RDIC chart", "a thin face poset remembers attaching occurrences",
            "every real weighting is flat", "curved incidence has ordinary homology",
            "the 4-simplex client proves arbitrary infinity-coherence",
            "a target Koszul section is a categorical Hochschild source lift",
            "Morita invariance materializes a missing chain representative",
            "strict pro-finite-dimensional comparison proves solid or condensed tensor laws",
            "a smooth collar alone realizes fractional dimension",
            "spectral ranking is proof", "recursive search proves external conjectures",
            "classic Hodge, categorical Kahler, or discrete-Lie is solved",
        ],
    })
    authority = seal({
        "schema": "Theory186-authority-contract-v1",
        "levels": ["native-exact", "native-exact-scoped", "source-authorized", "checker-promoted", "exact-negative", "inferred-state", "proposal-only", "open"],
        "promotion_rule": "typed proposal plus receiver-local exact checker plus explicit scope",
        "automatic_promotions": 0,
        "forbidden": ["proposal-is-ontology", "path-is-incidence-occurrence", "closed-is-exact", "curvature-is-homology", "target-section-is-source-cycle", "Morita-existence-is-explicit-cycle", "presentation-is-canonical", "completion-is-solidification", "spectral-is-proof", "benchmark-is-theorem"],
    })
    charter = seal({
        "schema": "Theory186-campaign-charter-v1", "theory": 186,
        "work_range": [13809, 14064], "claim_range": [1, 256],
        "governing_rule": "freeze evidence, not ontology",
        "fronts": ["psRDIC occurrence chart", "real-exponent weighted incidence", "curvature residual", "4-simplex Hom obstruction", "positive-length cusp source", "strict pro-presentation comparison", "fold and spectral realization", "foundry and recursive integration", "benchmark atlas"],
        "phases": [{"name": n, "work_range": [a, b], "claims": c} for n, a, b, c in PHASES],
    })
    checks = {
        "parent_closed": baseline["parent_work_range"] == [13553, 13808],
        "parent_digest_pinned": len(baseline["parent_closure_digest"]) == 64,
        "direction_digest_pinned": len(sources["sources"][0]["digest"]) == 64,
        "work_range_256": charter["work_range"][1] - charter["work_range"][0] + 1 == 256,
        "claim_total_256": sum(row[3] for row in PHASES) == 256,
        "ten_phases": len(PHASES) == 10,
        "nine_fronts": len(charter["fronts"]) == 9,
        "nine_sources": len(sources["sources"]) == 9,
        "twelve_nonclaims": len(sources["not_claimed"]) == 12,
        "eight_authority_levels": len(authority["levels"]) == 8,
        "ten_forbidden": len(authority["forbidden"]) == 10,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory186-governance-panel-v1", "theory": 186,
        "claim_range": [1, 16], "work_range": [13809, 13824],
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
