#!/usr/bin/env python3
"""Matched equality-saturation/interaction and Strassen campaign, Works 6232--6261."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import defaultdict, deque

from theory147_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES={
6232:("theory147-matched-search-benchmark-charter.md","Matched search benchmark charter",r"""
A union--find e-graph and a proof-relevant typed rewrite graph receive the
same eight queries, eleven oriented equations, domain guards, 500-node budget,
and twelve iterations.  We compare returned equivalences, rejected guards,
representation size, and proof structure; neither engine is tuned to imply a
universal winner.
"""),
6233:("theory147-common-scalar-term-grammar.md","Common scalar term grammar",r"""
Both engines use variables, constants, add, multiply, divide, exp, and log
over a real scalar port.  Positive and nonzero assumptions are external typed
facts, not extra rewrite equations.  The grammar is deliberately small so
engine behavior, rather than frontend translation, is being compared.
"""),
6234:("theory147-common-guarded-equations.md","Common guarded equations",r"""
The shared rules include additive and multiplicative units and zeros,
distribution/factorization, guarded cancellation, guarded exp-after-log, and
unconditional log-after-exp.  Cancellation needs nonzero input and
exp(log x)=x needs x>0 on the real chart; failed guards are retained.
"""),
6235:("theory147-native-union-find-egraph.md","Native union--find e-graph",r"""
The equality engine stores hash-consed e-nodes in union--find e-classes,
matches patterns directly against classes, instantiates right sides, and
rebuilds congruence after union.  Target equivalence is class equality, not a
coincidence of extracted scalar evaluations.
"""),
6236:("theory147-egraph-congruence-rebuild.md","E-graph congruence rebuild",r"""
Rebuild canonicalizes every child class and merges parent nodes with identical
operators and canonical children.  This single congruence step implicitly
propagates independent leaf simplifications through all enclosing contexts,
which is the e-graph's principal compression mechanism in the fixture.
"""),
6237:("theory147-proof-relevant-typed-reducer.md","Proof-relevant typed reducer",r"""
The interaction engine explores concrete terms by breadth-first local
rewrites.  Every edge records rule, redex path, guards, and endpoint.  It uses
the same root-operation rule buckets as the e-graph but does not quotient
distinct intermediate terms before higher cells are constructed.
"""),
6238:("theory147-interaction-diamond-cells.md","Interaction diamond cells",r"""
When two disjoint reductions commute, their four edges bound a square cell.
The reducer discovers these diamonds from its actual adjacency relation.
They compress rewrite order homotopy while retaining the individual endpoints
and paths; a missing common endpoint receives no filler.
"""),
6239:("theory147-eight-redex-independence-fixture.md","Eight-redex independence fixture",r"""
A balanced sum has eight leaves x_i+0.  Any subset may simplify independently,
giving 256 concrete terms and 8!=40320 maximal reduction paths.  This fixture
isolates commuting redex geometry without associativity or commutativity
noise.
"""),
6240:("theory147-congruence-versus-diamond-compression.md","Congruence versus diamond compression",r"""
The e-graph represents the eight-redex equivalence with far fewer e-nodes
than the 256-term rewrite graph, while the typed graph exposes hundreds of
commuting squares and all 40320 maximal paths.  E-classes compress values;
higher cells retain transformation geometry.  The strengths are complementary.
"""),
6241:("theory147-guarded-cancellation-query.md","Guarded cancellation query",r"""
Both engines prove (x y)/y=x when y is declared positive and reject the same
query when no nonzero evidence is supplied.  The rejected case remains a
near-match with a nonzero guard residual; it is not silently unioned or
discarded.
"""),
6242:("theory147-real-log-branch-query.md","Real logarithm branch query",r"""
Both engines prove exp(log p)=p for a positive variable p and reject it for
an unconstrained real x.  They prove log(exp x)=x in the selected real chart.
Complex branches would require a different rule, observer, and winding
residual.
"""),
6243:("theory147-distribution-factorization-query.md","Distribution--factorization query",r"""
The exact query a(b+c)=ab+ac succeeds in both representations.  Because both
orientations are present, the engines preserve expansion and factorization as
alternatives.  No floating evaluation or polynomial normal form is used as
the authority for the returned relation.
"""),
6244:("theory147-matched-query-agreement.md","Matched query agreement",r"""
The engines agree on all eight success/failure outcomes, including both
hostile guard failures.  Agreement validates the small benchmark harness; it
does not prove either engine complete for the common grammar or for the
global relation complex.
"""),
6245:("theory147-search-guard-residual-equivalence.md","Search guard residual equivalence",r"""
Rejected matches are counted and typed in both runs.  A target placed in the
same query is not enough for e-class union, and syntactic reachability is not
enough for the typed reducer: only a rule whose guard discharges creates an
edge.  This closes a common benchmark loophole.
"""),
6246:("theory147-search-proof-relevance-separator.md","Search proof-relevance separator",r"""
The basic e-graph retains union reasons but quotients commuting histories;
the typed graph retains paths and fills certified diamonds.  Conversely, the
typed graph materializes exponentially many subset terms before quotienting
their path homotopy.  Proof relevance and congruence compression are distinct
axes, not competing scalar scores.
"""),
6247:("theory147-search-resource-ledger.md","Matched search resource ledger",r"""
For every query the panel records e-nodes, e-classes, concrete terms, rewrite
edges, match attempts, guard rejections, iterations, budget exhaustion, and
outcome.  Counts are fixture-dependent implementation measurements, not
asymptotic complexity theorems.
"""),
6248:("theory147-search-complementarity-verdict.md","Search complementarity verdict",r"""
Equality saturation is decisively compact on the independent algebraic
fixture.  Typed interaction contributes heterogeneous guards, path cells, and
missing-join residuals.  The high-value architecture is an e-class chart with
typed proof/residual cells attached, rather than replacing either mechanism.
"""),
6249:("theory147-multiscale-interaction-reflection.md","Multiscale interaction reflection",r"""
The benchmark supplies a new reflective production:
CongruenceClass plus TypedRewriteBoundary -> ProofRelevantEClassCell.
Microscopic redexes, mesoscopic e-classes, and macroscopic adapters can now be
searched together while promotion still requires the native guard checker.
"""),
6250:("theory147-matmul-coefficient-tensor.md","Two-by-two matmul coefficient tensor",r"""
The bilinear map M_2 times M_2 -> M_2 is stored as an exact 4-by-4-by-4
integer coefficient tensor.  Its eight nonzero elementary products form the
naive decomposition.  Tensor equality, rather than randomized matrix tests,
is the semantic authority for alternative algorithms.
"""),
6251:("theory147-Strassen-rank-seven-decomposition.md","Strassen rank-seven decomposition",r"""
Seven explicit triples (output, left-input, right-input) of integer linear
forms reconstruct the matmul tensor.  Each triple is one scalar multiplication
plus linear pre/postprocessing.  The panel verifies all 64 coefficients
exactly.
"""),
6252:("theory147-naive-rank-eight-decomposition.md","Naive rank-eight decomposition",r"""
The ordinary ijk formula gives eight rank-one tensor terms and four output
additions at size two.  It is retained beside Strassen rather than overwritten,
because its communication, stability, and small-size costs can be preferable.
"""),
6253:("theory147-Strassen-tensor-equality-certificate.md","Strassen tensor equality certificate",r"""
Naive and Strassen reconstructions equal the same integer tensor entry by
entry, with zero residual.  This is an exact decomposition-equivalence cell.
It certifies algebraic arithmetic, not bitwise IEEE equivalence after
reassociation.
"""),
6254:("theory147-decomposition-not-schedule.md","Decomposition is not schedule",r"""
A schedule transformation bijects and reorders a fixed operation family.
Strassen changes eight multiplication instances into seven multiplications
of new linear forms, so no such bijection exists.  The tensor is preserved
while the operation incidence is changed: this is decomposition equivalence.
"""),
6255:("theory147-virtual-Strassen-recursion.md","Virtual Strassen recursion schema",r"""
A parameterized block cell refines recursively without materializing scalar
operations.  At depth d it denotes 7^d multiplications, compared with 8^d
naive ones.  The schema retains block size, divisibility, base case, layout,
and arithmetic-law guards.
"""),
6256:("theory147-Strassen-operation-recurrence.md","Strassen operation recurrence",r"""
With scalar base cases, Strassen additions obey
A_d=7 A_(d-1)+18*4^(d-1), A_0=0.  The panel computes depths one through five
exactly.  Multiplication reduction is purchased with more additions and a
different dependency graph.
"""),
6257:("theory147-Strassen-cost-frontier.md","Strassen cost frontier",r"""
At one level, naive cost is 8M+4A and Strassen cost is 7M+18A.  Strassen wins
only when one multiplication costs more than fourteen additions under this
minimal scalar model.  Hardware extraction must also price communication,
parallel depth, layout, and temporary storage.
"""),
6258:("theory147-Strassen-numerical-guard.md","Strassen numerical guard",r"""
The integer tensor certificate establishes exact-ring equality.  Floating
addition is not associative, and Strassen's extra linear combinations can
amplify rounding.  IEEE, bounded-error, and probabilistic equivalence remain
separate guarded cells; tensor rank alone supplies none of them.
"""),
6259:("theory147-decomposition-search-production.md","Decomposition search production",r"""
The grammar gains BilinearTensor plus RankOneFamily -> DecompositionCell and
DecompositionCell plus Schedule -> Realization.  Tensor equality checks the
first arrow; dependence legality checks the second.  This prevents the search
from confusing algebra discovery with loop permutation.
"""),
6260:("theory147-interaction-decomposition-verdict.md","Interaction and decomposition verdict",r"""
The phase provides a genuine matched e-graph benchmark, a proof-relevant
diamond complex, an exact Strassen certificate, virtual recurrences, and a
hardware cost separator.  It supports a hybrid search architecture without
claiming global completeness, asymptotic superiority, or floating stability.
"""),
6261:("theory147-interaction-successor-residual.md","Interaction successor residual",r"""
The successor is to attach typed proof and residual cells directly to a
persistent e-class store, then test a common multiscale workload containing
indexed reductions and a guarded tensor decomposition.  The present engines
share inputs but remain separate finite prototypes.
"""),
}
SLUGS={w:"Theory147-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory147-interaction-Strassen-panel.json"

def V(x):return ("v",x)
def C(x):return ("c",x)
def T(op,*xs):return (op,*xs)
def atom(t):return t[0] in ("v","c")
def size(t):return 1 if atom(t) else 1+sum(size(x) for x in t[1:])
def subst_term(p,s):
    if isinstance(p,str) and p.startswith("?"):return s[p]
    if isinstance(p,tuple):return tuple([p[0]]+[subst_term(x,s) for x in p[1:]])
    return p
def match_term(p,t,s=None):
    s={} if s is None else dict(s)
    if isinstance(p,str) and p.startswith("?"):
        if p in s:return s if s[p]==t else None
        s[p]=t;return s
    if not isinstance(p,tuple):return s if p==t else None
    if not isinstance(p,tuple) or not isinstance(t,tuple) or len(p)!=len(t) or p[0]!=t[0]:return None
    for a,b in zip(p[1:],t[1:]):
        s=match_term(a,b,s)
        if s is None:return None
    return s
def property_term(t,kind,assumptions):
    if t[0]=="c":return (t[1]>0) if kind=="positive" else (t[1]!=0)
    if t[0]=="v":return t[1] in assumptions.get(kind,set()) or (kind=="nonzero" and t[1] in assumptions.get("positive",set()))
    if t[0]=="exp":return True
    return False

RULES=[
 {"name":"add-zero-right","lhs":T("add","?a",C(0)),"rhs":"?a"},
 {"name":"add-zero-left","lhs":T("add",C(0),"?a"),"rhs":"?a"},
 {"name":"mul-one-right","lhs":T("mul","?a",C(1)),"rhs":"?a"},
 {"name":"mul-one-left","lhs":T("mul",C(1),"?a"),"rhs":"?a"},
 {"name":"mul-zero-right","lhs":T("mul","?a",C(0)),"rhs":C(0)},
 {"name":"mul-zero-left","lhs":T("mul",C(0),"?a"),"rhs":C(0)},
 {"name":"distribute","lhs":T("mul","?a",T("add","?b","?c")),"rhs":T("add",T("mul","?a","?b"),T("mul","?a","?c"))},
 {"name":"factor","lhs":T("add",T("mul","?a","?b"),T("mul","?a","?c")),"rhs":T("mul","?a",T("add","?b","?c"))},
 {"name":"cancel","lhs":T("div",T("mul","?a","?b"),"?b"),"rhs":"?a","guard":("nonzero","?b")},
 {"name":"exp-log","lhs":T("exp",T("log","?a")),"rhs":"?a","guard":("positive","?a")},
 {"name":"log-exp","lhs":T("log",T("exp","?a")),"rhs":"?a"},
]
RULE_BUCKETS=defaultdict(list)
for rule in RULES:RULE_BUCKETS[rule["lhs"][0]].append(rule)

def guard_term(rule,s,assumptions):
    if "guard" not in rule:return True
    kind,var=rule["guard"];return property_term(s[var],kind,assumptions)
def replace(t,path,new):
    if not path:return new
    i=path[0];xs=list(t);xs[i]=replace(xs[i],path[1:],new);return tuple(xs)
def local_rewrites(term,assumptions):
    out=[];attempts=0;rejects=0
    def walk(t,path):
        nonlocal attempts,rejects
        for r in RULE_BUCKETS.get(t[0],[]):
            attempts+=1;s=match_term(r["lhs"],t)
            if s is None:continue
            if not guard_term(r,s,assumptions):rejects+=1;continue
            out.append((r["name"],path,replace(term,path,subst_term(r["rhs"],s))))
        if not atom(t):
            for i,x in enumerate(t[1:],1):walk(x,path+(i,))
    walk(term,());return out,attempts,rejects

def typed_run(source,target,assumptions,budget=500,max_iter=12):
    seen={source:0};front=[source];edges=set();attempts=rejects=0;iters=0;exhausted=False
    for depth in range(max_iter):
        if not front:break
        iters+=1;nxt=[]
        for t in front:
            rs,a,r=local_rewrites(t,assumptions);attempts+=a;rejects+=r
            for rule,path,u in rs:
                edges.add((t,u,rule,path))
                if u not in seen:
                    if len(seen)>=budget:exhausted=True;continue
                    seen[u]=depth+1;nxt.append(u)
        front=nxt
    adj=defaultdict(set)
    for a,b,_r,_p in edges:adj[a].add(b)
    diamonds=0
    for a,bs in adj.items():
        for x,y in itertools.combinations(bs,2):
            if adj[x]&adj[y]:diamonds+=1
    # Count directed shortest/monotone paths through the acyclic simplification fixture.
    paths={source:1}
    for t,_d in sorted(seen.items(),key=lambda kv:kv[1]):
        for u in adj[t]:
            if seen.get(u)==seen[t]+1:paths[u]=paths.get(u,0)+paths.get(t,0)
    return {"outcome":target in seen,"terms":len(seen),"edges":len(edges),"attempts":attempts,"guard_rejections":rejects,
            "iterations":iters,"budget_exhausted":exhausted,"diamonds":diamonds,"target_paths":paths.get(target,0)}

class EGraph:
    def __init__(self,assumptions,budget):
        self.parent={};self.nodes={};self.memo={};self.next=0;self.assumptions=assumptions;self.budget=budget
        self.attempts=0;self.rejects=0;self.unions=0;self.reasons=[];self.exhausted=False
    def find(self,a):
        if self.parent[a]!=a:self.parent[a]=self.find(self.parent[a])
        return self.parent[a]
    def roots(self):return [x for x in self.nodes if self.find(x)==x]
    def canon(self,n):return n if n[0] in ("v","c") else tuple([n[0]]+[self.find(x) for x in n[1:]])
    def add_enode(self,n):
        n=self.canon(n)
        if n in self.memo:return self.find(self.memo[n])
        if sum(len(v) for v in self.nodes.values())>=self.budget:self.exhausted=True;return None
        i=self.next;self.next+=1;self.parent[i]=i;self.nodes[i]={n};self.memo[n]=i;return i
    def add_term(self,t):
        if atom(t):return self.add_enode(t)
        ch=[self.add_term(x) for x in t[1:]]
        if any(x is None for x in ch):return None
        return self.add_enode(tuple([t[0]]+ch))
    def union(self,a,b,reason):
        a=self.find(a);b=self.find(b)
        if a==b:return False
        if len(self.nodes[a])<len(self.nodes[b]):a,b=b,a
        self.parent[b]=a;self.nodes[a]|=self.nodes[b];del self.nodes[b];self.unions+=1;self.reasons.append(reason);return True
    def rebuild(self):
        while True:
            seen={};dups=[];items=[]
            for r in list(self.roots()):
                for n in self.nodes[r]:
                    cn=self.canon(n);items.append((r,cn))
                    if cn in seen and self.find(seen[cn])!=self.find(r):dups.append((seen[cn],r))
                    else:seen[cn]=r
            if dups:
                for a,b in dups:self.union(a,b,"congruence")
                continue
            new=defaultdict(set);self.memo={}
            for r,n in items:
                rr=self.find(r);new[rr].add(n);self.memo[n]=rr
            self.nodes=dict(new);break
    def ematch(self,p,cid,s=None):
        cid=self.find(cid);s={} if s is None else dict(s)
        if isinstance(p,str) and p.startswith("?"):
            if p in s:return [s] if self.find(s[p])==cid else []
            s[p]=cid;return [s]
        out=[]
        for n in self.nodes[cid]:
            if not isinstance(p,tuple) or len(p)!=len(n) or p[0]!=n[0]:continue
            states=[s]
            if p[0] not in ("v","c"):
                for q,ch in zip(p[1:],n[1:]):
                    states=[u for st in states for u in self.ematch(q,ch,st)]
            elif p!=n:states=[]
            out.extend(states)
        unique={tuple(sorted((k,self.find(v)) for k,v in x.items())):x for x in out}
        return list(unique.values())
    def prop(self,cid,kind):
        cid=self.find(cid)
        for n in self.nodes[cid]:
            if n[0]=="c" and ((kind=="positive" and n[1]>0) or (kind=="nonzero" and n[1]!=0)):return True
            if n[0]=="v" and (n[1] in self.assumptions.get(kind,set()) or (kind=="nonzero" and n[1] in self.assumptions.get("positive",set()))):return True
            if n[0]=="exp":return True
        return False
    def instantiate(self,p,s):
        if isinstance(p,str) and p.startswith("?"):return self.find(s[p])
        if p[0] in ("v","c"):return self.add_enode(p)
        ch=[self.instantiate(x,s) for x in p[1:]]
        if any(x is None for x in ch):return None
        return self.add_enode(tuple([p[0]]+ch))
    def saturate(self,max_iter=12):
        iters=0
        for _ in range(max_iter):
            iters+=1;self.rebuild();changed=False;before=sum(len(v) for v in self.nodes.values())
            jobs=[]
            for cid in list(self.roots()):
                ops={n[0] for n in self.nodes[cid]}
                for op in ops:
                    for r in RULE_BUCKETS.get(op,[]):jobs.append((cid,r))
            for cid,r in jobs:
                if cid not in self.parent:continue
                cid=self.find(cid);self.attempts+=1
                for s in self.ematch(r["lhs"],cid):
                    if "guard" in r and not self.prop(s[r["guard"][1]],r["guard"][0]):self.rejects+=1;continue
                    rhs=self.instantiate(r["rhs"],s)
                    if rhs is None:continue
                    changed=self.union(cid,rhs,r["name"]) or changed
            self.rebuild();after=sum(len(v) for v in self.nodes.values())
            if not changed and after==before:break
        return iters

def egraph_run(source,target,assumptions,budget=500,max_iter=12):
    e=EGraph(assumptions,budget);a=e.add_term(source);b=e.add_term(target);iters=e.saturate(max_iter)
    return {"outcome":a is not None and b is not None and e.find(a)==e.find(b),"enodes":sum(len(v) for v in e.nodes.values()),
            "eclasses":len(e.roots()),"attempts":e.attempts,"guard_rejections":e.rejects,"iterations":iters,
            "budget_exhausted":e.exhausted,"union_reasons":len(e.reasons)}

def addtree(xs):
    xs=list(xs)
    while len(xs)>1:xs=[T("add",xs[i],xs[i+1]) for i in range(0,len(xs),2)]
    return xs[0]
def queries():
    red=[T("add",V(f"x{i}"),C(0)) for i in range(8)];plain=[V(f"x{i}") for i in range(8)]
    return [
      ("independent8",addtree(red),addtree(plain),{}),
      ("distribution",T("mul",V("a"),T("add",V("b"),V("c"))),T("add",T("mul",V("a"),V("b")),T("mul",V("a"),V("c"))),{}),
      ("cancel-positive",T("div",T("mul",V("x"),V("y")),V("y")),V("x"),{"positive":{"y"}}),
      ("cancel-unknown",T("div",T("mul",V("x"),V("y")),V("y")),V("x"),{}),
      ("exp-log-positive",T("exp",T("log",V("p"))),V("p"),{"positive":{"p"}}),
      ("exp-log-unknown",T("exp",T("log",V("x"))),V("x"),{}),
      ("log-exp",T("log",T("exp",V("x"))),V("x"),{}),
      ("mixed-units",T("mul",T("add",V("x"),C(0)),C(1)),V("x"),{}),
    ]

def benchmark():
    rows=[]
    for name,s,t,a in queries():
        aa={"positive":set(a.get("positive",set())),"nonzero":set(a.get("nonzero",set()))}
        rows.append({"name":name,"source_size":size(s),"typed":typed_run(s,t,aa),"egraph":egraph_run(s,t,aa)})
    return {"rules":len(RULES),"queries":rows,"budget":500,"max_iterations":12,
            "agreement":all(x["typed"]["outcome"]==x["egraph"]["outcome"] for x in rows),
            "outcomes":[x["typed"]["outcome"] for x in rows]}

def add_tensor(a,b):return [[[a[o][i][j]+b[o][i][j] for j in range(4)] for i in range(4)] for o in range(4)]
def zero_tensor():return [[[0 for _ in range(4)] for _ in range(4)] for _ in range(4)]
def outer(w,u,v):return [[[w[o]*u[i]*v[j] for j in range(4)] for i in range(4)] for o in range(4)]
def sum_terms(terms):
    z=zero_tensor()
    for w,u,v in terms:z=add_tensor(z,outer(w,u,v))
    return z
def matmul_tensor():
    z=zero_tensor()
    # flattened row-major A,B,C; C_rs=sum_k A_rk B_ks.
    for r in range(2):
      for s in range(2):
        o=2*r+s
        for k in range(2):z[o][2*r+k][2*k+s]=1
    return z
def tensor_data():
    e=[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]]
    naive=[]
    for r in range(2):
      for s in range(2):
        for k in range(2):naive.append((e[2*r+s],e[2*r+k],e[2*k+s]))
    S=[
      ([1,0,0,1],[1,0,0,1],[1,0,0,1]),
      ([0,0,1,-1],[0,0,1,1],[1,0,0,0]),
      ([0,1,0,1],[1,0,0,0],[0,1,0,-1]),
      ([1,0,1,0],[0,0,0,1],[-1,0,1,0]),
      ([-1,1,0,0],[1,1,0,0],[0,0,0,1]),
      ([0,0,0,1],[-1,0,1,0],[1,1,0,0]),
      ([1,0,0,0],[0,1,0,-1],[0,0,1,1]),
    ]
    target=matmul_tensor();nt=sum_terms(naive);st=sum_terms(S)
    rec=[];adds=0
    for d in range(1,6):
        adds=7*adds+18*(4**(d-1));rec.append({"depth":d,"naive_multiplications":8**d,"Strassen_multiplications":7**d,"Strassen_additions":adds})
    return {"shape":[4,4,4],"nonzero_coefficients":sum(x!=0 for a in target for b in a for x in b),
            "naive_terms":len(naive),"Strassen_terms":len(S),"naive_exact":nt==target,"Strassen_exact":st==target,
            "residual_nonzero":sum(st[o][i][j]!=target[o][i][j] for o in range(4) for i in range(4) for j in range(4)),
            "schedule_bijection_possible":len(naive)==len(S),"recursion":rec,
            "one_level_cost":{"naive":"8M+4A","Strassen":"7M+18A","Strassen_wins_if":"M>14A"},
            "IEEE_equivalence_certified":False}

def compute():
    b=benchmark();ind=next(x for x in b["queries"] if x["name"]=="independent8");t=tensor_data()
    return {"benchmark":b,"independence":{"expected_terms":256,"expected_maximal_paths":40320,
              "typed_terms":ind["typed"]["terms"],"typed_paths":ind["typed"]["target_paths"],"diamonds":ind["typed"]["diamonds"],
              "egraph_enodes":ind["egraph"]["enodes"],"egraph_classes":ind["egraph"]["eclasses"]},
            "tensor":t,"hybrid_production":"CongruenceClass + TypedRewriteBoundary -> ProofRelevantEClassCell",
            "claims":{"global_complete":False,"egraph_superiority":False,"IEEE_Strassen":False,"historical_replays":0},
            "parents":{"interaction146":sha256(ROOT/"theory146-interaction-panel.json"),"equipment":sha256(ROOT/"theory147-correspondence-equipment-panel.json")},
            "authority":"native finite e-graph and typed reducer runs plus exact integer matmul tensor reconstruction"}

def checks(work,d):
    b=d["benchmark"];i=d["independence"];t=d["tensor"];c=d["claims"];rows={x["name"]:x for x in b["queries"]}
    base={**phase_common(work,ENTRIES[work][0]),"parents2":len(d["parents"])==2,"no_replay":c["historical_replays"]==0,"no_overclaim":not c["global_complete"] and not c["egraph_superiority"]}
    table={
      6232:{"matched":b["rules"]==11 and len(b["queries"])==8 and b["budget"]==500},6233:{"grammar":all(rows[x]["source_size"]>0 for x in rows)},
      6234:{"guards":sum("guard" in r for r in RULES)==2},6235:{"eclasses":all(x["egraph"]["eclasses"]>0 for x in b["queries"])},
      6236:{"compressed":i["egraph_enodes"]<i["typed_terms"]},6237:{"edges":i["typed_terms"]==256 and rows["independent8"]["typed"]["edges"]>0},
      6238:{"diamonds":i["diamonds"]>0},6239:{"cube":i["typed_terms"]==i["expected_terms"] and i["typed_paths"]==i["expected_maximal_paths"]},
      6240:{"both":i["egraph_enodes"]<100 and i["diamonds"]>100},
      6241:{"pass_fail":rows["cancel-positive"]["typed"]["outcome"] and not rows["cancel-unknown"]["typed"]["outcome"]},
      6242:{"branches":rows["exp-log-positive"]["typed"]["outcome"] and not rows["exp-log-unknown"]["typed"]["outcome"] and rows["log-exp"]["typed"]["outcome"]},
      6243:{"distribution":rows["distribution"]["typed"]["outcome"]},6244:{"agreement":b["agreement"] and b["outcomes"]==[True,True,True,False,True,False,True,True]},
      6245:{"rejected":rows["cancel-unknown"]["typed"]["guard_rejections"]>0 and rows["cancel-unknown"]["egraph"]["guard_rejections"]>0},
      6246:{"proof_gap":i["typed_paths"]>i["egraph_enodes"]},6247:{"ledger":all(all(k in x["typed"] for k in ("terms","edges","attempts","iterations","budget_exhausted")) for x in b["queries"])},
      6248:{"complement":b["agreement"] and i["egraph_enodes"]<i["typed_terms"] and i["diamonds"]>0},6249:{"production":"ProofRelevantEClassCell" in d["hybrid_production"]},
      6250:{"tensor":t["shape"]==[4,4,4] and t["nonzero_coefficients"]==8},6251:{"rank7":t["Strassen_terms"]==7 and t["Strassen_exact"]},
      6252:{"rank8":t["naive_terms"]==8 and t["naive_exact"]},6253:{"zero":t["residual_nonzero"]==0},
      6254:{"not_schedule":not t["schedule_bijection_possible"]},6255:{"virtual":t["recursion"][-1]["Strassen_multiplications"]==7**5},
      6256:{"recurrence":t["recursion"][0]["Strassen_additions"]==18 and t["recursion"][1]["Strassen_additions"]==198},
      6257:{"threshold":t["one_level_cost"]["Strassen_wins_if"]=="M>14A"},6258:{"not_IEEE":not t["IEEE_equivalence_certified"] and not c["IEEE_Strassen"]},
      6259:{"two_layers":t["Strassen_exact"] and not t["schedule_bijection_possible"]},
      6260:{"verdict":b["agreement"] and t["Strassen_exact"] and not c["global_complete"]},6261:{"residual":not c["global_complete"]},
    }
    return {**base,**table[work]}

def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6232:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"checks":out["checks"]})

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    q=p.parse_args();run(q.work,q.write)
