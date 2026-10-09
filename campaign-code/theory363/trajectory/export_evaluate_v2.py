"""Canonical, grouped Theory363 trajectory export and finite guard evaluation.

Freeze precedes this lane's new probes. Pinned prior checks are consumed, never
replayed. Exact finite shadows do not execute analytical or Chow constructors.
Every artifact is append-only and every authority boundary is root-owned.
"""
from copy import deepcopy
from datetime import datetime, timezone
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import gcd
from pathlib import Path
import gzip
import json
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
SCRIPT = str(Path(__file__).resolve().relative_to(ROOT))
FAMILY_INPUTS = {
    "physical-compact": ("geometry", "physical-compact-comparison-proof-v1.md", "exact-receipt-v1.json"),
    "five-collar": ("geometry", "five-torus-collar-lift-proof-v2.md", "exact-receipt-v1.json"),
    "chow-conjugator": ("geometry", "exact-hyperplane-chow-adapter-proof-v1.md", "exact-receipt-v1.json"),
    "continuous-pauli": ("rdic-density", "continuous-clock-proof-v1.md", "exact-receipt-v1.json"),
    "nambu-precision": ("rdic-density", "nambu-jet-proof-v1.md", "exact-receipt-v1.json"),
    "selected-gamma-clock": ("rdic-density", "conditional-gamma-proof-v1.md", "exact-receipt-v1.json"),
    "nonuniform-radius": ("work2-fold", "advisory-proof-v1.md", "sink-mismatch-dense-fixtures-v1.json"),
    "regular-pbw-fox": ("work2-fold", "advisory-proof-v1.md", "regular-PBW-Fox-modules-v1.json"),
    "fulltail-recorder": ("work2-fold", "advisory-proof-v1.md", "halfline-alltail-receipt-v1.json"),
    "retained-eml-hsi": ("work2-fold", "advisory-proof-v1.md", "eml-hsi-operation-receipt-v1.json"),
}
FAMILY_RESIDUALS = {
    "physical-compact": "Marked74To10PushPullAndActualAffineGenerator",
    "five-collar": "Native84CollarFillingAndJointNonzeroChargeCancellation",
    "chow-conjugator": "NativeCorrespondenceAndMarkedIntegralCoefficientTransport",
    "continuous-pauli": "FullMetricGlobalSpectralLowerBoundAndInfiniteAncillaDomains",
    "nambu-precision": "CorrectedGlobalTensorGrammarAndNativeObjectPerDimension",
    "selected-gamma-clock": "OriginalSelectedMellinStripAndNativeProbabilityProducer",
    "nonuniform-radius": "General84PhaseUnbalancedMultistarAllDegreeReceiver",
    "regular-pbw-fox": "ActualCubicalHigherAttachingWordsAndNativePolynomialMap",
    "fulltail-recorder": "SameCarrierFloorWholeBoxRoutingAndForcingStateProducer",
    "retained-eml-hsi": "OperationClosedRealTermQuotientAndNativePrimitivePort",
}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def read(path):
    p = ROOT / path
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == ".gz" else raw)


def pin(path):
    p = Path(path)
    if not p.is_absolute():
        p = ROOT / p
    raw = p.read_bytes()
    return {"path": str(p.relative_to(ROOT)), "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}


def write(name, value):
    p = OUT / name
    if p.exists():
        raise ValueError("Append-only artifact already exists: " + str(p))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    return pin(p)


def packets():
    specs = {
        "physical-compact": [(243,16,True,-1),(243,64,True,-1),(243,16,False,-1),(243,16,True,1)],
        "five-collar": [(0,0,3,-3,True),(1,1,0,3,True),(0,1,1,2,True),(0,0,3,-3,False)],
        "chow-conjugator": [(16,"Q","Kimura",True),(16,"Q","Kimura",False),(16,"Z","Kimura",True),(16,"Q","Schur",True)],
        "continuous-pauli": [("1/2",4,False,True),("1/3",4,False,True),("1/2",4,True,True),("1/2",4,False,False)],
        "nambu-precision": [(1,5,3,True),(2,5,3,True),(1,3,3,True),(1,5,3,False)],
        "selected-gamma-clock": [(1,1,"-3/2",True),(1,1,"0",True),(1,1,"-2",True),(1,1,"0",False)],
        "nonuniform-radius": [("1/4","1/8",True),("1/3","-1/12",True),("1/2","1/8",True),("1/4","1/8",False)],
        "regular-pbw-fox": [(2,2,"Z","bounded-PBW"),(3,2,"Z","bounded-PBW"),(2,2,"Z","full-ring"),(2,2,"F2","bounded-PBW")],
        "fulltail-recorder": [(1,True,True,False),(2,True,True,False),(1,False,True,False),(1,True,False,True)],
        "retained-eml-hsi": [(2,3,True,"ip"),(1,-1,True,"ip"),(0,3,True,"ip"),(2,3,False,"mp")],
    }
    out = []
    for family, cases in specs.items():
        for operands in cases:
            ast = {"op": "exact-finite-shadow", "family": family, "operands": list(operands),
                   "native_realization": False, "source_card_cast": False, "automatic_promotions": 0}
            out.append({"action_id": digest(ast), "canonical_action_ast": ast,
                        "mathematical_family": family, "source_sort": "LiteralFiniteShadowOperands",
                        "target_sort": "GuardedFiniteShadowReceipt", "residual_ast": {
                            "op": "unsupplied-receiver-map", "sort": FAMILY_RESIDUALS[family]},
                        "retained_guards": {"coefficient": "literal input", "domain": "bounded finite shadow",
                            "branch": "literal input", "orientation": "literal input", "grading": "receiver-local",
                            "variance": "no implicit push-pull", "native_realization": False}})
    assert len(out) == 40 and len({a["action_id"] for a in out}) == 40
    return out


def ingress_score(action):
    """Cheap unfitted declared guard ranking; no checker output or authority."""
    family, x = action["mathematical_family"], action["canonical_action_ast"]["operands"]
    if family == "physical-compact": return int(x[2]) + int(x[3] == -1)
    if family == "five-collar": return int(x[2] % 3 == 0) + int(x[4])
    if family == "chow-conjugator": return int(x[1] == "Q") + int(x[2] == "Kimura") + int(x[3])
    if family == "continuous-pauli": return int(not x[2]) + int(x[3])
    if family == "nambu-precision": return int(x[1] >= x[2] + 2) + int(x[3])
    if family == "selected-gamma-clock": return int(Q(x[2]) > -sum(x[:2])) + int(x[3])
    if family == "nonuniform-radius": return int(Q(x[0]) + abs(Q(x[1])) <= Q(1,2)) + int(x[2])
    if family == "regular-pbw-fox": return int(x[2] == "Z") + int(x[3] == "bounded-PBW")
    if family == "fulltail-recorder": return int(x[1]) + int(x[2]) + int(not x[3])
    if family == "retained-eml-hsi": return int(x[0] != 0) + int(x[2]) + int(x[3] == "ip")
    return 0


def orders(actions, heldout=None):
    return {
        "symbolic-canonical": [a["action_id"] for a in sorted(actions, key=lambda a: canonical(a["canonical_action_ast"]))],
        "typed-ingress-ranking": [a["action_id"] for a in sorted(actions, key=lambda a: (
            -(0 if a["mathematical_family"] == heldout else ingress_score(a)), canonical(a["canonical_action_ast"])))],
    }


def freeze():
    paths = [SCRIPT, "atlas-trajectory-synthesis-protocol.md", "theory363-baseline.json",
             "campaign-code/theory363/blind/freeze-manifest.json",
             "campaign-code/theory363/discovery-prep/runs/prospective-v3/freeze.json",
             "campaign-code/theory363/discovery-prep/prospective-portfolio-v3.json"]
    paths += [f"campaign-code/theory363/{d}/{p}" for d,p,e in FAMILY_INPUTS.values()]
    paths += [f"campaign-code/theory363/{d}/{e}" for d,p,e in FAMILY_INPUTS.values()]
    paths += ["campaign-code/theory363/geometry/manifest-v1.json",
              "campaign-code/theory363/rdic-density/manifest-v2.json",
              "campaign-code/theory363/work2-fold/manifest-v1.json"]
    actions = packets()
    plan = {"schema": "Theory363FrozenTrajectoryActions-v1", "created_utc": datetime.now(timezone.utc).isoformat(),
            "baseline_commit": read("theory363-baseline.json")["repository_commit"],
            "pins": {p:pin(p) for p in sorted(set(paths))}, "actions": actions, "orders": orders(actions),
            "whole_family_holdout_orders": {f:orders(actions,f) for f in FAMILY_INPUTS},
            "temporal_holdout": "All new Theory363 records are held out from any fit; Theory362 is immutable prior context only",
            "ranking_features": "Literal finite input AST and declared ingress guards only; unfitted ranking",
            "feature_masks": ["work/claim IDs", "file paths", "proof outcomes", "authority", "benchmark verdicts", "successor prose"],
            "checker_budget_per_arm": 40, "checker_calls_before_freeze": 0,
            "family_count": 10, "mathematical_evidence_already_conditioned": True,
            "native_constructor_calls": 0, "automatic_promotions": 0}
    write("questions-actions-freeze-v1.json", plan)
    write("freeze-v1.json", {"schema":"Theory363TrajectoryFreeze-v1", "plan":pin(str((OUT/"questions-actions-freeze-v1.json").relative_to(ROOT))),
          "companion_grouping":{"radius_rays":84,"recorder_branches":14592,"independent_families_added_by_companions":0},
          "checker_calls_before_freeze":0,"automatic_promotions":0})
    print(canonical({"frozen_actions":40,"proof_families":10,"checker_calls_before_freeze":0}))


def finite_check(ast):
    if ast.get("op") != "exact-finite-shadow" or ast.get("native_realization") is not False or ast.get("source_card_cast") is not False or type(ast.get("automatic_promotions")) is not int or ast.get("automatic_promotions") != 0:
        raise ValueError("Finite shadow authority boundary failed")
    f,x = ast["family"],ast["operands"]
    if f == "physical-compact":
        old,new,same,eta = x
        if not same or eta != -1 or old != 243 or new not in (16,64): raise ValueError("Same physical H3, actual affine sign and full/anti source guards required")
        if gcd(old,new) != 1: raise ValueError("Coprime actual quotient orders required")
        return {"coprime_quotient_orders":True,"annihilator_identity":"1=3-2","marked_columns_computed":False}
    if f == "five-collar":
        a,b,c,d,punctured = x
        if not punctured or c+d != 3*b or c%3: raise ValueError("All punctured boundary charges and ker psi required; nonzero psi only blocks individual collar method")
        charges = [(c-a,d-a,b),(d-a,c-a,b),(c-2*a,d-2*a,b-2*a),(d-2*a,c-2*a,b-2*a),(a,a,0)]
        adjusted = [a-a,b-b,c-3*(c//3),d-3*b+3*(c//3)]
        if adjusted != [0,0,0,0]: raise ArithmeticError("Literal adjustment did not kill all four windings")
        return {"all_five_charge_triples":charges,"adjusted_windings":adjusted,"native84_fillings":False}
    if f == "chow-conjugator":
        m,ring,parity,ck = x
        if ring != "Q" or parity != "Kimura" or not ck: raise ValueError("Actual algebraic CK and genuine Kimura decomposition over Q required; Betti/Schur cast rejected")
        import sympy as S
        e=S.diag(1,0); q=S.Matrix([[1,Q(2,3)],[0,0]]); r=(q-e)*(2*e-S.eye(2)); u=S.eye(2)+r; v=S.eye(2)-r
        if r*r != S.zeros(2) or u*v != S.eye(2) or q*u != u*e: raise ArithmeticError("Finite conjugator shadow identity failed")
        return {"written_coarse_exponent":m*(m*m+1)+m*m+1,"finite_shadow_nilpotence":2,"chow_groups_computed":False,"raw_projector_equality":False}
    if f == "continuous-pauli":
        z,clocks,expectation,original = x; z=Q(z)
        if not 0 < z < 1 or clocks != 4 or expectation or not original: raise ValueError("Four retained deck clocks, channel distinction and actual original clock required")
        a,b=(1+2*z)/3,(1-z)/3
        if a+2*b != 1: raise ArithmeticError("Deck weights not normalized")
        return {"deck_uniform_minorization":str((1-z)**4),"minimum_conjugation_weight":str(b**4),"continuous_analytic_bound_executed":False,"average_is_expectation":False}
    if f == "nambu-precision":
        scale,input_r,output_r,oriented = x
        if not oriented or input_r < output_r+2: raise ValueError("Oriented positive density and input r+2 to output r precision required")
        ks=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(0,1,1),(1,0,1),(1,2,2),(-4,-5,-5)]
        add=lambda vs:tuple(sum(v[j] for v in vs) for j in range(3))
        if add(ks)!=(0,0,0) or any(add([ks[i] for i in ix])==(0,0,0) for n in range(1,8) for ix in combinations(range(8),n)): raise ArithmeticError("Fourier block guard failed")
        return {"proper_subset_tests":254,"nine_order_coefficient_without_2pi":"3i*"+str(scale**9),"native_global_tensor":False}
    if f == "selected-gamma-clock":
        a,s,z,ratio = x
        if a != 1 or s != 1 or Q(z) <= -(a+s) or not ratio: raise ValueError("Positive shapes, literal open Mellin strip and selected jump weight ratio required")
        return {"selected_density_mass":"1","selected_first_moment":"3/2","original_clock_mean":"infinite retained written premise","selected_jump_ratio_retained":True,"original_density_produced":False}
    if f == "nonuniform-radius":
        t,d,balanced=x; t,d=Q(t),Q(d)
        if not balanced or t <= 0 or abs(d)>t or t+abs(d)>Q(1,2): raise ValueError("Balanced nonnegative two-star marginals require |D|<=T; centered integer-branch range T+|D|<=1/2 also required")
        return {"conditional_formula_shadow":str(max(t/8,(t+abs(d))/14)),"full_cubical_primal_dual_replayed":False,"broad84_parent_closed":False}
    if f == "regular-pbw-fox":
        n,torsion,ring,scope=x
        if n < 2 or ring != "Z" or torsion != 2 or scope != "bounded-PBW": raise ValueError("Integral bounded regular PBW module and coefficient2 torsion must be retained; full ring faithfulness rejected")
        rank=sum(1 for i in range(n+1) for j in range(n+1) for k in range(n+1) if i+j+2*k<=n)
        return {"PBW_rank":rank,"unit_detects_all_retained_symbols":True,"fixed_N_full_ring_faithful":False,"higher_native_attachment":False}
    if f == "fulltail-recorder":
        e,right,tail,uniform=x
        if e < 1 or not right or not tail or uniform: raise ValueError("Right neighbor and whole tail required; no all-time uniform precision")
        x0,y0=Q(2,7),Q(3,11); s=Q(49)**e; mapped=(x0/s,y0*s)
        if (mapped[0]*s,mapped[1]/s)!=(x0,y0): raise ArithmeticError("Affine full-tail inverse failed")
        return {"affine_det":"1","diagonal":[str(1/s),str(s)],"hessian":"zero","native_floor_or_force_produced":False}
    if f == "retained-eml-hsi":
        a,b,positive,grid=x
        if type(a) is not int or type(b) is not int or a <= 0 or b < 0 or not positive or grid != "ip": raise ValueError("Admitted primitive scope requires positive integral a, nonnegative integral b, retained positive real chart and corrected ip grid; broader algebraic log identity is not receiver admission")
        import sympy as S
        z=S.symbols('z',positive=True); F=z**(a*z+b)
        if S.simplify((S.diff(F,z)/F-a-b/z)/a-S.log(z)) != 0: raise ArithmeticError("Actual retained primitive log reconstruction failed")
        return {"log_reconstructed":True,"operation_closed_source_HSI_quotient":False,"native_EML_port":False}
    raise ValueError("Unavailable typed finite operation")


def state(context, source, target, ast, residual, guards, budget):
    return {"source_sort":source,"target_sort":target,"visible_atlas":context["atlas"],
            "visible_grammar":context["grammar"],"coordinates":context["coordinates"],
            "benchmark":context["benchmark"],"current_ast":ast,"residual_ast":residual,
            "native_realization_debt":residual,"retained_guards":guards,
            "remaining_checker_budget":budget,"derivation_digest":digest(ast)}


def step(before, action, feedback, after, checker):
    return {"state_before":before,"state_before_sha256":digest(before),"action":action,
            "checker_request":checker,"feedback":feedback,"state_after":after,"state_after_sha256":digest(after)}


def actual_sources(context, path, origin):
    context=deepcopy(context)
    if origin=="prospective-before363-publication":
        source_freeze=read("campaign-code/theory363/discovery-prep/runs/prospective-v3/freeze.json")
        source_configuration=source_freeze["current_configuration"]
        source_config=read(source_configuration["path"])
        context.update({k:pin(source_config["data"][k]) for k in ("atlas","grammar","coordinates")})
        context["actual_source_configuration"]=source_configuration
        context["actual_source_backend"]=source_config["backend"]
        context["actual_source_freeze"]=pin("campaign-code/theory363/discovery-prep/runs/prospective-v3/freeze.json")
        context["visible_slice"]="Pre363 frontier: exact frozen Theory362 Source view only; no current363 mathematics visible"
    else:
        source_freeze=read("campaign-code/theory363/postchange/freeze.json")
        context["actual_source_configuration"]=source_freeze["configuration"]
        context["actual_source_backend"]=read(source_freeze["configuration"]["path"])["backend"]
        context["actual_source_freeze"]=pin("campaign-code/theory363/postchange/freeze.json")
        context["visible_slice"]="Root-frozen actual activated Theory363 watched-current Source view"
    p=ROOT/path
    files=sorted(p.rglob("*.json.gz")); records=[]
    expected_count = 133 if origin == "prospective-before363-publication" else 148
    if len(files) != expected_count: raise ValueError(f"Expected {expected_count} completed {origin} outputs, got {len(files)}")
    for file in files:
        raw=read(str(file.relative_to(ROOT)))
        proposal=raw.get("frozen_proposal",raw.get("proposal",raw.get("request",{}))); query=raw.get("actual_query",raw.get("result",raw.get("source_result",{})))
        parents=proposal.get("target_parent_ids",proposal.get("parents",[]))
        ast={"op":"guarded-source-retrieval","question":proposal.get("query",query.get("question","")),
             "explicit_intent":proposal.get("explicit_intent_arguments",{}),"limit_per_arm":proposal.get("limit_per_arm",4)}
        if not ast["question"]: raise ValueError("Missing canonical source question: "+str(file))
        residual={"op":"unsupplied-receiver-map","parents":sorted(parents)}
        full_portfolio=raw.get("full_source_portfolio_captured",True)
        execution_origin=raw.get("execution_origin", "actual-frozen-prospective-query")
        observed_depth="full bounded Source result captured" if full_portfolio else query["observation_depth"]
        target_sort="GuardedSourcePortfolio" if full_portfolio else "CheckedCurrentSourceObservationSubset"
        guards={"source_card_executable":False,"source_to_receiver_promotion":False,"native_checker_budget":0,"full_source_portfolio_captured":full_portfolio}
        before=state(context,"FrozenProspectiveQuestion",target_sort,{"op":"question","question":ast["question"]},residual,guards,0)
        feedback={"completed":"captured bounded Source output" if full_portfolio else "completed actual independent call; observed assertion subset only","actual_source_output":pin(file),"source_card_cast":False,"native_checker_calls":0,
                  "execution_origin":execution_origin,"full_source_portfolio_captured":full_portfolio,"observation_depth":observed_depth}
        if full_portfolio:
            feedback["result_sha256"]=digest(query)
            feedback["result_sha256_scope"]="Entire actually captured bounded Source result"
        else:
            feedback["checked_subset_sha256"]=digest(query)
            feedback["digest_scope"]="Checked observed-row subset plus pinned independent receipt/script; not a full FTS portfolio digest"
            feedback["independent_receipt"]=query["independent_receipt"]
            feedback["independent_script"]=query["independent_script"]
            feedback["observed_row"]=query["observed_row"]
            feedback["checked_observation_subset"]=query
            feedback["source_branch_status"]="UNKNOWN" if proposal.get("kind")=="parent" else "known external version-routing assertions passed"
            feedback["accepted_versus_bounded_guard"]="UNKNOWN" if proposal.get("kind")=="parent" else "known external assertions"
            feedback["source_call_completed"]=True
            feedback["direct_exact_context_is_source_acceptance"] = False
        after=state(context,before["source_sort"],before["target_sort"],ast,residual,guards,0)
        after["feedback_digest"]=digest(feedback)
        records.append({"schema":"AtlasTrajectory-v1","trajectory_id":digest({"origin":origin,"ast":ast,"parents":sorted(parents)}),
            **context,"origin_class":origin,"mathematical_family":"question-parent-set:"+digest(sorted(parents)),
            "parent_families":parents,"canonical_construction_ast":ast,"source_sort":before["source_sort"],"target_sort":before["target_sort"],
            "dependency_partial_order":{"nodes":["question","proposal","source-query","receiver-hole"],"edges":[["question","proposal"],["proposal","source-query"],["source-query","receiver-hole"]]},
            "steps":[step(before,ast,feedback,after,{"kind":"advisory-Source-only","native_checker_budget":0})],
            "terminal_class":"conditional","authority_before":"prospective question","authority_after":"source-scoped candidates; root adjudication separate" if full_portfolio else "checked independent current-context/version assertions only; full Source portfolio not captured",
            "request_id":proposal.get("request_id",proposal.get("id")),"origin":origin,"request_origin":proposal.get("origin"),
            "execution_origin":execution_origin,"full_source_portfolio_captured":full_portfolio,"observation_depth":observed_depth,
            "full_context":raw.get("full_context",proposal.get("full_context")),
            "provenance":{"proposal":proposal,"full_context_reference":{"raw":pin(file),"json_pointer":"/full_context" if "full_context" in raw else "/request/full_context"},"checked_observation_subset":query if not full_portfolio else None,"actual_output":pin(file)},"blindness":False,"retrieval":True,"model":None,
            "training_eligible":False,"manual_decision":"No source result promotion","reopening_conditions":["changed producer","changed receiver","changed guard"]})
    if origin=="actual-current-source-after363-activation":
        partition={label:sum(r["execution_origin"]==label for r in records) for label in ("fresh-root-current-query","consumed-actual-independent-current-query")}
        if partition!={"fresh-root-current-query":83,"consumed-actual-independent-current-query":65}: raise ValueError("Actual 83+65 execution partition does not match frozen root receipt")
        for record in records:
            f=record["steps"][0]["feedback"]
            if record["execution_origin"]=="consumed-actual-independent-current-query":
                if record["full_source_portfolio_captured"] is not False or "result_sha256" in f: raise ValueError("Adopted subset was mislabeled as full Source result")
                for key in ("independent_receipt","independent_script"):
                    if pin(f[key]["path"])!=f[key]: raise ValueError("Changed independent evidence: "+f[key]["path"])
    return records


def execute(current_source_path):
    # Preserve the first frozen code/plan; this append-only version expands
    # actual postchange coverage to all 148 root-frozen requests.
    source_files=sorted((ROOT/current_source_path).rglob("*.json.gz"))
    if len(source_files)!=148: raise ValueError("Freeze only the complete 148-row current Source pass")
    observed_commit=subprocess.run(["git","rev-parse","HEAD"],cwd=ROOT,capture_output=True,text=True,check=True).stdout.strip()
    write("current-execution-freeze-v2.json", {"schema":"Theory363CurrentTrajectoryExecutionFreeze-v2",
        "prior_plan":pin("campaign-code/theory363/trajectory/questions-actions-freeze-v1.json"),
        "versioned_exporter":pin(SCRIPT),"expected_prospective_outputs":133,
        "expected_complete_postchange_outputs":148,"all_postchange_outputs":[pin(p) for p in source_files],
        "root_publication":pin("theory363-publication.json"),
        "root_specification":pin("theory363-publication-spec.json"),
        "root_integration_and_review_qualifications":pin("theory363-main-integration.md"),
        "root_postchange_freeze":pin("campaign-code/theory363/postchange/freeze.json"),
        "root_postchange_receipt":pin("campaign-code/theory363/postchange/receipt.json"),
        "prospective_receipt":pin("campaign-code/theory363/discovery-prep/runs/prospective-v3/receipt.json"),
        "prospective_complete_coverage":pin("campaign-code/theory363/discovery-prep/sealed-v3/execution-coverage-v1.json"),
        "runtime_wrapper":pin("campaign-code/theory361/run-python.sh"),
        "runtime_base_wrapper":pin("campaign-code/theory358/run-python.sh"),
        "observed_repository_commit":observed_commit,
        "checker_calls_before_freeze":0,"automatic_promotions":0})
    plan=read(str((OUT/"questions-actions-freeze-v1.json").relative_to(ROOT)))
    for row in plan["pins"].values():
        if pin(row["path"]) != row: raise ValueError("Frozen trajectory input changed: "+row["path"])
    pub=read("theory363-publication.json"); current=pub["current"]
    context={"campaign":"Theory363","frozen_commit":plan["baseline_commit"],"observed_repository_commit":observed_commit,
             "atlas":pin(current["atlas"]),"grammar":pin(current["grammar"]),"coordinates":pin(current["coordinates"]),
             "benchmark":pin("benchmark-clients/manifest.json"),"environment":pin(SCRIPT),"automatic_promotions":0,
             "blind_first_origin_credit":False,"visible_slice":"Frozen actual source outputs, root written proof families and explicit finite shadow inputs"}
    sources=actual_sources(context,"campaign-code/theory363/discovery-prep/runs/prospective-v3/queries","prospective-before363-publication")
    sources+=actual_sources(context,current_source_path,"actual-current-source-after363-activation")
    math=[]
    spec=read("theory363-publication-spec.json")
    for family,(directory,proof,evidence) in FAMILY_INPUTS.items():
        proof_path=f"campaign-code/theory363/{directory}/{proof}"; evidence_path=f"campaign-code/theory363/{directory}/{evidence}"
        ast={"op":"written-receiver-local-family","family":family,"native_executable":False}
        residual={"op":"unsupplied-receiver-map","sort":FAMILY_RESIDUALS[family]}
        guards={"exact_guards_in_proof":pin(proof_path),"no_implicit_native_map":True,"automatic_promotions":0}
        before=state(context,"ActualReceiverWithImportedFoundations","ScopedWrittenFamily",{"op":"unadjudicated-family"},residual,guards,0)
        feedback={"proof":pin(proof_path),"exact_evidence":pin(evidence_path),"root_publication":pin("theory363-publication.json"),
                  "root_specification":pin("theory363-publication-spec.json"),"root_integration_and_review_qualifications":pin("theory363-main-integration.md"),"mathematical_checker_executed_here":False,
                  "authority_boundary":"Root-adjudicated published written mathematics; this lane only exports pinned evidence"}
        after=state(context,before["source_sort"],before["target_sort"],ast,residual,guards,0); after["feedback_digest"]=digest(feedback)
        math.append({"schema":"AtlasTrajectory-v1","trajectory_id":digest(ast),**context,
            "origin_class":"published-root-written-family","mathematical_family":family,
            "dependency_group":directory,"canonical_construction_ast":ast,"source_sort":before["source_sort"],"target_sort":before["target_sort"],
            "dependency_partial_order":{"nodes":["question","proposal","source","local-proof","exact-shadow","independent-review","root-publication"],
                "edges":[["question","proposal"],["proposal","source"],["source","local-proof"],["local-proof","exact-shadow"],["local-proof","independent-review"],["independent-review","root-publication"]]},
            "steps":[step(before,ast,feedback,after,{"kind":"pinned-written-proof-export","native_checker_budget":0})],
            "terminal_class":"validated","authority_before":"written advisory family","authority_after":"root-published receiver-local written statement; no native port",
            "provenance":feedback,"training_eligible":False,"model":None,"blindness":False,"retrieval":False,
            "manual_decision":"Root publication; this lane grants no additional authority","reopening_conditions":[FAMILY_RESIDUALS[family]],
            "companion_count":84 if family=="nonuniform-radius" else 14592 if family=="fulltail-recorder" else None,
            "independent_family_count":1,"companion_receipts_are_independent_training_examples":False})
    actions={a["action_id"]:a for a in plan["actions"]}; transcripts={}; metrics={}
    for arm, order in plan["orders"].items():
        calls=[]
        for aid in order:
            action=actions[aid]; ast=action["canonical_action_ast"]; residual=action["residual_ast"]
            before=state(context,action["source_sort"],action["target_sort"],{"op":"finite-probe-request"},residual,action["retained_guards"],1)
            try: output=finite_check(ast); accepted=True; reason=None
            except (ValueError,ArithmeticError) as error: output=None; accepted=False; reason=str(error)
            feedback={"accepted":accepted,"output":output,"rejection_reason":reason,"native_constructor_calls":0,"mathematical_authority_added":False}
            if action["mathematical_family"]=="retained-eml-hsi" and ast["operands"][1]<0:
                feedback["reopening_question"]="The broader algebraic log identity is retained, but negative-b primitive admissibility requires a separate actual-source receiver extension; no extension is promoted."
                feedback["admitted_primitive_scope"]="C,a positive integral; b nonnegative integral; x positive"
            after=state(context,action["source_sort"],action["target_sort"],ast,residual,action["retained_guards"],0); after["feedback_digest"]=digest(feedback)
            calls.append({"action_id":aid,"family":action["mathematical_family"],"terminal_class":"useful-partial" if accepted else "invalid",
                          **step(before,ast,feedback,after,{"kind":"exact-finite-shadow","checker_calls":1})})
        transcripts[arm]=calls; accepts=sum(c["feedback"]["accepted"] for c in calls)
        metrics[arm]={"checker_calls":len(calls),"accepted":accepts,"rejected":len(calls)-accepts,
                      "valid_action_rate":str(Q(accepts,len(calls))),"calls_to_first_useful_partial":next((i+1 for i,c in enumerate(calls) if c["feedback"]["accepted"]),None),
                      "useful_partial_families":len({c["family"] for c in calls if c["feedback"]["accepted"]}),
                      "complete_native_routes":0,"guard_retention":"literal guard rejection before any authority action"}
    assert {c["action_id"]:c["feedback"] for c in transcripts["symbolic-canonical"]} == {c["action_id"]:c["feedback"] for c in transcripts["typed-ingress-ranking"]}
    finite=[]
    for call in transcripts["symbolic-canonical"]:
        finite.append({"schema":"AtlasTrajectory-v1","trajectory_id":call["action_id"],**context,
            "origin_class":"fresh-finite-guard-probe","mathematical_family":call["family"],"canonical_construction_ast":call["action"],
            "steps":[{k:v for k,v in call.items() if k not in {"action_id","family","terminal_class"}}],"terminal_class":call["terminal_class"],
            "authority_before":"finite proposal","authority_after":"finite-computational-shadow-only",
            "training_eligible":False,"model":None,"native_realization":False,"reopening_conditions":[FAMILY_RESIDUALS[call["family"]]]})
    records=sources+math+finite
    for record in records:
        for s in record["steps"]:
            assert digest(s["state_before"])==s["state_before_sha256"] and digest(s["state_after"])==s["state_after_sha256"]
    dataset=OUT/"canonical-trajectories-v1.jsonl"
    if dataset.exists(): raise ValueError("Append-only dataset exists")
    dataset.write_text("".join(canonical(r)+"\n" for r in records))
    unique_source_families={r["mathematical_family"] for r in sources}
    source_category_counts={}
    source_capture_depth_counts={}
    actual_parent_ids=set()
    for r in sources:
        proposal=r["provenance"]["proposal"]
        category=proposal.get("kind", "external-source" if "external" in proposal.get("request_id","") else "unspecified")
        key=r["origin_class"]+":"+category
        source_category_counts[key]=source_category_counts.get(key,0)+1
        source_capture_depth_counts[r["execution_origin"]]=source_capture_depth_counts.get(r["execution_origin"],0)+1
        if r["origin_class"]=="actual-current-source-after363-activation": actual_parent_ids.update(r["parent_families"])
    original63={q["identity"] for q in read("campaign-code/theory363/discovery-prep/prospective-portfolio-v3.json")["requests"] if q["kind"]=="parent"}
    if len(original63)!=63 or not original63 <= actual_parent_ids: raise ValueError("Complete original63 parent-context coverage missing from current-source canonical export")
    grouping=write("family-groups-v1.json",{"schema":"Theory363TrajectoryFamilyGroups-v1","source_events":281,"source_parent_set_groups":len(unique_source_families),
        "source_category_counts":source_category_counts,"source_execution_partition":source_capture_depth_counts,
        "root_fresh_current_query_calls":83,"consumed_actual_independent_current_queries":65,
        "unknown_current_parent_branches":63,"known_external_version_assertion_subsets":2,
        "all_original63_parent_contexts_retained":True,"current_parent_ids":sorted(actual_parent_ids),
        "proof_families":10,"finite_actions":40,"dependent_companions":{"nonuniform-radius":84,"fulltail-recorder":14592},
        "raw_receipt_count_is_effective_sample_size":False,"effective_independent_training_samples":0,"training_performed":False,"automatic_promotions":0})
    transcript_ref=write("finite-checker-transcripts-v1.json",{"schema":"Theory363FiniteCheckerTranscripts-v1","arms":transcripts,"automatic_promotions":0})
    holdouts={f:{"family_templates_removed":True,"orders_digest":digest(orders),"label_free":True,"learned_metric":None,
        "scope":"Whole family exclusion from ranking templates only; no fitted model or independent generalization estimate"} for f,orders in plan["whole_family_holdout_orders"].items()}
    evaluation=write("evaluation-v1.json",{"schema":"Theory363TrajectoryEvaluation-v1","arms":metrics,"equal_checker_budget_per_arm":40,
        "whole_family_holdouts":holdouts,"temporal_holdout":{"campaign":"Theory363","trained_on_current_campaign":False,"learned_metric":None},
        "leakage_audit":{"forbidden_features":plan["feature_masks"],"outcomes_used_by_ranker":False,"current_source_and_prospective_grouped_together":True,"postchange_original63_and_new13_facets_plus2_external_requests_not_truncated":True,"65_checked_subsets_do_not_claim_full_fts_digest":True,"63_unknown_acceptance_branches_are_not_source_success_or_negative_labels":True,"companion_family_grouping":True},
        "hostile_abstention":{"all_rejected_guard_controls_preserved":True,"labels_are_exact_finite_rejections_only":True,"unknown_queries_are_not_negative_labels":True},
        "effective_independent_training_samples":0,"fitted_policy":False,"training_performed":False,"confidence_claims":False,
        "readiness_gate":{"return_conditioning":"closed","reinforcement_learning":"closed","reason":"No fitted policy, no holdout gain, no independent training sample claim or calibration"},
        "authority":"finite arithmetic and representation diagnostics; no analytical/Chow/native proof or atlas mutation","automatic_promotions":0})
    all_inputs=list(plan["pins"].values())+[context[k] for k in ["atlas","grammar","coordinates","benchmark"]]
    all_inputs += [pin("theory363-publication.json"),pin("theory363-publication-spec.json")]
    manifest=write("manifest-v1.json",{"schema":"Theory363TrajectoryManifest-v1","dataset":pin(dataset),"records":len(records),
        "source_events":281,"proof_families":10,"finite_actions":40,"canonical_state_hashes_verified":True,
        "family_groups":grouping,"transcripts":transcript_ref,"evaluation":evaluation,"inputs":all_inputs,
        "frozen_plan":pin(str((OUT/"questions-actions-freeze-v1.json").relative_to(ROOT))),"python":platform.python_version(),
        "effective_independent_training_samples":0,"training_performed":False,"weights_created":False,"atlas_mutated":False,"automatic_promotions":0})
    print(canonical({"manifest":manifest,"records":len(records),"source_events":281,"proof_families":10,"finite_actions":40,"arms":metrics}))


if __name__ == "__main__":
    if len(sys.argv)==2 and sys.argv[1]=="freeze": freeze()
    elif len(sys.argv)==3 and sys.argv[1]=="execute": execute(sys.argv[2])
    else: raise SystemExit("Usage: export_evaluate.py freeze | execute CURRENT_SOURCE_QUERIES_DIRECTORY")
