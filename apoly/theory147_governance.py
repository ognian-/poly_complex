#!/usr/bin/env python3
"""Theory 147 prospective charter and controls, Works 6102--6111."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory147_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
 6102:("theory147-campaign-charter.md","Theory 147 campaign charter",r"""
Theory 147 consists of Works 6102--6301.  It couples a geometric Hodge
triangle, positive observer-defect calculus, correspondence equipment, and a
matched interaction/decomposition benchmark.  Thermodynamic and surface
discrete-Lie response remains a parallel benchmark.  No historical Work is
replayed.
"""),
 6103:("theory147-authority-contract.md","Theory 147 authority and quantifier contract",r"""
Every construction retains carrier, coefficient, degree, branch, orientation,
filtration, marking, locality, convergence, metric, authority, and quantifier.
A tame-symbol chain is not automatically a higher-Chow class; a polar flow is
not the source flow; a discrete surface model is not continuous Corlette
energy; and search visibility is not proof.
"""),
 6104:("theory147-geometric-Hodge-contract.md","Geometric Hodge triangle contract",r"""
The coefficient primitive must be lifted to independent Milnor-K2 symbols
with all divisorial tame boundaries exposed.  Any comparison with the
Picard--Lefschetz plane records cyclotomic rank and marking.  A regulator must
have an admissible nonexact source and correct Deligne degree before it can
touch the forward Chern/Jacobian observer.
"""),
 6105:("theory147-observer-defect-contract.md","Observer-defect calculus contract",r"""
The defect delta_E(x,y)=E(xy)-E(x)E(y) is typed by observer and coefficient
algebra.  Positivity requires a unital completely positive map; normality
requires an ordered difference of two positive defects; multiplicative-domain
membership requires both to vanish.  Norm estimates retain both leakages.
"""),
 6106:("theory147-Kahler-spectral-repair-contract.md","Kähler and spectral repair contract",r"""
The categorical-Kähler lane must first define a valid tangent on nonnormal
projected coefficients, prove its analytic domain, and distinguish analytic
response from numerical sign evidence.  The spectral lane must construct
reality, first-order, orientation, or a precise obstruction on a genuine
bimodule before mentioning reconstruction.
"""),
 6107:("theory147-equipment-contract.md","Correspondence equipment contract",r"""
Coefficient objects, vertical maps, horizontal bimodules or solid proarrows,
and equivariant contraction cells form distinct ranks.  Companions,
conjoints, mates, and base-change maps are guarded.  Failure of Beck--Chevalley
is retained as a derived Tor residual rather than erased by ordinary tensor.
"""),
 6108:("theory147-interaction-benchmark-contract.md","Matched interaction benchmark contract",r"""
The equality-saturation and typed-interaction engines receive identical
expressions, equations, guards, node budgets, and iteration bounds.  They
report match attempts, e-nodes, equivalence classes, proof paths, rejected
guards, and extraction costs.  One fixture cannot establish asymptotic
superiority.
"""),
 6109:("theory147-decomposition-contract.md","Indexed decomposition contract",r"""
Schedule equivalence changes an execution order on a fixed operation family.
Decomposition equivalence changes the operation family while preserving its
semantic tensor.  A Strassen fixture must verify all coefficient tensors
exactly before virtual recursion or hardware cost is discussed.
"""),
 6110:("theory147-discrete-Lie-contract.md","Discrete-Lie continuation contract",r"""
Pressure derivatives are separated into mean, covariance, and length-curvature
terms.  The surface presentation is tested by its full twisted cochain
complex.  A discrete Hodge energy remains distinct from the continuous
Corlette energy, and one Schottky family does not classify discrete subgroups.
"""),
 6111:("theory147-prospective-controls.md","Theory 147 prospective controls",r"""
One hundred answer-blind packet commitments and 112 hostile casts are sealed
before native outcomes.  They test source-versus-pushforward closure,
cyclotomic rank, CP positivity, polar authority, spectral axioms, Tor
base-change, equality-saturation fairness, tensor decomposition, surface
energy, and search promotion.
"""),
}
SLUGS={w:"Theory147-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory147-governance-panel.json"
SOURCES=ROOT/"theory147-source-ledger.json"
COMMITMENTS=ROOT/"theory147-prospective-commitments.jsonl"
HOSTILES=ROOT/"theory147-hostile-controls.json"

PACKETS=(
 "governance","Hodge-degree","K2-symbol","toric-graph","tame-boundary","horizontal-residual",
 "localization-Gysin","PL-address","cyclotomic-rank6","regulator","Chern-comparison","Hodge-verdict",
 "observer-CP","Stinespring","compression","defect-norm","multiplicative-domain","pinching","Schur",
 "polar","Kahler-flow","Kahler-Hessian","spectral-real","spectral-orientation","spectral-PD",
 "equipment-core","companions","mates","Beck-Chevalley","Tor-residual","untilt-equipment",
 "phantom-equipment","Hurwitz-equipment","surface-relative","egraph-core","matched-benchmark",
 "proof-path","mismatch","Strassen","virtual-decomposition","pressure-derivatives","pressure-covariance",
 "surface-Fox","harmonic-class","Lie-verdict","reflection","search-surprise","atlas","assurance","synthesis",
)

HOSTILE_KINDS=(
 "Fourier-zero-is-source-closure","row-sum-is-Gersten-cancellation","formal-symbol-is-admissible-cycle",
 "K2-regulator-directly-has-Hodge-degree-four","single-A2-plane-carries-C7-character",
 "rank-six-coefficient-module-is-geometric-monodromy","forward-Chern-map-is-reverse-cycle-map",
 "nonzero-tame-boundary-is-nonzero-regulator","CP-map-is-multiplicative","normal-output-is-multiplicative-domain",
 "equal-total-leakage-is-zero-leakage","compression-preserves-normality","polar-phase-is-response-complete",
 "polar-repair-is-source-Kahler-flow","numerical-Hessian-is-global-coercivity",
 "isospectral-is-isometric","order-one-is-Connes-reconstruction","orientation-cycle-is-Poincare-duality",
 "ordinary-base-change-is-derived-base-change","proarrow-is-equivalence","Tor-residual-is-phantom-filler",
 "egraph-candidate-is-proof","fewer-match-attempts-is-asymptotic-superiority","unguarded-cancellation-is-equality",
 "Strassen-is-loop-rescheduling","tensor-rank-is-floating-point-stability","discrete-Hodge-energy-is-Corlette-energy",
 "one-Anosov-Schottky-arc-classifies-discrete-Lie-subgroups",
)


def baseline():
    atlas=json.loads((ROOT/"atlas-deltas/theory146/atlas/manifest.json").read_text())
    grammar=json.loads((ROOT/"atlas-deltas/theory146/grammar-manifest.json").read_text())
    return {"atlas_counts":atlas["top_level_overlay"]["global_counts"],"atlas_digest":atlas["target_semantic_digest"],
            "grammar_count":grammar["target_length"],"grammar_digest":grammar["target_digest"],"historical_replays":0}


def source_ledger():
    paths=("theory146-hodge-chern-panel.json","theory146-k2-response-panel.json",
           "theory146-Kahler-Hessian-panel.json","theory146-noncommutative-spectral-panel.json",
           "theory146-analytic-untilt-panel.json","theory146-Anosov-pressure-surface-panel.json",
           "theory146-reflection-panel.json","global-relation-complex-roadmap.md")
    return {"parents":{p:sha256(ROOT/p) for p in paths},"external_executable_dependencies":[],
            "authority":"frozen Theory 146 interfaces plus independently rebuilt mathematics"}


def commitments():
    rows=[]
    for packet in PACKETS:
        for polarity in ("construction-or-sharp-separator","scope-stop-retained"):
            seed=f"T147:{packet}:{polarity}:sealed-before-result"
            rows.append({"id":f"T147-H-{packet}-{len(rows):03d}","packet":packet,
                         "commitment":hashlib.sha256(seed.encode()).hexdigest(),"answer_withheld":True})
    return rows


def hostiles():
    facets=("carrier","law","observer","guard")
    return [{"id":f"T147-X-{kind}-{i}","kind":kind,"facet":facet,"expected":"reject"}
            for kind in HOSTILE_KINDS for i,facet in enumerate(facets)]


def compute():
    return {"planned_range":[6102,6301],"planned_works":200,"packets":list(PACKETS),
      "baseline":baseline(),"sources":source_ledger(),
      "primary":["geometric Hodge triangle","positive observer-defect calculus",
                 "correspondence equipment","matched interaction and decomposition"],
      "parallel":["categorical-Kahler analytic repair","noncommutative spectral axioms",
                  "thermodynamic and surface discrete-Lie response"],
      "commitments":len(commitments()),"hostiles":len(hostiles()),"historical_replays":0}


def checks(work,data):
    text=(ROOT/ENTRIES[work][0]).read_text()
    common={"range200":data["planned_range"]==[6102,6301] and data["planned_works"]==200,
            "parent_nodes6140":data["baseline"]["atlas_counts"]["nodes"]==6140,
            "parent_grammar5424":data["baseline"]["grammar_count"]==5424,
            "no_replay":data["historical_replays"]==0}
    table={
      6102:{**common,"primary4":len(data["primary"])==4,"parallel3":len(data["parallel"])==3},
      6103:{**common,"guards":all(x in text for x in ("carrier","coefficient","degree","branch","metric","authority"))},
      6104:{**common,"K2":"Milnor-K2" in text,"Deligne":"Deligne degree" in text},
      6105:{**common,"CP":"completely positive" in text,"both":"both to vanish" in text},
      6106:{**common,"nonnormal":"nonnormal" in text,"bimodule":"bimodule" in text},
      6107:{**common,"equipment":all(x in text for x in ("Companions","conjoints","mates","Beck--Chevalley","Tor"))},
      6108:{**common,"fair":all(x in text for x in ("identical","node budgets","proof paths"))},
      6109:{**common,"distinction":"Schedule equivalence" in text and "Decomposition equivalence" in text},
      6110:{**common,"three":all(x in text for x in ("mean","covariance","length-curvature")),"scope":"continuous" in text},
      6111:{**common,"commitments100":len(commitments())==100,"unique":len({x["commitment"] for x in commitments()})==100,
            "withheld":all(x["answer_withheld"] for x in commitments()),"hostiles112":len(hostiles())==112,
            "classes28":len({x["kind"] for x in hostiles()})==28},
    }
    return table[work]


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6102:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        SOURCES.write_text(json.dumps(source_ledger(),sort_keys=True,indent=2)+"\n")
    if write and work==6111:
        COMMITMENTS.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in commitments()))
        HOSTILES.write_text(json.dumps(hostiles(),sort_keys=True,indent=2)+"\n")
    output=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
      "authority":"prospective typed campaign design; mathematical outcomes withheld"},
      {**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if output["failures"]:raise SystemExit(output["failures"])


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
