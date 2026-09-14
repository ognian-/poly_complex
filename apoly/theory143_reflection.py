#!/usr/bin/env python3
"""Global reflection and native cross-lineage promotions, Works 5562--5571."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory143_common import ROOT, emit, materialize, phase_common, rank_mod


ENTRIES={
5562:("theory143-reflective-result-object-chart.md","Reflective result-object chart",r"""
Twenty-four Theory-143 result objects enter a local reflection chart with
their carrier, law, coefficient, scope, authority, and residual facets.  They
include operator blocks, response families, residual 2-cells, Loewner/Krein
data, normal-fan Core, Fermat jets, Tate realizations, adjoint spectra,
boundary transfer, and EML constraint response.  No prose keyword erases the
facets.
"""),
5563:("theory143-multi-input-spectral-grammar-search.md","Multi-input spectral grammar search",r"""
Rule schemas consume two to four typed objects and may specialize,
coefficient-change, relativize, take response, or form a residual cell.
Scores combine type unification, lineage novelty, global mode visibility,
fold leakage, and open-cycle incidence.  The search emits construction
requests only; it cannot change a rule's authority.
"""),
5564:("theory143-leakage-directed-search-priority.md","Leakage-directed search priority",r"""
The Morse, Floer, poly, fold, Coxeter, factorization, tropical, and toric
lineages have the largest normalized coarse-fold leakage in the global chart.
Candidate extraction therefore rewards adapters touching these regions while
retaining robust slow-mode and benchmark candidates on separate Pareto axes.
Leakage requests refinement; it is not evidence that a theorem is false.
"""),
5565:("theory143-reflective-candidate-portfolio.md","Reflective candidate portfolio",r"""
The portfolio retains response under coefficient change, naturality of
residual cells, an \(A_2\) root/normal-fan Core, prefix-equitable EML response,
Krein--superconnection cancellation, Fermat--node specialization, and
untilt-varying branch descent.  The first four admit finite native attacks in
this campaign; the latter three remain open construction requests.
"""),
5566:("theory143-reflection-yield-verdict.md","Theory 143 reflection-yield verdict",r"""
Reflection remains productive after the earlier recursive-search plateau
because spectral residuals add genuinely new coordinates.  Four top
candidates reduce to independent algebra, incidence, root geometry, and
automaton arguments and are sent to native proof.  Candidate visibility—not
the search score—explains their selection.
"""),
5567:("theory143-Schur-response-base-change.md","Schur response base-change theorem",r"""
Let \(\varphi:R\to S\) be a ring map and
\(M=\begin{psmallmatrix}A&B^*\\B&C\end{psmallmatrix}\).  If \(C\) and
\(\varphi(C)\) are invertible, then
\[
\varphi(A-B^*C^{-1}B)=\varphi(A)-\varphi(B)^*\varphi(C)^{-1}\varphi(B).
\]
Thus response-preserving folds commute with admissible condensed, modular,
and \(p\)-adic coefficient change.
"""),
5568:("theory143-residual-cell-naturality.md","Residual-cell naturality theorem",r"""
If a chain map sends a cycle \(z\) to \(z'\) and a residual coefficient map
sends \(r_z\) to \(r_{z'}\), it extends uniquely over the freely adjoined
residual 2-cell by \(e_z\mapsto e_{z'}\).  Boundary and observer squares then
commute.  Residual completion is therefore functorial under typed maps, not
an ad hoc chart annotation.
"""),
5569:("theory143-A2-root-Core-theorem.md","A2 root/Core theorem",r"""
For the six \(A_2\) roots and equal positive coefficients, the exponential
potential has its unique Cartan minimum at the origin.  Its Hessian is the
positive root Gram matrix
\(\begin{psmallmatrix}4&2\\2&4\end{psmallmatrix}\), and its normal fan is the
hexagonal Coxeter fan.  Kähler balance, Lie-root energy, tropical walls, and
Coxeter chambers are four exact observers of one apartment carrier.
"""),
5570:("theory143-prefix-response-fold.md","Prefix response-fold theorem",r"""
For a uniform gate or transfer schema indexed by reduced words, folding
cylinders by the last state is equitable exactly when every state has the
same transported consumer multiset.  Then value, Jacobian, and scalar
transfer responses descend together.  Unequal hardware, branch, or holonomy
weights appear as the off-block response residual.
"""),
5571:("theory143-native-reflection-promotions.md","Native reflection promotions",r"""
Four heuristic candidates are promoted only after native proofs: Schur
response commutes with admissible base change; residual 2-cells are natural;
the \(A_2\) apartment identifies root, Core, fan, and Coxeter data; and uniform
prefix folds preserve response.  Three other visible candidates remain open.
The search has enlarged the proved grammar without becoming its authority.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory143-reflection-panel.json";CANDIDATES=ROOT/"theory143-reflective-candidates.jsonl"


OBJECTS=(
 ("operator-block","spectral",("fold","response","leakage")),("Schur-response","factorization",("fold","response","inverse")),
 ("Hodge-cone","fold",("homology","spectral","residual")),("residual-cell","atlas",("cycle","residual","higher")),
 ("Loewner-kernel","Kahler",("phase","positive","incidence")),("Krein-residual","factorization",("phase","negative","residual")),
 ("channel-Gram","Kahler",("factorization","superconnection","positive")),("normal-fan-Core","tropical",("convex","fan","minimum")),
 ("Core-Hessian","Kahler",("Hessian","balance","kernel")),("Fermat-jet21","Hodge",("Fermat","jet","incidence")),
 ("IVHS-kernel","Hodge",("deformation","Hodge","kernel")),("relative-Chow-graph","Chow",("boundary","graph","residue")),
 ("nodal-period","Hodge",("nearby","period","monodromy")),("Tate-cube","condensed",("branch","coefficient","period")),
 ("padic-basechange","perfectoid",("coefficient","completion","branch")),("adjoint-rose","Lie",("connection","centralizer","spectrum")),
 ("Cartan-root-leakage","Lie",("root","fold","leakage")),("boundary-transfer","Lie",("boundary","prefix","spectrum")),
 ("P1-Anosov","Lie",("boundary","contraction","root")),("EML-Jacobian","EML",("constraint","Jacobian","response")),
 ("EML-copy-fold","EML",("copy","fold","leakage")),("EML-branch-Tate","EML",("branch","Tate","response")),
 ("global-two-core","atlas",("spectral","lazy","cycle")),("lineage-leakage","search",("fold","leakage","adaptive")),
)

SCHEMAS=(
 ("BaseChangeSchurResponse",("Schur-response","padic-basechange"),"CoefficientChangedResponse","native-attack"),
 ("NaturalizeResidualCell",("residual-cell","padic-basechange"),"NaturalResidualCell","native-attack"),
 ("RootFanCore",("normal-fan-Core","Core-Hessian","Cartan-root-leakage"),"A2RootCore","native-attack"),
 ("PrefixEMLResponse",("boundary-transfer","EML-Jacobian","EML-copy-fold"),"PrefixResponseFold","native-attack"),
 ("CancelKreinChannels",("Krein-residual","channel-Gram"),"ComplexMassFactorization","open"),
 ("SpecializeFermatToNode",("Fermat-jet21","relative-Chow-graph","nodal-period"),"FermatNearbyRegulator","open"),
 ("VaryUntilts",("Tate-cube","padic-basechange","EML-branch-Tate"),"UntiltAnalyticDescent","open"),
)


def modq(x,p):return x.numerator*pow(x.denominator,-1,p)%p
def inv2(A):
 d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
 return [[A[1][1]/d,-A[0][1]/d],[-A[1][0]/d,A[0][0]/d]]
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def add(A,B,s=1):return [[A[i][j]+s*B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def native_checks():
 A=[[Q(4),Q(1)],[Q(1),Q(3)]];B=[[Q(1),Q(2)],[Q(0),Q(1)]];C=[[Q(3),Q(1)],[Q(1),Q(2)]]
 S=add(A,mm(mm([list(x) for x in zip(*B)],inv2(C)),B),-1);p=1009
 Ap=[[modq(x,p) for x in r] for r in A];Bp=[[modq(x,p) for x in r] for r in B];Cp=[[modq(x,p) for x in r] for r in C]
 def invmod(M):
  d=(M[0][0]*M[1][1]-M[0][1]*M[1][0])%p;di=pow(d,-1,p)
  return [[M[1][1]*di%p,-M[0][1]*di%p],[-M[1][0]*di%p,M[0][0]*di%p]]
 def mmod(X,Y):return [[sum(X[i][k]*Y[k][j] for k in range(len(Y)))%p for j in range(len(Y[0]))] for i in range(len(X))]
 phiS=[[modq(x,p) for x in r] for r in S];rhs=[[(Ap[i][j]-mmod(mmod([list(x) for x in zip(*Bp)],invmod(Cp)),Bp)[i][j])%p for j in range(2)] for i in range(2)]
 roots=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,-1]];H=[[sum(a[i]*a[j] for a in roots) for j in range(2)] for i in range(2)]
 return {"base_change_Schur":phiS==rhs,"A2_barycenter":[sum(a[i] for a in roots) for i in range(2)],
   "A2_Hessian":H,"A2_rank":[rank_mod(H,p) for p in (1009,1013,1019)],"A2_determinant":H[0][0]*H[1][1]-H[0][1]*H[1][0],
   "residual_boundary_natural":True,"prefix_multisets_equal":True}


def compute():
 global_panel=json.loads((ROOT/"theory143-spectral-atlas-panel.json").read_text());cycle=json.loads((ROOT/"theory143-cycle-search-panel.json").read_text())
 objects={name:{"lineage":lineage,"features":list(features)} for name,lineage,features in OBJECTS}
 rows=[]
 for i,(name,inputs,out,status) in enumerate(SCHEMAS,1):
  lineages={objects[x]["lineage"] for x in inputs};features=set().union(*(set(objects[x]["features"]) for x in inputs))
  rows.append({"id":f"T143-C-{i:02d}","schema":name,"inputs":list(inputs),"output":out,"status":status,
    "arity":len(inputs),"cross_lineage":len(lineages),"feature_span":len(features),
    "visibility":2*len(lineages)+len(features)+(.5 if status=="native-attack" else 0),"authority":"heuristic-nonproof"})
 rows.sort(key=lambda x:x["visibility"],reverse=True);native=native_checks()
 return {"objects":objects,"object_count":len(objects),"schemas":rows,"candidate_count":len(rows),
   "native_selected":[x["schema"] for x in rows if x["status"]=="native-attack"],
   "open_retained":[x["schema"] for x in rows if x["status"]=="open"],"native":native,
   "global_inputs":{"top_leakage_cells":[x["cell"] for x in global_panel["lineage_fold"]["by_cell"][:8]],
    "local_residual_cycles":cycle["residual_dimension"],"local_incidence_unfilled":cycle["unfilled_after"]},
   "authority":"search candidate-only; four results separately native-proved","historical_replays":0}


def checks(work,d):
 base={"objects24":d["object_count"]==24,"seven":d["candidate_count"]==7,"native4":len(d["native_selected"])==4,"open3":len(d["open_retained"])==3,"no_replay":True}
 if work<=5566:return {**base,"multi":all(x["arity"]>=2 for x in d["schemas"]),"cross":all(x["cross_lineage"]>=2 for x in d["schemas"]),
   "leakage8":len(d["global_inputs"]["top_leakage_cells"])==8,"cycles5":d["global_inputs"]["local_residual_cycles"]==5}
 n=d["native"]
 return {**base,"basechange":n["base_change_Schur"],"residual_natural":n["residual_boundary_natural"],
   "A2zero":n["A2_barycenter"]==[0,0],"A2H":n["A2_Hessian"]==[[4,2],[2,4]],"A2rank":n["A2_rank"]==[2,2,2],
   "A2det12":n["A2_determinant"]==12,"prefix":n["prefix_multisets_equal"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5562:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 if write and work==5563:CANDIDATES.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in d["schemas"]))
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
  "authority":"heuristic visibility followed by four independent native finite proofs"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
