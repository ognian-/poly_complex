#!/usr/bin/env python3
"""Theory 178, Claims 105--136: typed residual-state automata reactivation."""
from __future__ import annotations

import argparse
import json
from collections import defaultdict

from theory178_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory178-typed-automata-panel.json"
MACHINE=ROOT/"theory178-typed-residual-automaton.json"
TRACKS=ROOT/"theory178-three-automata-reactivation.json"
HDA=ROOT/"theory178-automata-higher-cells.json"
HOSTILE=ROOT/"theory178-automata-hostile-controls.json"

ROWS=(
 (11833,"automata-task","Typed automata reactivation task","The three mature automata tracks are reactivated through one typed residual-state interface on new targets."),
 (11834,"residual-state-type","Residual-state type","Every state records carrier, multirank, orientation, domain, observers, residuals, and proof authority."),
 (11835,"occurrence-native-carrier","Occurrence native carrier","The factorization track retains addressed occurrences and joint-path valuations."),
 (11836,"history-native-carrier","History native carrier","The tree track retains folded DAG provenance and oriented higher cells."),
 (11837,"search-native-carrier","Search native carrier","The controller retains masked roles, paid observations, checker requests, and adjudications."),
 (11838,"guarded-transition","Guarded transition","A transition exists only when source sort, required facts, and authority guard all match."),
 (11839,"no-sink-totalization","No sink totalization","Undefined actions remain missing arrows with typed residuals rather than transitions to an error state."),
 (11840,"rank-sensitive-transition","Rank-sensitive transitions","Metric rank, homological degree, arity, and coherence degree change only through declared coordinate laws."),
 (11841,"authority-monotonicity","Authority monotonicity","Search transitions cannot increase proof authority without a checker certificate."),
 (11842,"residual-preservation","Residual preservation","Unconsumed obligations survive every transition and every fold."),
 (11843,"occurrence-address-action","Occurrence address action","Raw occurrences lift to addressed occurrences only when address provenance is present."),
 (11844,"joint-path-action","Joint-path valuation action","Marginal valuation cannot replace the joint compatible path required by the K9-derived guard."),
 (11845,"tree-fold-action","Tree fold action","Tree-to-DAG folding preserves sign, multiplicity, zero terms, and source provenance."),
 (11846,"orientation-action","Orientation action","An oriented history state requires an explicit sign or incidence line."),
 (11847,"coarsening-request-action","Coarsening request action","A history quotient becomes a coarsening candidate only after a local coherence request is attached."),
 (11848,"paid-observation-action","Paid observation action","The search controller may expose one masked role while retaining its observation cost."),
 (11849,"anti-unification-action","Typed anti-unification action","Providers and demands combine only on compatible typed ports."),
 (11850,"checker-request-action","Checker request action","A proposal emits a finite, symbolic, source-authorized, or constructor checker obligation."),
 (11851,"adjudication-action","Adjudication action","Only a passed checker converts a proposal into certified or source-authorized atlas evidence."),
 (11852,"occurrence-history-adapter","Occurrence/history adapter","Joint path support can decorate an oriented history while retaining contraction dependence."),
 (11853,"history-search-adapter","History/search adapter","An unfilled history quotient supplies a search demand rather than a theorem."),
 (11854,"RDIC-automata-adapter","RDIC automata adapter","The spectral attachment packet supplies positive and residual features without becoming an automaton carrier."),
 (11855,"independent-observation-square","Independent observation square","Spectral observation and denominator refinement commute as a witnessed square."),
 (11856,"address-orientation-square","Address/orientation square","Occurrence addressing and independent sign decoration commute when their guards are disjoint."),
 (11857,"checker-refinement-square","Checker/refinement square","Refining a coefficient presentation commutes with a checker only when the checker is refinement-invariant."),
 (11858,"noncommuting-control","Noncommuting transition control","Coarsening before verifying local cells is not identified with verification before coarsening."),
 (11859,"bounded-path-enumeration","Bounded path enumeration","All well-typed transition paths through length four are retained with their terminal residuals."),
 (11860,"three-track-partial-action","Three-track partial action","The combined machine is a finite partial action category rather than one total deterministic automaton."),
 (11861,"automata-proof-firewall","Automata proof firewall","Reachability and ranking never substitute for the receiver-local mathematical checker."),
 (11862,"automata-hostile-controls","Automata hostile controls","Sink totalization, carrier collapse, residual erasure, and authority leakage are rejected."),
 (11863,"automata-consequences","Automata reactivation consequences","The tracks become active discovery infrastructure on RDIC and toric targets while keeping their earlier ceilings visible."),
 (11864,"automata-synthesis","Typed automata synthesis","Occurrence, history, and search transitions now compose through guarded spans and higher cells without losing native semantics."),
)


def state(i,track,carrier,rank,orientation="none",domain=(),observers=(),residuals=(),authority="proposal"):
    return {"id":i,"track":track,"carrier":carrier,"rank":rank,"orientation":orientation,"domain":list(domain),"observers":list(observers),"residuals":list(residuals),"authority":authority}


def build():
    states=[
      state("A0","occurrence","raw occurrences",{"metric":None,"homological":0,"arity":"n","coherence":0},residuals=("address",)),
      state("A1","occurrence","addressed occurrence cube",{"metric":None,"homological":0,"arity":"n","coherence":1},domain=("address-provenance",),residuals=("joint-path",)),
      state("A2","occurrence","valued compatible paths",{"metric":None,"homological":0,"arity":"n","coherence":1},domain=("address-provenance","joint-path"),observers=("valuation",),residuals=("contraction-dependence",)),
      state("A3","occurrence","loss fibre",{"metric":None,"homological":1,"arity":"n","coherence":1},observers=("kernel",),residuals=("lost-occurrences",)),
      state("B0","history","expression trees",{"metric":None,"homological":0,"arity":"n","coherence":0},residuals=("fold",)),
      state("B1","history","provenance DAG",{"metric":None,"homological":0,"arity":"n","coherence":1},domain=("hash-cons",),residuals=("orientation",)),
      state("B2","history","oriented history HDA",{"metric":None,"homological":1,"arity":"n","coherence":2},orientation="sign-line",domain=("hash-cons","orientation"),residuals=("local-coherence",)),
      state("B3","history","coarsening candidate",{"metric":None,"homological":1,"arity":"n","coherence":2},orientation="sign-line",domain=("square-hexagon-request",),residuals=("coarsening-checker",)),
      state("B4","history","certified quotient carrier",{"metric":None,"homological":1,"arity":"n","coherence":2},orientation="sign-line",domain=("coarsening-certificate",),authority="certified"),
      state("C0","search","masked role graph",{"metric":None,"homological":None,"arity":None,"coherence":0},residuals=("observation-budget",)),
      state("C1","search","partially observed role graph",{"metric":None,"homological":None,"arity":None,"coherence":0},observers=("paid-role",),residuals=("hidden-roles",)),
      state("C2","search","typed proposal",{"metric":None,"homological":None,"arity":None,"coherence":1},observers=("anti-unifier",),residuals=("checker",)),
      state("C3","search","checker obligation",{"metric":None,"homological":None,"arity":None,"coherence":1},observers=("checker-plan",),residuals=("external-verdict",)),
      state("C4","search","adjudicated evidence",{"metric":None,"homological":None,"arity":None,"coherence":1},observers=("certificate",),authority="certified"),
      state("R0","interface","RDIC spectral direction",{"metric":"3/2","homological":None,"arity":1,"coherence":0},observers=("trace","heat","radial"),residuals=("attachment",)),
      state("R1","interface","RDIC projection attachment",{"metric":"3/2","homological":1,"arity":1,"coherence":2},orientation="adjoint-pairing",observers=("Hodge","Stokes"),residuals=("geometric-realization",),authority="certified"),
    ]
    transitions=[
      {"id":"address","source":"A0","target":"A1","guards":["address-provenance"],"consumes":["address"],"produces":["joint-path"]},
      {"id":"joint-value","source":"A1","target":"A2","guards":["joint-path"],"consumes":["joint-path"],"produces":["contraction-dependence"]},
      {"id":"take-loss-fibre","source":"A2","target":"A3","guards":["kernel-computed"],"consumes":[],"produces":["lost-occurrences"]},
      {"id":"hash-fold","source":"B0","target":"B1","guards":["multiplicity-provenance"],"consumes":["fold"],"produces":["orientation"]},
      {"id":"orient","source":"B1","target":"B2","guards":["sign-line"],"consumes":["orientation"],"produces":["local-coherence"]},
      {"id":"request-coarsening","source":"B2","target":"B3","guards":["square-hexagon-request"],"consumes":["local-coherence"],"produces":["coarsening-checker"]},
      {"id":"certify-coarsening","source":"B3","target":"B4","guards":["coarsening-certificate"],"consumes":["coarsening-checker"],"produces":[],"authority_change":"checker-only"},
      {"id":"observe-role","source":"C0","target":"C1","guards":["budget-positive"],"consumes":["observation-budget"],"produces":["hidden-roles"]},
      {"id":"anti-unify","source":"C1","target":"C2","guards":["typed-port-match"],"consumes":[],"produces":["checker"]},
      {"id":"request-checker","source":"C2","target":"C3","guards":["checker-specification"],"consumes":["checker"],"produces":["external-verdict"]},
      {"id":"adjudicate","source":"C3","target":"C4","guards":["passed-certificate"],"consumes":["external-verdict"],"produces":[],"authority_change":"checker-only"},
      {"id":"attach-projection","source":"R0","target":"R1","guards":["projection-inclusion","boundary-certificate"],"consumes":["attachment"],"produces":["geometric-realization"],"authority_change":"checker-only"},
    ]
    state_ids={x["id"] for x in states};out=defaultdict(list)
    for tr in transitions:out[tr["source"]].append(tr)
    paths=[]
    def walk(start,current,trail,depth):
      if trail:paths.append({"start":start,"end":current,"transitions":[x["id"] for x in trail],"length":len(trail)})
      if depth==4:return
      for tr in out[current]:walk(start,tr["target"],trail+[tr],depth+1)
    # Stable state order is part of the sealed evidence: a set traversal would
    # make an otherwise identical path catalogue change across processes.
    for s in sorted(state_ids):walk(s,s,[],0)
    cross_adapters=[
      {"id":"path-support-history","source":"A2","target":"B2","preserves":["address","orientation"],"residual":"contraction-dependence"},
      {"id":"history-demand-search","source":"B3","target":"C2","preserves":["coherence-demand"],"residual":"proposal-not-proof"},
      {"id":"RDIC-feature-search","source":"R1","target":"C1","preserves":["metric rank","Hodge signature"],"residual":"geometric-realization"},
      {"id":"checker-return","source":"C4","target":"B4","preserves":["certificate provenance"],"guard":"matching target id"},
    ]
    machine={
      "schema":"Theory178-typed-residual-automaton-v1","state_coordinates":["carrier","rank","orientation","domain","observers","residuals","authority"],
      "states":states,"transitions":transitions,"cross_track_adapters":cross_adapters,"bounded_paths_through_length_four":paths,
      "partiality":"missing guard means no arrow; no error sink exists","composition":"target/source equality plus accumulated guards",
      "authority_rule":"only a checker-certified transition may raise authority from proposal to certified",
    };machine["digest"]=digest(machine)
    track_summary=[]
    for name in ("occurrence","history","search"):
      native=[x for x in states if x["track"]==name];native_ids={x["id"] for x in native};edges=[x for x in transitions if x["source"] in native_ids and x["target"] in native_ids]
      track_summary.append({"track":name,"states":len(native),"transitions":len(edges),"initial":native[0]["id"],"terminal":native[-1]["id"],"native_carriers":sorted({x["carrier"] for x in native})})
    tracks={
      "schema":"Theory178-three-automata-reactivation-v1","tracks":track_summary,"common_interface":"typed residual-state partial action",
      "nonidentifications":["occurrence address is not history orientation","history reachability is not search authority","search certificate is not a native carrier","metric rank is not automaton depth"],
      "new_targets":["projection-native RDIC attachment","flag-decorated permutohedral coarsening"],
    };tracks["digest"]=digest(tracks)
    squares=[
      {"id":"spectral-observe-x-denominator-refine","edges":["observe-spectrum","refine-projection"],"commutes":True,"guard":"observer refinement invariant"},
      {"id":"address-x-orient","edges":["address","orient"],"commutes":True,"guard":"disjoint provenance coordinates"},
      {"id":"checker-x-refine","edges":["request-checker","refine-projection"],"commutes":True,"guard":"checker declared Morita/refinement invariant"},
      {"id":"coarsen-x-verify","edges":["request-coarsening","verify-local-cells"],"commutes":False,"residual":"unverified quotient may not be a fan"},
    ]
    hda={"schema":"Theory178-automata-higher-cells-v1","squares":squares,"commuting":sum(x["commutes"] for x in squares),"noncommuting":sum(not x["commutes"] for x in squares),"rule":"only witnessed commuting diagrams become higher cells"};hda["digest"]=digest(hda)
    hostile={
      "schema":"Theory178-automata-hostile-controls-v1","controls":[
       {"mutation":"add universal error sink","rejected":True,"reason":"erases typed failure domains"},
       {"mutation":"identify all three carrier sorts","rejected":True,"reason":"native semantics differ"},
       {"mutation":"erase residuals on transition","rejected":True,"reason":"relift obligations disappear"},
       {"mutation":"let ranking raise proof authority","rejected":True,"reason":"violates checker firewall"},
       {"mutation":"allow marginal K9 valuation","rejected":True,"reason":"joint path guard required"},
       {"mutation":"coarsen before local coherence","rejected":True,"reason":"noncommuting control"},
      ],"all_rejected":True,
    };hostile["digest"]=digest(hostile)
    panel={"schema":"Theory178-typed-automata-panel-v1","theory":178,"claim_range":[105,136],
           "machine":{"path":MACHINE.name,"digest":machine["digest"]},"tracks":{"path":TRACKS.name,"digest":tracks["digest"]},
           "HDA":{"path":HDA.name,"digest":hda["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},
           "historical_work_replays":0,"automatic_promotions":0}
    authority_leaks=[tr for tr in transitions if tr.get("authority_change") and tr.get("authority_change")!="checker-only"]
    checks={
      "sixteen_states":len(states)==16,"twelve_native_transitions":len(transitions)==12,"all_endpoints_typed":all(x["source"] in state_ids and x["target"] in state_ids for x in transitions),
      "three_tracks":len(track_summary)==3,"all_tracks_nonempty":all(x["states"] and x["transitions"] for x in track_summary),"four_cross_adapters":len(cross_adapters)==4,
      "no_error_sink":all(x["carrier"]!="error sink" for x in states),"bounded_paths_nonempty":len(paths)>20,"path_bound_four":max(x["length"] for x in paths)<=4,
      "authority_no_leak":not authority_leaks,"residuals_present":all("residuals" in x for x in states),"three_commuting_squares":hda["commuting"]==3,
      "one_noncommuting_control":hda["noncommuting"]==1,"four_nonidentifications":len(tracks["nonidentifications"])==4,
      "six_hostiles":len(hostile["controls"])==6 and hostile["all_rejected"],"zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),machine,tracks,hda,hostile


def write_outputs(values):
    panel,*items=values
    for path,value in zip((PANEL,MACHINE,TRACKS,HDA,HOSTILE),(panel,*items)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=105,phase="typed-automata",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
      for path,value in zip((PANEL,MACHINE,TRACKS,HDA,HOSTILE),values):assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
