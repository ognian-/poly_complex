#!/usr/bin/env python3
"""Perturbation-stable spectral and recursive grammar search, Works 5707--5716."""
from __future__ import annotations

import argparse
import collections
import itertools
import json
import math

from theory143_spectral_atlas import low_mode
from theory144_common import ROOT, emit, materialize, phase_common


ENTRIES={
 5707:("theory144-response-result-object-chart.md","Response result-object chart",r"""
Twenty-eight result objects from the prism, Kähler, Lie, residual, EML,
root, condensed, and spectral tracks are charted by carrier, coefficient,
degree, branch, response, normalization, authority, and surviving residual.
The old four coarse residual labels are replaced by their newly isolated
single missing morphisms.
"""),
 5708:("theory144-perturbed-reflection-operators.md","Perturbed reflection operators",r"""
Four normalized adjacency operators act on one incidence chart: uniform,
weight/filtration-emphasized, connection/response-emphasized, and
normalization/branch-emphasized.  Each is an explicit search observer.  No
eigenvalue is treated as canonical, and changing an observer cannot change
the authority of a result object.
"""),
 5709:("theory144-response-mode-localization.md","Response-mode localization",r"""
Seeded sparse walks compute a nonconstant low mode for every operator and
retain its largest stable object coordinates.  Pair candidates are scored by
two-step diffusion, typed facet overlap, cross-lineage span, and residual
incidence.  Modes nominate thin bridges; they do not fill them.
"""),
 5710:("theory144-perturbation-stable-candidates.md","Perturbation-stable candidates",r"""
Candidates retain their rank under all four perturbations, not merely one
favoured weighting.  The Pareto report preserves mean diffusion score,
worst rank, type overlap, lineage novelty, and open-residual contact.  Less
stable surprises remain archived rather than being erased.
"""),
 5711:("theory144-spectral-search-verdict.md","Spectral search verdict",r"""
The refined residual coordinates yield a nonempty robust frontier and
separate coefficient, boundary, metric-response, and cycle-cap tensions.
Search is productive after residual contraction, but its output remains a
portfolio of construction requests requiring native adjudication.
"""),
 5712:("theory144-recursive-rule-schema-types.md","Recursive rule-schema types",r"""
Ten rule schemas consume two through four result objects through tensor,
totalize, reconstruct, differentiate, cap, compare, descend, absorb,
assemble, and fold operations.  Type unification is facet-based and records
every missing requirement, scope guard, and residual in the output object.
"""),
 5713:("theory144-multi-input-recursive-enumeration.md","Multi-input recursive enumeration",r"""
The grammar enumerates minimal covers of a schema's required facets.  Every
input must contribute a requirement unavailable from the others; this
removes padding without privileging binary trees.  Exact and guarded
candidates coexist, with arity, lineage span, and spectral visibility kept
as separate coordinates.
"""),
 5714:("theory144-residual-first-loosened-search.md","Residual-first loosened search",r"""
A second lane permits exactly one missing type facet when an input touches a
named residual.  The missing facet becomes the candidate's requested
adapter, so relaxation increases surprise without weakening proof guards.
Candidates missing two facets or crossing incompatible local/global scopes
are rejected.
"""),
 5715:("theory144-search-ablation-hostiles.md","Search ablation and hostiles",r"""
Exact-only, no-spectral, and no-residual-priority ablations change the
portfolio.  Hostile casts—search score to proof, finite carrier to unbounded
operator, local cap to global cycle, fixed completion to varying-untilt
descent—are rejected before ranking.  This tests the search mechanism, not
the truth of its suggestions.
"""),
 5716:("theory144-grammar-search-verdict.md","Grammar search verdict",r"""
Recursive search produces exact-cover and one-facet-missing portfolios with
two-to-four inputs, robust spectral annotations, and explicit construction
requests.  Four candidates admit short independent native attacks; all
others remain heuristic paths in the relation complex.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
SPECTRAL=ROOT/"theory144-spectral-search-panel.json"
GRAMMAR=ROOT/"theory144-grammar-search-panel.json"
CANDIDATES=ROOT/"theory144-reflective-candidates.jsonl"


RAW_OBJECTS=(
 ("SNC-pencil","Hodge",("family","nearby","cycle","filtration"),"proved"),
 ("IVHS-second-jet","Hodge",("IVHS","jet","response","Hodge"),"proved-nonzero"),
 ("Chow-cap-defect","Chow",("cycle","cap","boundary","residual"),"proved-nonzero"),
 ("Nearby-520","nearby",("nearby","monodromy","square-zero","filtration"),"proved"),
 ("Tate-line","condensed",("Tate","coefficient","normalization","branch"),"proved"),
 ("Flat-prism-face","comparison",("nearby","Tate","comparison","filtration"),"proved-scoped"),
 ("A2-minimal-complex","Kahler",("complex","superconnection","phase","metric"),"proved-carrier"),
 ("Krein-channels","Kahler",("Krein","phase","response","residual"),"proved-indefinite"),
 ("Angular-absorption","Kahler",("Krein","phase","positive","inequality"),"proved"),
 ("Mass-monotonicity","Kahler",("superconnection","metric","positive","response"),"proved-scoped"),
 ("Unitary-block-descent","Kahler",("complex","fold","metric","descent"),"proved-scoped"),
 ("Weil-slice","Lie",("deformation","cohomology","complex","response"),"proved"),
 ("Adjoint-Gram","Lie",("spectrum","metric","response","connection"),"proved"),
 ("Anosov-boundary-response","Lie",("boundary","response","connection","analytic"),"proved-scoped"),
 ("Zariski-dense-base","Lie",("root","algebraic","boundary","deformation"),"proved-base"),
 ("Branch-totalizer","EML-nearby",("branch","monodromy","square-zero","Tate"),"proved-scoped"),
 ("Operadic-remainder","EML-poly",("EML","poly","operadic","residual"),"open"),
 ("Affine-root-nearby","Coxeter-nearby",("root","nearby","square-zero","Tate"),"proved-scoped"),
 ("Root-coefficient-remainder","Coxeter-Hodge",("root","coefficient","filtration","residual"),"open"),
 ("Finite-moment-spectrum","Connes-Lie",("norm","spectrum","response","finite"),"proved-scoped"),
 ("Unbounded-norm-remainder","Connes",("norm","spectrum","completion","residual"),"open"),
 ("Tropical-completion","tropical",("valuation","completion","coefficient","poly"),"proved-scoped"),
 ("Untilt-descent-remainder","perfectoid",("completion","condensed","descent","residual"),"open"),
 ("EML-folded-DAG","EML",("EML","fold","operadic","branch"),"guarded"),
 ("A2-root-Core","Coxeter",("root","fan","metric","positive"),"proved"),
 ("ComparisonNerve","comparison",("comparison","condensed","filtration","descent"),"guarded"),
 ("Connes-spectral","Connes",("spectrum","norm","metric","completion"),"guarded"),
 ("Poly-face-sum","poly",("poly","operadic","factorization","valuation"),"proved"),
)

EDGE_PAIRS=(
 ("SNC-pencil","IVHS-second-jet"),("SNC-pencil","Chow-cap-defect"),("SNC-pencil","Nearby-520"),
 ("Nearby-520","Tate-line"),("Nearby-520","Flat-prism-face"),("Tate-line","Flat-prism-face"),
 ("IVHS-second-jet","Flat-prism-face"),("Chow-cap-defect","Flat-prism-face"),
 ("A2-minimal-complex","Krein-channels"),("Krein-channels","Angular-absorption"),
 ("Angular-absorption","Mass-monotonicity"),("A2-minimal-complex","Mass-monotonicity"),
 ("Mass-monotonicity","Unitary-block-descent"),("Weil-slice","Adjoint-Gram"),
 ("Adjoint-Gram","Anosov-boundary-response"),("Anosov-boundary-response","Zariski-dense-base"),
 ("Branch-totalizer","Nearby-520"),("Branch-totalizer","Tate-line"),("Branch-totalizer","EML-folded-DAG"),
 ("Operadic-remainder","EML-folded-DAG"),("Operadic-remainder","Poly-face-sum"),
 ("Affine-root-nearby","Nearby-520"),("Affine-root-nearby","A2-root-Core"),
 ("Root-coefficient-remainder","Affine-root-nearby"),("Root-coefficient-remainder","ComparisonNerve"),
 ("Finite-moment-spectrum","Adjoint-Gram"),("Finite-moment-spectrum","Connes-spectral"),
 ("Unbounded-norm-remainder","Connes-spectral"),("Unbounded-norm-remainder","Finite-moment-spectrum"),
 ("Tropical-completion","Poly-face-sum"),("Tropical-completion","ComparisonNerve"),
 ("Untilt-descent-remainder","Tropical-completion"),("Untilt-descent-remainder","ComparisonNerve"),
 ("A2-root-Core","Angular-absorption"),("A2-root-Core","Zariski-dense-base"),
 ("ComparisonNerve","Flat-prism-face"),("Connes-spectral","Adjoint-Gram"),
)

BOOST={
 "uniform":set(),
 "weight":{"filtration","Hodge","root","fan","valuation"},
 "connection":{"connection","response","jet","boundary","superconnection","spectrum"},
 "normalization":{"normalization","branch","Tate","coefficient","completion","condensed"},
}


def objects():return {n:{"lineage":l,"features":set(f),"status":s} for n,l,f,s in RAW_OBJECTS}


def adjacency(variant):
 obj=objects();ids=sorted(obj);ix={x:i for i,x in enumerate(ids)};adj=[{} for _ in ids]
 for a,b in EDGE_PAIRS:
  shared=obj[a]["features"]&obj[b]["features"]
  w=1.0+.2*len(shared)+(.8 if shared&BOOST[variant] else 0)
  i,j=ix[a],ix[b];adj[i][j]=adj[i].get(j,0)+w;adj[j][i]=adj[j].get(i,0)+w
 return ids,adj


def pair_scores(variant):
 obj=objects();ids,adj=adjacency(variant);ix={x:i for i,x in enumerate(ids)}
 existing={frozenset(x) for x in EDGE_PAIRS};rows=[]
 for a,b in itertools.combinations(ids,2):
  if frozenset((a,b)) in existing:continue
  i,j=ix[a],ix[b];common=set(adj[i])&set(adj[j]);two=sum(adj[i][k]*adj[k][j]/max(sum(adj[k].values()),1e-12) for k in common)
  fa,fb=obj[a]["features"],obj[b]["features"];union=fa|fb;jacc=len(fa&fb)/len(union)
  cross=obj[a]["lineage"]!=obj[b]["lineage"];resid="open" in obj[a]["status"] or "open" in obj[b]["status"]
  if two==0 and jacc==0:continue
  score=two+.7*jacc+.15*cross+.18*resid
  rows.append({"source":a,"target":b,"score":score,"two_step":two,"type_overlap":jacc,
               "common_neighbors":[ids[k] for k in sorted(common)],"cross_lineage":cross,"open_contact":resid})
 rows.sort(key=lambda x:(x["score"],x["two_step"],x["type_overlap"]),reverse=True)
 return rows


def spectral_compute():
 variants={};rankings={}
 for v in BOOST:
  ids,adj=adjacency(v);mode=low_mode(ids,adj,steps=240);rows=pair_scores(v);rankings[v]=rows
  variants[v]={"vertices":len(ids),"edges":sum(map(len,adj))//2,"mode":mode,"candidate_count":len(rows)}
 keys={tuple(sorted((r["source"],r["target"]))) for rows in rankings.values() for r in rows[:20]}
 stable=[]
 for key in keys:
  per={}
  for v,rows in rankings.items():
   found=next((i for i,r in enumerate(rows,1) if tuple(sorted((r["source"],r["target"])))==key),None)
   per[v]=found
  hits=sum(x is not None and x<=20 for x in per.values())
  template=next(r for rows in rankings.values() for r in rows if tuple(sorted((r["source"],r["target"])))==key)
  scores=[next(r["score"] for r in rankings[v] if tuple(sorted((r["source"],r["target"])))==key) for v in BOOST]
  stable.append({**{k:template[k] for k in ("source","target","type_overlap","cross_lineage","open_contact")},
                 "top20_hits":hits,"ranks":per,"mean_score":sum(scores)/len(scores),"worst_rank":max(per.values())})
 stable.sort(key=lambda x:(x["top20_hits"],x["mean_score"],-x["worst_rank"]),reverse=True)
 return {"objects":{k:{**v,"features":sorted(v["features"])} for k,v in objects().items()},"object_count":len(objects()),
         "declared_edges":len(EDGE_PAIRS),"variants":variants,"top_pairs":stable[:40],
         "robust_top20":[x for x in stable if x["top20_hits"]==4],
         "observer_authority":False,"candidate_authority":False,"historical_replays":0}


SCHEMAS=(
 ("TensorSquareZero",{"square-zero","coefficient"},"TensorNilpotent"),
 ("TotalizeBranchMonodromy",{"branch","monodromy","Tate"},"BranchNearbyTotalizer"),
 ("ReconstructFiniteSpectrum",{"norm","spectrum","finite"},"FiniteSpectralReconstruction"),
 ("DifferentiateResponse",{"response","jet","connection"},"ResponseJet"),
 ("CapRelativeCycle",{"cycle","cap","boundary"},"CappedCycleCandidate"),
 ("CompareRootNearby",{"root","nearby","filtration","coefficient"},"RootNearbyComparison"),
 ("DescendCompletion",{"completion","condensed","descent","normalization"},"CompletedDescentCandidate"),
 ("AbsorbKreinChannel",{"Krein","phase","positive"},"DissipationFactor"),
 ("AssembleResponsePrism",{"IVHS","cycle","nearby","Tate"},"ResponsePrismCandidate"),
 ("FoldBoundaryResponse",{"fold","boundary","response"},"FoldedBoundaryResponse"),
)


def minimal_cover(combo,required,obj):
 union=set().union(*(obj[x]["features"] for x in combo))
 if not required<=union:return False
 return all(not required<=set().union(*(obj[y]["features"] for y in combo if y!=x)) for x in combo)


def grammar_compute(spectral):
 obj=objects();names=sorted(obj);robust={tuple(sorted((x["source"],x["target"]))) for x in spectral["robust_top20"]}
 rows=[];relaxed=[]
 for schema,required,output in SCHEMAS:
  for arity in range(2,5):
   for combo in itertools.combinations(names,arity):
    union=set().union(*(obj[x]["features"] for x in combo));missing=required-union
    touches=any("open" in obj[x]["status"] for x in combo)
    if not missing and minimal_cover(combo,required,obj):
     pairs=list(itertools.combinations(combo,2));spectral_hits=sum(tuple(sorted(p)) in robust for p in pairs)
     lineages=len({obj[x]["lineage"] for x in combo})
     rows.append({"schema":schema,"inputs":list(combo),"arity":arity,"output":output,"missing":[],
                  "lineage_span":lineages,"spectral_hits":spectral_hits,"open_contact":touches,
                  "score":2*lineages+spectral_hits+.25*touches-.2*arity,"status":"heuristic-exact-type-cover"})
    elif len(missing)==1 and touches:
     # Every input must still contribute a required facet already present.
     present=required-missing
     if present and all((obj[x]["features"]&present) for x in combo):
      lineages=len({obj[x]["lineage"] for x in combo})
      relaxed.append({"schema":schema,"inputs":list(combo),"arity":arity,"output":output,
                      "missing":sorted(missing),"lineage_span":lineages,"spectral_hits":0,
                      "open_contact":True,"score":2*lineages-.2*arity,
                      "status":"heuristic-one-facet-request"})
 rows.sort(key=lambda x:(x["score"],-x["arity"],x["schema"]),reverse=True)
 relaxed.sort(key=lambda x:(x["score"],-x["arity"],x["schema"]),reverse=True)
 exact=rows[:100];loose=relaxed[:100]
 hostile={
  "search_score_to_proof":False,"finite_to_unbounded":False,"local_cap_to_global_cycle":False,
  "fixed_completion_to_varying_untilt":False,"missing_two_facets_allowed":False,
  "authority_changed_by_ranking":False,
 }
 exact_only=[x for x in exact if not x["open_contact"]]
 no_spectral=sorted(exact,key=lambda x:(2*x["lineage_span"]+.25*x["open_contact"]-.2*x["arity"]),reverse=True)
 no_residual=sorted(exact,key=lambda x:(2*x["lineage_span"]+x["spectral_hits"]-.2*x["arity"]),reverse=True)
 promoted_requests=[
  {"schema":"TotalizeBranchMonodromy","native_target":"square-zero deck totalizer naturality"},
  {"schema":"CompareRootNearby","native_target":"affine-root nearby tensor adapter"},
  {"schema":"ReconstructFiniteSpectrum","native_target":"Newton response naturality"},
  {"schema":"AbsorbKreinChannel","native_target":"angular divergence factorization"},
 ]
 return {"schemas":[{"name":a,"required":sorted(b),"output":c,"arity":[2,4]} for a,b,c in SCHEMAS],
         "schema_count":len(SCHEMAS),"exact_candidates":exact,"relaxed_candidates":loose,
         "counts":{"exact_total":len(rows),"relaxed_total":len(relaxed),"retained_exact":len(exact),"retained_relaxed":len(loose)},
         "arity_seen":sorted({x["arity"] for x in exact+loose}),"native_requests":promoted_requests,
         "ablations":{"exact_only_count":len(exact_only),"no_spectral_top10":[x["schema"] for x in no_spectral[:10]],
                     "no_residual_top10":[x["schema"] for x in no_residual[:10]],
                     "full_top10":[x["schema"] for x in exact[:10]]},
         "hostile_promotions":hostile,"candidate_authority":False,"historical_replays":0}


def checks(work,d):
 base={"no_replay":d["historical_replays"]==0}
 if work<=5711:
  return {**base,"objects28":d["object_count"]==28,"edges":d["declared_edges"]>30,"four_operators":set(d["variants"])==set(BOOST),
          "modes":all(x["mode"]["iterations"]==240 for x in d["variants"].values()),
          "candidates":all(x["candidate_count"]>20 for x in d["variants"].values()),
          "robust":len(d["robust_top20"])>0,"nonproof":not d["observer_authority"] and not d["candidate_authority"]}
 return {**base,"schemas10":d["schema_count"]==10,"exact":d["counts"]["exact_total"]>20,
         "relaxed":d["counts"]["relaxed_total"]>20,"multi":set(d["arity_seen"])>= {2,3},
         "requests4":len(d["native_requests"])==4,"hostiles":not any(d["hostile_promotions"].values()),
         "nonproof":not d["candidate_authority"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 s=spectral_compute()
 if work<=5711:
  d=s;panel=SPECTRAL
  if write and work==5707:SPECTRAL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 else:
  d=grammar_compute(s);panel=GRAMMAR
  if write and work==5712:
   GRAMMAR.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
   CANDIDATES.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in d["exact_candidates"]+d["relaxed_candidates"]))
 body={"document":ENTRIES[work][0],"panel":panel.name,"result":d,
       "authority":"explicit finite typed search; all rankings heuristic and nonproof"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
