#!/usr/bin/env python3
"""Theory 184, Claims 1--16: atlas-wide stateful campaign governance."""
from __future__ import annotations

import argparse

from theory184_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory184-governance-panel.json"
CHARTER = ROOT / "theory184-campaign-charter.json"
BASELINE = ROOT / "theory184-baseline-commitment.json"
SOURCE = ROOT / "theory184-source-ledger.json"
AUTHORITY = ROOT / "theory184-authority-contract.json"

ROWS = (
    (13297, "campaign-charter", "Theory 184 campaign charter", "The campaign couples atlas-wide state indexing to three exact mathematical receivers: coherent cones, the cusp cyclic tower, and tensor/product images."),
    (13298, "baseline-freeze", "Theory 184 baseline freeze", "Theory 183 is the immutable append-only parent and its five successor residuals remain visible."),
    (13299, "atlas-index-source-scope", "Atlas index source scope", "Every parent collection is scanned, while stratification and stable sampling remain observations rather than proof."),
    (13300, "coherent-cone-source-scope", "Coherent cone source scope", "Mapping-cone comparison uses homological chain complexes, explicit signs, and finite matrix clients."),
    (13301, "cusp-cyclic-source-scope", "Cusp cyclic source scope", "The local matrix-factorization and twisted de Rham calculations are separated from any global curved HKR claim."),
    (13302, "product-image-source-scope", "Product-image source scope", "Tensor/product image claims are proved for displayed module classes; solid and nuclear analogies remain guarded."),
    (13303, "foundry-source-scope", "Atlas-wide foundry source scope", "Stratified routing proposes adapters, but independent receiver-local calculations adjudicate every masked client."),
    (13304, "coherence-success-gate", "Coherence success gate", "Success requires the general triangular cone map, a secondary obstruction equation, a fillable client, and a nonfillable hostile control."),
    (13305, "curved-success-gate", "Curved comparison success gate", "Success requires the full even endomorphism source, its boundary--bulk matrix, the marked tower isomorphism, and the unit cokernel."),
    (13306, "product-success-gate", "Product image success gate", "Success requires exact image descriptions for free modules and directed finite-free unions plus sharp injectivity and surjectivity boundaries."),
    (13307, "foundry-success-gate", "Atlas-wide foundry success gate", "All parent collections must be indexed and masked positive/hostile twins must be ranked then independently checked."),
    (13308, "history-firewall", "Ordered-state firewall", "Endpoint equality may not erase homotopy, second homotopy, mark, stage, completion, or provenance state."),
    (13309, "authority-firewall", "Theory 184 authority firewall", "Search, spectra, frequency, and analogy have proposal authority only; exact local checks control promotion."),
    (13310, "negative-evidence-rule", "Theory 184 negative-evidence rule", "Nonfillable coherence, the unit-tower cokernel, unbounded support, and failed ablations remain first-class atlas objects."),
    (13311, "phase-plan", "Theory 184 phase plan", "Two hundred fifty-six works are partitioned into ten mathematical, discovery, publication, and closure phases."),
    (13312, "governance-synthesis", "Theory 184 governance synthesis", "The campaign tests whether atlas-wide state can discover exact adapters without weakening local mathematical authority."),
)

PHASES = (
    ("governance", 13297, 13312, 16),
    ("atlas-state-index", 13313, 13344, 32),
    ("coherent-RDIC", 13345, 13384, 40),
    ("cusp-cyclic", 13385, 13416, 32),
    ("product-image", 13417, 13448, 32),
    ("atlas-wide-foundry", 13449, 13488, 40),
    ("recursive-reflection", 13489, 13512, 24),
    ("benchmark-integration", 13513, 13520, 8),
    ("publication", 13521, 13528, 8),
    ("independent-closure", 13529, 13552, 24),
)


def build():
    baseline = seal({
        "schema": "Theory184-baseline-commitment-v1", "parent_theory": 183,
        "parent_work_range": [13041, 13296], "parent_claims": 256,
        "parent_head": "591ea1cb1",
        "parent_closure_digest": "2c5ea16028f765f14a7449d0a3991185400a11d65129a06d729ad1e31c1362b5",
        "historical_work_replays": 0, "append_only": True,
    })
    sources = seal({
        "schema": "Theory184-source-ledger-v1",
        "sources": [
            {"id": "Theory183-stateful-foundry", "authority": ["state contract", "masked twins", "checker firewall"]},
            {"id": "Theory183-spatial-RDIC", "authority": ["projection cone", "explicit contraction", "triangular comparison client"]},
            {"id": "homological-algebra", "authority": ["mapping cone", "chain homotopy", "Hom-complex differential"]},
            {"id": "Theory183-cusp", "authority": ["Koszul factorization", "closed marks", "socle density"]},
            {"id": "Dyckerhoff-0904.4713", "authority": ["stabilized residue-field matrix factorization"]},
            {"id": "Polishchuk-Vaintrob-1002.2116", "authority": ["source-scoped boundary--bulk supertrace"]},
            {"id": "module-product-algebra", "authority": ["free support", "finite presentation", "directed union"]},
            {"id": "Theory182-183-root-tower", "authority": ["finite root stages", "unbounded stage witness"]},
            {"id": "Theory183-global-atlas", "authority": ["append-only collections", "typed fibres", "residuals"]},
        ],
        "not_claimed": [
            "all homotopy-coherent diagrams have native RDIC fillers",
            "real rank supplies a real suspension functor",
            "the cusp unit tower is in the boundary--bulk image of the displayed generator",
            "the local marked comparison is a global curved HKR equivalence",
            "completion or flatness alone repairs arbitrary products",
            "solid or nuclear hypotheses are characterized here",
            "atlas frequency measures truth",
            "foundry ranking is proof",
            "recursive reflection proves external conjectures",
            "classic Hodge is solved",
            "categorical Kahler conjectures are solved",
            "discrete-Lie arithmeticity is solved",
        ],
    })
    authority = seal({
        "schema": "Theory184-authority-contract-v1",
        "levels": ["native-exact", "native-exact-scoped", "source-authorized", "checker-promoted", "exact-negative", "proposal-only", "open"],
        "state_fields": ["domain", "carrier", "endpoint", "occurrence", "history", "coherence", "completion", "observer", "authority", "residual"],
        "promotion_rule": "typed proposal plus receiver-local exact checker plus explicit scope",
        "automatic_promotions": 0,
        "forbidden": ["endpoint-is-history", "homotopy-is-equality", "cycle-is-boundary", "local-is-global", "finite-window-is-limit", "flat-is-finitely-presented", "search-is-proof"],
    })
    charter = seal({
        "schema": "Theory184-campaign-charter-v1", "theory": 184,
        "work_range": [13297, 13552], "claim_range": [1, 256],
        "governing_rule": "freeze evidence, not ontology",
        "fronts": ["atlas state index", "coherent cone theorem", "secondary coherence obstruction", "cusp marked cyclic comparison", "unit-tower cokernel", "product image theorem", "atlas-wide foundry", "recursive reflection", "benchmark atlas"],
        "primary_decision": "determine whether ordered state scales from local clients to atlas-wide prospective adapter discovery",
        "success_includes": "an exact theorem, exact obstruction, or typed residual with an executable next obligation",
        "phases": [{"name": name, "work_range": [first, last], "claims": count}
                   for name, first, last, count in PHASES],
    })
    checks = {
        "parent_closed": baseline["parent_work_range"] == [13041, 13296],
        "parent_digest_pinned": len(baseline["parent_closure_digest"]) == 64,
        "work_range_256": charter["work_range"][1] - charter["work_range"][0] + 1 == 256,
        "claim_total_256": sum(row[3] for row in PHASES) == 256,
        "ten_phases": len(PHASES) == 10,
        "nine_fronts": len(charter["fronts"]) == 9,
        "nine_sources": len(sources["sources"]) == 9,
        "twelve_nonclaims": len(sources["not_claimed"]) == 12,
        "seven_authority_levels": len(authority["levels"]) == 7,
        "ten_state_fields": len(authority["state_fields"]) == 10,
        "seven_forbidden": len(authority["forbidden"]) == 7,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory184-governance-panel-v1", "theory": 184,
        "claim_range": [1, 16], "work_range": [13297, 13312],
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
    write_claims(rows=ROWS, start_claim=1, phase="governance",
                 panel_path=PANEL, panel=panel)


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
