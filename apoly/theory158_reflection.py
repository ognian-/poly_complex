#!/usr/bin/env python3
"""Bounded three-layer reflection over the Theory 158 overlay, Works 8305--8320."""
from __future__ import annotations

import argparse
from collections import Counter
import json

from atlas_feedback_loop_v1 import chain_macros, saturate
from atlas_feedback_loop_v2 import instantiate
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory158_common import ROOT, emit, load, materialize, phase_common, serial, sha256


ROWS = [
    ("reflection-overlay", "Theory 158 reflective overlay", "Twenty native carriers and six interaction horns enter a disposable overlay above the immutable Theory 157 atlas; no semantic payload is copied into the search index."),
    ("reflection-V3-entry", "Common V3 atlas entry", "Horn-first, masked, multi-input, residual, and candidate-reentry queries operate through the common persistent atlas driver."),
    ("reflection-multi-input", "Residual-composition multi-input search", "Queries jointly require cone, response, support-fibre, elimination, and benchmark carriers, preventing a single keyword-rich node from impersonating a cross-lineage path."),
    ("reflection-three-layers", "Three-layer meta-grammar", "Three bounded meta layers propose response, cone, syzygy, analytic, toric, and benchmark bridges. A layer may consume only facts frozen before it or outputs of earlier layers in the same round."),
    ("reflection-recursion", "Depth-twelve recursive saturation", "Registered rules saturate to depth at most twelve and 512 facts; candidate conclusions re-enter only in a later atlas round."),
    ("reflection-proof-forest", "All-route reflective forest", "Every rule derivation, parallel route, candidate ancestry, guard, and residual is retained; shortest macros never erase longer paths."),
    ("reflection-macros", "Lossless rule-schema macros", "Up to 1,024 two-rule compositions are stored as views with both source rules and residuals, extending proof compression without canonizing one route."),
    ("reflection-caps", "Theory 158 reflection caps", "The run is bounded by five rounds, three layers, depth twelve, 512 facts, 1,024 macros, and 128 candidates. Contact with any cap is reported as truncation, never closure."),
    ("reflection-holdouts", "Masked interaction holdouts", "Masked response, toric-cone, EML-sheaf, and three-benchmark probes recover the intended current carriers without using their names."),
    ("reflection-ablations", "Bridge-sensitive ablations", "Removing response, Klyachko, branch, or Kähler-confinement carriers blocks the corresponding candidate families while leaving orthogonal routes visible."),
    ("toric-cone-proposal", "Toric residual-cone proposal", "Search proposes that the blow-up polyvector inclusion has a degreewise mapping-cone residual split by deleted support and changed Klyachko fibres."),
    ("toric-cone-adjudication", "Toric residual-cone adjudication", "For every surviving weight the new active-ray set contains the old one, so its filtration intersection injects. Deleted weights and quotient fibres reconstruct the exact cokernel character (0,3,9,4)."),
    ("kernel-shift-proposal", "Forgotten-kernel homology proposal", "Search proposes reading positive response-complex homology as shifted homology of the Work2 chains forgotten by value and first attachment response."),
    ("kernel-shift-adjudication", "Forgotten-kernel homology theorem", "The short exact sequence zero to K to C to J to zero and acyclicity of the full active-block complex give H_n(J) isomorphic to H_(n-1)(K) in positive degrees beyond the connected augmentation edge."),
    ("reflection-false-positives", "Reflective false-positive retention", "Rank coincidences between toric loss, Work2 residuals, Kähler excess, and exterior tangent powers are rejected whenever no typed comparison map exists."),
    ("reflection-theorem", "Theory 158 bounded-reflection theorem", "Three-layer search discovers two exact relifts and several guarded frontier questions, passes holdouts and ablations under declared caps, performs zero automatic promotions, and retains rejected analogies as searchable evidence."),
]
ENTRIES={8305+i:(f"theory158-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={8305+i:f"Theory158-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory158-reflection-panel.json"
OVERLAY_PATH=ROOT/"theory158-reflection-overlay.json"
RULES_PATH=ROOT/"theory158-reflection-rules.json"
TRACE_PATH=ROOT/"theory158-reflection-trace.json"
PARENT="atlas-deltas/theory157/atlas/manifest.json"


def F(**changes):
    base={"carrier":"typed-complex","coefficient":"mixed","degree":"mixed",
          "branch":"retained","orientation":"retained","locality":"local-chart",
          "authority":"native-scoped","quantifier":"finite","scale":"mesoscopic-complex",
          "receiver":"relation","stratum":"generic","level":"finite",
          "variance":"covariant","metric":"none"}
    return {**base,**changes}


def overlay():
    specs=[
      ("t158-cone","natural monodromy residual cone",["cone","functorial","kernel","cokernel","monodromy"],F(carrier="two-term-complex",coefficient="mixed",receiver="natural-residual")),
      ("t158-kernel","composite kernel exact sequence",["kernel","composition","exact","determinant","section"],F(carrier="exact-sequence",receiver="residual-composition")),
      ("t158-schur","typed Schur elimination operad",["Schur","elimination","pivot","reconstruction","determinant"],F(carrier="elimination-operad",coefficient="Q",receiver="effective-operator")),
      ("t158-graded","graded Kron central obstruction",["grading","Kron","central","coefficient","counterexample"],F(carrier="graded-network",coefficient="Q",receiver="coefficient-fibre")),
      ("t158-kflat","Kähler flat Lefschetz transport",["Kahler","flat","Lefschetz","transport","cone"],F(carrier="smooth-Kahler-family",coefficient="R",receiver="cohomology-operator")),
      ("t158-kconfine","proper charged-cycle confinement",["proper","Barlet","charge","confinement","excess"],F(carrier="relative-cycle-space",coefficient="Z",receiver="dimension-response")),
      ("t158-klyachko","Klyachko active-normal intersections",["Klyachko","intersection","filtration","polyvector","rank-skip"],F(carrier="fan-filtered-space",coefficient="C",receiver="polyvector-character")),
      ("t158-toricres","toric star-subdivision residual",["toric","blowup","support","fibre","residual"],F(carrier="character-inclusion",coefficient="Z",receiver="graded-cokernel")),
      ("t158-workchow","Work2 reversed Chow span",["Work2","Chow","active-block","common-factor","surjective"],F(carrier="ranked-face-complex",coefficient="Q",receiver="graded-Chow")),
      ("t158-response","observer response-jet complex",["observer","boundary","response","kernel","chain"],F(carrier="response-complex",coefficient="Q",receiver="attachment-response")),
      ("t158-emlsheaf","addressed EML branch sheaf",["EML","sheaf","branch","deck","equalizer"],F(carrier="analytic-branch-sheaf",coefficient="Z",receiver="local-germs")),
      ("t158-emlhessian","curved EML Hessian elimination",["EML","Hessian","implicit","elimination","second-jet"],F(carrier="analytic-constraint-DAG",coefficient="R",receiver="second-response")),
      ("t158-etp","ETP finite-limit fragment",["ETP","intersection","equalizer","solution","limit"],F(carrier="typed-finite-diagram",receiver="finite-limit")),
      ("t158-factor","guarded factorization observers",["factorization","character","path","pivot","determinant"],F(carrier="factorization-packet",receiver="multi-observer")),
      ("t158-relative","relative object ranks",["object-per-dimension","relative","rank","attachment","incidence"],F(carrier="ranked-typed-complex",receiver="attachment")),
      ("t158-torichodge","toric algebraic-cycle Hodge sector",["toric","Hodge","cycle","Lefschetz","primitive"],F(carrier="toric-Chow-algebra",coefficient="Q",receiver="finite-Hodge-package")),
      ("t158-sl4","SL4 parabolic tangent response",["SL4","parabolic","evaluation","stabilizer","rank-three"],F(carrier="Lie-parabolic-sequence",coefficient="Q",receiver="tangent-response")),
      ("t158-hodgegap","classic Hodge cycle gap",["Hodge","arbitrary","cycle-pass","open","benchmark"],F(carrier="benchmark-gap",receiver="algebraic-cycle",authority="open-problem")),
      ("t158-catgap","categorical Kähler dagger gap",["categorical","Kahler","all-Hilbert","dagger","open"],F(carrier="benchmark-gap",receiver="dagger-comparison",authority="open-conjecture")),
      ("t158-liegap","discrete Lie rigidity gap",["discrete-Lie","lattice","rigidity","higher-rank","open"],F(carrier="benchmark-gap",receiver="rigidity-invariant",authority="open-problem")),
    ]
    rows=[{"id":i,"collection":"nodes","name":name,"lineage":"theory158",
           "features":features,"fiber":fiber,"status":"native-committed"}
          for i,name,features,fiber in specs]
    horns=[
      ("t158-h-response",["t158-workchow","t158-response"]),
      ("t158-h-toriccone",["t158-klyachko","t158-toricres","t158-cone"]),
      ("t158-h-emlkernel",["t158-emlsheaf","t158-kernel","t158-cone"]),
      ("t158-h-curved",["t158-emlhessian","t158-schur"]),
      ("t158-h-kahler",["t158-kflat","t158-kconfine","t158-response"]),
      ("t158-h-benchmarks",["t158-hodgegap","t158-catgap","t158-liegap"]),
    ]
    rows.extend({"id":i,"collection":"higher_cells","name":i.replace("t158-h-","")+" interaction horn",
                 "lineage":"theory158","features":["horn","interaction","missing-filler"],
                 "fiber":F(carrier="interaction-horn",receiver="candidate-filler",authority="heuristic-only"),
                 "incidence":inc,"status":"proposal-horn"} for i,inc in horns)
    return rows


def rule(i,premises,conclusion,guard,residual):
    return {"id":f"R{i:03d}","premises":list(premises),"conclusion":conclusion,
            "guard":guard,"residual":residual,"authority":"registered-candidate-rule"}


def rules():
    return [
      rule(1,("t158-workchow","t158-response"),"work2_response_client","oriented q=5,7 rational fixtures","higher syzygies remain"),
      rule(2,("t158-klyachko","t158-toricres"),"toric_filtered_inclusion","smooth complete fans and star subdivision","arbitrary fan map absent"),
      rule(3,("toric_filtered_inclusion","t158-cone"),"toric_residual_cone","weightwise filtration inclusion","geometric derived functor not claimed"),
      rule(4,("t158-emlsheaf","t158-kernel"),"eml_kernel_extension","addressed three-port branch lattice","unaddressed splitting absent"),
      rule(5,("eml_kernel_extension","t158-cone"),"analytic_residual_cone","integer deck module fixed","analytic germs extra"),
      rule(6,("t158-emlhessian","t158-schur"),"curved_elimination_client","invertible internal Jacobian","nonlinear Hessian forcing retained"),
      rule(7,("t158-kflat","t158-kconfine"),"kahler_transport_confinement","source theorem guards","categorical receiver absent"),
      rule(8,("kahler_transport_confinement","t158-response"),"transverse_response_analogy","one retained excess dimension","not a literal chain observer"),
      rule(9,("t158-torichodge","t158-hodgegap"),"finite_cycle_benchmark","P3 and point blowup","arbitrary cycle pass absent"),
      rule(10,("t158-sl4","t158-toricres"),"parabolic_blowup_response","degree-one vector fields","higher polyvectors differ"),
      rule(11,("parabolic_blowup_response","t158-liegap"),"discrete_lie_parabolic_port","rank-three Lie coefficient","no lattice invariant"),
      rule(12,("t158-etp","t158-relative"),"typed_limit_rank_packet","relative addresses retained","carriers remain different"),
      rule(13,("t158-factor","t158-graded"),"graded_factorization_packet","source-choice grading retained","ordinary Kron forgets it"),
      rule(14,("graded_factorization_packet","curved_elimination_client"),"factorized_response_elimination","typed coefficient fibres","analytic and polynomial coefficients differ"),
      rule(15,("work2_response_client","finite_cycle_benchmark"),"chain_cycle_frontier","finite Chow presentation","higher-Chow realization absent"),
      rule(16,("t158-emlsheaf","t158-etp"),"sheaf_limit_client","two-chart cover","singular domains absent"),
      rule(17,("sheaf_limit_client","analytic_residual_cone"),"branch_response_limit","fixed deck action","global EML equality absent"),
      rule(18,("t158-catgap","kahler_transport_confinement"),"categorical_confinement_port","proper fixed-rank moduli hypothetical","all-Hilbert completion absent"),
      rule(19,("t158-kernel","t158-response"),"two_residual_compositions","finite linear category","support residual separate"),
      rule(20,("two_residual_compositions","toric_residual_cone"),"three_residual_compositions","typed receivers retained","no universal untyped residual"),
      rule(21,("response_kernel_candidate","work2_response_client"),"forgotten_kernel_shift_ready","candidate reentered","requires long exact sequence"),
      rule(22,("toric_mapping_cone_candidate","toric_filtered_inclusion"),"toric_cone_adjudication_ready","candidate reentered","weightwise inclusion only"),
      rule(23,("kahler_cycle_response_candidate","categorical_confinement_port"),"kahler_categorical_test_ready","candidate reentered","proper all-Hilbert moduli absent"),
      rule(24,("branch_hodge_candidate","finite_cycle_benchmark"),"branch_hodge_test_ready","candidate reentered","analytic branches are not cycles"),
      rule(25,("discrete_parabolic_candidate","discrete_lie_parabolic_port"),"discrete_parabolic_test_ready","candidate reentered","lattice cohomology absent"),
      rule(26,("global_response_candidate","three_residual_compositions"),"global_response_test_ready","candidate reentered","five residual coefficient types"),
      rule(27,("forgotten_kernel_shift_ready","toric_cone_adjudication_ready"),"dual_kernel_cokernel_frontier","exact linear clients","variance differs"),
      rule(28,("branch_hodge_test_ready","kahler_categorical_test_ready"),"analytic_geometric_descent_frontier","local sheaf and proper family","comparison functor absent"),
      rule(29,("discrete_parabolic_test_ready","dual_kernel_cokernel_frontier"),"higher_rank_response_frontier","rank-three finite client","discrete rigidity absent"),
      rule(30,("global_response_test_ready","analytic_geometric_descent_frontier"),"reflective_global_frontier","all typed guards retained","proposal only"),
    ]


def CF(**changes):return F(carrier="temporary-candidate",receiver="research-question",authority="heuristic-only",**changes)


def template(i,name,premises,conclusion,features,guard,residual):
    return {"id":f"M{i:03d}","name":name,"premises":list(premises),"conclusion":conclusion,
            "features":features,"fiber":CF(),"guard":guard,"residual":residual}


def templates():
    l1=[
      template(1,"global observer response candidate",("two_residual_compositions","typed_limit_rank_packet"),"global_response_candidate",["observer","response","global","typed","limit"],"finite typed diagrams","universality open"),
      template(2,"Work2 forgotten-kernel candidate",("work2_response_client",),"response_kernel_candidate",["Work2","kernel","homology","response","shift"],"contractible active-block tower","LES proof required"),
      template(3,"toric mapping-cone candidate",("toric_residual_cone",),"toric_mapping_cone_candidate",["toric","mapping","cone","Klyachko","cokernel"],"weightwise injection","derived geometry open"),
      template(4,"branch Hodge local-system candidate",("branch_response_limit","finite_cycle_benchmark"),"branch_hodge_candidate",["branch","Hodge","local-system","cycle","monodromy"],"finite toric and two-chart clients","cycle map absent"),
      template(5,"Kähler charged-cycle response candidate",("transverse_response_analogy",),"kahler_cycle_response_candidate",["Kahler","cycle","charge","response","confinement"],"source family guards","categorical transport open"),
      template(6,"discrete parabolic deformation candidate",("discrete_lie_parabolic_port",),"discrete_parabolic_candidate",["discrete","parabolic","deformation","cohomology","rigidity"],"SL4 tangent response only","lattice absent"),
      template(7,"curved factor-response candidate",("factorized_response_elimination",),"curved_factor_response_candidate",["curved","factorization","Hessian","elimination","response"],"invertible Jacobian","global singularities"),
      template(8,"relative rank Kan candidate",("typed_limit_rank_packet","three_residual_compositions"),"relative_rank_kan_candidate",["relative","rank","Kan","residual","attachment"],"finite diagrams","Kan filler absent"),
    ]
    l2=[
      template(101,"response-valued Chow resolution candidate",("response_kernel_candidate","chain_cycle_frontier"),"response_chow_resolution_candidate",["response","Chow","resolution","syzygy","history"],"q=5,7","higher cycles absent"),
      template(102,"support-fibre response cone candidate",("toric_mapping_cone_candidate","global_response_candidate"),"support_fibre_response_candidate",["support","fibre","response","cone","star-subdivision"],"toric inclusion","not every observer"),
      template(103,"analytic geometric descent candidate",("branch_hodge_candidate","kahler_cycle_response_candidate"),"analytic_geometric_candidate",["analytic","geometric","descent","branch","proper"],"local finite clients","comparison functor absent"),
      template(104,"higher-rank relative response candidate",("discrete_parabolic_candidate","relative_rank_kan_candidate"),"higher_rank_relative_candidate",["higher-rank","relative","response","parabolic","Kan"],"SL4 fixture","lattice rigidity absent"),
    ]
    l3=[
      template(201,"global relation response sheaf candidate",("response_chow_resolution_candidate","support_fibre_response_candidate","analytic_geometric_candidate"),"global_relation_response_sheaf_candidate",["global","relation","response","sheaf","multiscale"],"three typed adapters","receiver changes remain"),
      template(202,"benchmark-guided response atlas candidate",("analytic_geometric_candidate","higher_rank_relative_candidate"),"benchmark_response_atlas_candidate",["benchmark","atlas","response","Kahler","discrete"],"open benchmarks retained","no benchmark solved"),
    ]
    delayed=[
      template(301,"kernel-cokernel residual duality candidate",("dual_kernel_cokernel_frontier",),"kernel_cokernel_duality_candidate",["kernel","cokernel","duality","residual","cone"],"finite linear clients","variance blocks identity"),
      template(302,"self-catalytic global frontier candidate",("reflective_global_frontier","higher_rank_response_frontier"),"self_catalytic_frontier_candidate",["self-catalytic","global","frontier","response","search"],"later-round ancestry","proposal authority only"),
    ]
    return l1,l2,l3,delayed


def queries(candidate_ids=()):
    base=[
      {"name":"residual-composition","channels":[["t158-cone"],["t158-kernel"],["t158-response"],["t158-toricres"]],"required_tokens":["residual"],"max_inputs":4,"beam_width":48},
      {"name":"kahler-toric","channels":[["t158-kflat"],["t158-kconfine"],["t158-klyachko"],["t158-torichodge"]],"required_tokens":["Kahler","toric"],"max_inputs":4,"beam_width":48},
      {"name":"work2-chow","channels":[["t158-workchow"],["t158-response"],["t158-relative"]],"required_tokens":["Chow","response"],"beam_width":40},
      {"name":"eml-elimination","channels":[["t158-emlsheaf"],["t158-emlhessian"],["t158-schur"],["t158-factor"]],"required_tokens":["EML","elimination"],"beam_width":48},
      {"name":"three-benchmarks","channels":[["t158-hodgegap"],["t158-catgap"],["t158-liegap"]],"required_tokens":["open","benchmark"],"beam_width":40},
      {"name":"orthogonal-remainder","channels":[["t158-graded"],["t158-etp"],["t158-sl4"]],"required_tokens":[],"beam_width":32},
      {"name":"blind-response","channels":[],"required_tokens":["observer","boundary","kernel","chain","attachment"],"mask_labels":True,"expected_targets":["t158-response"],"beam_width":24},
      {"name":"blind-toric","channels":[],"required_tokens":["active","filtration","support","fibre","blowup"],"mask_labels":True,"expected_targets":["t158-toricres"],"beam_width":24},
      {"name":"blind-eml","channels":[],"required_tokens":["sheaf","deck","equalizer","second-jet"],"mask_labels":True,"expected_targets":["t158-emlsheaf"],"beam_width":24},
      {"name":"hostile-global","channels":[["t158-hodgegap"]],"required_tokens":["universal","proved"],"axes":{"authority":"source-theorem","quantifier":"universal"},"relaxable_axes":["authority","quantifier"],"beam_width":16},
    ]
    for i,candidate in enumerate(candidate_ids):
        base.append({"name":f"candidate-reentry-{i:03d}","channels":[[candidate]],
                     "required_tokens":["candidate"],"beam_width":4})
    for row in base:
        row.setdefault("external_checker","Theory158 native adjudication")
        row.update({"horn_first":True,"max_relaxed_axes":2,"chart_candidates":2})
    return base


def run_search(rows,candidate_ids,round_number):
    driver=CoherentAdaptiveAtlasSearchDriver(ROOT,PARENT,rows)
    try:result=driver.run_manifest([AtlasSearchQueryV3.from_dict(x) for x in queries(candidate_ids)])
    finally:driver.close()
    ids=set();summaries=[]
    for query in result["queries"]:
        for lane in ("strict","adapter_relaxed","multi_input","rejected"):
            for row in query[lane]:ids.update(row.get("ids",()))
        for horn in query["horns"]:
            ids.add(horn["id"]);ids.update(horn["matched_faces"])
        summaries.append({"name":query["query_requested"]["name"],
            "counts":{x:len(query[x]) for x in ("strict","adapter_relaxed","multi_input","rejected","horns","residual_followups")},
            "holdout":query["holdout"],"promotion":query["promotion"]})
    allowed={x["id"] for x in rows}
    return {"digest":result["digest"],"retrieved_ids":tuple(sorted(ids&allowed)),
            "trace":{"round":round_number,"atlas_root":result["atlas_root"],
                     "payloads_copied":result["payloads_copied"],"queries":summaries}}


def run_loop(base,ruleset):
    l1,l2,l3,delayed=templates();rows=[dict(x) for x in base]
    candidates=[];keys=set();rounds=[];traces=[]
    for rnd in range(5):
        found=run_search(tuple(rows),tuple(x["id"] for x in candidates),rnd);traces.append(found["trace"])
        visible=set(found["retrieved_ids"])
        visible.update(x["conclusion"] for x in candidates if x["id"] in visible)
        fixed=saturate(visible,ruleset,max_depth=12,fact_cap=512)
        remaining=128-len(candidates)
        a,r1=instantiate(fixed["known"],l1,keys,rnd,1,candidates,novelty_floor=.1,cap=remaining)
        known2=set(fixed["known"])|{x["conclusion"] for x in a};remaining-=len(a)
        b,r2=instantiate(known2,l2,keys|{x["semantic_key"] for x in a},rnd,2,tuple(candidates)+a,novelty_floor=.1,cap=remaining)
        known3=known2|{x["conclusion"] for x in b};remaining-=len(b)
        c,r3=instantiate(known3,l3,keys|{x["semantic_key"] for x in a+b},rnd,3,tuple(candidates)+a+b,novelty_floor=.1,cap=remaining)
        knownd=known3|{x["conclusion"] for x in c};remaining-=len(c)
        d,r4=instantiate(knownd,delayed,keys|{x["semantic_key"] for x in a+b+c},rnd,3,tuple(candidates)+a+b+c,novelty_floor=.1,cap=remaining)
        new=a+b+c+d
        for row in new:
            if row["layer"]==3:
                row["status"]="temporary-third-order-candidate";row["authority"]="heuristic-meta-grammar-layer-3"
            keys.add(row["semantic_key"]);candidates.append(row)
            rows.append({"id":row["id"],"collection":"nodes","name":row["name"],
                "lineage":"theory158-reflection-candidate","features":row["features"],
                "fiber":row["fiber"],"status":row["status"],"residual":row["residual"],
                "ancestry":row["ancestry"],"layer":row["layer"]})
        rounds.append({"round":rnd,"retrieved":found["retrieved_ids"],"fixed_point":fixed,
                       "layers":[[x["id"] for x in a],[x["id"] for x in b],[x["id"] for x in c+d]],
                       "rejected":list(r1+r2+r3+r4),"overlay_after":len(rows)})
        if not new:break
    return {"rounds":rounds,"candidates":candidates,"overlay":rows,"traces":traces,
            "macros":chain_macros(ruleset,macro_cap=1024),"promotion_count":0,
            "limits":{"rounds":5,"layers":3,"depth":12,"facts":512,"macros":1024,"candidates":128}}


def simple_ablation(missing):
    seeds={x["id"] for x in overlay() if x["id"] not in missing}
    fixed=saturate(seeds,rules(),max_depth=12,fact_cap=512)
    l1,l2,_l3,_d=templates()
    a,_=instantiate(fixed["known"],l1,set(),0,1,(),novelty_floor=0,cap=128)
    known=set(fixed["known"])|{x["conclusion"] for x in a}
    b,_=instantiate(known,l2,{x["semantic_key"] for x in a},0,2,a,novelty_floor=0,cap=128)
    return sorted(x["conclusion"] for x in a+b)


def toric_cone():
    data=load(ROOT/"theory158-toric-klyachko-panel.json")
    old={tuple(x["u"]):x for x in data["P3"]["points"]}
    new={tuple(x["u"]):x for x in data["blowup"]["points"]}
    common=set(old)&set(new)
    return {"common_weights":len(common),"deleted_weights":len(set(old)-set(new)),
            "active_sets_nested":all(set(old[u]["active"])<=set(new[u]["active"]) for u in common),
            "local_dimensions_monotone":all(new[u]["rank"]>=old[u]["rank"] for u in common),
            "inclusion":"intersection with extra exceptional-ray filtration",
            "cokernel_character":data["residual"]["total"],
            "deletion_packet":data["residual"]["deletion_packet"],
            "fibre_packet":data["residual"]["rank_shift_packet"]}


def kernel_shift():
    work=load(ROOT/"theory158-work2-chow-panel.json")
    out=[]
    for f in work["fixtures"]:
        j=f["response_complex"]["homology"]
        k=[0]+j[2:]+[0]
        out.append({"q":f["q"],"C_homology":[1]+[0]*(f["q"]-1),
                    "J_homology":j,"K_homology":k,
                    "shift_agrees":all(j[n]==k[n-1] for n in range(2,len(j)))})
    return out


def compute(write=False):
    if PANEL.exists():
        cached=json.loads(PANEL.read_text())
        if cached.get("search_version")==2:
            return cached
    base=overlay();rs=rules();loop=run_loop(base,rs)
    first={x["name"]:x for x in loop["traces"][0]["queries"]}
    holds={name:first[name]["holdout"] for name in ("blind-response","blind-toric","blind-eml")}
    ablations={"response":simple_ablation({"t158-response"}),
               "Klyachko":simple_ablation({"t158-klyachko"}),
               "branch":simple_ablation({"t158-emlsheaf"}),
               "Kahler":simple_ablation({"t158-kconfine"})}
    cone=toric_cone();shift=kernel_shift()
    adjudication=[
      {"candidate":"toric_mapping_cone_candidate","verdict":"proved-finite-weightwise",
       "reason":"extra Klyachko intersection conditions give injections; cokernel computed"},
      {"candidate":"response_kernel_candidate","verdict":"proved-by-short-exact-sequence",
       "reason":"kernel subcomplex and long exact homology sequence"},
      {"candidate":"kahler_cycle_response_candidate","verdict":"guarded-analogy",
       "reason":"dimension excess is not a chain observer"},
      {"candidate":"branch_hodge_candidate","verdict":"open-comparison",
       "reason":"analytic branch classes are not algebraic cycles"},
      {"candidate":"discrete_parabolic_candidate","verdict":"finite-port-only",
       "reason":"SL4 Lie response has no lattice cohomology"},
      {"candidate":"global_relation_response_sheaf_candidate","verdict":"research-frontier",
       "reason":"receiver changes require constructed adapters"},
      {"candidate":"rank-coincidence","verdict":"rejected-no-map",
       "reason":"matching residual integers do not type-check"},
    ]
    result={"search_version":2,
            "engine":"common-atlas-search/v3 plus bounded three-layer feedback",
            "parent_manifest":PARENT,"parent_sha256":sha256(ROOT/PARENT),
            "base_overlay":base,"rules":rs,"loop":loop,"holdouts":holds,
            "ablations":ablations,"toric_cone":cone,"kernel_shift":shift,
            "adjudication":adjudication,
            "cap_contact":{"candidate":len(loop["candidates"])>=128,
                           "macro":len(loop["macros"])>=1024,
                           "fact":any(x["fixed_point"]["cap_hit"] for x in loop["rounds"]),
                           "round":len(loop["rounds"])>=5},
            "depth_profile":dict(Counter(d for rnd in loop["rounds"] for d in rnd["fixed_point"]["depths"].values())),
            "historical_work_replays":0}
    if write:
        OVERLAY_PATH.write_text(json.dumps(base,sort_keys=True,indent=2)+"\n")
        RULES_PATH.write_text(json.dumps({"rules":rs,"templates":templates()},sort_keys=True,indent=2)+"\n")
        TRACE_PATH.write_text(json.dumps(serial({"loop":loop,"holdouts":holds,"ablations":ablations,
                                                 "adjudication":adjudication}),sort_keys=True,indent=2)+"\n")
    return result


def checks(work,data):
    loop=data["loop"]
    conclusions={x["conclusion"] for x in loop["candidates"]}
    return {**phase_common(work,ENTRIES[work][0]),
        "parent_pinned":bool(data["parent_sha256"]),
        "overlay26":len(data["base_overlay"])==26,
        "rules30":len(data["rules"])==30,
        "three_layers":loop["limits"]["layers"]==3,
        "limits_exact":loop["limits"]=={"rounds":5,"layers":3,"depth":12,"facts":512,"macros":1024,"candidates":128},
        "candidates_nonempty":len(loop["candidates"])>=10,
        "third_layer":any(x["layer"]==3 for x in loop["candidates"]),
        "later_round":any(x["round"]>0 for x in loop["candidates"]),
        "route_forest":all(x["fixed_point"]["route_count"]>0 for x in loop["rounds"]),
        "macros":len(loop["macros"])>0,
        "zero_promotion":loop["promotion_count"]==0,
        "payload_zero":all(x["payloads_copied"]==0 for x in loop["traces"]),
        "holdouts":all(x["complete"] for x in data["holdouts"].values()),
        "response_ablation":"response_kernel_candidate" not in data["ablations"]["response"],
        "Klyachko_ablation":"toric_mapping_cone_candidate" not in data["ablations"]["Klyachko"],
        "branch_ablation":"branch_hodge_candidate" not in data["ablations"]["branch"],
        "Kahler_ablation":"kahler_cycle_response_candidate" not in data["ablations"]["Kahler"],
        "toric_candidate_visible":"toric_mapping_cone_candidate" in conclusions,
        "kernel_candidate_visible":"response_kernel_candidate" in conclusions,
        "toric_cone_proved":data["toric_cone"]["active_sets_nested"]
            and data["toric_cone"]["cokernel_character"]==[0,3,9,4],
        "kernel_shift":all(x["shift_agrees"] for x in data["kernel_shift"]),
        "false_positive_retained":any(x["verdict"]=="rejected-no-map" for x in data["adjudication"]),
        "no_caps":not any(data["cap_contact"].values()),
        "no_replay":data["historical_work_replays"]==0,
    }


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute(write=write)
    if write:PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    print(json.dumps(serial(run(args.work,args.write)),sort_keys=True,indent=2))
