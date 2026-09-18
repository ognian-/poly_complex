#!/usr/bin/env python3
"""Theory 195, Claims 1--16: campaign governance."""
from __future__ import annotations

import argparse

from theory195_common import ROOT, finalize_panel, load, seal, valid_digest, write_claims, write_json


PANEL = ROOT / "theory195-governance-panel.json"
CONTRACT = ROOT / "theory195-campaign-contract.json"
PHASES = ROOT / "theory195-phase-plan.json"
SOURCE = ROOT / "theory195-source-scope.json"
AUTHORITY = ROOT / "theory195-authority-boundaries.json"
HOSTILE = ROOT / "theory195-governance-hostiles.json"
ACCEPTANCE = ROOT / "theory195-acceptance-tests.json"
RESIDUALS = ROOT / "theory195-governance-residuals.json"

ROWS = (
    (16489, "campaign-contract", "Theory195 campaign contract", "The campaign has 280 addressed claims, nine phases, explicit acceptance tests, and no automatic promotions."),
    (16490, "frozen-parent", "Frozen Theory194 parent", "Theory194 closes green at Work 16488 and is consumed append-only."),
    (16491, "work-range", "Theory195 work range", "Works 16489 through 16768 are reserved bijectively for Claims 195.1 through 195.280."),
    (16492, "phase-plan", "Theory195 phase plan", "Governance, symmetry, choice groupoids, non-product Hodge geometry, untilts, solid comparison, integration, publication, and closure remain separate phases."),
    (16493, "s8-target", "S-eight symmetry target", "Every Chow degree receives a conjugacy-class character and Specht decomposition from executable quotient actions."),
    (16494, "equivariant-lefschetz-target", "Equivariant Lefschetz target", "The ample operator and primitive packets must be checked against adjacent-transposition actions."),
    (16495, "choice-groupoid-target", "Choice-groupoid target", "K7 contraction charts and symplectic polarizations receive native transport groupoids before comparison."),
    (16496, "isotropy-separator", "Isotropy separator", "A common choice-fibre schema does not identify groupoids whose automorphism groups differ."),
    (16497, "graph-cycle-target", "Graph-cycle target", "Multiplication graphs on an elliptic square must expose cross H1 tensor H1 components and exact intersections."),
    (16498, "blowup-target", "Non-product blow-up target", "The blow-up of an elliptic cube along its small diagonal must carry an explicit shifted non-Tate summand."),
    (16499, "untilt-target", "Explicit untilt target", "One mixed-characteristic untilt is constructed with topology and primitive A_inf kernel data, without claiming canonicity."),
    (16500, "solid-target", "Finite-free solid target", "Condensed and solid comparison is restricted to finite-free complete modules with executable inverse-limit and tensor witnesses."),
    (16501, "source-scope", "Theory195 source scope", "Native calculations, inherited exact artifacts, and source-authorized theorems remain distinguishable."),
    (16502, "authority-boundaries", "Theory195 authority boundaries", "Keel, blow-up, tilting, and condensed comparison inputs retain their theorem authority instead of being rediscovered numerically."),
    (16503, "governance-hostiles", "Theory195 governance hostile controls", "General Hodge, full contraction, canonical-untilt, arbitrary-solid, and groupoid-equivalence overclaims are rejected in advance."),
    (16504, "governance-synthesis", "Theory195 governance synthesis", "The campaign freezes a symmetry-to-choice-to-comparison route with exact negative separators."),
)


def build():
    parent = load("theory194-actual-closure-panel.json")
    phases = [
        ("governance", 16489, 16504, 16), ("s8-equivariance", 16505, 16560, 56),
        ("choice-groupoids", 16561, 16608, 48), ("nonproduct-hodge", 16609, 16648, 40),
        ("untilt", 16649, 16688, 40), ("solid-finite-free", 16689, 16720, 32),
        ("integration", 16721, 16752, 32), ("publication", 16753, 16760, 8),
        ("closure", 16761, 16768, 8),
    ]
    contract = seal({
        "schema": "Theory195-campaign-contract-v1", "theory": 195,
        "work_range": [16489, 16768], "claim_range": [1, 280], "work_count": 280,
        "governing_rule": "freeze evidence, not ontology", "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    plan = seal({"schema": "Theory195-phase-plan-v1", "phases": [
        {"phase": name, "work_range": [first, last], "claims": count}
        for name, first, last, count in phases], "total": sum(row[3] for row in phases)})
    source = seal({
        "schema": "Theory195-source-scope-v1",
        "native": ["S8 quotient actions and character extraction", "finite choice-groupoid enumeration",
                   "elliptic graph exterior-algebra calculation", "finite root-tower and module checks"],
        "inherited_exact": ["Theory194 Keel normal forms", "Theory194 Lefschetz matrices",
                            "Theory194 K7 contractions", "Theory194 Sp4 enumeration",
                            "Theory194 completed characteristic-p root field"],
        "source_authorized": ["Keel presentation", "smooth blow-up cohomology formula",
                              "perfectoid tilting theorem", "finite-projective condensed/solid comparison"],
    })
    authority = seal({
        "schema": "Theory195-authority-boundaries-v1",
        "boundaries": [
            {"result": "S8 character packet", "authority": "native from inherited exact quotient"},
            {"result": "graph and blow-up classes", "authority": "native exterior algebra plus standard geometric theorems"},
            {"result": "untilt identification", "authority": "perfectoid tilting theorem plus explicit primitive element"},
            {"result": "solid finite-free comparison", "authority": "source theorem plus finite matrix checks"},
        ], "external_conjectures_solved": 0,
    })
    hostile = seal({"schema": "Theory195-governance-hostiles-v1", "controls": [
        {"id": "S8-character-proves-motive", "rejected": True},
        {"id": "shared-choice-schema-means-equivalent-groupoids", "rejected": True},
        {"id": "one-graph-cycle-proves-Hodge", "rejected": True},
        {"id": "blowup-Hodge-numbers-count-rational-cycles", "rejected": True},
        {"id": "one-untilt-is-canonical", "rejected": True},
        {"id": "finite-free-solid-implies-arbitrary-solid", "rejected": True},
        {"id": "heuristic-search-promotes-theorem", "rejected": True},
        {"id": "parent-artifacts-may-be-rewritten", "rejected": True},
    ]})
    acceptance = seal({"schema": "Theory195-acceptance-tests-v1", "tests": [
        "all 22 S8 conjugacy classes", "integral nonnegative Specht multiplicities",
        "adjacent-generator Lefschetz equivariance", "groupoid composition and isotropy",
        "graph intersection and Hodge-type checks", "blow-up Hodge/Betti duality",
        "primitive A_inf kernel and finite tower", "finite-free limit/tensor/Hom comparison",
        "append-only grammar and atlas", "independent closure and 280 exact commits",
    ]})
    residuals = seal({"schema": "Theory195-governance-residuals-v1", "open": [
        "motivic S8 lift", "full K7 contraction infinity-groupoid", "non-product general Hodge client",
        "classification of untilts", "derived solid comparison", "formal proof import",
    ]})
    checks = {
        "parent_green": parent["failures"] == 0 and valid_digest(parent),
        "sixteen_rows": len(ROWS) == 16, "nine_phases": len(phases) == 9,
        "work_total": contract["work_count"] == plan["total"] == 280,
        "contiguous": all(phases[i][2] + 1 == phases[i + 1][1] for i in range(len(phases) - 1)),
        "source_layers": all(source[key] for key in ("native", "inherited_exact", "source_authorized")),
        "eight_hostiles": len(hostile["controls"]) == 8 and all(row["rejected"] for row in hostile["controls"]),
        "ten_acceptance": len(acceptance["tests"]) == 10, "six_residuals": len(residuals["open"]) == 6,
        "zero_auto": contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory195-governance-panel-v1", "claim_range": [1, 16],
        "work_range": [16489, 16504], "parent_digest": parent["digest"],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "plan": {"path": PHASES.name, "digest": plan["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "acceptance": {"path": ACCEPTANCE.name, "digest": acceptance["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, (contract, plan, source, authority, hostile, acceptance, residuals)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, values = build()
    if args.write:
        for path, value in zip((CONTRACT, PHASES, SOURCE, AUTHORITY, HOSTILE, ACCEPTANCE, RESIDUALS),
                               values, strict=True):
            write_json(path, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=panel)
    print(panel["digest"])
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
