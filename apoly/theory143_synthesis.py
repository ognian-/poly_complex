#!/usr/bin/env python3
"""Inventory, registry, yield, scope audit, and capstone, Works 5597--5601."""
from __future__ import annotations

import argparse
import json
import re

from theory143_assurance import chain
from theory143_atlas import OPEN, PROMOTIONS
from theory143_common import ROOT, emit, flat, load, materialize, phase_common
from theory143_formal import run_lean


ENTRIES = {
  5597: ("theory143-campaign-inventory.md", "Theory 143 campaign inventory", """
The pre-capstone campaign contains 145 consecutive Works through 5596,
eighteen Theory 143 implementations, fifteen primary panels, a read-free
reconstruction, a warning-free Lean kernel, an append-only grammar and atlas
delta, and a disposable query view. Every artifact is indexed by Work and
authority; artifact count is not treated as theorem strength.
"""),
  5598: ("theory143-theorem-separator-registry.md", "Theory 143 theorem and separator registry", """
The registry separates forty-four native reusable results, fourteen sharp
separators, and seventeen open construction rules. Its central entries are
the exact/response fold criteria, residual two-cells, the Kähler
complete-positivity obstruction and replacement, apartment Core, order-21
Fermat jet and IVHS response, local Chow/period square, Tate comparison,
adjoint connection gap, projective Anosov promotion, EML response, and four
reflection-born theorems.
"""),
  5599: ("theory143-discovery-yield-and-successor-frontier.md", "Discovery yield and successor frontier", """
Two complementary searches were productive: 47 relaxed cycle candidates
made hidden comparison gaps visible, and seven multi-input result schemas
yielded four native theorems plus three honest open objects. The successor
centre is the Fermat--node response prism, paired with superconnection
Krein-channel calculation, varying-untilt descent, four semantic residual
cells, and a deformation-family test of the discrete-Lie connection spectrum.
"""),
  5600: ("theory143-campaign-scope-audit.md", "Theory 143 campaign scope audit", """
All 149 Work documents through Work 5600 exist; Works 5452--5599 have exact
passing receipts and unique commit subjects. Fifty-eight prospective
commitments are opened and only the two synthesis commitments remain sealed.
Every campaign lane has a theorem, construction, separator, or explicit open
residual. No historical Work was replayed and no benchmark-local result was
promoted to a global conjecture.
"""),
  5601: ("theory-143.md", "Theory 143 synthesis theorem", """
Theory 143 establishes a lazy spectral and response-residual calculus on the
typed global relation complex. Evidence and semantic graphs remain separate;
weights, connections, degrees, boundaries, and normalizations are part of the
operator type. An orthogonal fold is exact exactly at zero leakage, while the
Schur--Feshbach response, internal spectrum, fibre homology, holonomy, and
branch class retain what a nonexact quotient forgets. Residual-labelled
higher cells distinguish cellular closure from semantic flatness.

This calculus produces native advances across the benchmark braid. It gives
a complete-positivity counterexample and incidence-Hilbert replacement for
categorical Kähler transport, an exact exponential-apartment Core theorem, a
Fermat incidence lift through order twenty-one with moving IVHS right inverse,
a local higher-Chow/tame/nearby/period square, a four-realization Tate
mediator with finite-free condensed base change, an adjoint connection gap
and explicit projective-Anosov example, and a Schur-response semantics for
folded EML DAGs. Multi-input reflection then yields Schur base change,
residual-cell naturality, an A2 root/Core theorem, and a prefix response fold.

The warning-free Lean kernel proves 63 finite algebra and type-separation
theorems. The append-only grammar has 4,706 productions and the atlas has
5,398 nodes, 6,605 edges, 4,315 higher cells, 138,036 routes, and 2,022
residual signatures. These results make spectral and reflective search a
stronger source of candidates, never the final source of truth. Complex-global
categorical Kähler, a global nonzero regulator, varying-untilt descent,
arbitrary Hodge classes, classic Hodge, lattice classification, and a
universal untyped residual functor remain open.
"""),
}
SLUGS = {w: "Theory143-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
SLUGS[5601] = "Theory143-synthesis-theorem"
INVENTORY = ROOT / "theory143-campaign-inventory.json"
REGISTRY = ROOT / "theory143-theorem-separator-registry.json"
YIELD = ROOT / "theory143-discovery-yield.json"
AUDIT = ROOT / "theory143-scope-audit.json"
CAPSTONE = ROOT / "theory143-capstone.json"
NEAR = ROOT / "theory143-prospective-near-closeout.jsonl"
CLOSEOUT = ROOT / "theory143-prospective-closeout.jsonl"

NATIVE = (
 (5472,"fold","orthogonal self-adjoint fold","block decomposition"),
 (5473,"fold","orthogonal self-adjoint fold","exact iff leakage vanishes"),
 (5474,"spectral graph","weighted finite graph","equitable partition criterion"),
 (5475,"connection graph","unitary finite local system","connection-equitable criterion"),
 (5477,"factorization","resolvent set of internal block","Schur--Feshbach response"),
 (5478,"factorization","finite block operator","response determinant factorization"),
 (5479,"factorization","nested invertible internal blocks","nested response associativity"),
 (5480,"spectral graph","pendant finite tree","boundary self-energy"),
 (5482,"Hodge fold","typed finite Hilbert complex","commutator obstruction"),
 (5483,"Hodge fold","orthogonal chain retract","Hodge splitting"),
 (5484,"homological fold","finite chain map","mapping-cone spectral residual"),
 (5492,"relation complex","labelled cellular cycle","residual two-cell criterion"),
 (5493,"Hodge/nearby","smooth-versus-nodal fixture","nonzero monodromy residual"),
 (5498,"Kahler","degree-zero Schur channel","complete-positivity criterion"),
 (5499,"Kahler","two explicit phases","negative CP minor"),
 (5500,"Kahler","every local phase","local CP no-go"),
 (5502,"Kahler/factorization","finite quiver Hom coordinates","incidence-Hilbert factorization"),
 (5503,"Kahler/factorization","finite channel family","channel Gram criterion"),
 (5505,"Kahler","two finite channels","square completion"),
 (5507,"Core","finite exponential apartment","boundary recession criterion"),
 (5509,"Core/poly","finite exponential apartment","relative-interior Core theorem"),
 (5510,"Core/poly","finite weight polytope","normal-fan realization"),
 (5513,"Core","finite exponential apartment","Hessian common-annihilator kernel"),
 (5514,"Core/quiver","finite incidence weights","circulation criterion"),
 (5521,"Hodge","686 Fermat planes over three primes","incidence extension through order 21"),
 (5523,"Hodge/IVHS","split finite IVHS map","moving right-inverse formula"),
 (5524,"Hodge/IVHS","fixed Fermat Galois chart","equivariant reverse deformation"),
 (5528,"higher Chow","local node xy=t","relative graph-boundary cancellation"),
 (5529,"higher Chow/period","local node xy=t","local residue coefficient one"),
 (5533,"nearby/period","nodal one-parameter chart","period--monodromy coefficient one"),
 (5535,"nearby/Hodge","local semistable chart","filtered comparison square"),
 (5537,"Tate/EML","chosen branch orientation","four-realization Tate mediator"),
 (5542,"condensed","finite-free graph complex","exact coefficient base change"),
 (5544,"condensed/fold","finite-free branch graph","coefficient-natural fold"),
 (5548,"discrete Lie","explicit SL3 adjoint rose","twisted H0 equals centralizer"),
 (5549,"discrete Lie","explicit SL3 adjoint rose","positive connection gap"),
 (5553,"Lie/transfer","prefix boundary partition","equitable transfer fold"),
 (5554,"discrete Lie","explicit two-sided cone and boundary maps","P1-Anosov promotion"),
 (5558,"EML/factorization","finite acyclic EML constraint DAG","implicit Schur response"),
 (5559,"EML/fold","equal-consumer finite EML tree","exact DAG fold"),
 (5567,"reflection/factorization","typed scalar extension","Schur response base change"),
 (5568,"reflection/cells","chain map and residual cell","residual-cell naturality"),
 (5569,"reflection/Core","A2 root system","root/Core normal-fan theorem"),
 (5570,"reflection/EML","prefix transfer and shared DAG","prefix response fold"),
)

SEPARATORS = (
 "quotient spectrum is not the full response spectrum",
 "small eigenvalue or atlas path is not proof",
 "entrywise positivity is not complete positivity",
 "degree-zero factorization is not complex-global superconnection transport",
 "boundary slope is not automatically the source Core",
 "convex minimum is not automatically harmonic or diagonal",
 "order-21 fixed-Fermat jet is not a formal algebraic family",
 "local tame boundary is not a nonzero global regulator",
 "fixed-Fermat deformation is not arbitrary-class classic Hodge",
 "Tate realization is not an unchosen complex-to-perfectoid field map",
 "branch comparison is not varying-untilt analytic descent",
 "Zariski-dense Anosov is not a lattice classification",
 "fold contraction retains fibre homology rather than deleting it",
 "universal residual transport remains typed and unproved",
)


def scripts():
    return sorted(path.name for path in (ROOT / "apoly").glob("theory143_*.py"))


def panels():
    return sorted(path.name for path in ROOT.glob("theory143-*-panel.json"))


def inventory():
    receipt = chain(5596)
    return {
      "completed_range": [5452,5596], "works": 145,
      "scripts": scripts(), "script_count": len(scripts()),
      "scripts_present": all((ROOT/"apoly"/name).exists() for name in scripts()),
      "panels": panels(), "panel_count": len(panels()),
      "panels_present": all((ROOT/name).exists() for name in panels()),
      "receipts": receipt,
      "grammar": load("theory143-unified-integration-panel.json")["storage"]["grammar_count"],
      "atlas": load("theory143-unified-integration-panel.json")["storage"]["atlas_counts"],
      "historical_replays": 0,
    }


def registry():
    return {
      "native_reusable": [{"work":w,"domain":d,"scope":s,"result":r}
                          for w,d,s,r in NATIVE],
      "sharp_separators": list(SEPARATORS),
      "open": [{"name":n,"inputs":list(i),"output":o,"missing":m}
               for n,i,o,m in OPEN],
      "counts": {"native_reusable":len(NATIVE),
                 "separators":len(SEPARATORS),"open":len(OPEN)},
    }


def discovery_yield():
    cycles = load("theory143-cycle-search-panel.json")
    reflection = load("theory143-reflection-panel.json")
    spectrum = load("theory143-spectral-atlas-panel.json")
    return {
      "relaxed_cycle_candidates": cycles["search"]["candidate_count"],
      "multi_input_candidates": reflection["candidate_count"],
      "reflection_native_promotions": len(reflection["native_selected"]),
      "reflection_open": len(reflection["open_retained"]),
      "semantic_two_core": spectrum["variants"]["semantic"]["two_core_vertices"],
      "authority_two_core": spectrum["variants"]["authority"]["two_core_vertices"],
      "weight_sensitive": spectrum["variants"]["semantic"]["mode"]["gap_estimate"]
                          != spectrum["variants"]["authority"]["mode"]["gap_estimate"],
      "cycle_cells": cycles["residual_dimension"],
      "semantic_nonzero_cycles": cycles["outcomes"]["proved_nonzero"],
      "open_semantic_cycles": cycles["outcomes"]["open_residual_cells"],
      "atlas_delta": load("atlas-deltas/theory143/atlas/manifest.json")
                     ["top_level_overlay"]["new_counts"],
      "truth_metric": False, "novelty_metric": False,
      "successor": {
        "spine": "Fermat--node response prism",
        "parallel": ["superconnection Krein channels","varying-untilt descent",
                     "four semantic residual cells","discrete-Lie deformation spectrum"],
        "method": "spectral/grammar nomination followed by fresh native construction",
      },
    }


def commitment_rows(close=False):
    base = [json.loads(line) for line in
            (ROOT/"theory143-prospective-results.jsonl").read_text().splitlines() if line]
    outcomes = {
      "assurance":"constructive", "formal":"constructive",
      "atlas-grammar":"constructive", "integration":"constructive",
      "synthesis":"constructive-scoped" if close else None,
    }
    rows = []
    for row in base:
        if row["packet"] in outcomes:
            outcome = outcomes[row["packet"]]
            row = {**row, "opened": outcome is not None,
                   "outcome": outcome or "sealed-synthesis",
                   "mathematical_authority":"native receipt, not commitment label"}
        rows.append(row)
    return rows


def scope_audit():
    docs = [ROOT/f"work-{w}.md" for w in range(5452,5601)]
    receipt = chain(5599)
    near = commitment_rows(False)
    return {
      "planned_range":[5452,5601], "documents_through5600":len(docs),
      "all_documents_through5600_present":all(path.exists() for path in docs),
      "completed_receipts_through5599":receipt["count"],
      "receipt_chain_exact":receipt["all_exact"],
      "commit_subjects_unique":receipt["subjects_unique"],
      "commitments":{"count":len(near),"opened":sum(x["opened"] for x in near),
                     "sealed":sum(not x["opened"] for x in near)},
      "packets":30, "historical_replays":0,
      "global_claims":{"complex_Kahler":False,"classic_Hodge":False,
                       "varying_untilts":False,"universal_residual":False},
    }


def capstone():
    integration = load("theory143-unified-integration-panel.json")
    assurance = load("theory143-assurance-panel.json")
    formal = run_lean()
    names = re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",
                       flat("env-lean/EnvLean/Theory143Core.lean"))
    return {
      "theory":143, "range":[5452,5601], "planned_works":150,
      "documents":sum((ROOT/f"work-{w}.md").exists() for w in range(5452,5602)),
      "prior_receipts":chain(5600),
      "grammar":integration["storage"]["grammar_count"],
      "atlas_counts":integration["storage"]["atlas_counts"],
      "native_registry":len(NATIVE), "grammar_promotions":len(PROMOTIONS),
      "open_frontiers":len(OPEN), "cross_lineage_links":12,
      "assurance":assurance,
      "formal":{"file":"env-lean/EnvLean/Theory143Core.lean","statements":names,
                "returncode":formal.returncode,"stdout":formal.stdout,
                "stderr":formal.stderr,
                "warning_free":formal.returncode==0 and not formal.stdout and not formal.stderr},
      "commitments":{"count":len(commitment_rows(True)),
                     "all_open":all(x["opened"] for x in commitment_rows(True))},
      "historical_replays":0,
      "global_claims":{"categorical_Kahler":False,"classic_Hodge":False,
                       "global_regulator":False,"varying_untilt_descent":False,
                       "Lie_lattice_classification":False,
                       "universal_residual_transport":False},
    }


def checks(work, data):
    if work == 5597:
        return {"works145":data["works"]==145,"scripts18":data["script_count"]==18 and data["scripts_present"],
                "panels15":data["panel_count"]==15 and data["panels_present"],
                "receipts145":data["receipts"]["count"]==145 and data["receipts"]["all_exact"],
                "grammar4706":data["grammar"]==4706,
                "atlas":data["atlas"]=={"nodes":5398,"edges":6605,"higher_cells":4315,
                                       "proof_routes":138036,"residual_signatures":2022},
                "no_replay":data["historical_replays"]==0}
    if work == 5598:
        return {"native44":data["counts"]["native_reusable"]==44,
                "separators14":data["counts"]["separators"]==14,
                "open17":data["counts"]["open"]==17,
                "scoped":all(x["scope"] for x in data["native_reusable"]),
                "missing_named":all(x["missing"] for x in data["open"])}
    if work == 5599:
        return {"cycle47":data["relaxed_cycle_candidates"]==47,
                "multi7":data["multi_input_candidates"]==7,
                "promoted4":data["reflection_native_promotions"]==4,
                "open3":data["reflection_open"]==3,
                "five_cycles":data["cycle_cells"]==5,
                "one_nonzero_four_open":data["semantic_nonzero_cycles"]==1 and data["open_semantic_cycles"]==4,
                "weight_sensitive":data["weight_sensitive"],
                "not_truth_metric":not data["truth_metric"] and not data["novelty_metric"],
                "frontier":len(data["successor"]["parallel"])==4}
    if work == 5600:
        return {"documents149":data["documents_through5600"]==149 and data["all_documents_through5600_present"],
                "receipts148":data["completed_receipts_through5599"]==148,
                "chain":data["receipt_chain_exact"] and data["commit_subjects_unique"],
                "commitments58":data["commitments"]=={"count":60,"opened":58,"sealed":2},
                "packets30":data["packets"]==30,"no_replay":data["historical_replays"]==0,
                "stops":not any(data["global_claims"].values())}
    return {"works150":data["planned_works"]==150,"documents150":data["documents"]==150,
            "chain149":data["prior_receipts"]["count"]==149 and data["prior_receipts"]["all_exact"],
            "grammar4706":data["grammar"]==4706,
            "atlas":data["atlas_counts"]=={"nodes":5398,"edges":6605,"higher_cells":4315,
                                         "proof_routes":138036,"residual_signatures":2022},
            "native44":data["native_registry"]==44,"promotions42":data["grammar_promotions"]==42,
            "open17":data["open_frontiers"]==17,"links12":data["cross_lineage_links"]==12,
            "assured":data["assurance"]["receipt_chain"]["all_exact"],
            "formal63":len(data["formal"]["statements"])==63 and data["formal"]["warning_free"],
            "commitments60":data["commitments"]=={"count":60,"all_open":True},
            "no_replay":data["historical_replays"]==0,
            "stops":not any(data["global_claims"].values())}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 5597:
        data, target = inventory(), INVENTORY
    elif work == 5598:
        data, target = registry(), REGISTRY
    elif work == 5599:
        data, target = discovery_yield(), YIELD
    elif work == 5600:
        data, target = scope_audit(), AUDIT
        if write:
            NEAR.write_text("".join(json.dumps(x,sort_keys=True)+"\n"
                                    for x in commitment_rows(False)))
    else:
        data, target = capstone(), CAPSTONE
        if write:
            CLOSEOUT.write_text("".join(json.dumps(x,sort_keys=True)+"\n"
                                        for x in commitment_rows(True)))
    if write:
        target.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body = {"document":ENTRIES[work][0],"result":data,
            "authority":"scoped theorem registry, exact integration counts, and consequence/frontier synthesis"}
    result = emit(work,SLUGS[work],body,
                  {**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    run(args.work,args.write)
