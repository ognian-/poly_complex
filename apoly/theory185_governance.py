#!/usr/bin/env python3
"""Theory 185, Claims 1--16: chain-level state-completion governance."""
from __future__ import annotations

import argparse

from theory185_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory185-governance-panel.json"
CHARTER = ROOT / "theory185-campaign-charter.json"
BASELINE = ROOT / "theory185-baseline-commitment.json"
SOURCE = ROOT / "theory185-source-ledger.json"
AUTHORITY = ROOT / "theory185-authority-contract.json"

ROWS = (
    (13553, "campaign-charter", "Theory 185 campaign charter", "The campaign couples active atlas enrichment to tetrahedral coherence, a unit cotrace, and completed coordinate products."),
    (13554, "baseline-freeze", "Theory 185 baseline freeze", "Theory 184 is retained as the immutable append-only parent."),
    (13555, "enrichment-source-scope", "Atlas enrichment source scope", "Only parent incidence, endpoint, native-axis, and provenance data may generate inferred state."),
    (13556, "tetrahedral-source-scope", "Tetrahedral coherence source scope", "Third homotopies are studied through the differential graded Hom complex on displayed finite clients."),
    (13557, "cotrace-source-scope", "Cotrace source scope", "The target-side Koszul/Jacobi deformation retract is distinguished from a matrix-factorization Hochschild lift."),
    (13558, "linearly-compact-source-scope", "Linearly compact source scope", "Completed tensor claims concern coordinate spaces k^J with the finite-coordinate topology."),
    (13559, "foundry-source-scope", "Enriched foundry source scope", "Inferred state may improve proposals but never upgrades mathematical authority."),
    (13560, "enrichment-success-gate", "Active enrichment success gate", "Success requires append-only inferred fibres, masked evaluation, ambiguity retention, and fewer insufficient-state routes."),
    (13561, "tetrahedral-success-gate", "Tetrahedral success gate", "Success requires the oriented face defect, its cycle law, one native filler, and one nonfillable H2 control."),
    (13562, "cotrace-success-gate", "Unit cotrace success gate", "Success requires an explicit unit section, monomial contraction, u-tower extension, and a proved zero-length lift obstruction."),
    (13563, "topological-product-success-gate", "Topological product success gate", "Success requires the inverse-limit tensor formula and an arbitrary coordinate-product comparison."),
    (13564, "search-success-gate", "Enriched search success gate", "Masked counterfactuals require improved proposal coverage followed by exact receiver-local adjudication."),
    (13565, "inference-firewall", "Inference/proof firewall", "Propagated state remains inferred even when several incident witnesses agree."),
    (13566, "category-firewall", "Category-change firewall", "Ordinary, completed linearly compact, solid, and nuclear tensor products remain distinct."),
    (13567, "phase-plan", "Theory 185 phase plan", "Two hundred fifty-six works are partitioned into ten construction, discovery, publication, and closure phases."),
    (13568, "governance-synthesis", "Theory 185 governance synthesis", "The campaign asks whether completing state and chain levels closes real adapters while sharpening every remaining obstruction."),
)

PHASES = (
    ("governance", 13553, 13568, 16),
    ("active-enrichment", 13569, 13600, 32),
    ("tetrahedral-coherence", 13601, 13640, 40),
    ("unit-cotrace", 13641, 13680, 40),
    ("linearly-compact-product", 13681, 13712, 32),
    ("enriched-foundry", 13713, 13744, 32),
    ("recursive-integration", 13745, 13768, 24),
    ("benchmark-integration", 13769, 13776, 8),
    ("publication", 13777, 13784, 8),
    ("independent-closure", 13785, 13808, 24),
)


def build():
    baseline = seal({
        "schema": "Theory185-baseline-commitment-v1", "parent_theory": 184,
        "parent_work_range": [13297, 13552], "parent_claims": 256,
        "parent_head": "351f323a5",
        "parent_closure_digest": "aee942a84192c06303aeb4bb17155f3c73e48b037ef8f9383c2ca325cf2d6b30",
        "historical_work_replays": 0, "append_only": True,
    })
    sources = seal({
        "schema": "Theory185-source-ledger-v1",
        "sources": [
            {"id": "Theory184-state-index", "authority": ["seven axes", "5271 insufficient records", "proposal-only routing"]},
            {"id": "Theory184-secondary-coherence", "authority": ["H1 Hom obstruction", "native q filler"]},
            {"id": "dg-Hom-complex", "authority": ["graded differential", "simplicial alternating boundary"]},
            {"id": "Theory184-cusp-cyclic", "authority": ["diag(0,-6)", "unit cokernel", "marked tower"]},
            {"id": "Koszul-regular-sequence", "authority": ["Jacobi quotient", "explicit division contraction"]},
            {"id": "Theory184-product-image", "authority": ["finite-submodule locus", "ordinary tensor obstruction"]},
            {"id": "coordinate-linearly-compact-spaces", "authority": ["finite-coordinate inverse limits", "completed tensor"]},
            {"id": "Theory184-foundry", "authority": ["masked twins", "receiver-local checker", "five-round reflection"]},
            {"id": "Theory184-global-atlas", "authority": ["append-only state index", "proof and residual collections"]},
        ],
        "not_claimed": [
            "incidence propagation discovers semantic truth",
            "all inferred axes are correct",
            "tetrahedral filling gives arbitrary infinity-coherence",
            "relative rank constructs real suspensions",
            "target-side cotrace is a matrix-factorization Hochschild lift",
            "the unit is hit by a zero-length endomorphism mark",
            "the local target retract is global curved HKR",
            "all linearly compact spaces are treated canonically",
            "coordinate completed tensor is solid tensor",
            "nuclear product preservation follows",
            "search proves external conjectures",
            "classic Hodge, categorical Kahler, or discrete-Lie is solved",
        ],
    })
    authority = seal({
        "schema": "Theory185-authority-contract-v1",
        "levels": ["native-exact", "native-exact-scoped", "source-authorized", "checker-promoted", "exact-negative", "inferred-state", "proposal-only", "open"],
        "state_fields": ["domain", "carrier", "endpoint", "native_state", "inferred_state", "history", "coherence", "completion", "observer", "authority", "residual"],
        "promotion_rule": "typed proposal plus receiver-local exact checker plus explicit scope",
        "automatic_promotions": 0,
        "forbidden": ["inference-is-native", "cycle-is-boundary", "target-section-is-source-lift", "completion-is-solidification", "finite-coordinate-is-arbitrary-topology", "ranking-is-proof", "search-is-proof"],
    })
    charter = seal({
        "schema": "Theory185-campaign-charter-v1", "theory": 185,
        "work_range": [13553, 13808], "claim_range": [1, 256],
        "governing_rule": "freeze evidence, not ontology",
        "fronts": ["active state enrichment", "tetrahedral Hom obstruction", "native third homotopy", "unit Koszul cotrace", "positive-length lift residual", "coordinate completed tensor", "enriched foundry", "recursive reflection", "benchmark atlas"],
        "primary_decision": "test whether chain-level and inferred-state completion create new exact adapters without erasing category boundaries",
        "success_includes": "an exact theorem, exact obstruction, or typed residual with an executable next obligation",
        "phases": [{"name": name, "work_range": [first, last], "claims": count}
                   for name, first, last, count in PHASES],
    })
    checks = {
        "parent_closed": baseline["parent_work_range"] == [13297, 13552],
        "parent_digest_pinned": len(baseline["parent_closure_digest"]) == 64,
        "work_range_256": charter["work_range"][1] - charter["work_range"][0] + 1 == 256,
        "claim_total_256": sum(row[3] for row in PHASES) == 256,
        "ten_phases": len(PHASES) == 10,
        "nine_fronts": len(charter["fronts"]) == 9,
        "nine_sources": len(sources["sources"]) == 9,
        "twelve_nonclaims": len(sources["not_claimed"]) == 12,
        "eight_authority_levels": len(authority["levels"]) == 8,
        "eleven_state_fields": len(authority["state_fields"]) == 11,
        "seven_forbidden": len(authority["forbidden"]) == 7,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory185-governance-panel-v1", "theory": 185,
        "claim_range": [1, 16], "work_range": [13553, 13568],
        "charter": {"path": CHARTER.name, "digest": charter["digest"]},
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "source": {"path": SOURCE.name, "digest": sources["digest"]},
        "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, charter, baseline, sources, authority


def write_outputs(values):
    panel, charter, baseline, sources, authority = values
    for path, value in ((PANEL, panel), (CHARTER, charter), (BASELINE, baseline),
                        (SOURCE, sources), (AUTHORITY, authority)):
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
