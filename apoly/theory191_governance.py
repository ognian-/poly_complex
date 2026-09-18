#!/usr/bin/env python3
"""Theory 191, Claims 1--20: campaign governance and authority boundaries."""
from __future__ import annotations

import argparse

from theory191_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory191-governance-panel.json"
CHARTER = ROOT / "theory191-campaign-charter.json"
BASELINE = ROOT / "theory191-baseline-commitment.json"
SOURCES = ROOT / "theory191-source-ledger.json"
AUTHORITY = ROOT / "theory191-authority-contract.json"
PARENT_HEAD = "ae847afea7a70786e22c90ae99505512f978fd8f"
PARENT_DIGEST = "ac0a8578b01ff33d7ec43022b258c613cafa1f729fec1b65fb9900ec7796f004"

ROWS = (
    (15209, "campaign-charter", "Theory 191 campaign charter", "Twelve phases make intrinsic realization and observer towers the common spine of nine successor fronts."),
    (15210, "baseline-freeze", "Theory 191 baseline freeze", "Theory190 remains an immutable append-only parent and no historical Work is replayed."),
    (15211, "pascal-incidence-contract", "Pascal incidence contract", "Every coefficient occurrence, recurrence face, modulus, and support address remains explicit."),
    (15212, "observer-tower-contract", "Observer tower contract", "Truncation depth, observer kernel, information debt, and full-vector recovery remain separate."),
    (15213, "character-duality-contract", "Character duality contract", "Full finite character separation is distinguished from any partial or compressed character family."),
    (15214, "certificate-construction-contract", "Certificate construction contract", "Certificate existence, construction, verification, and bit complexity remain distinct predicates."),
    (15215, "rdic-reactivation-contract", "RDIC reactivation contract", "Real rank must control incidence, filtration, folding, curvature, or spectrum rather than serve as a decorative label."),
    (15216, "native-realization-contract", "Native realization contract", "Observer vanishing, free attachment, chart realization, and native realization receive separate verdicts."),
    (15217, "type-a-contract", "Type-A overlap contract", "Associahedral, cluster, operadic, and motivic carriers are compared only after convention and face-poset checks."),
    (15218, "cusp-duality-contract", "Cusp duality contract", "Parabolic characters, Fourier modes, modular geometry, and automorphic spectra remain typed layers."),
    (15219, "classic-hodge-gate", "Classic Hodge gate", "Mixed-Tate control and bottom-weight cycles do not imply global algebraicity or nontrivial Abel-Jacobi classes."),
    (15220, "categorical-kahler-gate", "Categorical Kahler gate", "A shared response pattern or carrier does not supply the same-object geometric arrow."),
    (15221, "condensed-perfectoid-gate", "Condensed-perfectoid gate", "Locally compact character duality does not pass to unbounded perfectoid limits without topology and uniformity."),
    (15222, "discrete-lie-gate", "Discrete-Lie gate", "The modular rank-one client does not imply higher-rank arithmeticity or automorphic spectral control."),
    (15223, "search-gate", "Reflective-search gate", "Relaxed, multihop, and meta-grammar candidates remain proposals until a receiver-local checker succeeds."),
    (15224, "source-role-partition", "Inherited source-role partition", "Five Theory190 sources retain duality, defect, stratification, obstruction, and spectral-automata roles."),
    (15225, "phase-plan", "Theory 191 phase plan", "Three hundred twenty Works are partitioned into twelve construction, integration, publication, and closure phases."),
    (15226, "success-criteria", "Theory 191 success criteria", "Each construction phase must supply exact clients or exact negatives, hostile neighbors, residuals, and reconstructible evidence."),
    (15227, "nonclaim-ledger", "Theory 191 initial nonclaim ledger", "Fast factoring, intrinsic universal RDIC, Hodge, categorical Kahler, perfectoid comparison, and higher-rank Lie remain unclaimed."),
    (15228, "governance-synthesis", "Theory 191 governance synthesis", "The campaign tests whether observer towers and native-realization gates create exact bridges without erasing mathematical type."),
)

PHASES = (
    ("governance", 15209, 15228, 20),
    ("pascal-prime-incidence", 15229, 15264, 36),
    ("nilpotent-observer", 15265, 15296, 32),
    ("character-crt-duality", 15297, 15328, 32),
    ("certificate-ecology", 15329, 15360, 32),
    ("rdic-valuation", 15361, 15400, 40),
    ("rdic-realization-spectral", 15401, 15436, 36),
    ("type-a-overlap", 15437, 15472, 36),
    ("cusp-duality-lie", 15473, 15500, 28),
    ("search-benchmark-integration", 15501, 15512, 12),
    ("publication", 15513, 15520, 8),
    ("independent-closure", 15521, 15528, 8),
)


def build():
    parent = load("theory190-actual-closure-panel.json")
    theory190_sources = load("theory190-source-ledger.json")
    baseline = seal({
        "schema": "Theory191-baseline-commitment-v1", "parent_theory": 190,
        "parent_work_range": [14889, 15208], "parent_claims": 320,
        "parent_head": PARENT_HEAD, "parent_closure_digest": PARENT_DIGEST,
        "observed_parent_digest": parent["digest"], "append_only": True,
        "historical_work_replays": 0,
    })
    sources = seal({
        "schema": "Theory191-source-ledger-v1",
        "inherited_external_sources": theory190_sources["papers"],
        "internal_sources": [
            {"id": "Theory190", "authority": "eight exact/scoped clients and eight successor residuals"},
            {"id": "Theory189", "authority": "full binomial defect, factor support, and certificate geometry"},
            {"id": "Theory186", "authority": "psRDIC definition, real filtration, fold curvature, and spectral clients"},
            {"id": "Theory187", "authority": "higher-path interpretation of the next coherence cell"},
            {"id": "Theory173-175", "authority": "addressed K7 face lattice and Work2 effectivity"},
        ],
        "not_claimed": [
            "a truncated defect is a compressed primality proof", "a character transform is automatically compression",
            "valuation fibres factor integers efficiently", "certificate verification constructs certificates",
            "real-valued decoration is intrinsic dimension", "chart realization is native realization",
            "a face-poset match is a motivic equivalence", "mixed Tate proves classic Hodge",
            "an external response supplies the categorical Kahler arrow", "rank-one cusp Fourier theory proves higher-rank arithmeticity",
            "finite locally compact duality proves perfectoid comparison", "a search proposal is a theorem",
        ],
    })
    authority = seal({
        "schema": "Theory191-authority-contract-v1",
        "levels": ["native-exact", "exact-scoped", "source-authorized", "checker-certified", "exact-negative", "heuristic", "proposal-only", "external-open"],
        "packet_fields": ["carrier", "operation", "hypotheses", "observer_depth", "witness", "residual", "hostile_neighbor", "checker", "provenance", "authority"],
        "hard_guards": [
            "coefficient ring and modulus", "full versus truncated observer", "factor not assumed",
            "topology and local compactness", "occurrence fibre retained", "native realization",
            "Type-A convention and same carrier", "mixed-Tate versus non-Tate", "same-object arrow",
            "finite versus infinite spectrum",
        ],
        "soft_axes": ["representation", "observer depth", "receiver analogue", "spectral summary"],
        "promotion_rule": "a same-carrier receiver-local checker discharges every hard residual",
        "automatic_promotions": 0, "governing_rule": "freeze evidence, not ontology",
    })
    charter = seal({
        "schema": "Theory191-campaign-charter-v1", "theory": 191,
        "work_range": [15209, 15528], "claim_range": [1, 320],
        "governing_rule": "freeze evidence, not ontology",
        "spine": "intrinsic realization and observer towers",
        "fronts": [
            "W26 primality and certificate construction", "Pascal valuation RDIC", "native realization and fold spectra",
            "Type-A cluster K7 associator", "classic Hodge", "categorical Kahler",
            "condensed perfectoid", "discrete Lie", "reflective search",
        ],
        "phases": [{"name": n, "work_range": [a, b], "claims": c} for n, a, b, c in PHASES],
    })
    checks = {
        "parent_head_pinned": baseline["parent_head"] == PARENT_HEAD,
        "parent_digest_pinned": baseline["observed_parent_digest"] == PARENT_DIGEST,
        "five_inherited_papers": len(sources["inherited_external_sources"]) == 5,
        "five_internal_sources": len(sources["internal_sources"]) == 5,
        "twelve_nonclaims": len(sources["not_claimed"]) == 12,
        "twelve_phases": len(PHASES) == 12,
        "three_hundred_twenty_works": charter["work_range"][1] - charter["work_range"][0] + 1 == 320,
        "three_hundred_twenty_claims": sum(row[3] for row in PHASES) == 320,
        "contiguous_phases": all(PHASES[i][2] + 1 == PHASES[i + 1][1] for i in range(len(PHASES) - 1)),
        "nine_fronts": len(charter["fronts"]) == 9,
        "ten_packet_fields": len(authority["packet_fields"]) == 10,
        "ten_hard_guards": len(authority["hard_guards"]) == 10,
        "zero_replays": baseline["historical_work_replays"] == 0,
        "zero_promotions": authority["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory191-governance-panel-v1", "theory": 191,
        "claim_range": [1, 20], "work_range": [15209, 15228],
        "charter": {"path": CHARTER.name, "digest": charter["digest"]},
        "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
        "sources": {"path": SOURCES.name, "digest": sources["digest"]},
        "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, charter, baseline, sources, authority


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CHARTER, BASELINE, SOURCES, AUTHORITY), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
