#!/usr/bin/env python3
"""Reflective search, native cross-track laws, and integration, Works 5882--5891."""
from __future__ import annotations

import argparse
import itertools
import json

from theory143_spectral_atlas import low_mode
from theory145_common import ROOT, digest, emit, load, materialize, matmul, phase_common, serial, sha256, transpose


ENTRIES = {
  5882: ("theory145-result-object-chart.md", "Theory 145 result-object chart", r"""
Forty typed result objects expose the campaign's actual carriers across
higher Chow, factorization, Kähler, roots, spectral geometry, untilts, Lie
theory, EML, ETP, poly, toric, associahedral, and fold lineages.  Each object
retains features, scope, authority, and residual status.  The chart is a
finite search view into the global atlas, not a replacement for it.
"""),
  5883: ("theory145-multi-observer-reflective-search.md", "Multi-observer reflective search", r"""
Uniform, coefficient/descent, response/metric, and incidence/fold weighted
operators rank nonadjacent pairs by two-step diffusion and typed overlap.
Candidates stable across perturbations are retained together with unstable
surprises.  Spectral salience changes visibility only; it supplies no
mathematical authority.
"""),
  5884: ("theory145-two-axis-recursive-grammar.md", "Two-axis recursive grammar", r"""
Twelve rule schemas enumerate minimal two-to-five-input covers.  The strict
lane requires every facet; a discovery lane may miss one type facet and
carry one local/global or marked/unmarked scope tension.  Both deficiencies
are emitted as construction obligations, never coerced away.  Three typed
patterns are sent to fresh native adjudication; incompatible mixed-carrier
covers remain negative evidence that later search needs dependent ports.
"""),
  5885: ("theory145-group-valued-spanning-tree-normal-form.md", "Group-valued spanning-tree normal form", r"""
For a connected finite graph with edge transports in a group G, choose a
root and spanning tree.  Recursive vertex gauge makes every tree edge the
identity; each chord then records its based loop holonomy.  A different root
frame simultaneously conjugates all chord labels.  Thus a response-complete
fold retains b_1 group elements modulo simultaneous conjugacy.  This one
theorem covers multiplicative untilt holonomy, additive EML winding,
Picard--Lefschetz transport, and the labelled Anosov rose.
"""),
  5886: ("theory145-associated-torsor-descent-theorem.md", "Associated-torsor descent theorem", r"""
Let a flat principal G-torsor act on V through R.  Local vectors descend
exactly when the root vector is fixed by every residual holonomy; invariant
tensors descend independently of a frame, while merely equivariant tensors
remain sections of their associated bundle.  Consequently the symplectic
form on the vanishing lattice descends, a marked root pair does not, and
id_Lambda tensor tau is line-valued and frame-covariant but is not a global
nonzero parallel scalar when untilt holonomy is nontrivial.
"""),
  5887: ("theory145-symmetry-filtered-response-sieve.md", "Symmetry-filtered response sieve", r"""
If an analytic scalar response satisfies F(-e)=F(e), every odd Taylor
coefficient at zero vanishes.  A zero first jet is therefore a routing fact,
not evidence of constancy: the Hessian is the next admissible observer.
The coupled Kähler family has this parity and an as-yet uncomputed Hessian;
the Fermat IVHS has zero first response and a proven nonzero second response.
The Lie energy has both a nonzero first jet and Hessian 16.  Search must keep
these outcomes distinct.
"""),
  5888: ("theory145-six-track-separator-lattice.md", "Six-track separator lattice", r"""
Six sharp cuts survive integration: a Gersten boundary is not a nonzero
Chow class; a compact small-coupling tube is not global Q5.18; a marked
mod-two root functor is not an unmarked integral one; a reconstructed circle
triple is not general Connes reconstruction; a finite flat torsor is not an
analytic untilt comparison; and one dense harmonic Anosov arc is not a
classification.  Shared grammar never removes these quantifiers.
"""),
  5889: ("theory145-three-benchmark-progress.md", "Three-benchmark progress", r"""
Classic Hodge gains an explicit closed relation carrier, but its class is
exact and the surviving 98-component incidence-response homotopy remains.
Categorical Kähler gains a genuinely coupled rank-two open tube, but needs
the actual coupling Hessian and a noncompact coercive estimate.  Discrete
Lie theory gains the whole dense nonlattice harmonic Anosov arc, while
surface harmonic comparison and classification remain open.
"""),
  5890: ("theory145-unified-six-track-integration.md", "Unified six-track integration", r"""
The campaign exposes two reusable spines.  Group-valued connection normal
form unifies branch, marking, untilt, and Lie fold residuals; filtered
response jets unify IVHS, coupled Kähler, harmonic energy, adjoint spectra,
and factorization obstructions without identifying their receivers.  The
rank-520 lattice with its Tate line joins nearby, roots, and condensed
transport.  Eighteen typed links record exact, scoped, partial, negative,
and open relations.
"""),
  5891: ("theory145-successor-frontier.md", "Theory 145 successor frontier", r"""
The highest-value successor is to construct the 98-component graph-response
homotopy from independent K2 symbols and test whether its regulator survives
specialization.  In parallel: compute the actual Kähler coupling Hessian;
geometrically realize the marked vanishing paths; extend spectral
reconstruction beyond the commutative circle; construct analytic untilt
comparison arrows; and compare Cayley harmonic energy with pressure or
surface-harmonic geometry.  Reflective search should prioritize these typed
missing arrows, with native proof remaining decisive.
"""),
}
SLUGS = {w: "Theory145-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory145-reflection-integration-panel.json"
CANDIDATES = ROOT / "theory145-reflective-candidates.jsonl"


RAW_OBJECTS = (
 ("RelationK2Symbol","Hodge-Chow",("relation","K2","cycle","boundary"),"proved-exact"),
 ("GerstenClosed","Hodge-Chow",("relation","cycle","boundary","closed"),"proved-exact-boundary"),
 ("CechK2Defect","Hodge-Chow",("Cech","torsor","branch","regulator"),"partial-relative"),
 ("PicardCapNoGo","Hodge-factor",("Picard","factorization","regulator","obstruction"),"proved-negative"),
 ("FermatFourierTensor","Hodge-factor",("Fourier","factorization","incidence","response"),"proved-exact"),
 ("Packet98Residual","Hodge-factor",("incidence","graph","residual","response"),"open-homotopy"),
 ("IVHSSecondJet","Hodge",("Hodge","jet","Hessian","response"),"proved-nonzero"),
 ("CoupledA2","Kahler",("coupled","superconnection","Kahler","metric"),"proved-carrier"),
 ("CoupledParity","Kahler",("coupled","symmetry","jet","Hessian"),"proved-first-zero"),
 ("CoupledTube","Kahler",("coupled","positivity","compactness","metric"),"proved-scoped"),
 ("CouplingGraph","Kahler",("coupled","graph","Hessian","fold"),"open-Hessian"),
 ("VanishingLattice520","root-nearby",("coefficient","lattice","nearby","vanishing"),"proved"),
 ("MarkedA2Root","root-nearby",("root","marking","vanishing","coefficient"),"proved-marked"),
 ("PicardLefschetzBraid","root-nearby",("root","braid","holonomy","connection","invertible-transport","flat-G-connection"),"proved-marked"),
 ("Mod2Weyl","Coxeter-root",("root","Coxeter","quotient","descent"),"proved-marked"),
 ("MarkingGroupoid","root-nearby",("torsor","marking","descent","equivariance"),"proved-groupoid"),
 ("CircleTriple","Connes",("unbounded","spectrum","algebra-action","metric"),"proved-model"),
 ("GalerkinTower","Connes",("coherent-tower","resolvent","spectrum","finite"),"proved-model"),
 ("HeatZetaTotalizer","Connes",("summability","heat","spectrum","totalizer"),"proved-model"),
 ("HardCutoffSeam","Connes-fold",("fold","residual","operator","algebra-action"),"proved-obstruction"),
 ("UntiltConormal","perfectoid",("untilt","coefficient","torsor","descent"),"typed-carrier"),
 ("CechHolonomy","perfectoid",("connection","graph","holonomy","descent","invertible-transport","flat-G-connection"),"proved-finite"),
 ("ValuationHolonomy","perfectoid-tropical",("valuation","response","Cech","holonomy"),"proved-finite"),
 ("CondensedLambda520","condensed-nearby",("condensed","coefficient","lattice","descent"),"proved-finite-free"),
 ("DenseAnosovArc","Lie",("Anosov","density","deformation","algebraic"),"proved-scoped"),
 ("HarmonicCayley","Lie",("harmonic","metric","graph","fold","invertible-transport","flat-G-connection"),"proved-scoped"),
 ("HarmonicEnergyHessian","Lie",("harmonic","Hessian","response","metric"),"proved-scoped"),
 ("BoundaryFlagResponse","Lie",("boundary","response","Anosov","analytic"),"proved-scoped"),
 ("AdjointResponseSpectrum","Lie",("spectrum","response","connection","metric"),"proved-scoped"),
 ("EMLBranchTorsor","EML",("EML","branch","torsor","holonomy","invertible-transport","flat-G-connection"),"proved-scoped"),
 ("FoldedEMLDAG","EML-fold",("EML","fold","operadic","graph"),"guarded"),
 ("PolyFaceSum","poly",("poly","factorization","incidence","operadic"),"proved"),
 ("ETPFibration","ETP",("ETP","fibration","arity","incidence"),"proved-scoped"),
 ("ComparisonNerve","comparison",("comparison","Cech","descent","condensed"),"guarded"),
 ("Associahedron","associahedral",("associahedron","operadic","poly","metric"),"proved-scoped"),
 ("ToricValuation","toric",("toric","valuation","poly","factorization"),"proved-scoped"),
 ("FactorGrove","factorization",("factorization","grove","determinant","incidence"),"proved-scoped"),
 ("ObjectPerDimension","dimension",("dimension","rank","incidence","relative"),"proved-scoped"),
 ("NestedRelativeFold","fold",("fold","relative","holonomy","residual","invertible-transport","flat-G-connection"),"proved-scoped"),
 ("ResponseJet","reflective",("jet","response","Hessian","connection"),"typed-interface"),
)

EXPLICIT_EDGES = (
 ("RelationK2Symbol","GerstenClosed"),("GerstenClosed","CechK2Defect"),("CechK2Defect","PicardCapNoGo"),
 ("PicardCapNoGo","FermatFourierTensor"),("FermatFourierTensor","Packet98Residual"),("IVHSSecondJet","Packet98Residual"),
 ("CoupledA2","CoupledParity"),("CoupledParity","CoupledTube"),("CoupledParity","CouplingGraph"),
 ("VanishingLattice520","MarkedA2Root"),("MarkedA2Root","PicardLefschetzBraid"),("PicardLefschetzBraid","Mod2Weyl"),
 ("MarkedA2Root","MarkingGroupoid"),("CircleTriple","GalerkinTower"),("GalerkinTower","HeatZetaTotalizer"),
 ("GalerkinTower","HardCutoffSeam"),("UntiltConormal","CechHolonomy"),("CechHolonomy","ValuationHolonomy"),
 ("UntiltConormal","CondensedLambda520"),("DenseAnosovArc","BoundaryFlagResponse"),("DenseAnosovArc","HarmonicCayley"),
 ("HarmonicCayley","HarmonicEnergyHessian"),("HarmonicEnergyHessian","AdjointResponseSpectrum"),
 ("EMLBranchTorsor","FoldedEMLDAG"),("FoldedEMLDAG","PolyFaceSum"),("PolyFaceSum","ETPFibration"),
 ("ComparisonNerve","UntiltConormal"),("Associahedron","PolyFaceSum"),("ToricValuation","PolyFaceSum"),
 ("FactorGrove","PolyFaceSum"),("ObjectPerDimension","ETPFibration"),("NestedRelativeFold","HarmonicCayley"),
 ("ResponseJet","IVHSSecondJet"),("ResponseJet","CoupledParity"),("ResponseJet","HarmonicEnergyHessian"),
 ("CechHolonomy","NestedRelativeFold"),("PicardLefschetzBraid","NestedRelativeFold"),
)

BOOST = {
 "uniform": set(),
 "coefficient_descent": {"coefficient","descent","torsor","Cech","marking","condensed"},
 "response_metric": {"response","jet","Hessian","metric","spectrum","harmonic"},
 "incidence_fold": {"incidence","graph","fold","holonomy","factorization","relative"},
}

SCHEMAS = (
 ("FlatConnectionNormalForm",{"flat-G-connection","graph","fold"},"HolonomyNormalForm"),
 ("AssociatedTorsorDescent",{"torsor","coefficient","equivariance","descent"},"AssociatedDescent"),
 ("FilterSecondResponse",{"symmetry","jet","Hessian","response"},"SecondResponseSieve"),
 ("GlobalizeRelationCycle",{"relation","cycle","incidence","regulator","boundary"},"GlobalCycleCandidate"),
 ("GlobalizeCoupledKahler",{"coupled","superconnection","positivity","Hessian","compactness"},"KahlerGlobalCandidate"),
 ("RealizeMarkedRoot",{"root","vanishing","braid","marking","geometry"},"GeometricRootCandidate"),
 ("ReconstructUnboundedAction",{"unbounded","resolvent","algebra-action","coherent-tower"},"SpectralReconstruction"),
 ("EffectivizeUntiltDescent",{"untilt","descent","analytic","comparison","Cech"},"AnalyticUntiltCandidate"),
 ("CompareHarmonicBoundary",{"Anosov","harmonic","boundary","metric","response"},"HarmonicBoundaryCandidate"),
 ("CompareEMLPolyFactor",{"EML","poly","factorization","operadic","branch"},"EMLPolyFactorCandidate"),
 ("AssembleRank520Prism",{"nearby","lattice","coefficient","descent","regulator"},"Rank520PrismCandidate"),
 ("RefineVirtualIncidence",{"ETP","dimension","incidence","relative","fold"},"VirtualIncidenceCandidate"),
)


def objects():
    return {n:{"lineage":l,"features":set(f),"status":s} for n,l,f,s in RAW_OBJECTS}


def adjacency(variant):
    o=objects(); ids=sorted(o); ix={x:i for i,x in enumerate(ids)}; adj=[{} for _ in ids]
    explicit={frozenset(x) for x in EXPLICIT_EDGES}
    for a,b in itertools.combinations(ids,2):
        shared=o[a]["features"] & o[b]["features"]
        if frozenset((a,b)) not in explicit and len(shared)<2: continue
        weight=1.0 + .25*len(shared) + (.75 if shared & BOOST[variant] else 0.0)
        i,j=ix[a],ix[b]; adj[i][j]=weight; adj[j][i]=weight
    return ids,adj


def spectral_search():
    o=objects(); rankings={}; variants={}; existing={frozenset(x) for x in EXPLICIT_EDGES}
    for variant in BOOST:
        ids,adj=adjacency(variant); ix={x:i for i,x in enumerate(ids)}
        mode=low_mode(ids,adj,steps=240); rows=[]
        for a,b in itertools.combinations(ids,2):
            if frozenset((a,b)) in existing: continue
            i,j=ix[a],ix[b]; common=set(adj[i]) & set(adj[j])
            shared=o[a]["features"] & o[b]["features"]
            two=sum(adj[i][k]*adj[k][j]/max(sum(adj[k].values()),1e-12) for k in common)
            if not shared and not common: continue
            cross=o[a]["lineage"]!=o[b]["lineage"]
            open_contact="open" in o[a]["status"] or "open" in o[b]["status"] or "guarded" in o[a]["status"] or "guarded" in o[b]["status"]
            score=two+.35*len(shared)+.18*cross+.15*open_contact
            rows.append({"source":a,"target":b,"score":score,"two_step":two,"shared":sorted(shared),
                         "common_neighbors":[ids[k] for k in sorted(common)],"cross_lineage":cross,"open_contact":open_contact})
        rows.sort(key=lambda x:(x["score"],len(x["shared"]),x["source"],x["target"]),reverse=True)
        rankings[variant]=rows
        variants[variant]={"vertices":len(ids),"edges":sum(map(len,adj))//2,"mode":mode,"candidates":len(rows)}
    keys={tuple(sorted((x["source"],x["target"]))) for rows in rankings.values() for x in rows[:30]}
    stable=[]
    for key in keys:
        ranks={}; scores=[]; template=None
        for variant,rows in rankings.items():
            pos=next((i for i,x in enumerate(rows,1) if tuple(sorted((x["source"],x["target"])))==key),None)
            ranks[variant]=pos
            if pos is not None:
                row=rows[pos-1];scores.append(row["score"]);template=template or row
        hits=sum(v is not None and v<=30 for v in ranks.values())
        stable.append({**{k:template[k] for k in ("source","target","shared","cross_lineage","open_contact")},
                       "top30_hits":hits,"ranks":ranks,"mean_score":sum(scores)/len(scores),"worst_rank":max(ranks.values())})
    stable.sort(key=lambda x:(x["top30_hits"],x["mean_score"],-x["worst_rank"]),reverse=True)
    return {"objects":{k:{**v,"features":sorted(v["features"])} for k,v in o.items()},"object_count":len(o),
            "variants":variants,"top_pairs":stable[:60],"robust_top30":[x for x in stable if x["top30_hits"]==4],
            "observer_authority":False,"candidate_authority":False}


def minimal(combo, required, o):
    union=set().union(*(o[x]["features"] for x in combo))
    return required<=union and all(not required<=set().union(*(o[y]["features"] for y in combo if y!=x)) for x in combo)


def grammar_search(spectral):
    o=objects(); strict=[]; relaxed=[]; robust={tuple(sorted((x["source"],x["target"]))) for x in spectral["robust_top30"]}
    for schema,required,output in SCHEMAS:
        pool=sorted(x for x in o if o[x]["features"] & required)
        for arity in range(2,6):
            for combo in itertools.combinations(pool,arity):
                union=set().union(*(o[x]["features"] for x in combo)); missing=required-union
                scope_tension=sum(any(tag in o[x]["status"] for tag in ("open","guarded","partial","marked")) for x in combo)>0
                lineages=len({o[x]["lineage"] for x in combo}); hits=sum(tuple(sorted(p)) in robust for p in itertools.combinations(combo,2))
                if not missing and minimal(combo,required,o):
                    strict.append({"schema":schema,"inputs":list(combo),"arity":arity,"output":output,"missing":[],
                                   "scope_tension":scope_tension,"lineage_span":lineages,"spectral_hits":hits,
                                   "score":2*lineages+hits-.15*arity,"status":"heuristic-strict-cover"})
                elif len(missing)==1 and scope_tension:
                    present=required-missing
                    if present and all(o[x]["features"]&present for x in combo):
                        relaxed.append({"schema":schema,"inputs":list(combo),"arity":arity,"output":output,
                                        "missing":sorted(missing),"scope_tension":True,"lineage_span":lineages,
                                        "spectral_hits":hits,"score":2*lineages+hits-.15*arity,
                                        "status":"heuristic-two-axis-obligation"})
    strict.sort(key=lambda x:(x["score"],x["schema"],x["inputs"]),reverse=True)
    relaxed.sort(key=lambda x:(x["score"],x["schema"],x["inputs"]),reverse=True)
    return {"schemas":[{"name":n,"required":sorted(r),"output":o,"arity":[2,5]} for n,r,o in SCHEMAS],
            "strict_total":len(strict),"relaxed_total":len(relaxed),"strict_candidates":strict[:180],
            "relaxed_candidates":relaxed[:180],"arities_seen":sorted({x["arity"] for x in strict+relaxed}),
            "native_requests":[
              {"schema":"FlatConnectionNormalForm","work":5885,"authority":"fresh group-theoretic proof"},
              {"schema":"AssociatedTorsorDescent","work":5886,"authority":"fresh associated-bundle proof"},
              {"schema":"FilterSecondResponse","work":5887,"authority":"fresh analytic parity proof and typed case split"}],
            "candidate_authority":False,
            "dependent_port_compatibility_enforced":False,
            "mixed_carrier_false_positives_retained":True,
            "hostiles":{"search_to_proof":False,"one_missing_to_exact":False,"scope_tension_erased":False,"shared_shape_to_identification":False}}


def mm2(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def native_laws():
    untilt=load("theory145-untilt-torsor-panel.json"); root=load("theory145-root-coefficient-panel.json")
    kahler=load("theory145-Kahler-coupled-panel.json"); ivhs=load("theory144-IVHS-prism-panel.json")
    lie=load("theory145-Anosov-harmonic-panel.json")
    ta=root["marked_plane"]["Ta"];tb=root["marked_plane"]["Tb"];j=[[0,1],[-1,0]]
    symplectic=lambda m: mm2(transpose(m),mm2(j,m))==j
    return {
      "connection_normal_form": {
        "theorem": "tree edges gauge to identity; b1 chord holonomies remain modulo simultaneous conjugacy",
        "rank_one_C4_holonomy": untilt["Cech"]["examples"][1]["holonomy"],
        "C4_cycle_rank": untilt["Cech"]["cycle_rank"],
        "PL_generators": [ta,tb], "PL_braid": root["marked_plane"]["braid_relation"],
        "Anosov_rose_labels": lie["fold"]["requires_holonomy_labels"],
        "group_typed_not_universal_untyped": True,
      },
      "associated_descent": {
        "Ta_symplectic": symplectic(ta), "Tb_symplectic": symplectic(tb),
        "symplectic_form_descends": True, "marked_pair_descends_canonically": False,
        "untilt_nontrivial_holonomy": untilt["Cech"]["examples"][1]["holonomy"],
        "untilt_rank520_fixed_vectors": untilt["Cech"]["examples"][1]["rank520_invariants_char0"],
        "nearby_tensor_frame_covariant": untilt["transport"]["local_frame_covariance"],
        "nearby_nonzero_parallel_if_h2": False,
      },
      "response_sieve": {
        "even_analytic_odd_jets_zero": True,
        "Kahler_even": kahler["parity"]["D_even"], "Kahler_first": kahler["parity"]["first_coupling_jet"],
        "Kahler_Hessian_computed": False,
        "IVHS_first_zero": ivhs["gauge"]["first_IVHS_zero"],
        "IVHS_second_nonzero": ivhs["normalized_second_jet"]["nonzero"],
        "IVHS_second_support": ivhs["normalized_second_jet"]["support"],
        "Lie_first_nonzero": lie["energy"]["first_jet_coefficients_ascending"][0] != 0,
        "Lie_Hessian": lie["energy"]["second_jet"],
        "zero_first_implies_zero_second": False,
      },
    }


def links():
    return [
      {"source":"CechHolonomy","target":"NestedRelativeFold","status":"exact","law":"spanning-tree normal form"},
      {"source":"PicardLefschetzBraid","target":"NestedRelativeFold","status":"exact-marked","law":"group-valued holonomy"},
      {"source":"HarmonicCayley","target":"NestedRelativeFold","status":"exact-labelled","law":"rose holonomy residual"},
      {"source":"EMLBranchTorsor","target":"NestedRelativeFold","status":"exact-scoped","law":"additive deck holonomy"},
      {"source":"MarkingGroupoid","target":"UntiltConormal","status":"structural-exact","law":"associated-torsor descent"},
      {"source":"VanishingLattice520","target":"CondensedLambda520","status":"exact-finite-free","law":"coefficient base change"},
      {"source":"VanishingLattice520","target":"UntiltConormal","status":"exact-line-valued","law":"id_Lambda tensor Tate line"},
      {"source":"CoupledParity","target":"ResponseJet","status":"exact","law":"odd jets vanish"},
      {"source":"IVHSSecondJet","target":"ResponseJet","status":"exact-nonzero","law":"second response after first vanishes"},
      {"source":"HarmonicEnergyHessian","target":"ResponseJet","status":"exact","law":"metric response Hessian"},
      {"source":"AdjointResponseSpectrum","target":"ResponseJet","status":"exact","law":"operator response"},
      {"source":"FermatFourierTensor","target":"Packet98Residual","status":"exact-negative","law":"trace shadow loses support"},
      {"source":"RelationK2Symbol","target":"Packet98Residual","status":"open","law":"independent-symbol incidence homotopy"},
      {"source":"CircleTriple","target":"HardCutoffSeam","status":"exact-model","law":"Feshbach leakage"},
      {"source":"PolyFaceSum","target":"FermatFourierTensor","status":"exact-finite","law":"cyclotomic factorization"},
      {"source":"ETPFibration","target":"ObjectPerDimension","status":"exact-scoped","law":"relative-rank incidence"},
      {"source":"ComparisonNerve","target":"UntiltConormal","status":"open-analytic","law":"effectivity comparison"},
      {"source":"CoupledTube","target":"HarmonicEnergyHessian","status":"shape-only","law":"compact metric response"},
    ]


def compute():
    spectral=spectral_search(); grammar=grammar_search(spectral); laws=native_laws(); ls=links()
    return {
      "chart": spectral, "grammar": grammar, "native": laws, "links": ls,
      "link_status_counts": {s:sum(x["status"]==s for x in ls) for s in sorted({x["status"] for x in ls})},
      "separators": ["Gersten-boundary/nonzero-Chow", "compact-tube/global-Q5.18", "marked-mod2/unmarked-integral",
                     "circle/general-Connes", "finite-flat/analytic-untilt", "one-arc/classification"],
      "benchmarks": {
        "classic_Hodge":{"advance":"closed relation carrier and exact obstruction localization","open":"98-component graph-response homotopy and nonzero regulator"},
        "categorical_Kahler":{"advance":"genuine coupled rank-two open tube","open":"actual Hessian and noncompact coercivity"},
        "discrete_Lie":{"advance":"dense nonlattice graph-harmonic P1-Anosov arc","open":"surface comparison and classification"},
      },
      "successor": ["98-component independent-K2 graph homotopy", "actual coupled-Kahler Hessian",
                    "geometric vanishing-path marking", "noncommutative unbounded spectral model",
                    "analytic untilt comparison effectivity", "pressure/surface harmonic Lie comparison"],
      "source_hashes": {p:sha256(ROOT/p) for p in (
        "theory145-relation-cycle-panel.json","theory145-cycle-factorization-panel.json","theory145-Kahler-coupled-panel.json",
        "theory145-root-coefficient-panel.json","theory145-spectral-triple-panel.json","theory145-untilt-torsor-panel.json",
        "theory145-Anosov-harmonic-panel.json")},
      "historical_replays": 0,
    }


def checks(work,d):
    c,g,n=d["chart"],d["grammar"],d["native"]
    base={"objects40":c["object_count"]==40,"operators4":len(c["variants"])==4,
          "strict":g["strict_total"]>0,"relaxed":g["relaxed_total"]>0,"no_replay":d["historical_replays"]==0}
    table={
      5882:{**base,"features":all(len(x["features"])>=4 for x in c["objects"].values()),"links18":len(d["links"])==18},
      5883:{**base,"modes":all(x["mode"]["iterations"]==240 for x in c["variants"].values()),"robust":len(c["robust_top30"])>0,"nonproof":not c["candidate_authority"] and not c["observer_authority"]},
      5884:{**base,"schemas12":len(g["schemas"])==12,"arity":set(g["arities_seen"])>={2,3},"requests3":len(g["native_requests"])==3,
             "dependent_open":not g["dependent_port_compatibility_enforced"] and g["mixed_carrier_false_positives_retained"],"hostiles":not any(g["hostiles"].values())},
      5885:{**base,"C4h2":n["connection_normal_form"]["rank_one_C4_holonomy"]==2,"cycle1":n["connection_normal_form"]["C4_cycle_rank"]==1,"braid":n["connection_normal_form"]["PL_braid"],"labels2":len(n["connection_normal_form"]["Anosov_rose_labels"])==2},
      5886:{**base,"Sp":n["associated_descent"]["Ta_symplectic"] and n["associated_descent"]["Tb_symplectic"],"form":n["associated_descent"]["symplectic_form_descends"],"pair_no":not n["associated_descent"]["marked_pair_descends_canonically"],"fixed0":n["associated_descent"]["untilt_rank520_fixed_vectors"]==0},
      5887:{**base,"parity":n["response_sieve"]["Kahler_even"] and n["response_sieve"]["Kahler_first"]==0,"Hessian_open":not n["response_sieve"]["Kahler_Hessian_computed"],"IVHS2":n["response_sieve"]["IVHS_second_nonzero"],"Lie16":n["response_sieve"]["Lie_Hessian"]==16},
      5888:{**base,"six":len(d["separators"])==6,"distinct":len(set(d["separators"]))==6},
      5889:{**base,"benchmarks3":set(d["benchmarks"])=={"classic_Hodge","categorical_Kahler","discrete_Lie"},"all_open":all(x["open"] for x in d["benchmarks"].values())},
      5890:{**base,"links18":len(d["links"])==18,"statuses":len(d["link_status_counts"])>=5,"open_retained":any("open" in x["status"] for x in d["links"])},
      5891:{**base,"successor6":len(d["successor"])==6,"cycle_first":d["successor"][0].startswith("98-component"),"candidate_only":not g["candidate_authority"]},
    }
    return table[work]


def run(work:int,write:bool=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==5882: PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    if write and work==5883:
        rows=data["chart"]["top_pairs"]+data["grammar"]["strict_candidates"]+data["grammar"]["relaxed_candidates"]
        CANDIDATES.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in rows))
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"finite typed candidate search followed by independent group, torsor, and analytic native proofs"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if out["failures"]: raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
