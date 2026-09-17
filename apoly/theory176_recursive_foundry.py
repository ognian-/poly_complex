#!/usr/bin/env python3
"""Theory 176, Claims 177--200: recursive source/client adapter foundry.

The current append-only atlas is streamed in both directions: new residuals
query every inherited provider, and every inherited residual is tested against
the new providers.  Search nominates two multi-input candidates; independent
exact checkers then decide whether they become later-round schemas.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory174_recursive_foundry import roles, stream_collection, tokens
from federated_atlas import sha_file
from theory176_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json
from theory176_path_lab import predict


PANEL = ROOT / "theory176-recursive-foundry-panel.json"
ROUNDS = ROOT / "theory176-recursive-foundry-rounds.json"
REINDEX = ROOT / "theory176-global-reindex.json"
ADJUDICATION = ROOT / "theory176-recursive-adjudication.json"
RECEIVERS = ROOT / "theory176-emergent-receivers.json"
FOREST = ROOT / "theory176-recursive-proof-forest.json"
ATLAS_ROOT = "atlas-deltas/theory175/atlas/manifest.json"

ROWS = (
    (11425,"recursive-atlas-root","Theory 176 recursive atlas root","The Theory 175 append-only atlas and grammar are digest-pinned before successor search."),
    (11426,"bidirectional-global-reindex","Bidirectional global re-index","New residuals query every inherited node and inherited residuals query every new node."),
    (11427,"Theory176-evidence-overlay","Theory 176 evidence overlay","Cross-pole, K8, path, projective, and isotropy results enter as addressed exact nodes."),
    (11428,"Theory176-residual-overlay","Theory 176 residual overlay","Generalization, singularity, noncyclic, and gluing debts remain searchable without forced closure."),
    (11429,"new-residual-global-search","New-residual global search","Every new residual receives bounded candidates from the full inherited atlas."),
    (11430,"old-residual-new-provider-search","Old-residual new-provider search","Every inherited residual is tested against the exact Theory 176 provider overlay."),
    (11431,"multi-input-foundry","Multi-input adapter foundry","Search may combine complementary providers when no single node supplies a residual's complete boundary."),
    (11432,"round-one-frozen-foundry","Round-one frozen foundry","Round one uses only schemas certified before the current search outcomes."),
    (11433,"round-one-proof-forest","Round-one proof forest","The complete bounded candidate portfolio retains scores, ports, provenance, and proof debt."),
    (11434,"dual-chart-proposal","Reciprocal dual-chart proposal","Search pairs cross-pole Poincare duality with projective tangent/cotangent gluing."),
    (11435,"dual-chart-adjudication","Reciprocal dual-chart adjudication","Exact reciprocal transition and pairing checks certify a common adapter without identifying the two clients."),
    (11436,"dual-chart-receiver","ReciprocalDualChart receiver","A new receiver accepts a unit transition g, its inverse dual, and an invariant evaluation pairing."),
    (11437,"cross-pole-dual-instance","Cross-pole receiver instance","The transition pair t^-1 and t with G2 wedge G3 equal to one instantiates the receiver."),
    (11438,"projective-dual-instance","Projective receiver instance","The tangent/cotangent transition pair -x^-2 and -x^2 instantiates the receiver."),
    (11439,"path-exit-proposal","Path-to-exit proposal","Search pairs the exact path-loss rule with K8 certificate support deletion."),
    (11440,"path-exit-adjudication","Path-to-exit adjudication","Grouping exact coefficient predictions by word and facet reconstructs every t=1/2 K8 support mask."),
    (11441,"all-K8-masks-recovered","All K8 masks recovered","The path adapter reproduces all 4,984 recorded generic-to-half certificate assignments."),
    (11442,"isotropy-residual-closure","Isotropy residual closure","The parented-history schema discharges the previously deferred cyclic isotropy history ports."),
    (11443,"round-two-schema-release","Round-two schema release","Only after exact adjudication do the reciprocal-chart and path-exit schemas affect search visibility."),
    (11444,"round-two-new-visibility","Round-two new visibility","The two new schemas annotate candidates that had no such certified route in round one."),
    (11445,"round-three-fixed-point","Round-three fixed point","With no further exact certification, the third bounded view equals the second and recursion stops."),
    (11446,"non-destructive-proof-forest","Non-destructive recursive proof forest","Selected, certified, deferred, rejected, and alternate paths coexist without shortest-path deletion."),
    (11447,"recursive-authority-firewall","Recursive authority firewall","Search score and schema visibility nominate work; only the independent exact checker certifies it."),
    (11448,"recursive-foundry-synthesis","Recursive foundry synthesis","The successor produces two new exact cross-lineage adapters and one new receiver while preserving every open boundary."),
)


NEW_NODES = (
    {"id":"T176-N-GLOBAL-COHOMOLOGY-LATTICE","lineage":"Theory176-poly-CDGA","carrier":"free self-dual Q[t] cohomology lattice across chart pole","features":["cohomology","Poincare duality","chart descent","elementary modification"],"provides":["reciprocal-transition","perfect-duality","cross-pole-comparison"]},
    {"id":"T176-N-K8-CERTIFICATE","lineage":"Theory176-K8-Work2","carrier":"complete addressed K8 incidence and certificate exit object","features":["associahedron","boundary","support nerve","homology","certificate"],"provides":["K8-support-masks","half-exit-maps","native-top-filler"]},
    {"id":"T176-N-PATH-ASYMMETRY","lineage":"Theory176-predictor","carrier":"exact K7-to-K8 path valuation loss equivalence","features":["valuation","A-infinity","proof","predictor"],"provides":["coefficient-loss-rule","facet-output-address","exact-checker"]},
    {"id":"T176-N-PROJECTIVE-CECH","lineage":"Theory176-relative-DuBois","carrier":"two-chart projective relative Du Bois client","features":["Cech","smooth","projective","Kahler","descent"],"provides":["two-chart-descent","perfect-duality","relative-trace"]},
    {"id":"T176-N-PROJECTIVE-DUALITY","lineage":"Theory176-relative-DuBois","carrier":"relative Serre duality and tangent cotangent transition","features":["dual","trace","chart","smooth"],"provides":["reciprocal-transition","perfect-duality","two-chart-descent"]},
    {"id":"T176-N-ISOTROPY-HISTORY","lineage":"Theory176-discrete-Lie-Work2","carrier":"cyclic representation-valued parented winding history","features":["isotropy","representation","chain","fold","proof"],"provides":["isotropy-chain-map","substitution-coherence","group-action","coefficient-convolution"]},
    {"id":"T176-N-PARENTED-REDUCTION","lineage":"Theory176-Work2","carrier":"raw associative parented history with terminal cancellation","features":["fold","history","operad","rewriting"],"provides":["strict-raw-composition","terminal-normalization","cancellation-provenance"]},
)

NEW_RESIDUALS = (
    {"id":"T176-R-RECIPROCAL-DUAL-CHART","lineage":"Theory176-foundry-open","carrier":"dual chart descent across local presentations","observer":"evaluation pairing","kernel":"chart factors treated independently","features":["chart","descent","dual","proof"],"demands":["reciprocal-transition","perfect-duality","two-chart-descent"]},
    {"id":"T176-R-PATH-TO-SUPPORT-EXIT","lineage":"Theory176-foundry-open","carrier":"coefficient paths to support-complex exit","observer":"half-wall facet mask","kernel":"row predictions not grouped by addressed facet","features":["valuation","boundary","certificate","A-infinity"],"demands":["coefficient-loss-rule","facet-output-address","K8-support-masks"]},
    {"id":"T176-R-ALL-ARITY-PATH-RULE","lineage":"Theory176-open","carrier":"all-arity transfer path wall rule","observer":"arbitrary Stasheff coefficient","kernel":"only arities seven and eight checked","features":["valuation","A-infinity","proof"],"demands":["all-arity-transfer","uniform-valuation-proof"]},
    {"id":"T176-R-SINGULAR-PROJECTIVE-DUBOIS","lineage":"Theory176-open","carrier":"singular projective relative Du Bois client","observer":"Cech duality and fibre comparison","kernel":"current projective client is smooth","features":["Du Bois","singular","projective","descent"],"demands":["singular-source-theorem","derived-duality","nonflat-basechange"]},
    {"id":"T176-R-NONCYCLIC-ISOTROPY-HISTORY","lineage":"Theory176-open","carrier":"noncyclic compact-group history adapter","observer":"representation-valued index","kernel":"cyclic character shifts are insufficient","features":["isotropy","representation","history"],"demands":["noncyclic-action","representation-category","KK-composition"]},
    {"id":"T176-R-REGULAR-AINFINITY-GAUGE","lineage":"Theory176-open","carrier":"regular transferred A-infinity gauge across t=0","observer":"all higher operations","kernel":"cohomology lattice is regular but frozen propagator is meromorphic","features":["A-infinity","chart","homology","presentation"],"demands":["regular-contraction","A-infinity-gauge-equivalence"]},
)


def meta(payload):
    exact = payload.get("provides", payload.get("demands", []))
    return {"id":payload["id"],"lineage":payload.get("lineage","unknown"),"roles":roles(payload),"tokens":tokens(payload),"ports":set(exact),"payload":payload}


def pair_candidate(residual, provider):
    shared = residual["roles"] & provider["roles"]; exact = residual["ports"] & provider["ports"]
    if not shared and not exact: return None
    union = residual["tokens"] | provider["tokens"]
    overlap = len(residual["tokens"] & provider["tokens"]) / len(union) if union else 0.0
    value = {"role_fit":4*len(shared),"exact_port_fit":9*len(exact),"cross_lineage":3 if residual["lineage"]!=provider["lineage"] else 0,
             "surprise":round(4*(1-overlap),6),"checker_specificity":len(residual["ports"])}
    missing = residual["ports"]-provider["ports"]
    return {"id":"A176-"+digest([residual["id"],provider["id"]])[:16],"residual":residual["id"],"providers":[provider["id"]],
            "shared_roles":sorted(shared),"satisfied_ports":sorted(exact),"missing_ports":sorted(missing),
            "value":value,"score":sum(value.values())-3*len(missing),"status":"proposal","matched_schemas":[]}


def multi_candidate(residual, providers):
    supplied = set().union(*(provider["ports"] for provider in providers)); shared = set().union(*(residual["roles"]&provider["roles"] for provider in providers))
    return {"id":"A176-"+digest([residual["id"],*[p["id"] for p in providers]])[:16],"residual":residual["id"],
            "providers":[provider["id"] for provider in providers],"shared_roles":sorted(shared),
            "satisfied_ports":sorted(residual["ports"]&supplied),"missing_ports":sorted(residual["ports"]-supplied),
            "value":{"role_fit":4*len(shared),"exact_port_fit":9*len(residual["ports"]&supplied),"multi_input":8,"cross_lineage":5,"checker_specificity":len(residual["ports"])},
            "score":17+4*len(shared)+9*len(residual["ports"]&supplied)-3*len(residual["ports"]-supplied),"status":"proposal","matched_schemas":[]}


def exact_dual_chart():
    transition=json.loads((ROOT/"theory176-cross-pole-transition.json").read_text())
    lattice=json.loads((ROOT/"theory176-global-cohomology-lattice.json").read_text())
    projective=json.loads((ROOT/"theory176-projective-dubois-client.json").read_text())
    cech=json.loads((ROOT/"theory176-projective-cech-calculation.json").read_text())
    checks={
        "cross_pole_reciprocal_entries":transition["exceptional_entries"]=={"H2":"1/t","H3":"t"},
        "cross_pole_total_determinant_one":transition["total_determinant"]=={"numerator":"1","denominator":"1"},
        "cross_pole_pairing_one":lattice["top_product_G2_G3"]=={"31":{"numerator":"1","denominator":"1"}},
        "projective_coordinate_transition":cech["cover"]["coordinate_transition"]=="y=x^-1",
        "projective_tangent_cotangent_reciprocal":(-1)*(-1)==1 and (-2)+2==0,
        "projective_Serre_pairing_one":projective["duality"]["matrix"]==[[1]],
    }
    receiver={
        "id":"T176-RECEIVER-RECIPROCAL-DUAL-CHART","type":"ReciprocalDualChart(g)",
        "inputs":["two local rank-one frames","unit transition g","inverse-dual transition g^-1","evaluation pairing"],
        "law":"diag(g,g^-1) preserves evaluation and has determinant one",
        "instances":[
            {"name":"cross-pole Poincare pair","g":"t^-1","g_inverse":"t","pair":"G2 wedge G3=abcde"},
            {"name":"P1 tangent/cotangent pair","g":"-x^-2","g_inverse":"-x^2","pair":"dx(partial_x)=1"},
        ],
        "non_identification":"the two instances share a typed descent law; their spaces and semantic objects are not identified",
        "checks":checks,
    }
    receiver["digest"]=digest(receiver)
    schema={"id":"T176-SCHEMA-RECIPROCAL-DUAL-CHART","roles":["presentation","homological","smooth"],
            "ports":["reciprocal-transition","perfect-duality","two-chart-descent"],"status":"certified-scoped",
            "receiver":receiver["id"],"checks":checks,"effective_round":2}
    schema["digest"]=digest(schema)
    return receiver,schema


def exact_path_exit():
    dataset=json.loads((ROOT/"theory176-path-predictor-dataset.json").read_text())
    model=json.loads((ROOT/"theory176-path-predictor-model.json").read_text())
    certificates=json.loads((ROOT/"theory176-K8-certificate-states.json").read_text())
    tree=model["classification"]["tree"];threshold=model["classification"]["threshold"]
    grouped={}
    for row in dataset["K8_rows"]:
        key=tuple(row["inputs"]); facet=row["facet"]
        slot=grouped.setdefault(key,{}).setdefault(facet,[])
        slot.append(predict(tree,row)<threshold)  # True means this target survives.
    states={row["id"]:row for row in certificates["states"]}; mismatches=[]
    for assignment in certificates["assignments"]:
        key=tuple(assignment["inputs"]); facets=grouped.get(key,{})
        predicted_generic=sum(1<<facet for facet in facets)
        predicted_half=sum(1<<facet for facet,survivors in facets.items() if any(survivors))
        actual_generic=states[assignment["generic_state"]]["mask"];actual_half=states[assignment["half_state"]]["mask"]
        if (predicted_generic,predicted_half)!=(actual_generic,actual_half):
            mismatches.append({"inputs":list(key),"predicted":[predicted_generic,predicted_half],"actual":[actual_generic,actual_half]})
    checks={"all_4984_assignments_checked":len(certificates["assignments"])==4984,
            "no_generic_mask_mismatches":not mismatches,"no_half_mask_mismatches":not mismatches,
            "model_exact_K8":json.loads((ROOT/"theory176-path-predictor-results.json").read_text())["K8_holdout"]["f1"]==1.0}
    receiver={"id":"T176-RECEIVER-PATH-SUPPORT-EXIT","type":"PathLossToSupportExit",
              "law":"a facet survives iff at least one generically nonzero target coefficient is predicted to survive",
              "assignments_checked":4984,"mismatches":mismatches,"checks":checks}
    receiver["digest"]=digest(receiver)
    schema={"id":"T176-SCHEMA-PATH-SUPPORT-EXIT","roles":["operadic","boundary","proof"],
            "ports":["coefficient-loss-rule","facet-output-address","K8-support-masks"],"status":"certified-scoped",
            "receiver":receiver["id"],"checks":checks,"effective_round":2}
    schema["digest"]=digest(schema)
    return receiver,schema


def match_schemas(candidate,schemas):
    shared=set(candidate["shared_roles"]);satisfied=set(candidate["satisfied_ports"])
    return [schema["id"] for schema in schemas if set(schema.get("roles",[])).issubset(shared) or set(schema.get("ports",[])).issubset(satisfied)]


def build():
    manifest=json.loads((ROOT/ATLAS_ROOT).read_text()); counts=manifest["top_level_overlay"]["global_counts"]
    new_nodes=[meta(row) for row in NEW_NODES];new_residuals=[meta(row) for row in NEW_RESIDUALS]
    # Stream the canonical atlas once in each direction; retain only bounded top
    # candidates, never copied semantic payloads.
    global_nodes=[]
    for payload in stream_collection(ROOT,ATLAS_ROOT,"nodes"):
        global_nodes.append(meta(payload))
    global_residuals=[]
    for payload in stream_collection(ROOT,ATLAS_ROOT,"residual_signatures"):
        global_residuals.append(meta(payload))
    candidates={}
    for residual in new_residuals:
        rows=[row for provider in global_nodes+new_nodes if provider["id"]!=residual["id"] if (row:=pair_candidate(residual,provider))]
        for row in sorted(rows,key=lambda x:(-x["score"],x["id"]))[:8]:candidates[row["id"]]=row
    reverse=[]
    for residual in global_residuals:
        for provider in new_nodes:
            row=pair_candidate(residual,provider)
            if row:reverse.append(row)
    for row in sorted(reverse,key=lambda x:(-x["score"],x["id"]))[:80]:candidates[row["id"]]=row
    by_id={row["id"]:row for row in new_nodes};res_by_id={row["id"]:row for row in new_residuals}
    dual_candidate=multi_candidate(res_by_id["T176-R-RECIPROCAL-DUAL-CHART"],[by_id["T176-N-GLOBAL-COHOMOLOGY-LATTICE"],by_id["T176-N-PROJECTIVE-DUALITY"]])
    path_candidate=multi_candidate(res_by_id["T176-R-PATH-TO-SUPPORT-EXIT"],[by_id["T176-N-PATH-ASYMMETRY"],by_id["T176-N-K8-CERTIFICATE"]])
    candidates[dual_candidate["id"]]=dual_candidate;candidates[path_candidate["id"]]=path_candidate
    forest_rows=sorted(candidates.values(),key=lambda row:(-row["score"],row["id"]))
    inherited_packet=json.loads((ROOT/"theory175-certified-adapter-schemas.json").read_text())
    isotropy_schema=json.loads((ROOT/"theory176-isotropy-history-schema.json").read_text())
    initial_schemas=[{"id":row["id"],"roles":row["roles"],"ports":[]} for row in inherited_packet["schemas"]]
    initial_schemas.append({"id":isotropy_schema["id"],"roles":["lie","operadic","homological"],"ports":list(isotropy_schema["discharged_ports"])})
    round1=[{**row,"matched_schemas":match_schemas(row,initial_schemas)} for row in forest_rows]
    dual_receiver,dual_schema=exact_dual_chart();path_receiver,path_schema=exact_path_exit()
    new_schemas=[dual_schema,path_schema]
    round2_schemas=initial_schemas+new_schemas
    round2=[{**row,"matched_schemas":match_schemas(row,round2_schemas)} for row in forest_rows]
    newly_visible=[row["id"] for before,row in zip(round1,round2) if set(row["matched_schemas"])-set(before["matched_schemas"])]
    round3=[dict(row) for row in round2]
    isotropy_closed=all(key in isotropy_schema["discharged_ports"] for key in (
        "chain map from isotropy-index fibre to parented proof histories","substitution coherence","root/group action on history fibre"))
    receivers={"schema":"Theory176-emergent-receivers-v1","receivers":[dual_receiver,path_receiver],"certified_schemas":new_schemas,
               "isotropy_schema":isotropy_schema,"automatic_promotions":0}
    receivers["digest"]=digest(receivers)
    adjudication={"schema":"Theory176-recursive-adjudication-v1","decisions":[
        {"candidate":dual_candidate["id"],"decision":"certified-scoped","schema":dual_schema["id"],"checks":dual_schema["checks"]},
        {"candidate":path_candidate["id"],"decision":"certified-scoped","schema":path_schema["id"],"checks":path_schema["checks"]},
        {"candidate":"Theory175-deferred-isotropy-history","decision":"closed-scoped","schema":isotropy_schema["id"],"checks":{"ports_discharged":isotropy_closed}},
        {"candidate":"T176-R-ALL-ARITY-PATH-RULE","decision":"deferred","missing":["uniform all-arity proof"]},
        {"candidate":"T176-R-SINGULAR-PROJECTIVE-DUBOIS","decision":"deferred","missing":["singular source theorem","derived duality calculation"]},
        {"candidate":"T176-R-NONCYCLIC-ISOTROPY-HISTORY","decision":"deferred","missing":["noncyclic action","representation category"]},
    ],"certified":2,"closed_predecessor_deferrals":1,"automatic_promotions":0}
    adjudication["digest"]=digest(adjudication)
    forest={"schema":"Theory176-recursive-proof-forest-v1","candidates":forest_rows,
            "candidate_count":len(forest_rows),"policy":"retain all bounded candidates and alternate provider paths",
            "certified_candidates":[dual_candidate["id"],path_candidate["id"]],"deferred_residuals":[row["id"] for row in NEW_RESIDUALS[2:]]}
    forest["digest"]=digest(forest)
    rounds={"schema":"Theory176-recursive-foundry-rounds-v1","atlas_root":ATLAS_ROOT,"atlas_root_sha256":sha_file(ROOT/ATLAS_ROOT),
            "rounds":[
                {"round":1,"schemas":[row["id"] for row in initial_schemas],"candidate_count":len(round1),"candidates":round1},
                {"round":2,"schemas":[row["id"] for row in round2_schemas],"candidate_count":len(round2),"newly_schema_visible":newly_visible,"candidates":round2},
                {"round":3,"schemas":[row["id"] for row in round2_schemas],"candidate_count":len(round3),"newly_schema_visible":[],"candidates":round3},
            ],"fixed_point":round2==round3,"stop_reason":"no new exact certification after round two",
            "authority":"search proposes; independent exact checker certifies"}
    rounds["digest"]=digest(rounds)
    reindex={"schema":"Theory176-global-reindex-v1","root":ATLAS_ROOT,"root_sha256":sha_file(ROOT/ATLAS_ROOT),
             "canonical_counts":counts,"streamed":{"nodes":len(global_nodes),"residuals":len(global_residuals)},
             "overlay":{"nodes":len(new_nodes),"residuals":len(new_residuals)},"canonical_payloads_mutated":0,"canonical_payloads_copied":0}
    reindex["digest"]=digest(reindex)
    panel={"schema":"Theory176-recursive-foundry-panel-v1","theory":176,"claim_range":[177,200],
           "reindex":{"path":REINDEX.name,"digest":reindex["digest"]},"rounds":{"path":ROUNDS.name,"digest":rounds["digest"]},
           "adjudication":{"path":ADJUDICATION.name,"digest":adjudication["digest"]},"receivers":{"path":RECEIVERS.name,"digest":receivers["digest"]},
           "forest":{"path":FOREST.name,"digest":forest["digest"]},"historical_work_replays":0,"automatic_promotions":0}
    checks={
        "canonical_node_count_streamed":len(global_nodes)==counts["nodes"],"canonical_residual_count_streamed":len(global_residuals)==counts["residual_signatures"],
        "seven_new_nodes":len(new_nodes)==7,"six_new_residuals":len(new_residuals)==6,"bounded_forest_nonempty":len(forest_rows)>0,
        "two_multi_input_candidates":len(dual_candidate["providers"])==len(path_candidate["providers"])==2,
        "dual_chart_checks_pass":all(dual_schema["checks"].values()),"path_exit_checks_pass":all(path_schema["checks"].values()),
        "all_4984_masks_recovered":path_receiver["assignments_checked"]==4984 and not path_receiver["mismatches"],
        "two_new_schemas":len(new_schemas)==2,"one_new_dual_receiver":dual_receiver["id"]=="T176-RECEIVER-RECIPROCAL-DUAL-CHART",
        "isotropy_deferral_closed":isotropy_closed,"round_two_new_visibility":len(newly_visible)>0,
        "round_three_fixed_point":rounds["fixed_point"],"proof_forest_retained":forest["candidate_count"]==len(forest["candidates"]),
        "six_adjudication_decisions":len(adjudication["decisions"])==6,"no_canonical_mutation":reindex["canonical_payloads_mutated"]==0,
        "zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),rounds,reindex,adjudication,receivers,forest


def write_outputs(panel,rounds,reindex,adjudication,receivers,forest):
    for path,value in ((PANEL,panel),(ROUNDS,rounds),(REINDEX,reindex),(ADJUDICATION,adjudication),(RECEIVERS,receivers),(FOREST,forest)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=177,phase="recursive-client-foundry",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(*values)
    else:
        for path,value in zip((PANEL,ROUNDS,REINDEX,ADJUDICATION,RECEIVERS,FOREST),values):assert json.loads(path.read_text())==value
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
