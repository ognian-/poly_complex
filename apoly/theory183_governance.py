#!/usr/bin/env python3
"""Theory 183, Claims 1--16: stateful-adapter campaign governance."""
from __future__ import annotations

import argparse

from theory183_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory183-governance-panel.json"
CHARTER = ROOT / "theory183-campaign-charter.json"
BASELINE = ROOT / "theory183-baseline-commitment.json"
SOURCE = ROOT / "theory183-source-ledger.json"
AUTHORITY = ROOT / "theory183-authority-contract.json"

ROWS = (
    (13041, "campaign-charter", "Theory 183 campaign charter", "The campaign couples spatial coherent RDIC, a marked cusp trace, solid comparison repairs, stateful automata, and a prospective adapter foundry."),
    (13042, "baseline-freeze", "Theory 183 baseline freeze", "Theory 182 remains an immutable append-only parent with its four successor residuals retained."),
    (13043, "spatial-source-scope", "Spatial RDIC source scope", "Finite Hilbert-module cones, adjoints, mapping cones, and chain homotopies are used only on displayed finite projection clients."),
    (13044, "boundary-bulk-source-scope", "Boundary--bulk source scope", "Kapustin--Li style supertrace density is used with fixed parity, derivative order, and Jacobi reduction."),
    (13045, "solid-repair-source-scope", "Solid repair source scope", "Finite projectivity and bounded root stage are tested as algebraic product-preservation hypotheses, not as automatic solid descent."),
    (13046, "automata-source-scope", "Stateful automata source scope", "Occurrence, provenance, proposal, and adjudication actions remain partial typed transitions with no theorem authority."),
    (13047, "foundry-source-scope", "Adapter-foundry source scope", "Candidate synthesis may expose missing arrows while receiver-local exact checkers alone certify them."),
    (13048, "spatial-success-gate", "Spatial coherent RDIC success gate", "Success requires an actual projection-module complex, exact contraction, Laplacians, refinement transport, and one coherent cone comparison."),
    (13049, "marked-trace-success-gate", "Marked cusp trace success gate", "Success requires a closed nonidentity mark with a nonzero Jacobi boundary--bulk class and exact sign checks."),
    (13050, "solid-repair-success-gate", "Solid comparison repair success gate", "Positive repairs must be proved on explicit finite-projective or uniformly bounded-stage clients and separated from the failed limit."),
    (13051, "automata-success-gate", "Stateful automata success gate", "All three tracks must act on current clients, retain absent transitions as residuals, and include commuting and noncommuting higher cells."),
    (13052, "foundry-success-gate", "Prospective foundry success gate", "Masked heterogeneous clients require top-one adapter recall followed by independent positive or negative adjudication."),
    (13053, "history-firewall", "History-loss firewall", "Snapshot, endpoint, and scalar observers may rank candidates but may not erase continuation, completion, mark, or provenance state."),
    (13054, "promotion-firewall", "Theory 183 promotion firewall", "No automaton transition, foundry score, spectral similarity, or recursive path promotes a theorem without an exact checker."),
    (13055, "phase-plan", "Theory 183 phase plan", "Two hundred fifty-six works are partitioned into ten construction, search, integration, publication, and closure phases."),
    (13056, "governance-synthesis", "Theory 183 governance synthesis", "The campaign rewards exact closure and sharp residuals while keeping global curved, real-suspension, and external conjectural claims open."),
)

PHASES = (
    ("governance", 13041, 13056, 16),
    ("spatial-coherent-RDIC", 13057, 13096, 40),
    ("marked-cusp-trace", 13097, 13128, 32),
    ("solid-comparison-repair", 13129, 13152, 24),
    ("stateful-automata", 13153, 13192, 40),
    ("prospective-foundry", 13193, 13224, 32),
    ("recursive-integration", 13225, 13248, 24),
    ("benchmark-integration", 13249, 13256, 8),
    ("publication", 13257, 13264, 8),
    ("independent-closure", 13265, 13296, 32),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    baseline = seal({
        "schema": "Theory183-baseline-commitment-v1", "parent_theory": 182,
        "parent_work_range": [12785, 13040], "parent_claims": 256,
        "parent_head": "37e590715",
        "parent_closure_digest": "77d61ee640460452a9e6ee9b66b6ff8a687176fca9aa3599b67757eb020bc3bc",
        "historical_work_replays": 0, "append_only": True,
    })
    sources = seal({
        "schema": "Theory183-source-ledger-v1",
        "sources": [
            {"id": "Theory182-RDIC", "authority": ["strict RHI", "q-free parity core", "projection filtration", "continuation separator"]},
            {"id": "Theory182-curved-cusp", "authority": ["cusp factorization", "twisted homology", "zero identity density"]},
            {"id": "Theory182-solid-obstruction", "authority": ["perfectoid root tower", "coordinate-span counterexample"]},
            {"id": "Theory178-typed-automata", "authority": ["occurrence", "history", "search partial actions"]},
            {"id": "Theory179-prospective-automata", "authority": ["masked targets", "checker firewall", "higher squares"]},
            {"id": "Dyckerhoff-0904.4713", "title": "Compact generators in categories of matrix factorizations", "authority": ["stabilized residue-field matrix factorizations"]},
            {"id": "Polishchuk-Vaintrob-1002.2116", "title": "Chern characters and Hirzebruch--Riemann--Roch formula for matrix factorizations", "authority": ["source-scoped boundary--bulk supertrace formula"]},
            {"id": "finite-projective-algebra", "authority": ["finite projective tensor commutes with products", "idempotent splitting"]},
        ],
        "not_claimed": [
            "arbitrary projection RDIC is spatial", "q-free RDIC has real suspensions",
            "one marked class gives full matrix-factorization HKR", "a standalone MF Connes operator exists",
            "flatness repairs infinite products", "perfectoidness implies product preservation",
            "automata certify theorems", "foundry ranking is proof", "classic Hodge is solved",
            "categorical Kahler conjectures are solved", "discrete-Lie arithmeticity follows",
        ],
    })
    authority = seal({
        "schema": "Theory183-authority-contract-v1",
        "levels": ["native-exact", "native-exact-scoped", "source-authorized", "checker-promoted", "exact-negative", "proposal-only", "open"],
        "state_fields": ["domain", "carrier", "occurrence", "observation", "history", "completion", "adapter", "obligation", "authority", "residual"],
        "promotion_rule": "typed proposal plus receiver-local exact checker plus explicit scope",
        "automatic_promotions": 0,
        "forbidden": ["snapshot-is-continuation", "identity-trace-is-all-traces", "finite-stage-is-limit", "flat-is-dualizable", "homotopy-is-strict-equality", "automaton-is-proof", "search-is-proof"],
    })
    charter = seal({
        "schema": "Theory183-campaign-charter-v1", "theory": 183,
        "work_range": [13041, 13296], "claim_range": [1, 256],
        "governing_rule": "freeze evidence, not ontology",
        "fronts": ["spatial coherent RDIC", "marked cusp trace", "solid comparison repair", "occurrence automaton", "history automaton", "search automaton", "prospective adapter foundry", "recursive stateful reflection", "benchmark atlas"],
        "primary_decision": "test whether state and provenance turn open adapters into exact mathematics on current frontier clients",
        "success_includes": "an exact theorem, exact counterexample, or typed residual with an executable next obligation",
        "phases": [{"name": name, "work_range": [first, last], "claims": count}
                   for name, first, last, count in PHASES],
    })
    checks = {
        "parent_closed": baseline["parent_work_range"] == [12785, 13040],
        "parent_digest_pinned": len(baseline["parent_closure_digest"]) == 64,
        "work_range_256": charter["work_range"][1] - charter["work_range"][0] + 1 == 256,
        "claim_total_256": sum(row[3] for row in PHASES) == 256,
        "ten_phases": len(PHASES) == 10,
        "nine_fronts": len(charter["fronts"]) == 9,
        "eight_sources": len(sources["sources"]) == 8,
        "eleven_nonclaims": len(sources["not_claimed"]) == 11,
        "seven_authority_levels": len(authority["levels"]) == 7,
        "ten_state_fields": len(authority["state_fields"]) == 10,
        "seven_forbidden": len(authority["forbidden"]) == 7,
        "three_automata_named": all(name in charter["fronts"] for name in
                                     ("occurrence automaton", "history automaton", "search automaton")),
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory183-governance-panel-v1", "theory": 183,
        "claim_range": [1, 16], "work_range": [13041, 13296],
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
