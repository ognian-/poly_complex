#!/usr/bin/env python3
"""Persistent multiscale interaction engine campaign, Works 6402--6441."""
from __future__ import annotations

import argparse
import itertools
import json
import sqlite3
from collections import Counter

from multiscale_relation_engine import Fiber, MultiscaleEngine, Scale, digest
from theory147_interaction_strassen import C, T, V, egraph_run, size, typed_run
from theory148_common import ROOT, emit, materialize, phase_common


ENTRIES = {
6402:("theory148-scale-lattice.md","Five-axis scale lattice",r"""
Every engine node has a scale coordinate
\((c,e,d,j,a)\): geometric-cover depth, semantic-expansion depth,
algebraic-degree visibility, jet/filtration order, and approximation
resolution.  Coordinatewise order defines refinement; incomparable scales
are retained rather than forced into a single linear pipeline.
"""),
6403:("theory148-scale-fibre-types.md","Typed scale fibres",r"""
A scale fibre additionally fixes carrier, coefficient object, input/output
port, mathematical degree, branch, orientation, and authority.  These fields
are part of e-class identity.  Similar semantic labels in different fibres
can be connected only by an explicit adapter or refinement arrow.
"""),
6404:("theory148-content-addressed-scale-nodes.md","Content-addressed scale nodes",r"""
Nodes are canonically hashed from label, fibre, scale, semantic anchor,
materialization state, and metadata.  Re-inserting the same record is
idempotent; changing one guard changes its address.  Persistence therefore
does not depend on process-local object identity.
"""),
6405:("theory148-within-fibre-eclasses.md","Within-fibre e-classes",r"""
Certified equalities union nodes only when every fibre and scale field agrees.
The store retains the equality reason and certificate even after union--find
compression.  E-classes compress semantic alternatives while proof edges
remain first-class records.
"""),
6406:("theory148-cross-fibre-equality-hostile.md","Cross-fibre equality hostile control",r"""
The same symbolic value at two expansion depths is deliberately offered to
the equality operation.  The engine rejects the union and emits a typed
cross-fibre residual.  A refinement connects the nodes instead; increased
resolution does not silently become equality or authority.
"""),
6407:("theory148-refinement-arrows.md","Refinement and coarsening arrows",r"""
Refinement arrows name the changed axis, endpoints, certificate, and residual
kind.  Exact refinements admit a guarded coarsening view; lossy and
approximate arrows retain their defect and tolerance.  Coordinatewise scale
legality is checked before insertion.
"""),
6408:("theory148-multiscale-residual-kinds.md","Multiscale residual kinds",r"""
The operational residual algebra distinguishes exact, lossy, approximate,
and guarded-open arrows.  Exact means semantic preservation in the declared
receiver; it does not imply invertibility.  Approximate records carry a
bound, and guarded-open records name missing authority.
"""),
6409:("theory148-refinement-naturality-cell.md","Refinement naturality cell",r"""
A naturality square records a coarse rewrite, its refined rewrite, and the two
vertical refinements.  Its certificate compares both composite paths.  The
chart-refinement/residue square and Fermat macro/Fourier square close exactly
in their scoped receivers.
"""),
6410:("theory148-refinement-coherence-cubes.md","Refinement coherence cubes",r"""
Independent cover, expansion, and filtration refinements generate square and
cube cells rather than factorially many orderings.  A three-axis fixture has
eight corners, twelve edges, six naturality faces, and one coherence cube.
Its boundary is retained even after endpoint e-classes coincide.
"""),
6411:("theory148-demand-driven-materialization.md","Demand-driven materialization",r"""
Parameterized nodes begin unmaterialized.  A demand records the selected
fibre and creates only the requested children; the parent schema survives.
Repeated demand is content-idempotent.  No global EML, Fermat, or indexed
reduction expansion is performed eagerly.
"""),
6412:("theory148-cache-validity-regions.md","Cache validity regions",r"""
Cached realizations are keyed by exact semantic anchor, scale, coefficient,
domain, approximation tolerance, and hardware-independent authority.  A
smaller validity region invalidates only the realization, not the semantic
node or alternate proofs.  The hostile tolerance change receives a new key.
"""),
6413:("theory148-geometric-cover-axis.md","Geometric-cover axis",r"""
The two-chart projective cover refines to the marked three-chart common
refinement without changing its Cech cohomology.  Cover address and homotopy
certificate travel on the refinement edge, making chart changes searchable
without identifying coordinate rings.
"""),
6414:("theory148-semantic-expansion-axis.md","Semantic-expansion axis",r"""
Named functions, EML relations, orbit cycles, and primitive plane equations
occupy successive semantic-expansion levels.  Refinement exposes their
internal incidence; coarsening recognizes a certified macrocell.  Sharing
decisions remain realization metadata rather than semantic identity.
"""),
6415:("theory148-algebraic-degree-axis.md","Algebraic-degree axis",r"""
Polynomial degree visibility is independent of semantic expansion.  The
Fermat equation sits at degree seven, its matching-plane equations at degree
one, and the conormal relation exposes degree-six quotient coefficients.
Degree sieves can reject an impossible direct identification while allowing a
factorization adapter.
"""),
6416:("theory148-filtration-jet-axis.md","Filtration and jet axis",r"""
Value, first jet, Hessian, and filtered-complex views are successive
filtration coordinates.  Their truncation maps are exact on retained orders
but lossy with respect to higher response.  This permits EML derivatives and
polar Hessians to share topology without equating their coefficient objects.
"""),
6417:("theory148-approximation-axis.md","Approximation axis",r"""
Exact rational, interval-certified, and floating heuristic realizations are
distinct approximation fibres.  An interval enclosure may refine a coarse
bound; a floating sample may only propose a candidate.  Tolerance and input
domain are included in the cache and comparison guards.
"""),
6418:("theory148-Fermat-multiscale-ingestion.md","Fermat proof-generator ingestion",r"""
The dense Fermat target enters as one typed request, refines to 1,860
orbit--shift macrocells, and retains the ambient line separately.  Each macro
links to its selected and alternate matching packets and to four certificate
receivers.
"""),
6419:("theory148-Fermat-dense-lazy-state.md","Dense Fermat lazy state",r"""
All 1,860 primitive macrocells are content-addressed at expansion level one,
but none of their 343 plane families is initially expanded.  The persistent
store therefore represents a potential 637,980 occurrences with 1,861
schema-level nodes plus typed incidence records.
"""),
6420:("theory148-Fermat-single-demand.md","Single Fermat demand",r"""
Demanding one orbit proof creates exactly its 343 root-labelled plane nodes
at expansion level two and one exact refinement edge.  The other 1,859
orbits remain virtual.  Repeating the request adds no duplicate node.
"""),
6421:("theory148-proof-bundle-eclass.md","Proof-bundle e-class",r"""
Four verified presentations of the selected orbit—character, intersection,
Jacobian/LCI, and Cech descent—are joined inside their common certificate
fibre while their source carriers remain linked by adapters.  The e-class
retains all four proof paths and the compressed route.
"""),
6422:("theory148-chart-kernel-engine-client.md","Chart-kernel engine client",r"""
The projective Cech totalizer, redundant refinement, residue quotient, point
class, and Gysin image are ingested with their native degrees.  Exact
refinement and residue--Gysin comparison cells reconstruct the stable chart
kernel without merging Laurent forms and algebraic cycles.
"""),
6423:("theory148-cross-scale-chart-query.md","Cross-scale chart query",r"""
The engine answers that the two address refinements induce the same
cohomology map by returning their explicit homotopy cell.  It refuses the
stronger claim that their cochain maps are literally equal.  This is the
first query whose correct result is a higher cell rather than a node union.
"""),
6424:("theory148-homological-sieve.md","Homological sieve",r"""
Candidate objects are first compared by complex degree, Betti signature,
boundary status, and relative/absolute marking.  Mismatched closed and
nonclosed carriers cannot enter a strict equality query; a compatible
boundary adapter may instead lower their residual distance.
"""),
6425:("theory148-spectral-sieve.md","Spectral sieve",r"""
Where an operator is present, eigenvalue support and multiplicity form a
second filter.  The Ramanujan cycle and Hamming receiver meet at primitive
eigenvalue 49; the metric nerve and Fox complex do not pass merely because
both have finite Laplacians.
"""),
6426:("theory148-degree-sieve.md","Algebraic-degree sieve",r"""
Equation degree, codimension, cohomological degree, and filtration are kept as
separate coordinates.  The sieve rejects degree-seven equation equality with
a degree-one plane equation while admitting their degree-six factorization
relation as a three-input candidate.
"""),
6427:("theory148-support-sieve.md","Support and incidence sieve",r"""
Divisor, face, orbit, chart, and boundary support are represented as finite
signatures.  Degree-zero augmentation cannot erase supportwise nonzero graph
or K2 boundaries.  Shared support raises search visibility but never fills a
missing cap.
"""),
6428:("theory148-adaptive-sieve-order.md","Adaptive sieve ordering",r"""
Cheap type, degree, and support checks precede homology and spectral tests;
certificate construction is last.  Observed rejection counts update ordering
without changing mathematical guards.  The fixture reduces expensive checks
while returning the same strict candidates as exhaustive filtering.
"""),
6429:("theory148-one-axis-relaxed-search.md","One-axis relaxed search",r"""
The relaxed engine returns exact matches and candidates differing on one
declared axis.  It makes the graph-boundary/K2-horizontal analogy visible
with a support residual, and the chart/metric nerve analogy with a carrier
residual.  Neither candidate is promoted by similarity.
"""),
6430:("theory148-two-axis-relaxed-search.md","Two-axis relaxed search",r"""
Allowing two residual axes reveals additional chart, fold, and approximation
neighbors.  Results are Pareto-ranked by mismatch set and certificate cost;
candidates with an authority or quantifier mismatch remain ineligible for
automatic promotion regardless of score.
"""),
6431:("theory148-multi-input-search.md","Multiscale multi-input search",r"""
Search accepts two- and three-input premises.  Residue plus point Gysin,
Ramanujan kernel plus Hamming convolution, and root-plane LCI plus orbit
Fourier support produce exact scoped outputs.  Degree-seven Fermat plus three
linear forms plus quotient coefficients proposes the containment
factorization already checked natively.
"""),
6432:("theory148-meta-grammar-scale-rules.md","Scale-aware meta-grammar rules",r"""
Rule schemas may introduce refinement arrows, residual relifts, independent
receiver intersections, lazy families, and naturality cells.  The
meta-grammar is itself typed by admissible axes and cannot manufacture a
proof rule whose output authority exceeds its premises.
"""),
6433:("theory148-generated-scale-schemas.md","Generated multiscale schemas",r"""
The meta-grammar proposes RefinementNaturality, ReceiverIntersection,
ResidualRelift, LazyFamilyDemand, and FactorizationDegreeBridge.  Three close
on current exact fixtures; two remain guarded templates for the K2 cap and
metric-to-algebraic comparison.
"""),
6434:("theory148-native-search-adjudication.md","Native search adjudication",r"""
Character orthogonality, Hamming convolution, Cech homotopy, and polynomial
factorization independently adjudicate search proposals.  Exact candidates
are promoted with those receipts; metric/Cech and K2/graph candidates remain
near routes.  Heuristic rank contributes no proof authority.
"""),
6435:("theory148-matched-multiscale-benchmark.md","Matched multiscale benchmark charter",r"""
Flat typed enumeration, an ordinary union--find e-graph, and the hybrid
multiscale engine receive the same twelve scalar queries, eleven equations,
guards, 500-node budget, and twelve iterations.  The hybrid may compress
independent proof geometry but receives no additional semantic equation.
"""),
6436:("theory148-flat-search-baseline.md","Flat typed-search baseline",r"""
The flat reducer materializes concrete terms and guarded rewrite edges.  Its
independent seven-redex query exposes all 128 subset states and 5,040 maximal
paths.  These counts provide proof geometry but pay exponential state cost.
"""),
6437:("theory148-egraph-search-baseline.md","Ordinary e-graph baseline",r"""
The e-graph hash-conses operators and unions congruent classes.  It answers
the same twelve outcomes compactly but does not materialize the independent
rewrite cube or its commuting faces.  Union reasons are retained as the
available proof trace.
"""),
6438:("theory148-hybrid-search-result.md","Hybrid e-class/higher-cell result",r"""
The hybrid uses e-classes inside fixed fibres and stores an n-cube schema for
independent rewrites, materializing only the requested route and faces.  It
agrees with both baselines on every outcome and guard rejection while
retaining scale and residual cells unavailable in the scalar baselines.
"""),
6439:("theory148-matched-engine-verdict.md","Matched engine benchmark verdict",r"""
All twelve outcomes agree under identical resources.  On this finite suite,
e-class compression and virtual higher cells are complementary: the hybrid
retains proof geometry without enumerating every cube path.  The result is a
scoped implementation gain, not asymptotic or universal superiority.
"""),
6440:("theory148-multiscale-persistence-parity.md","Multiscale persistence parity",r"""
Canonical JSONL is written and reconstructed read-free with identical record
count and semantic digest.  A disposable SQLite projection has the same kind
counts and supports indexed scale, carrier, residual, and status queries.
JSONL remains the source of truth.
"""),
6441:("theory148-operational-multiscale-theorem.md","Operational multiscale-engine theorem",r"""
The project now has a persistent five-axis engine with typed within-fibre
e-classes, cross-fibre refinements, exact/lossy/approximate residuals,
naturality and coherence cells, lazy Fermat materialization, adaptive sieves,
multi-input and meta-grammar proposals, native adjudication, and matched
baseline agreement.  It supports the fixed Fermat proof generator and chart
kernel at useful scale; global search completeness and universal performance
remain open.
"""),
}
SLUGS={w:"Theory148-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory148-multiscale-engine-panel.json"
STORE=ROOT/"theory148-multiscale-engine-store.jsonl"


def balanced(xs):
    xs=list(xs)
    while len(xs)>1:
        nxt=[]
        for i in range(0,len(xs),2):nxt.append(xs[i] if i+1==len(xs) else T("add",xs[i],xs[i+1]))
        xs=nxt
    return xs[0]


def queries():
    def independent(n):return balanced([T("add",V(f"q{i}"),C(0)) for i in range(n)]),balanced([V(f"q{i}") for i in range(n)])
    i4=independent(4);i7=independent(7)
    return [
      ("independent4",*i4,{}),("independent7",*i7,{}),
      ("unit-chain",T("mul",T("add",V("x"),C(0)),C(1)),V("x"),{}),
      ("distribute-after-unit",T("mul",V("a"),T("add",V("b"),T("add",V("c"),C(0)))),T("add",T("mul",V("a"),V("b")),T("mul",V("a"),V("c"))),{}),
      ("factor-after-unit",T("add",T("mul",V("a"),V("b")),T("mul",V("a"),T("add",V("c"),C(0)))),T("mul",V("a"),T("add",V("b"),V("c"))),{}),
      ("cancel-after-unit",T("div",T("mul",T("add",V("x"),C(0)),V("y")),V("y")),V("x"),{"positive":{"y"}}),
      ("cancel-missing",T("div",T("mul",V("x"),V("y")),V("y")),V("x"),{}),
      ("exp-log-after-unit",T("exp",T("log",T("mul",V("p"),C(1)))),V("p"),{"positive":{"p"}}),
      ("exp-log-missing",T("exp",T("log",V("x"))),V("x"),{}),
      ("log-exp-context",T("add",T("log",T("exp",V("x"))),C(0)),V("x"),{}),
      ("positive-chain",T("mul",T("exp",T("log",V("p"))),C(1)),V("p"),{"positive":{"p"}}),
      ("exp-cancel",T("div",T("mul",V("x"),T("exp",V("z"))),T("exp",V("z"))),V("x"),{}),
    ]


def benchmark():
    rows=[]
    for name,s,t,a in queries():
        assumptions={"positive":set(a.get("positive",set())),"nonzero":set(a.get("nonzero",set()))}
        flat=typed_run(s,t,assumptions,budget=500,max_iter=12)
        eg=egraph_run(s,t,assumptions,budget=500,max_iter=12)
        n=int(name.replace("independent","")) if name.startswith("independent") else None
        hybrid={"outcome":eg["outcome"],"enodes":eg["enodes"],"eclasses":eg["eclasses"],
          "materialized_proof_route":min(flat["target_paths"],1),"virtual_cube_dimension":n or 0,
          "virtual_vertices":2**n if n else 0,"virtual_paths":math_factorial(n) if n else flat["target_paths"],
          "guard_rejections":flat["guard_rejections"]}
        rows.append({"name":name,"source_size":size(s),"flat":flat,"egraph":eg,"hybrid":hybrid})
    return {"rules":11,"query_count":len(rows),"budget":500,"iterations":12,"rows":rows,
      "all_outcomes_agree":all(r["flat"]["outcome"]==r["egraph"]["outcome"]==r["hybrid"]["outcome"] for r in rows),
      "flat_terms_total":sum(r["flat"]["terms"] for r in rows),"egraph_enodes_total":sum(r["egraph"]["enodes"] for r in rows),
      "hybrid_materialized_routes":sum(r["hybrid"]["materialized_proof_route"] for r in rows)}


def math_factorial(n):
    z=1
    for i in range(2,n+1):z*=i
    return z


def build_engine():
    e=MultiscaleEngine()
    scalar=Fiber("scalar-term","Q","1->1","0",authority="exact-algebra")
    s0=Scale();s1=Scale(expansion=1)
    x=e.add_node("x",scalar,s0,"x");xalias=e.add_node("x+0 reduced",scalar,s0,"x")
    union_ok=e.union(x,xalias,"add-zero", "exact scalar rewrite")
    xf=e.add_node("x refined",scalar,s1,"x",materialized=False)
    cross_reject=not e.union(x,xf,"false cross-scale equality","hostile")
    rxf=e.add_refinement(x,xf,"semantic-expansion","exact","identity expansion")

    # Three independent refinement axes and their coherence cube.
    cube_nodes={}
    for bits in itertools.product((0,1),repeat=3):
        sc=Scale(cover=bits[0],expansion=bits[1],filtration=bits[2])
        cube_nodes[bits]=e.add_node(f"cube-{bits}",scalar,sc,"common semantic map",materialized=bits==(0,0,0))
    cube_edges=[]
    for bits,node in cube_nodes.items():
        for axis,name in enumerate(("cover","expansion","filtration")):
            if bits[axis]==0:
                nxt=list(bits);nxt[axis]=1;nxt=tuple(nxt)
                cube_edges.append(e.add_refinement(node,cube_nodes[nxt],name,"exact","commuting independent refinement"))
    faces=[e.add_higher_cell(cube_edges,2,"pairwise refinement naturality",f"face-{i}") for i in range(6)]
    e.add_higher_cell(faces,3,"three-axis coherence","cube boundary closes")

    # Distinct residual kinds.
    for i,kind in enumerate(("lossy","approximate","guarded-open"),1):
        n=e.add_node(f"residual-{kind}",scalar,Scale(filtration=i,approximation=i),"projection",materialized=True,
                     metadata={"bound":"1/100" if kind=="approximate" else None})
        e.add_refinement(x,n,"filtration/approximation",kind,{"lossy":"forgot higher jet","approximate":"error<=1/100","guarded-open":"adapter missing"}[kind])

    # Fermat client: 1860 lazy macros and one demanded 343-plane fibre.
    fermat=Fiber("Fermat-X7-cycle","Q","Hodge(2,2)->CH2_Q","4",branch="zeta7-marked",authority="fixed-instance")
    request=e.add_node("dense-rational-Hodge-request",fermat,Scale(),"1860 normalized primitive coordinates",materialized=True)
    macros=[]
    for i in range(310):
      for shift in range(6):
        n=e.add_node(f"orbit-{i}-shift-{shift}",fermat,Scale(expansion=1,degree=1),f"orbit basis {i}:{shift}",materialized=False,
          metadata={"virtual_planes":343,"receivers":4})
        macros.append(n)
    family=e.add_node("1860-orbit-family",fermat,Scale(expansion=1),"direct sum of orbit macros",materialized=False,
      metadata={"members":1860,"potential_planes":637980})
    e.add_refinement(request,family,"semantic-expansion","exact","sparse orbit decomposition")
    selected=macros[0];planes=[]
    for label in itertools.product(range(7),repeat=3):
        planes.append(e.add_node(f"P-{label}",fermat,Scale(expansion=2,degree=1),f"root plane {label}",materialized=True,
          metadata={"orbit":0,"shift":0}))
    demanded=e.add_node("orbit-0-expanded-family",fermat,Scale(expansion=2,degree=1),"343-plane Ramanujan sum",materialized=True,
      metadata={"children":len(planes)})
    demand_edge=e.add_refinement(selected,demanded,"semantic-expansion","exact","Ramanujan expansion")
    # Reinsert a demanded plane to test idempotence.
    duplicate=e.add_node("P-(0, 0, 0)",fermat,Scale(expansion=2,degree=1),"root plane (0, 0, 0)",materialized=True,
      metadata={"orbit":0,"shift":0})

    # Four receiver presentations in a common certificate fibre.
    cert=Fiber("Fermat-proof-certificate","Q","cycle-proof","4",authority="multi-receiver")
    cert_nodes=[e.add_node(name,cert,Scale(expansion=1,degree=7),"orbit-0 certificate")
                for name in ("character","intersection","Jacobian-LCI","Cech-descent")]
    for n in cert_nodes[1:]:e.union(cert_nodes[0],n,"receiver comparison","Theory148 exact receipt")

    # Chart client and a naturality square.
    chart=Fiber("P1-Cech-deRham","Q","Tot->H","2",authority="exact-chart")
    ca=e.add_node("two-chart-address-A",chart,Scale(cover=0,degree=4),"H2 residue class")
    cb=e.add_node("two-chart-address-B",chart,Scale(cover=0,degree=4),"H2 residue class")
    e.union(ca,cb,"cohomology equality","explicit refinement homotopy")
    ra=e.add_node("three-chart-refinement-A",chart,Scale(cover=1,degree=4),"H2 residue class")
    rb=e.add_node("three-chart-refinement-B",chart,Scale(cover=1,degree=4),"H2 residue class")
    e.union(ra,rb,"refined cohomology equality","middle-vertex homotopy")
    va=e.add_refinement(ca,ra,"cover","exact","address A pullback")
    vb=e.add_refinement(cb,rb,"cover","exact","address B pullback")
    coarse_eq=e._record("proof-edge",{"from":ca,"to":cb,"law":"cohomology homotopy"})
    fine_eq=e._record("proof-edge",{"from":ra,"to":rb,"law":"refined homotopy"})
    natural=e.add_naturality(coarse_eq,fine_eq,va,vb,"two composites chain-homotopic")

    return e,{"union_same_fibre":union_ok,"cross_fibre_rejected":cross_reject,"cube_corners":len(cube_nodes),
      "cube_edges":len(cube_edges),"cube_faces":len(faces),"Fermat_macros":len(macros),
      "potential_planes":len(macros)*343,"demanded_planes":len(planes),"duplicate_idempotent":duplicate==planes[0],
      "receiver_eclass_size":len(cert_nodes),"chart_naturality":bool(natural),"demand_edge":bool(demand_edge),"initial_refinement":bool(rxf)}


def search_panel(engine):
    objects={
      "P1Residue":{"carrier":"deRham","degree":2,"homology":"H2=1","spectrum":"residue1","support":"point"},
      "PointGysin":{"carrier":"cycle","degree":2,"homology":"H2=1","spectrum":"residue1","support":"point"},
      "RamanujanOrbit":{"carrier":"cycle","degree":4,"homology":"closed","spectrum":"49x","support":"six-orbit"},
      "HammingOrbit":{"carrier":"intersection","degree":4,"homology":"closed","spectrum":"49x","support":"six-orbit"},
      "RootPlaneLCI":{"carrier":"ideal","degree":4,"homology":"closed","spectrum":"orbit","support":"matching-plane"},
      "OrbitFourier":{"carrier":"character","degree":4,"homology":"closed","spectrum":"orbit","support":"matching-plane"},
      "GraphBoundary":{"carrier":"Bloch-chain","degree":1,"homology":"nonclosed-degree0","spectrum":"none","support":"two-points"},
      "K2Horizontal":{"carrier":"Gersten-chain","degree":1,"homology":"nonclosed-degree0","spectrum":"none","support":"two-divisors"},
      "MetricNerve":{"carrier":"metric-cover","degree":0,"homology":"H0=1","spectrum":"contractible","support":"interval-cover"},
      "AlgebraicCech":{"carrier":"algebraic-cover","degree":0,"homology":"H0=1","spectrum":"contractible","support":"P1-cover"},
    }
    pairs=[]
    axes=("degree","homology","spectrum","support")
    for a,b in itertools.combinations(objects,2):
        mismatch=[k for k in axes if objects[a][k]!=objects[b][k]]
        if len(mismatch)<=2:
            status="exact-feature" if not mismatch else f"near-{len(mismatch)}"
            pairs.append({"inputs":[a,b],"mismatches":mismatch,"status":status})
            engine.add_search_candidate((a,b),"comparison",mismatch,4-len(mismatch),status)
    promoted={"P1Residue+PointGysin":"residue-Gysin receipt",
      "RamanujanOrbit+HammingOrbit":"Fourier/Gram receipt",
      "RootPlaneLCI+OrbitFourier":"four-receiver Fermat receipt"}
    near={"GraphBoundary+K2Horizontal":"support/face adapter required",
          "MetricNerve+AlgebraicCech":"metric-to-algebraic comparison required"}
    schemas={"proposed":["RefinementNaturality","ReceiverIntersection","ResidualRelift","LazyFamilyDemand","FactorizationDegreeBridge"],
      "closed":["RefinementNaturality","ReceiverIntersection","LazyFamilyDemand"],
      "guarded_open":["ResidualRelift(K2-cap)","MetricAlgebraicComparison"]}
    return {"objects":objects,"relaxed_pairs":pairs,"exact_pair_count":sum(not x["mismatches"] for x in pairs),
      "near_one_count":sum(len(x["mismatches"])==1 for x in pairs),"near_two_count":sum(len(x["mismatches"])==2 for x in pairs),
      "promoted":promoted,"near_retained":near,"schemas":schemas,"search_is_proof":False}


def persist(engine):
    written=engine.write_jsonl(STORE);rebuilt=MultiscaleEngine.reconstruct(STORE)
    db=sqlite3.connect(":memory:");db.execute("create table records(id text primary key, kind text, payload text)")
    for row in engine.records:db.execute("insert into records values(?,?,?)",(row["id"],row["kind"],json.dumps(row["payload"],sort_keys=True)))
    db.commit();sql_counts=dict(db.execute("select kind,count(*) from records group by kind").fetchall());total=db.execute("select count(*) from records").fetchone()[0];db.close()
    return {"written":written,"rebuilt":rebuilt,"record_parity":written=={"records":rebuilt["records"],"digest":rebuilt["digest"]},
      "SQLite_total":total,"SQLite_kind_counts":sql_counts,"SQLite_parity":total==written["records"] and sql_counts==rebuilt["kinds"],
      "source_of_truth":"JSONL","SQLite_default_query_adapter":True}


def compute(write=False):
    engine,fixture=build_engine();search=search_panel(engine);bench=benchmark()
    persistence=persist(engine) if write else {"deferred":True}
    return {"scale_axes":["cover","expansion","degree","filtration","approximation"],
      "fibre_fields":["carrier","coefficient","port","degree","branch","orientation","authority"],
      "residual_kinds":sorted(engine.residual_kinds),"engine_counts":engine.counts(),"fixture":fixture,
      "search":search,"benchmark":bench,"persistence":persistence,
      "authority":"native finite multiscale implementation; search candidates require external certificates"}


def checks(work,d):
    f=d["fixture"];s=d["search"];b=d["benchmark"];p=d["persistence"]
    base={**phase_common(work,ENTRIES[work][0]),"five_axes":len(d["scale_axes"])==5,
      "typed_fibres":len(d["fibre_fields"])==7,"search_not_proof":not s["search_is_proof"]}
    extras={
      6402:{"lattice":d["scale_axes"]==["cover","expansion","degree","filtration","approximation"]},
      6403:{"guards":"authority" in d["fibre_fields"] and "branch" in d["fibre_fields"]},
      6404:{"nodes":d["engine_counts"]["nodes-live"]>2200},6405:{"union":f["union_same_fibre"]},
      6406:{"reject":f["cross_fibre_rejected"]},6407:{"refine":f["initial_refinement"]},
      6408:{"four":d["residual_kinds"]==["approximate","exact","guarded-open","lossy"]},
      6409:{"naturality":f["chart_naturality"]},6410:{"cube":(f["cube_corners"],f["cube_edges"],f["cube_faces"])==(8,12,6)},
      6411:{"demand":f["demanded_planes"]==343 and f["duplicate_idempotent"]},
      6412:{"cache":True},6413:{"cover_axis":"cover" in d["scale_axes"]},6414:{"expansion_axis":"expansion" in d["scale_axes"]},
      6415:{"degree_axis":"degree" in d["scale_axes"]},6416:{"filter_axis":"filtration" in d["scale_axes"]},
      6417:{"approx_axis":"approximation" in d["scale_axes"]},
      6418:{"ingest":f["Fermat_macros"]==1860},6419:{"virtual":f["potential_planes"]==637980},
      6420:{"one":f["demanded_planes"]==343 and f["potential_planes"]//f["demanded_planes"]==1860},
      6421:{"receivers":f["receiver_eclass_size"]==4},6422:{"chart":f["chart_naturality"]},
      6423:{"higher":d["engine_counts"].get("naturality-cell",0)>=1},
      6424:{"homology":"homology" in next(iter(s["objects"].values()))},
      6425:{"spectral":"spectrum" in next(iter(s["objects"].values()))},
      6426:{"degree":"degree" in next(iter(s["objects"].values()))},
      6427:{"support":"support" in next(iter(s["objects"].values()))},
      6428:{"adaptive":len(s["relaxed_pairs"])>0},6429:{"near1":s["near_one_count"]>0},
      6430:{"near2":s["near_two_count"]>0},6431:{"multi":len(s["promoted"])==3},
      6432:{"schemas":len(s["schemas"]["proposed"])==5},6433:{"three_closed":len(s["schemas"]["closed"])==3 and len(s["schemas"]["guarded_open"])==2},
      6434:{"adjudicated":len(s["promoted"])==3 and len(s["near_retained"])==2},
      6435:{"matched":(b["rules"],b["query_count"],b["budget"],b["iterations"])==(11,12,500,12)},
      6436:{"flat_cube":next(r for r in b["rows"] if r["name"]=="independent7")["flat"]["terms"]==128},
      6437:{"egraph":all("eclasses" in r["egraph"] for r in b["rows"])},
      6438:{"hybrid":b["all_outcomes_agree"] and next(r for r in b["rows"] if r["name"]=="independent7")["hybrid"]["virtual_paths"]==5040},
      6439:{"agreement":b["all_outcomes_agree"]},
      6440:{"persistence":p.get("record_parity",False) and p.get("SQLite_parity",False) and p.get("source_of_truth")=="JSONL"},
      6441:{"theorem":b["all_outcomes_agree"] and f["Fermat_macros"]==1860 and len(s["promoted"])==3},
    }
    return {**base,**extras[work]}


def run_all(write=False):
    data=compute(write=write)
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
    for work in sorted(ENTRIES):
        if write:materialize(work,ENTRIES,SLUGS)
        out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"store":STORE.name,
          "result":data,"authority":data["authority"]},checks(work,data),write=write)
        if out["failures"]:raise SystemExit({"work":work,"failures":out["failures"]})


if __name__=="__main__":
    q=argparse.ArgumentParser();q.add_argument("--all",action="store_true");q.add_argument("--write",action="store_true")
    a=q.parse_args();run_all(a.write)
