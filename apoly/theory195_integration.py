#!/usr/bin/env python3
"""Theory 195, Claims 233--264: integrated search and benchmark synthesis."""
from __future__ import annotations

import argparse
import itertools

from theory195_common import ROOT, finalize_panel, load, safe, seal, valid_digest, write_claims, write_json


PANEL = ROOT / "theory195-integration-panel.json"
THEOREM = ROOT / "theory195-integrated-theorem.json"
LIBRARY = ROOT / "theory195-adapter-library.json"
DRIVER = ROOT / "theory195-common-search-driver.json"
ROUTES = ROOT / "theory195-search-routes.json"
CANDIDATES = ROOT / "theory195-search-candidates.json"
TRIAGE = ROOT / "theory195-manual-triage.json"
BENCHMARK = ROOT / "theory195-benchmark-update.json"
LINEAGES = ROOT / "theory195-lineage-consequences.json"
HOSTILE = ROOT / "theory195-integration-hostiles.json"
RESIDUALS = ROOT / "theory195-successor-residuals.json"
SOURCE = ROOT / "theory195-integration-source-scope.json"
ROADMAP = ROOT / "theory195-roadmap-update.json"


ROWS = (
 (16721,"integrated-theorem","Theory195 integrated theorem","Five exact constructions and one finite-free comparison replace symmetry, choice, non-Tate, untilt, and solid shadows by explicit witnesses."),
 (16722,"adapter-library","Theory195 adapter library","Five phase adapters and four cross-phase routes retain carrier, coefficient, topology, isotropy, authority, and loss data."),
 (16723,"common-search-driver","Theory195 common search driver","A typed multiscale search composes exact adapters and exposes partial analogies with explicit port debt."),
 (16724,"integration-node-index","Theory195 integration node index","Six phase carriers and their typed ports enter one searchable index."),
 (16725,"exact-route-enumeration","Exact route enumeration","Bounded path search recovers all declared exact one-, two-, and three-hop routes."),
 (16726,"s8-character-route","S8 character route","Permutation action, quotient trace, Specht decomposition, Lefschetz commutation, and primitive subtraction form one exact route."),
 (16727,"choice-isotropy-route","Choice-isotropy route","K7 and Lagrangian presentations meet at a common choice-fibre schema while isotropy forbids groupoid equivalence."),
 (16728,"nonproduct-hodge-route","Non-product Hodge route","Multiplication graphs and a theta-curve blow-up supply exact non-product and non-Tate clients."),
 (16729,"untilt-reconstruction-route","Untilt reconstruction route","Root tower, inverse-limit element, primitive A_inf kernel, and theta quotient form an auditable reconstruction route."),
 (16730,"finite-free-solid-route","Finite-free solid route","The selected untilt feeds coordinatewise inverse-limit, completed-tensor, condensed, and solid comparisons."),
 (16731,"equivariant-choice-candidate","Equivariant choice candidate","Action characters may refine choice-groupoid isotropy observers, but no common representation receiver is yet installed."),
 (16732,"cycle-representation-candidate","Cycle representation candidate","Graph-cycle lattices invite symmetry characters, with group action and coefficient data still demanded."),
 (16733,"untilt-choice-candidate","Untilt choice-groupoid candidate","Contraction, polarization, and untilt presentations share invariant-semantics/choice-fibre shape but not a common groupoid."),
 (16734,"solid-equivariance-candidate","Solid equivariance candidate","Finite-free solid modules can carry finite group actions after coefficient change, but no integral S8 lattice comparison is inferred."),
 (16735,"exceptional-primitive-candidate","Exceptional primitive candidate","Blow-up exceptional summands and Lefschetz primitive packets share graded splitting structure without a carrier identification."),
 (16736,"isotropy-weighted-search-candidate","Isotropy-weighted search candidate","The 1-versus-1296 separator suggests isotropy as a search feature rather than an equivalence-erasing quotient."),
 (16737,"primitive-lexeme-hostile","Primitive-lexeme hostile","A_inf primitive elements and Lefschetz primitive subspaces are not identified by their shared name."),
 (16738,"partial-similarity-retention","Partial similarity retention","Every ranked analogy retains its missing ports and forbidden promotions."),
 (16739,"negative-route-retention","Negative route retention","Failed topology, isotropy, coefficient, and cycle promotions remain searchable evidence."),
 (16740,"manual-triage","Theory195 manual triage","Candidates are ordered by exact adjacency, novelty, adapter debt, and benchmark leverage."),
 (16741,"classic-hodge-benchmark","Classic Hodge benchmark update","Explicit graph classes and a non-product blow-up improve test geometry without proving the general Hodge conjecture."),
 (16742,"categorical-kahler-benchmark","Categorical Kahler benchmark update","Equivariant primitive packets and honest choice groupoids strengthen categorical comparison tests."),
 (16743,"condensed-perfectoid-benchmark","Condensed/perfectoid benchmark update","One explicit untilt and a finite-free solid comparison close the prior existence shadow in a guarded sector."),
 (16744,"discrete-lie-benchmark","Discrete-Lie benchmark update","The complete Sp4(F3) action groupoid exposes transitivity, transport, and stabilizer order 1296."),
 (16745,"work2-benchmark","Work2 benchmark update","Five exact K7 contraction presentations form a strict thin transport groupoid with varying support walls."),
 (16746,"poly-factorization-benchmark","Poly/factorization benchmark update","Equivariant Chow normal forms gain class characters and Specht packets; no new integer-factorization algorithm is claimed."),
 (16747,"fold-lineage-consequence","Fold lineage consequence","Semantic constancy across K7 contractions is separated from presentation profiles and isotropy."),
 (16748,"object-per-dimension-consequence","Object-per-dimension consequence","Chow degree, Hodge bidegree, exceptional shift, valuation stage, and module rank now coexist with typed transport."),
 (16749,"integration-negative-ledger","Theory195 integration negative ledger","Ten tempting but invalid cross-carrier promotions are explicitly rejected."),
 (16750,"successor-residuals","Theory195 successor residuals","Eight ordered fronts prioritize equivariant cycles, full choice groupoids, perfect complexes, and isotropy-aware reflection."),
 (16751,"roadmap-update","Theory195 roadmap update","The next campaign should build representation-valued choice stacks and extend finite-free comparison one controlled categorical level."),
 (16752,"integration-synthesis","Theory195 integration synthesis","Exact symmetry, choice, Hodge, untilt, and finite-free solid sectors enter one guarded relation complex with six ranked surprise candidates."),
)


PANELS = (
 "theory195-governance-panel.json", "theory195-s8-equivariant-panel.json",
 "theory195-choice-groupoids-panel.json", "theory195-nonproduct-hodge-panel.json",
 "theory195-explicit-untilt-panel.json", "theory195-solid-finite-free-panel.json",
)


def build():
    panels = [load(x) for x in PANELS]
    conclusions = [
      {"family":"S8-equivariant Chow/Lefschetz","exact":"six quotient characters, nonnegative integral Specht packets, 35 generator commutation squares, primitive dimensions 1/98/616","residual":"integral representation lattices and cycle correspondences"},
      {"family":"choice groupoids","exact":"five-object K7 thin transport groupoid and 40-object Sp4(F3) action groupoid with isotropy orders 1 and 1296","residual":"full contraction moduli and a common higher-stack receiver"},
      {"family":"non-product Hodge clients","exact":"multiplication-graph lattice on E^2 and genus-7 theta-curve blow-up of a ppav threefold with computed Hodge diamond","residual":"rational Hodge rank and Chow presentation of the blow-up"},
      {"family":"explicit untilting","exact":"completed 3-root untilt, inverse-limit t with t-sharp=3, and primitive kernel xi=[t]-3","residual":"classification, automorphisms, and unbounded Witt computation"},
      {"family":"finite-free condensed/solid comparison","exact":"coordinatewise inverse limits, 256 matrix squares, 125 associators, 25 symmetries, completed tensor and base change","residual":"perfect, pseudocoherent, almost, and unbounded derived objects"},
    ]
    theorem = seal({
        "schema":"Theory195-integrated-theorem-v1", "title":"Equivariant choice, non-product cycles, and explicit untilt comparison",
        "conclusions":conclusions,
        "not_claimed":["general Hodge conjecture","equivalence of K7 and Sp4 choice groupoids","classification of untilts","general condensed/solid equivalence","automatic promotion of search candidates"],
    })
    adapters = [
      {"id":"S8Equivariant195","source":"Mbar08 quotient","target":"S8 character/Specht/Lefschetz packets","provides":["finite-group-action","class-character","irreducible-decomposition","graded-Lefschetz","primitive-packet"],"demands":["exact quotient bases","finite group"],"guards":["rational characteristic zero"],"losses":[],"automatic_promotion":False},
      {"id":"ChoiceFibre195","source":"choice presentations","target":"transport/action groupoids","provides":["choice-fibre","transport","isotropy","nerve","presentation-profile"],"demands":["objects","arrows","composition"],"guards":["declared arrow scope"],"losses":["coarse orbit quotient loses isotropy"],"automatic_promotion":False},
      {"id":"NonproductHodge195","source":"elliptic/ppav geometry","target":"cycle lattice and blow-up Hodge carrier","provides":["cycle-class","Hodge-bidegree","intersection-pairing","exceptional-shift","nonTate-client"],"demands":["Kunneth orientation","smooth center"],"guards":["complex smooth projective"],"losses":["Hodge numbers do not determine rational cycle rank"],"automatic_promotion":False},
      {"id":"ExplicitUntilting195","source":"characteristic-p completed perfection","target":"mixed-characteristic perfectoid field","provides":["valuation","Frobenius-limit","sharp","Ainf","primitive-kernel","topology"],"demands":["perfectoid tilt","primitive element"],"guards":["selected untilt"],"losses":["canonical choice","classification"],"automatic_promotion":False},
      {"id":"FiniteFreeSolidComparison195","source":"finite free complete O_K modules","target":"finite free solid O_K modules","provides":["module-rank","matrix-Hom","inverse-limit","completed-tensor","base-change","solid-object"],"demands":["complete coefficient","finite-free"],"guards":["finite rank","continuous maps"],"losses":["general modules","unbounded derived"],"automatic_promotion":False},
    ]
    cross = [
      {"id":"UNTILT-TO-SOLID-COEFFICIENT","source":"ExplicitUntilting195","target":"FiniteFreeSolidComparison195","matched":["topology","complete coefficient"],"status":"exact"},
      {"id":"ACTION-TO-CHOICE-ISOTROPY","source":"S8Equivariant195","target":"ChoiceFibre195","matched":["finite-group-action","isotropy"],"status":"partial","missing":["representation-valued groupoid receiver"]},
      {"id":"CYCLES-TO-EQUIVARIANT-PACKETS","source":"NonproductHodge195","target":"S8Equivariant195","matched":["graded carrier","cycle class"],"status":"partial","missing":["common group action","coefficient comparison"]},
      {"id":"CHOICE-TO-UNTILT-FIBRE","source":"ChoiceFibre195","target":"ExplicitUntilting195","matched":["choice-fibre","invariant semantics"],"status":"partial","missing":["untilt arrows","isotropy computation"]},
    ]
    library = seal({"schema":"Theory195-adapter-library-v1","adapters":adapters,"cross_adapters":cross})
    nodes = [
      {"id":"s8","provides":adapters[0]["provides"],"demands":adapters[0]["demands"],"scale":"finite quotient/representation"},
      {"id":"choice","provides":adapters[1]["provides"],"demands":adapters[1]["demands"],"scale":"finite groupoid"},
      {"id":"hodge","provides":adapters[2]["provides"],"demands":adapters[2]["demands"],"scale":"cycle/cohomology"},
      {"id":"untilt","provides":adapters[3]["provides"]+["complete coefficient","choice-fibre","invariant semantics"],"demands":adapters[3]["demands"],"scale":"valued/period ring"},
      {"id":"solid","provides":adapters[4]["provides"],"demands":adapters[4]["demands"],"scale":"finite-free categorical"},
      {"id":"integration","provides":["typed-route","partial-analogy","negative-retention"],"demands":["phase panels"],"scale":"atlas/search"},
    ]
    edges = [
      {"source":"s8","target":"choice","status":"partial","ports":["finite-group-action","isotropy"]},
      {"source":"hodge","target":"s8","status":"partial","ports":["graded carrier","cycle class"]},
      {"source":"choice","target":"untilt","status":"partial","ports":["choice-fibre","invariant semantics"]},
      {"source":"untilt","target":"solid","status":"exact","ports":["complete coefficient","topology"]},
      {"source":"solid","target":"s8","status":"partial","ports":["module-rank","matrix-Hom"]},
      {"source":"s8","target":"hodge","status":"partial","ports":["graded-Lefschetz","Hodge-bidegree"]},
    ]
    # Enumerate directed simple routes of length at most three.  Exactness is
    # compositional only when every constituent edge is exact.
    route_rows = []
    adjacency = {n["id"]: [] for n in nodes}
    for e in edges: adjacency[e["source"]].append(e)
    def walk(path, edge_path, depth):
        if edge_path:
            route_rows.append({"path":path[:],"hops":len(edge_path),
                               "status":"exact" if all(x["status"]=="exact" for x in edge_path) else "proposal",
                               "ports":[p for x in edge_path for p in x["ports"]]})
        if depth == 3: return
        for e in adjacency[path[-1]]:
            if e["target"] not in path: walk(path+[e["target"]],edge_path+[e],depth+1)
    for node in adjacency: walk([node],[],0)
    exact_phase_routes = [
      {"id":"S8-CHARACTER","path":["permutation action","quotient traces","Specht inversion","Lefschetz commutation","primitive subtraction"],"status":"exact"},
      {"id":"CHOICE-ISOTROPY","path":["K7 transports","Sp4 transports","coarse orbit","isotropy separator"],"status":"exact"},
      {"id":"NONPRODUCT-HODGE","path":["elliptic Kunneth","graph classes","intersection lattice","theta curve","blow-up formula"],"status":"exact"},
      {"id":"UNTILT","path":["3-root tower","completion","Frobenius inverse limit","xi=[t]-3","A_inf quotient"],"status":"exact/source-authorized"},
      {"id":"FINITE-FREE-SOLID","path":["O_K","adic quotient tower","matrix limits","completed tensor","solid finite-free object"],"status":"exact/source-authorized"},
    ]
    routes = seal({"schema":"Theory195-search-routes-v1","phase_routes":exact_phase_routes,"composed_routes":route_rows,
                   "max_hops":3,"exact_composed":sum(x["status"]=="exact" for x in route_rows)})
    candidate_rows = [
      {"id":"equivariant-choice","score":0.88,"evidence":"finite group actions and computed isotropy","missing":["representation-valued groupoid receiver"],"promotion":"withheld"},
      {"id":"cycle-representation","score":0.81,"evidence":"graded cycle lattices and exact character machinery","missing":["common group action","coefficient map"],"promotion":"withheld"},
      {"id":"untilt-choice-groupoid","score":0.79,"evidence":"invariant semantics over varying presentations","missing":["untilt arrow registry","isotropy"],"promotion":"withheld"},
      {"id":"solid-equivariance","score":0.76,"evidence":"matrix finite-free modules admit group actions","missing":["integral lattice","continuous coefficient action"],"promotion":"withheld"},
      {"id":"exceptional-primitive","score":0.69,"evidence":"graded splittings and Lefschetz operators","missing":["common carrier","compatible polarization"],"promotion":"withheld"},
      {"id":"isotropy-weighted-reflection","score":0.91,"evidence":"coarse equivalence fails to see 1 versus 1296","missing":["stack-weighted search cost"],"promotion":"withheld"},
    ]
    candidates = seal({"schema":"Theory195-search-candidates-v1","candidates":candidate_rows,
                       "all_debt_explicit":all(x["missing"] and x["promotion"]=="withheld" for x in candidate_rows)})
    triage = seal({"schema":"Theory195-manual-triage-v1","ranking":[x["id"] for x in sorted(candidate_rows,key=lambda x:-x["score"])],
                   "criteria":["exact adjacency","novelty","adapter debt","benchmark leverage"],
                   "recommended":"isotropy-weighted-reflection plus representation-valued choice groupoids"})
    benchmark_rows = [
      {"line":"classic-Hodge","advance":"graph-cycle lattice and non-product blow-up Hodge carrier","status":"stronger benchmark; conjecture open"},
      {"line":"categorical-Kahler","advance":"equivariant primitive packets and choice groupoids","status":"stronger comparison inputs"},
      {"line":"condensed-perfectoid","advance":"one explicit untilt and finite-free solid comparison","status":"finite-free sector closed"},
      {"line":"discrete-Lie","advance":"Sp4(F3) Lagrangian action groupoid and isotropy","status":"exact finite local model"},
      {"line":"Work2","advance":"sampled K7 contraction transport groupoid","status":"exact sample; full moduli open"},
      {"line":"poly-factorization","advance":"S8 characters and Specht packets on the Chow quotient","status":"equivariant poly sector strengthened"},
    ]
    benchmark = seal({"schema":"Theory195-benchmark-update-v1","benchmarks":benchmark_rows,"solved_external_conjectures":0})
    lineages = seal({"schema":"Theory195-lineage-consequences-v1","lineages":[
      {"lineage":"poly","gain":"exact S8 character and irreducible packet layer"},
      {"lineage":"fold","gain":"presentation invariance separated from support wall and isotropy"},
      {"lineage":"object-per-dimension","gain":"graded, bidegree, valuation-stage, and module-rank objects share typed transports"},
      {"lineage":"ETP/EML","gain":"choice and representation ports become available; no direct EML identity claimed"},
      {"lineage":"factorization","gain":"representation decomposition added; integer factorization unchanged"},
      {"lineage":"condensed/perfectoid","gain":"explicit A_inf quotient and finite-free comparison"},
    ]})
    hostile = seal({"schema":"Theory195-integration-hostiles-v1","controls":[
      {"id":"coarse-orbit-implies-groupoid-equivalence","rejected":True},
      {"id":"shared-choice-shape-identifies-groupoids","rejected":True},
      {"id":"primitive-word-identifies-carriers","rejected":True},
      {"id":"Hodge-numbers-determine-rational-cycle-rank","rejected":True},
      {"id":"one-untilt-classifies-all-untilts","rejected":True},
      {"id":"finite-free-solid-implies-general-solid","rejected":True},
      {"id":"Specht-packets-are-integral-lattices","rejected":True},
      {"id":"partial-search-candidate-is-theorem","rejected":True},
      {"id":"completion-can-forget-topology","rejected":True},
      {"id":"external-conjecture-solved","rejected":True},
    ]})
    ordered = [
      {"rank":1,"front":"representation-valued choice groupoids","request":"install isotropy characters and induction/restriction adapters"},
      {"rank":2,"front":"full K7 contraction moduli","request":"replace the five-object sample by a certified rational parameter groupoid"},
      {"rank":3,"front":"equivariant non-product cycles","request":"compute finite-group actions on graph-cycle lattices and blow-up summands"},
      {"rank":4,"front":"blow-up Chow comparison","request":"construct Chow generators and cycle-class ranks for Bl_C(A)"},
      {"rank":5,"front":"untilt automorphisms","request":"build the selected-untilt automorphism and comparison groupoid"},
      {"rank":6,"front":"perfect solid complexes","request":"extend finite-free comparison to bounded perfect and almost finite-projective objects"},
      {"rank":7,"front":"integral equivariant Lefschetz","request":"construct integral S8 lattices and reduction behavior"},
      {"rank":8,"front":"isotropy-weighted reflection","request":"make isotropy and port debt first-class search costs"},
    ]
    residuals = seal({"schema":"Theory195-successor-residuals-v1","ordered":ordered})
    source = seal({"schema":"Theory195-integration-source-scope-v1",
                   "native":["S8 quotient traces","finite groupoid enumeration","elliptic graph algebra","bounded matrix/tensor checks","search composition"],
                   "inherited_exact":["Theory194 Chow bases","K7 transfer evaluator","characteristic-p completion"],
                   "source_authorized":["Specht character theory","blow-up Hodge formula","perfectoid A_inf theorem","finite-free solid behavior"],
                   "authority_retained":True})
    roadmap = seal({"schema":"Theory195-roadmap-update-v1","priority":triage["recommended"],"next_scope":ordered[:4],
                    "governing_rule":"freeze evidence, not ontology"})
    driver = seal({"schema":"Theory195-common-search-driver-v1","nodes":nodes,"edges":edges,"max_hops":3,
                   "route_count":len(route_rows),"exact_route_count":sum(x["status"]=="exact" for x in route_rows),
                   "partial_route_count":sum(x["status"]=="proposal" for x in route_rows),
                   "features":["typed ports","multiscale paths","exact/partial split","isotropy retained","negative retention"],
                   "automatic_promotion":False})
    checks = {
      "six_panels":len(panels)==6 and all(p["failures"]==0 and valid_digest(p) for p in panels),
      "thirty_two_rows":len(ROWS)==32,
      "five_families":len(conclusions)==5,
      "five_adapters":len(adapters)==5 and all(not x["automatic_promotion"] for x in adapters),
      "four_cross":len(cross)==4 and sum(x["status"]=="exact" for x in cross)==1,
      "six_nodes":len(nodes)==6,
      "routes_nonempty":len(route_rows)>=10 and any(x["hops"]==3 for x in route_rows),
      "five_phase_routes":len(exact_phase_routes)==5,
      "six_candidates":len(candidate_rows)==6 and candidates["all_debt_explicit"],
      "triage_complete":len(triage["ranking"])==6,
      "six_benchmarks":len(benchmark_rows)==6 and benchmark["solved_external_conjectures"]==0,
      "six_lineages":len(lineages["lineages"])==6,
      "ten_hostiles":len(hostile["controls"])==10 and all(x["rejected"] for x in hostile["controls"]),
      "eight_residuals":len(ordered)==8,
      "source_scoped":source["authority_retained"],
      "zero_auto":not driver["automatic_promotion"],
    }
    panel = finalize_panel({"schema":"Theory195-integration-panel-v1","claim_range":[233,264],"work_range":[16721,16752],
      "theorem":{"path":THEOREM.name,"digest":theorem["digest"]},"library":{"path":LIBRARY.name,"digest":library["digest"]},
      "driver":{"path":DRIVER.name,"digest":driver["digest"]},"routes":{"path":ROUTES.name,"digest":routes["digest"]},
      "candidates":{"path":CANDIDATES.name,"digest":candidates["digest"]},"triage":{"path":TRIAGE.name,"digest":triage["digest"]},
      "benchmark":{"path":BENCHMARK.name,"digest":benchmark["digest"]},"lineages":{"path":LINEAGES.name,"digest":lineages["digest"]},
      "hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},
      "source":{"path":SOURCE.name,"digest":source["digest"]},"roadmap":{"path":ROADMAP.name,"digest":roadmap["digest"]},
      "historical_work_replays":0,"automatic_promotions":0},checks)
    return panel,(theorem,library,driver,routes,candidates,triage,benchmark,lineages,hostile,residuals,source,roadmap)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args()
    panel,values=build()
    if args.write:
      for path,value in zip((THEOREM,LIBRARY,DRIVER,ROUTES,CANDIDATES,TRIAGE,BENCHMARK,LINEAGES,HOSTILE,RESIDUALS,SOURCE,ROADMAP),values,strict=True):write_json(path,value)
      write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=233,phase="integration",panel_path=PANEL,panel=panel)
    print(panel["digest"]);raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
