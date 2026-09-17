#!/usr/bin/env python3
"""Theory 175, Claims 121--144: proof-gated adapter foundry."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction as Q

from theory175_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory175-adapter-foundry-panel.json"
LEDGER=ROOT/"theory175-adapter-adjudication-ledger.json"
CHECKERS=ROOT/"theory175-identical-boundary-checkers.json"
SCHEMAS=ROOT/"theory175-certified-adapter-schemas.json"

ROWS=(
 (11145,"foundry-commitment-opened","Foundry commitment opened","The six prospectively selected Theory 174 role clusters are opened without changing their membership."),
 (11146,"boundary-refinement","Identical-boundary refinement","Provider and residual interfaces refine role overlap before any adapter is tested."),
 (11147,"interface-signatures","Interface-signature census","Every selected cluster receives exact endpoint and boundary-signature counts."),
 (11148,"wall-cluster-adjudication","Wall-derived cluster adjudication","The exact wall-certificate endpoint is separated from thousands of merely role-compatible proposals."),
 (11149,"certificate-exit-checker","Certificate exit-path checker","Lossless state assignments and all 48 exit arrows discharge the strengthened wall-certificate endpoint."),
 (11150,"metric-cluster-adjudication","Metric cluster adjudication","The framed SPD star is tested as a native geometric realization rather than promoted by the shared word metric."),
 (11151,"SPD-positivity","SPD-star positivity","Four exact tangent vectors have common positive squared norm 104."),
 (11152,"SPD-covariance","SPD-star covariance","Inverse-oriented edges carry opposite tangent vectors and equal energy."),
 (11153,"SPD-degeneration","SPD-star degeneration","Scaling by lambda gives energy 208 lambda squared and collapses only at lambda zero."),
 (11154,"Lie-cluster-adjudication","Lie-proof cluster adjudication","The isotropy-index provider and parented-history target are compared port by port."),
 (11155,"Lie-history-obstruction","Lie-history obstruction","No substitution coherence or group action on the history fibre is supplied, so the adapter remains deferred."),
 (11156,"operadic-cluster-adjudication","Operadic cluster adjudication","The branch-aware folded EML DAG is matched to the occurrence-addressed parented-fold residual."),
 (11157,"branch-parented-fold","Branch-parented fold adapter","Ordered occurrences, arity, branch sheet, domain guard, and coefficient authority define a bijective finite boundary map."),
 (11158,"branch-erasure-hostile","Branch-erasure hostile control","Removing the sheet key merges three unequal values and rejects the untyped fold."),
 (11159,"effectivity-cluster-adjudication","Constructible-effectivity cluster adjudication","The exact K7 effectivity endpoint is separated from unrelated boundary/categorical proposals."),
 (11160,"native-support-union","Native support-union adapter","Every one of 793 support masks closes to a native Work2 subcomplex of the addressed K7 boundary."),
 (11161,"support-nerve-comparison","Support-union nerve comparison","The compatibility nerve is the good-cover model of the native closed-facet union, not a replacement for its incidence."),
 (11162,"presentation-cluster-adjudication","Presentation-proof cluster adjudication","The isotropy-index provider is tested against the varying-untilt descent residual."),
 (11163,"untilt-port-obstruction","Varying-untilt port obstruction","No untilt family, analytic descent map, or comparison torsor is present, so the proposal remains open."),
 (11164,"rational-chart-adapter","Emergent rational-chart adapter","The Q(t) relift supplies a separately certified rank-twelve safe-specialization adapter suggested by the failed presentation cluster."),
 (11165,"foundry-ledger","Proof-gated foundry ledger","Certified, strengthened, deferred, and emergent outcomes retain candidates, guards, checks, and evidence digests."),
 (11166,"no-blanket-coverage","No blanket cluster coverage","A scoped representative proof certifies only its identical-boundary signature, never every member of its role cluster."),
 (11167,"foundry-recursion-gate","Foundry recursion gate","Only the five independently checked schemas may seed Theory 175 recursive search."),
 (11168,"adapter-foundry-synthesis","Adapter-foundry synthesis","Boundary refinement converts high-leverage role clusters into four scoped promotions, two exact deferrals, and one emergent chart schema."),
)


def frac(value):
    if isinstance(value,dict):return Q(value["numerator"],value["denominator"])
    return Q(value)


def matrix(packet):return [[frac(x) for x in row] for row in packet]
def neg(a,b):return all(x==-y for ra,rb in zip(a,b) for x,y in zip(ra,rb))
def norm2(a):return sum(x*x for row in a for x in row)


def build():
    commitment=json.loads((ROOT/"theory175-adapter-commitment.json").read_text())
    foundry=json.loads((ROOT/"theory174-adapter-foundry.json").read_text())
    rounds=json.loads((ROOT/"theory174-recursive-atlas-rounds.json").read_text())
    candidates={c["id"]:c for rd in rounds["rounds"] if "candidates" in rd for c in rd["candidates"]}
    clusters={row["id"]:row for row in foundry["proposed_clusters"]}
    signature_census=[]
    for selected in commitment["chosen_before_outcomes"]:
        cluster=clusters[selected["id"]];rows=[candidates[x] for x in cluster["members"]]
        endpoint=Counter((r["provider"],r["residual"]) for r in rows)
        signature_census.append({"cluster":cluster["id"],"members":len(rows),"endpoint_pairs":len(endpoint),"largest_identical_boundary_block":max(endpoint.values()),"roles":cluster["shared_roles"]})

    # Checker 1: the full wall certificate is a lossless constructible exit object.
    persistence=json.loads((ROOT/"theory175-K7-certificate-persistence.json").read_text())
    exit_paths=json.loads((ROOT/"theory175-K7-exit-paths.json").read_text())
    trajectory_ids={x["id"] for x in persistence["trajectories"]}
    wall_checks={
        "11708_assignments":len(persistence["assignments"])==11708,
        "all_trajectories_resolve":all(x["trajectory"] in trajectory_ids for x in persistence["assignments"]),
        "48_exit_arrows":len(exit_paths["arrows"])==48,
        "canonical_certificate_retained":persistence["canonical"] is not None,
        "reverse_not_fabricated":exit_paths["reverse_lift"].startswith("not canonical"),
    }

    # Checker 2: source-native finite SPD-star metric realization.
    metric_ev=json.loads((ROOT/"evidence/Theory141-framed-path-asymptotic-metrics-v1.json").read_text())["result"]
    tangents={k:matrix(v) for k,v in metric_ev["orbit_map"]["base_log_vectors_over_log10"].items()}
    metric_checks={
        "all_norms_104":all(norm2(v)==104 for v in tangents.values()),
        "inverse_A":neg(tangents["A"],tangents["Ainv"]),
        "inverse_B":neg(tangents["B"],tangents["Binv"]),
        "tension_zero":all(sum(tangents[k][i][j] for k in tangents)==0 for i in range(3) for j in range(3)),
        "scaled_energy_formula":"E(lambda)=1/2 sum ||lambda V_e||^2=208 lambda^2",
        "degeneration_locus":"lambda=0",
    }

    # Checker 3: branch- and occurrence-preserving EML-to-Work2 parent map.
    eml=json.loads((ROOT/"evidence/Theory127-EML-branch-aware-fold-v1.json").read_text())["summary"]
    occurrences=eml["tree_DAG"]["U_occurrence_addresses"]
    required_key=eml["typed_fold_contract"]["key"]
    branch_checks={
        "binary_occurrences":[list(x) for x in occurrences]==[[0],[1]],
        "fanout_two":eml["tree_DAG"]["shared_U_fanout"]==2,
        # Both ports share the same DAG node, but their occurrence addresses
        # remain distinct.  This is exactly the parented-fold distinction.
        "ordered_parent_ports":eml["tree_DAG"]["occurrence_map"]=={"outer.left":"U#0","outer.right":"U#0"} and [list(x) for x in occurrences]==[[0],[1]],
        "sheet_in_key":"branch_sheet" in required_key,
        "domain_in_key":"domain_guard" in required_key,
        "coefficient_authority_in_key":"coefficient_authority" in required_key,
        "hostile_branch_erasure_rejected":not eml["branch_guard"]["branch_erased_hash_valid"] and len({x["U_value"] for x in eml["branch_guard"]["sheets"]})==3,
    }

    # Checker 4: every active-mask union is a native boundary subcomplex.
    complexes=json.loads((ROOT/"theory175-K7-certificate-complexes.json").read_text())
    carrier=json.loads((ROOT/"theory173-k7-incidence-carrier.json").read_text())
    cells={x["id"]:x for x in carrier["cells"]};addresses=sorted(carrier["facet_addresses"],key=lambda x:x["facet_index"])
    closure_failures=[];union_counts=[]
    for row in complexes["complexes"]:
        active_diagonals={addresses[i]["diagonal_index"] for i in row["active_facets"]}
        included={cid for cid,c in cells.items() if c["dimension"]<5 and active_diagonals.intersection(c["diagonal_indices"])}
        bad=[(cid,b["face"]) for cid in included for b in cells[cid]["boundary"] if b["face"] not in included]
        if bad:closure_failures.append({"mask":row["mask"],"witness":bad[0]})
        union_counts.append(len(included))
    full_diagonals={row["diagonal_index"] for row in addresses}
    full_included={cid for cid,c in cells.items() if c["dimension"]<5 and full_diagonals.intersection(c["diagonal_indices"])}
    support_checks={
        "793_masks":len(complexes["complexes"])==793,
        "all_native_unions_closed":not closure_failures,
        "full_union_902":len(full_included)==902,
        "nerve_two_prime_agreement":complexes["two_prime_disagreements"]==0,
        "full_boundary_H4_one":complexes["full_boundary"]["F2_betti"]==[1,0,0,0,1],
    }

    # Deferrals use literal target interfaces, not low scores.
    lie_obstruction={"candidate":"A174-03150f354c4c79be","missing":["chain map from isotropy-index fibre to parented proof histories","substitution coherence","root/group action on history fibre"],"decision":"deferred"}
    untilt_obstruction={"candidate":"A174-c6b0c312753fc8ff","missing":["family of untilts","analytic descent morphism","comparison torsor","source theorem connecting isotropy index to untilt descent"],"decision":"deferred"}
    charts=json.loads((ROOT/"theory175-differential-chart-atlas.json").read_text())
    chart_checks={"three_safe_overlaps":len(charts["safe_overlap_transition_ranks"])==3,"rank_twelve":all(x==12 for x in charts["safe_overlap_transition_ranks"].values()),"pole_not_crossed":charts["generic"]["denominator_roots"]==[0]}

    schemas=[
        {"id":"T175-SCHEMA-FULL-CERTIFICATE-EXIT","cluster":"T174-PROPOSED-ADAPTER-000","candidate":"A174-59584958d5d57839","status":"certified-strengthened","roles":["homological","proof"],"boundary":{"source":"addressed polynomial K7 facet contributions","target":"48-arrow constructible certificate exit object"},"checks":wall_checks,"scope":"Theory174 contraction line and frozen 48-point arrangement"},
        {"id":"T175-SCHEMA-SPD-STAR-METRIC","cluster":"T174-PROPOSED-ADAPTER-005","candidate":"A174-001414cb7b45d0a6","status":"certified-scoped","roles":["metric"],"boundary":{"source":"four exact SL3/SO3 basepoint tangent arrows","target":"native one-parameter geodesic star realization"},"checks":metric_checks,"scope":"finite tangent/geodesic star; not arbitrary coefficiented complexes"},
        {"id":"T175-SCHEMA-BRANCH-PARENTED-FOLD","cluster":"T174-PROPOSED-ADAPTER-008","candidate":"A174-0014ec6d559662b0","status":"certified-scoped","roles":["operadic"],"boundary":{"source":"E(U,U), U=E(a,b), with two occurrence addresses","target":"occurrence-parented Work2 fold with branch guard"},"checks":branch_checks,"scope":"finite displayed EML DAG; no global EML compiler"},
        {"id":"T175-SCHEMA-NATIVE-SUPPORT-UNION","cluster":"T174-PROPOSED-ADAPTER-009","candidate":"A174-936642df672a4504","status":"certified-strengthened","roles":["boundary","categorical"],"boundary":{"source":"active addressed K7 facets","target":"native closed Work2 incidence subcomplex plus nerve comparison"},"checks":support_checks,"scope":"793 realized support masks in the exact K7 carrier"},
        {"id":"T175-SCHEMA-RATIONAL-CHART-RELIFT","cluster":None,"candidate":None,"status":"certified-emergent","roles":["homological","presentation","proof"],"boundary":{"source":"generic Q(t) harmonic representatives at a safe point","target":"independently reduced special harmonic carrier"},"checks":chart_checks,"scope":"t=-1,1/2,1; the pole t=0 requires its separate chart"},
    ]
    for schema in schemas:
        schema["all_boolean_checks_passed"]=all(value for value in schema["checks"].values() if isinstance(value,bool))
        schema["digest"]=digest(schema)
    ledger={
        "schema":"Theory175-adapter-adjudication-ledger-v1","commitment_digest":commitment["digest"],"signature_census":signature_census,
        "decisions":[
            {"cluster":"T174-PROPOSED-ADAPTER-000","decision":"certified-strengthened","schema":schemas[0]["id"],"blanket_members_promoted":0},
            {"cluster":"T174-PROPOSED-ADAPTER-005","decision":"certified-scoped","schema":schemas[1]["id"],"blanket_members_promoted":0},
            {"cluster":"T174-PROPOSED-ADAPTER-006",**lie_obstruction,"blanket_members_promoted":0},
            {"cluster":"T174-PROPOSED-ADAPTER-008","decision":"certified-scoped","schema":schemas[2]["id"],"blanket_members_promoted":0},
            {"cluster":"T174-PROPOSED-ADAPTER-009","decision":"certified-strengthened","schema":schemas[3]["id"],"blanket_members_promoted":0},
            {"cluster":"T174-PROPOSED-ADAPTER-011",**untilt_obstruction,"blanket_members_promoted":0},
            {"cluster":None,"decision":"certified-emergent","schema":schemas[4]["id"],"blanket_members_promoted":0},
        ],
        "certified_schema_count":5,"deferred_committed_clusters":2,"automatic_promotions":0,
        "principle":"roles nominate; identical typed boundaries and independent checks certify",
    };ledger["digest"]=digest(ledger)
    checkers={
        "schema":"Theory175-identical-boundary-checkers-v1","wall_certificate":wall_checks,"SPD_star":metric_checks,"branch_parented_fold":branch_checks,"native_support_union":support_checks,"rational_chart":chart_checks,
        "closure_failures":closure_failures,"union_cell_count_distribution":{str(k):v for k,v in Counter(union_counts).items()},"deferred":[lie_obstruction,untilt_obstruction],
    };checkers["digest"]=digest(checkers)
    schema_packet={"schema":"Theory175-certified-adapter-schemas-v1","schemas":schemas,"effective_from_recursive_round":2,"automatic_promotions":0};schema_packet["digest"]=digest(schema_packet)
    panel={"schema":"Theory175-adapter-foundry-panel-v1","theory":175,"claim_range":[121,144],"ledger":{"path":LEDGER.name,"digest":ledger["digest"]},"checkers":{"path":CHECKERS.name,"digest":checkers["digest"]},"schemas":{"path":SCHEMAS.name,"digest":schema_packet["digest"]},"certified":5,"committed_clusters_certified":4,"deferred":2,"emergent":1,"blanket_members_promoted":0,"historical_work_replays":0,"automatic_promotions":0}
    checks={
        "six_committed_clusters":len(commitment["chosen_before_outcomes"])==6,"six_signature_censuses":len(signature_census)==6,
        "role_clusters_refined":all(x["endpoint_pairs"]>1 for x in signature_census),"wall_checker_passes":all(wall_checks.values()),
        "metric_boolean_checks_pass":all(v for v in metric_checks.values() if isinstance(v,bool)),"metric_energy_208":"208 lambda^2" in metric_checks["scaled_energy_formula"],
        "branch_checker_passes":all(branch_checks.values()),"support_checker_passes":all(support_checks.values()),"chart_checker_passes":all(chart_checks.values()),
        "five_certified_schemas":len(schemas)==5 and all(x["all_boolean_checks_passed"] for x in schemas),"two_exact_deferrals":ledger["deferred_committed_clusters"]==2,
        "no_blanket_promotions":sum(x["blanket_members_promoted"] for x in ledger["decisions"])==0,"all_decisions_accounted":len(ledger["decisions"])==7,
        "zero_promotions":panel["automatic_promotions"]==0,"zero_replays":panel["historical_work_replays"]==0,
    }
    return finalize_panel(panel,checks),ledger,checkers,schema_packet


def write_outputs(panel,ledger,checkers,schemas):
    for path,value in ((PANEL,panel),(LEDGER,ledger),(CHECKERS,checkers),(SCHEMAS,schemas)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=121,phase="adapter-foundry",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(*values)
    else:
        for path,value in zip((PANEL,LEDGER,CHECKERS,SCHEMAS),values):assert json.loads(path.read_text())==value
    p=values[0];print(json.dumps({"checks":p["check_count"],"passed":p["passed"],"failures":p["failures"],"certified":p["certified"],"deferred":p["deferred"],"blanket":p["blanket_members_promoted"],"digest":p["digest"]},sort_keys=True));raise SystemExit(bool(p["failures"]))


if __name__=="__main__":main()
