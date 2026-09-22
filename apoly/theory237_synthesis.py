#!/usr/bin/env python3
"""Synthesis and roadmap boundary for Theory 237."""
from __future__ import annotations
import argparse,json
from theory237_common import ROOT,finalize_panel,load,seal,valid_digest,write_json

DISCOVERIES=[
"A four-component hierarchy can be evaluated independently rather than hidden in one score.",
"The hierarchy lowers recovered-route cost but loses one recovery against the flat planner at equal checker budget.",
"A type-set trajectory state is not adequate: one projected tangent state can require two incompatible actions.",
"A ten-field occurrence/AST/coefficient/branch/residual/guard/native/authority/budget state separates the hostile pair.",
"The exact optimizer is complete on 24 projected finite relevance cones, not on the semantic atlas.",
"R(2,4) has an exact nonnormal resolvent excess invisible to its characteristic roots.",
"Power dynamics extends from residue monoids to arbitrary finite commutative monoids through stable images.",
"Stable-image product dynamics uses maximum tails and lcm periods in the exact clients.",
"Noncommutativity is a sharp obstruction to treating a power map as an endomorphism.",
"Derived base change of K(3) retains a one-dimensional Tor1 class erased by the underived shadow.",
"The second congruence fibre supports an 81-vertex, 324-edge deck-equivariant chain complex.",
"The congruence bouquet fold is a chain map but loses 80 occurrence labels.",
"Pascal deck transport is a flat response local system with one-dimensional characteristic-zero circle H0 and H1.",
"Response cohomology jumps in characteristic p, making the coefficient a structural coordinate.",
"Spectral counting measures transport cover multiplicity while the radius shadow does not.",
"The m^4 quotient is a positive Work2 native filler distinct from flexible strictification.",
"Fixed support topology does not determine spectral gap; operator weights and normalization are required.",
"Flat commuting transport need not be diagonalizable.",
"Factorization forests offer an exact bounded hierarchy baseline but do not repair state aliasing.",
"Unitary disk-like categories are a promising external object-per-dimension receiver, still source-scoped.",
]
CONSEQUENCES=[
"Model complexity cannot substitute for semantic state adequacy.",
"The negative hierarchy delta is training evidence, not a failed theorem or a hidden metric.",
"Future trajectories must preserve occurrence multiplicity and native guard facts at collection time.",
"Pseudospectral coordinates add genuinely new data beyond spectral radius and characteristic polynomial.",
"Finite commutative-monoid dynamics is now independent of modular arithmetic.",
"Any claimed solid K(pi) comparison must visibly transport Tor1.",
"The discrete-Lie line now has a native finite action chain but still no affine-flag/global building map.",
"EML response carries topological cohomology and coefficient-sensitive holonomy information.",
"Spectral search must type support, weights, operator, normalization, and multiplicity separately.",
"Work2 can compare native quotient filling with multiple flexible strictification theorems without identifying them.",
"The frozen prospective deck begins a longitudinal experiment and remains unscored in this campaign.",
"Fifty-nine new routes are manually classified; none inherits truth from its model rank.",
"Five benchmark obligations gain sharper local structure while all fifteen remain open.",
"Corpus surprises now enter grammar search as guarded source routes, not automatic ontology.",
]
SUCCESSORS=[
"collect genuinely prospective ten-field rich-state trajectories and rerun the equal-budget hierarchy",
"use Simon factorization forests as an exact hierarchical baseline and test the tangent alias boundary",
"construct degree-weighted symmetric spectral folds with explicit off-block complement residuals",
"extend append resolvent certificates across a parameter family and distinguish transient regimes",
"classify stable images and idempotents for broader finite commutative monoid families",
"test CCE-guarded product-factor recovery without claiming efficient integer factorization",
"construct the native completed solid K(pi) square under WPR and finite-Tor hypotheses",
"lift the 81-vertex congruence action chain to one rank-two affine-flag residue",
"attach response local-system cohomology to a native spherical-matrix Kähler carrier",
"construct the explicit filtered blowup regulator chain map",
"promote operator-weight-normalization spectral coordinates into the atlas index",
"build the n=1 unitary disk-like skeleton/string-diagram round-trip pilot",
"install empty-native-Higgs-fibre as a Work2 negative receiver test",
"test codimension-two spectral trickle-down on one pure measured complex",
"evaluate the frozen prospective deck only in a later campaign without changing its digest",
"keep RL disabled until prospective utility, rich-state abstention, and randomized review evidence exist",
]

def build(write=False):
    parents={p:load(p)["digest"] for p in ("theory237-governance.json","theory237-trajectories.json","theory237-prospective-deck.json","theory237-hierarchical-evaluation.json","theory237-state-adequacy.json","theory237-mathematics.json","theory237-corpus.json","theory237-search.json","theory237-adjudication.json","theory237-halo.json","theory237-lean-declarations.json","theory237-independent-reconstruction.json")}
    central="Across planning, analysis, arithmetic, chains, local systems, spectra, and strictification, the decisive datum is not a larger score but the typed information lost by projection: when occurrence, coefficient, branch, derived degree, multiplicity, operator weight, or native provenance is retained, the residual becomes exact; when it is erased, flat hierarchy and observer agreement can become false positives."
    result=seal({"schema":"Theory237-synthesis-v1","central_theorem":central,"discoveries":DISCOVERIES,"consequences":CONSEQUENCES,"successor_frontier":SUCCESSORS,"parents":parents,"quantitative_summary":{"trajectory_records":load("theory237-trajectories.json")["statistics"]["records"],"grammar_rules":load("theory237-search.json")["rule_count"],"new_rules":load("theory237-search.json")["new_rule_count"],"search_candidates":load("theory237-search.json")["retained_candidate_count"],"manual_route_reviews":len(load("theory237-adjudication.json")["retrospective_route_reviews"]),"corpus_sources":len(load("theory237-corpus.json")["source_pins"]),"Lean_theorems":load("theory237-lean-build-receipt.json")["theorem_count"],"benchmark_local_advances":sum(r["conditioned_status"]!="unchanged-open" for r in load("theory237-halo.json")["obligations"]),"benchmark_hard_discharges":0},"nonclaims":["hierarchy is not proven superior to flat search","historical projected states are not semantic-Markov states","projected Pareto optimality is not global atlas optimality","no unrestricted pseudospectral theorem","no efficient factorization algorithm","no native solid K(pi) square","no affine-flag or building globalization","no benchmark conjecture discharge","no autonomous theorem promotion","no RL readiness"],"automatic_promotions":0})
    checks={"twelve_parents":len(parents)==12,"twenty_discoveries":len(DISCOVERIES)==20,"fourteen_consequences":len(CONSEQUENCES)==14,"sixteen_successors":len(SUCCESSORS)==16,"all_parents_pinned":all(len(x)==64 for x in parents.values()),"negative_delta_retained":load("theory237-hierarchical-evaluation.json")["assessment"]["hierarchical-recovery-delta-versus-flat"]==-1,"frozen_deck_still_null":all(r["outcome"] is None for r in load("theory237-prospective-deck.json")["clients"]),"zero_hard_discharges":result["quantitative_summary"]["benchmark_hard_discharges"]==0,"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory237-synthesis-panel-v1","result_digest":result["digest"]},checks)
    if write:write_json(ROOT/"theory237-synthesis.json",result);write_json(ROOT/"theory237-synthesis-computation-panel.json",panel)
    return panel,result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"discoveries":len(result["discoveries"]),"consequences":len(result["consequences"]),"successors":len(result["successor_frontier"])},indent=2));raise SystemExit(bool(panel["failures"]))
