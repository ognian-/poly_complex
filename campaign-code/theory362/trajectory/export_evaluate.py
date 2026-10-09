"""Family-aware actual trajectory export and bounded exact-shadow evaluation.

No atlas mutation, new native rule, fitted policy, analytic proof or promotion.
Freeze and execute are separate invocations. Old mathematical receipts are read
as evidence, not rerun. New finite probes test the representation on new guards.
"""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import comb, factorial, prod
from pathlib import Path
import gzip
import importlib.util
import json
import platform
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
REPRESENTATION = "campaign-code/theory358/trajectory/portfolio.py"


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def digest(x):
    return sha256(canonical(x).encode()).hexdigest()


def read(path):
    p = ROOT / path
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == ".gz" else raw)


def pin(path):
    raw = (ROOT / path).read_bytes()
    return {"path": path, "sha256": sha256(raw).hexdigest(), "bytes": len(raw)}


def write(name, x):
    p = OUT / name
    if p.exists():
        raise RuntimeError("Append-only artifact already exists: " + name)
    p.write_text(json.dumps(x, indent=2, sort_keys=True) + "\n")


def representation():
    spec = importlib.util.spec_from_file_location("frozen_358_shape_representation", ROOT / REPRESENTATION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


FAMILIES = {
    "conic-arithmetic": ("actual-conic-and-curve", "UnmarkedConicFreeBettiArithmetic", "OddLocalizedImageAndSmithIndex", "ActualGL10AndAffineComparison"),
    "curve-graph": ("actual-conic-and-curve", "FiniteCurveGraphDegree", "RationalH1GraphInverseCoefficient", "ChowGraphProofAndThreeLocalGuard"),
    "graph-projector": ("actual-conic-and-curve", "FiniteDegreeGraphComposition", "RationalProjectorScalarArithmetic", "ActualChowGraphAndMarkedTransport"),
    "chiral-coefficients": ("original-smooth-crossed-RDIC", "EvenEntropyProductionCoefficients", "ExactRestrictedCoefficientGap", "SmoothFullMetricSpectralProducerAndGlobalRate"),
    "expectation-shadow": ("original-smooth-crossed-RDIC", "FiniteWeightedProjectionMatrices", "CommutingProjectionAndChannelShadow", "ActualDiffuseExpectationsAndContinuousClock"),
    "nested-poisson": ("density-higher-jets", "FiveIntegralFourierFrequencies", "NestedPoissonHomogeneousSeparator", "SmoothNaturalityAndCorrectedHigherTensorGrammar"),
    "heisenberg-action": ("integral-filtered-group", "IntegralHeisenbergFlaggedMatrix", "FilteredActionDepthAndPBWSeparator", "AllDegreePBWAndNativeHigherReceiver"),
    "koszul-guard": ("integral-filtered-group", "LiteralCoefficientRingAndLinearForm", "CoefficientLocalContractionWitness", "IntegralPrimitivityAndActualCoverComparison"),
    "gamma-beta": ("gamma-selection-source", "PositiveIntegralGammaShapePair", "ExactIntegerShapeIncompleteBeta", "ComplexMellinStripAndActualOriginalClockLaw"),
}


def packets():
    actions = []

    def add(family, operands, coefficient, constraints, note):
        dep, source, target, residual = FAMILIES[family]
        packet = {"schema": "Theory362FiniteShadowInput-v1", "operation": family,
                  "operands": operands, "coefficient": coefficient,
                  "target_scope": "finite-computational-shadow-only",
                  "native_realization": False, "source_card_cast": False,
                  "automatic_promotions": 0}
        guards = [{"op": "literal-equals", "path": [key], "value": value}
                  for key, value in packet.items() if key != "operands"] + constraints
        ast = {"op": "exact-finite-shadow-probe", "input": packet}
        actions.append({"action_id": digest(ast), "canonical_action_ast": ast,
                        "mathematical_family": family, "dependency_group": dep,
                        "source_sort": source, "target_sort": target,
                        "residual_ast": {"op": "missing-written-or-native-adapter", "sort": residual},
                        "ingress_constraints": guards, "provenance_note": note})

    def eq(key, val):
        return {"op": "literal-equals", "path": ["operands", key], "value": val}

    for prime, free in [(3, True), (5, True), (2, True), (3, False)]:
        add("conic-arithmetic", {"prime": prime, "free_target": free, "anti_smith": [1]*4+[2]*6,
                               "full_smith": [1]*6+[2]*4}, "Z localized at declared prime",
            [eq("free_target", True)], "Actual source images are distinct; no physical old243 identification")
    for coefficient in ["Q", "Z_(3)"]:
        add("curve-graph", {"degree": 9, "inverse": "1/9"}, coefficient,
            [], "Actual degree-nine curve graph; arithmetic is not a Chow graph proof")
    for degree in [9, 0]:
        add("graph-projector", {"degree": degree, "composition_scalar": degree}, "Q", [],
            "AB=d identity is a supplied written premise; scalar check does not establish Chow intersection")
    for n, amplitude in [(1, "1/2"), (4, "1/2"), (8, "1/3"), (4, "1")]:
        add("chiral-coefficients", {"n": n, "amplitude": amplitude, "rate_expression": ["Psi", ["add", "ell", ["mul", 3, "q"]]]}, "Q",
            [{"op": "strict-rational-interval", "path": ["operands", "amplitude"], "lower": "0", "upper": "1"}],
            "Finite coefficient only; actual smooth eigenfunction, spectral ell and analytic integration remain written")
    for mode in ["commuting", "noncommuting", "average-channel", "average-expectation-cast"]:
        add("expectation-shadow", {"mode": mode, "weights": ["1/3", "2/3"]}, "Q", [],
            "Nonuniform finite weighted shadow; never replacement of actual full metric")
    freqs = [[1,0],[0,1],[1,-1],[0,1],[-2,-1]]
    for scale, assertion, fs in [(1, 6, freqs), (2, 6, freqs), (1, 4, freqs), (1, 6, freqs[:-1]+[[-1,-1]])]:
        add("nested-poisson", {"frequencies": fs, "scale": scale, "asserted_derivative_degree": assertion}, "Z", [],
            "Exact homogeneous coefficient and subset witness; smooth nonlinear covariance is separately written")
    for a,b,c,scope in [(1,0,0,"group-symbol"),(0,0,2,"group-symbol"),(1,0,0,"full-PBW-faithfulness"),("1/2",0,0,"group-symbol")]:
        add("heisenberg-action", {"a": a, "b": b, "c": c, "scope": scope}, "Z", [],
            "Module action retained; nilpotent operator square is not zero PBW data")
    for coefficient, lam, inverse in [("Z",1,1),("F5",2,3),("Z",2,1),("F2",2,1)]:
        add("koszul-guard", {"lambda": lam, "contraction": inverse}, coefficient, [],
            "Ring-local coefficient test; no characteristic cast")
    for a,s,claim in [(1,2,"beta-selection"),(2,3,"beta-selection"),(1,2,"eta-special-case"),(0,2,"beta-selection")]:
        add("gamma-beta", {"a": a, "s": s, "claim": claim}, "Q", [],
            "Literal integer shape calculation; printed eta and entire claims excluded")
    assert len(actions) == 32 and len({a["action_id"] for a in actions}) == 32
    return actions


def cheap_features(action, rep):
    """Frozen358 ingress representation: no label, proof, output or filename."""
    p = action["canonical_action_ast"]["input"]
    return [rep.shape_guard(p, constraint) for constraint in action["ingress_constraints"]]


def ordered(actions, rep, excluded_family=None):
    # Retrieval stores declared typed ingress templates, not successful outputs.
    # Family exclusion removes every template from that family together.
    catalog = {f: [a for a in actions if a["mathematical_family"] == f]
               for f in FAMILIES if f != excluded_family}

    def retrieve_score(action):
        family = action["canonical_action_ast"]["input"]["operation"]
        if family not in catalog:
            return 0
        features = cheap_features(action, rep)
        return Q(sum(features), len(features))

    return {
        "symbolic-canonical": [a["action_id"] for a in sorted(actions, key=lambda a: canonical(a["canonical_action_ast"]))],
        "typed-ingress-retrieval": [a["action_id"] for a in sorted(actions, key=lambda a: (-retrieve_score(a), canonical(a["canonical_action_ast"])))],
    }


def freeze():
    rep = representation()
    actions = packets()
    paths = [REPRESENTATION, "atlas-trajectory-synthesis-protocol.md", "theory362-baseline.json",
             "theory362-main-integration.md", "theory362-geometric-adjudication.md", "theory362-rdic-adjudication.md",
             "theory362-corpus-adjudication.md", "theory362-publication-spec.json", "theory362-publication.json",
             "theory362-commitment-adjudication-v1.json", "theory362-question-context-v1.json",
             "theory362-source-context-manifest-v1.json", "theory362-external-sourcecards-v1.json",
             "campaign-code/theory362/root-discovery/freeze.json", "campaign-code/theory362/root-discovery/receipt.json",
             "campaign-code/theory362/discovery-prep/prospective-portfolio-v1.json",
             "campaign-code/theory362/discovery-prep/runs/prospective-v1/freeze.json",
             "campaign-code/theory362/discovery-prep/runs/prospective-v1/failure.json",
             "campaign-code/theory362/discovery-prep/runs/prospective-continuation-v1/freeze.json",
             "campaign-code/theory362/discovery-prep/runs/prospective-continuation-v1/receipt.json",
             "campaign-code/theory362/discovery-prep/runs/operand-followups-v1/freeze.json",
             "campaign-code/theory362/discovery-prep/runs/operand-followups-v1/receipt.json",
             "campaign-code/theory362/conic-source/exact-receipt-v2.json",
             "campaign-code/theory362/review/conic-lattice/independent-receipt-v1.json",
             "campaign-code/theory362/curve-quotients/exact-checks-v3.json",
             "campaign-code/theory362/curve-quotients/reverse-isogeny-exact-v1.json",
             "campaign-code/theory362/curve-quotients/point-projector-exact-v1.json",
             "campaign-code/theory362/rdic-smooth/exact-v1.json",
             "campaign-code/theory362/corpus-reader/exact-v1.json",
             "campaign-code/theory362/trajectory/export_evaluate.py"]
    paths += ["work-"+str(i)+".md" for i in range(41736,41748)]
    paths += ["evidence/Theory362-work-"+str(i)+"-v1.json" for i in range(41736,41748)]
    paths += [str(p.relative_to(ROOT)) for p in sorted((ROOT/"campaign-code/theory362/discovery-prep/runs").rglob("*.json.gz"))]
    paths += [str(p.relative_to(ROOT)) for p in sorted((ROOT/"campaign-code/theory362/root-discovery").glob("*.json.gz"))]
    baseline = read("theory362-baseline.json")
    publication = read("theory362-publication.json")
    paths += [baseline[k]["path"] for k in ["atlas","grammar","coordinates","benchmark_manifest"]]
    paths += [publication["current"][k] for k in ["atlas","grammar","coordinates"]]
    context = {"campaign": "Theory362", "frozen_commit": baseline["commit"],
               "atlas": pin(publication["current"]["atlas"]), "grammar": pin(publication["current"]["grammar"]),
               "coordinates": pin(publication["current"]["coordinates"]), "benchmark": baseline["benchmark_manifest"],
               "visible_slice": "Only 32 explicit finite arithmetic/shadow packets and guarded preactivation Source receipts; no native search route",
               "runtime_activation_observed": False, "inherited_native_rule_count": 420,
               "authority_boundary": "Exact finite arithmetic; root written proofs and native execution are separate",
               "source_conditioned": True, "blind_first_origin_credit": False, "automatic_promotions": 0}
    environment = {"python": platform.python_version(), "representation": pin(REPRESENTATION),
                   "checker": pin("campaign-code/theory362/trajectory/export_evaluate.py"),
                   "native_checker_calls": 0, "analytic_checker_available": False,
                   "native_rules_added": 0, "learned_policy": None, "read_only_atlas": True}
    plan = {"schema": "Theory362FrozenFiniteTrajectoryPortfolio-v1", "context": context,
            "environment": environment, "pins": {p: pin(p) for p in sorted(set(paths))},
            "actions": actions, "orders": ordered(actions, rep), "checker_calls_before_freeze": 0,
            "checker_budget_per_arm": 32, "ranking_representation_frozen_at": "Theory358",
            "ranking_features": "Canonical literal input AST and declared ingress-template overlap via frozen358 shape_guard",
            "feature_masks": ["claim/work IDs","global addresses","filenames","titles","successor prose","benchmark verdicts","authority labels","terminal outcomes","probe outputs"],
            "representation_scope": "Old generic shape/guard representation applies only to finite packet ingress; no analytical proof actions",
            "family_templates": {f: {"source_sort": values[1], "target_sort": values[2]} for f,values in FAMILIES.items()},
            "family_holdout_orders": {f: ordered(actions, rep, f) for f in FAMILIES},
            "chronology": "Freeze predates new finite-shadow execution; source/math evidence already adjudicated and therefore conditioned",
            "automatic_promotions": 0}
    write("questions-actions-freeze-v1.json", plan)
    write("freeze-v1.json", {"schema":"Theory362TrajectoryQuestionFreeze-v1", "plan":pin("campaign-code/theory362/trajectory/questions-actions-freeze-v1.json"), "automatic_promotions":0})
    print(canonical({"frozen_actions":len(actions), "families":len(FAMILIES), "checker_calls_before_freeze":0}))


def finite_check(packet, constraints, rep):
    for constraint in constraints:
        if not rep.shape_guard(packet, constraint):
            raise ValueError("Declared ingress guard failed: " + canonical(constraint))
    op, x, ring = packet["operation"], packet["operands"], packet["coefficient"]
    if op == "conic-arithmetic":
        p = x["prime"]
        if type(p) is not int or p < 2 or any(p%d == 0 for d in range(2, int(p**0.5)+1)):
            raise ValueError("Prime-local coefficient required")
        if p == 2:
            raise ValueError("Inverse -B/2 unavailable at two")
        anti, full = prod(x["anti_smith"]), prod(x["full_smith"])
        if anti != 64 or full != 16:
            raise ValueError("Distinct source Smith images not retained")
        return {"anti_index":anti, "full_index":full, "odd_local_inverse_scalar":"-1/2", "physical_GL10_marking":False}
    if op == "curve-graph":
        degree = x["degree"]
        if ring != "Q" or degree != 9 or Q(x["inverse"])*degree != 1:
            raise ValueError("Degree-nine rational inverse retains denominator at three")
        return {"inverse_coefficient":x["inverse"], "three_local_inverse":False, "chow_graph_proof_executed":False}
    if op == "graph-projector":
        d = x["degree"]
        if type(d) is not int or d <= 0 or x["composition_scalar"] != d:
            raise ValueError("Positive finite degree and stated graph scalar required")
        return {"idempotent_scalar_identity":str(Q(1,d)**2*d), "expected_scalar":str(Q(1,d)), "AB_relation_is_written_premise":True}
    if op == "chiral-coefficients":
        n = x["n"]
        if type(n) is not int or n <= 0:
            raise ValueError("Positive even-series order required")
        if x["rate_expression"] != ["Psi",["add","ell",["mul",3,"q"]]]:
            raise ValueError("Nonadditive joint clock retained")
        entropy, production = Q(1,2*n*(2*n-1)), Q(1,2*n-1)
        return {"entropy_coefficient":str(entropy), "production_over_rate":str(production),
                "gap":str(production-2*entropy), "fisher_gap":str(1-Q(1,2*n-1)),
                "smooth_eigenfunction_constructed":False}
    if op == "expectation-shadow":
        # Two unequal orbit weights, three branches; conditional expectations
        # are literal rational operators on a six-point weighted space.
        weights = [Q(z) for z in x["weights"]]
        if weights != [Q(1,3),Q(2,3)]:
            raise ValueError("Pinned nonuniform weights required")
        def geo(v):
            return [sum(weights[o]*v[3*o+b] for o in range(2)) for o in range(2) for b in range(3)]
        def deck(v):
            return [sum(v[3*o+b] for b in range(3))/3 for o in range(2) for b in range(3)]
        def skew(v):
            # A second conditional expectation on an incompatible partition.
            groups = [[0,1],[2,3,4,5]]
            m = [weights[i//3]/3 for i in range(6)]
            result = [Q(0)]*6
            for group in groups:
                z = sum(m[i]*v[i] for i in group)/sum(m[i] for i in group)
                for i in group: result[i] = z
            return result
        mode = x["mode"]
        e2 = skew if mode == "noncommuting" else deck
        basis = [[Q(int(i==j)) for i in range(6)] for j in range(6)]
        commute = all(geo(e2(v)) == e2(geo(v)) for v in basis)
        avg = lambda v: [(a+b)/2 for a,b in zip(geo(v),e2(v))]
        idempotent = all(avg(avg(v)) == avg(v) for v in basis)
        if not commute:
            raise ValueError("Literal finite expectations do not commute")
        if mode == "average-expectation-cast" and not idempotent:
            raise ValueError("Average channel is not an idempotent expectation")
        return {"commuting":commute, "average_idempotent":idempotent,
                "channel_vs_expectation_guard":True, "full_metric_replaced":False, "analytic_AT_proved_by_shadow":False}
    if op == "nested-poisson":
        f = x["frequencies"]
        if len(f)!=5 or any(len(v)!=2 or any(type(z) is not int for z in v) for v in f):
            raise ValueError("Five two-dimensional integral frequencies required")
        if [sum(v[j] for v in f) for j in range(2)] != [0,0]:
            raise ValueError("Total Fourier frequency must vanish")
        if any(all(sum(f[i][j] for i in subset)==0 for j in range(2)) for k in range(1,5) for subset in combinations(range(5),k)):
            raise ValueError("No proper zero-sum block allowed in separator")
        if x["asserted_derivative_degree"] != 6:
            raise ValueError("Nested bracket degree six cannot be replaced by first-order-slot degree four")
        det = lambda u,v: u[0]*v[1]-u[1]*v[0]
        c = -det(f[0],f[1])*det([f[0][j]+f[1][j] for j in range(2)],f[2])*det(f[3],f[4])
        return {"coefficient_without_2pi_power":c*x["scale"]**6, "homogeneous_degree":6, "proper_subset_tests":30,
                "source_generator_upper_degree":4, "smooth_naturality_proved_by_shadow":False}
    if op == "heisenberg-action":
        if any(type(x[k]) is not int for k in ["a","b","c"]):
            raise ValueError("Integral Heisenberg matrix coefficients required")
        if x["scope"] != "group-symbol":
            raise ValueError("Faithful group action kills (x-1)^2; full PBW faithfulness unavailable")
        a,b,c = (x[k] for k in ["a","b","c"])
        return {"raising_depth":1 if a or b else 2 if c else None, "operator_X_square":0,
                "PBW_X_square_zero_inferred":False}
    if op == "koszul-guard":
        scalar = x["lambda"]*x["contraction"]
        p = {"F2":2,"F5":5}.get(ring)
        valid = scalar==1 if ring=="Z" else p is not None and scalar%p==1
        if not valid:
            raise ValueError("Contraction scalar is not identity in the declared coefficient ring")
        return {"homotopy_scalar":scalar, "ring":ring, "integral_denominator_erased":False}
    if op == "gamma-beta":
        a,s = x["a"],x["s"]
        if any(type(v) is not int or v<=0 for v in [a,s]):
            raise ValueError("Positive integer Gamma shapes required for exact polynomial probe")
        # Independent polynomial-beta integral and incomplete-gamma finite sum.
        integral = sum(Q((-1)**j*comb(s-1,j), (a+j)*2**(a+j)) for j in range(s))
        beta = integral/Q(factorial(a-1)*factorial(s-1),factorial(a+s-1))
        direct = 1-sum(Q(prod(range(s,s+k)), factorial(k)*2**(s+k)) for k in range(a))
        if beta != direct:
            raise ArithmeticError("Independent integer-shape beta formulas disagree")
        if x["claim"] == "eta-special-case" and beta != 1-Q(1,2**(s-1)):
            raise ValueError("Printed eta factor differs from literal odd-series multiplier")
        return {"M":str(beta), "independent_beta_formula_agreed":True, "complex_holomorphy_checked":False,
                "actual_original_clock_identified":False}
    raise ValueError("Unavailable exact finite operation")


def source_export(plan):
    events = []
    initial = "campaign-code/theory362/discovery-prep/runs/prospective-v1"
    paths = sorted((ROOT/initial/"queries").rglob("*.json.gz"))
    paths += sorted((ROOT/"campaign-code/theory362/discovery-prep/runs/prospective-continuation-v1/queries").rglob("*.json.gz"))
    paths += sorted((ROOT/"campaign-code/theory362/discovery-prep/runs/operand-followups-v1/queries").rglob("*.json.gz"))
    root_freeze = read("campaign-code/theory362/root-discovery/freeze.json")
    root_by_id = {r["id"]:r for r in root_freeze["questions"]}
    root_receipt = read("campaign-code/theory362/root-discovery/receipt.json")
    for row in root_receipt["queries"]:
        events.append((row["raw"]["path"], read(row["raw"]["path"]), root_by_id[row["id"]], "root-prospective"))
    for p in paths:
        path = str(p.relative_to(ROOT))
        x = read(path)
        events.append((path,x,x["frozen_proposal"],"portfolio-prospective"))
    adjudicated = {r["commitment_id"]:r for r in read("theory362-commitment-adjudication-v1.json")["rows"]}
    records = []
    def summarize_hits(query):
        # Complete source output stays pinned. Tiny IDs and literal guards are
        # provenance only, and never enter the scoring input.
        result = {}
        for arm in ["interpretations","metadata","reviewed_roles","literature_candidates"]:
            value = query.get(arm,{})
            result[arm] = {k:v for k,v in value.items() if k in ["abstained","before_cap","lost_to_cap","indexed_records","authority","bounds"]}
            for key in ["portfolio","alternatives","composable"]:
                items = value.get(key)
                if isinstance(items,list):
                    result[arm][key+"_count"] = len(items)
                    result[arm][key+"_digest"] = digest(items)
        return result
    for path, raw, proposal, origin in events:
        query = raw.get("actual_query",raw.get("source_result",raw.get("result",raw)))
        parents = proposal.get("target_parent_ids",proposal.get("parents",[]))
        text = proposal.get("query",query.get("question",""))
        ast = {"op":"guarded-source-retrieval", "question":text,
               "explicit_intent":proposal.get("explicit_intent_arguments",{}), "limit_per_arm":proposal.get("limit_per_arm",4)}
        feedback = {"source_query_completed":True,"native_checker_calls":0,"hits":summarize_hits(query),
                    "source_output":pin(path),"source_to_receiver_promotion":False,
                    "root_parent_feedback":[{"parent":p,"root_adjudication_pointer":"/rows/"+str(list(adjudicated).index(p)),
                                             "exact_missing_operand":adjudicated[p]["exact_missing_operand"],
                                             "full_parent_closed":False} for p in parents if p in adjudicated]}
        state = {"current_ast":{"op":"question"},"visible_slice":"frozen predecessor361 Source advisory lanes",
                 "remaining_checker_budget":0,"full_context":proposal.get("full_context"),"parents":parents}
        after = {**state,"current_ast":ast,"residual_ast":{"op":"unsupplied-receiver-map","parents":parents}}
        records.append({"schema":"AtlasTrajectory-v1","trajectory_id":digest({"ast":ast,"parents":parents}),
            **plan["context"],"source_sort":"FrozenProspectiveQuestion","target_sort":"GuardedSourceCandidatePortfolio",
            "canonical_construction_ast":ast,"mathematical_family":"question-parent-set:"+digest(sorted(parents)),
            "parent_families":parents,"origin_class":origin,"canonicalization":"Addresses and file names excluded from construction hash; exact pinned provenance retained",
            "steps":[{"state_before":state,"state_before_sha256":digest(state),"action":ast,
                       "checker_request":{"kind":"advisory-Source-only","native_checker_budget":0},"feedback":feedback,
                       "state_after":after,"state_after_sha256":digest(after)}],
            "terminal_class":"conditional","authority_before":"prospective question/proposal","authority_after":"candidate Source matches; mathematical root admission is separate",
            "manual_decision":"Existing root commitment adjudication only; full parents remain partial",
            "model":None,"decoding_budget":{"source_review_cap_per_arm":4,"native_checker_calls":0},
            "blindness":False,"retrieval":True,"provenance":{"frozen_proposal":proposal,"actual_source_outcome":pin(path)},
            "training_eligible":False,"reopening_conditions":["changed producer","changed literal receiver","changed guard","current backend activation"]})
    failure = read(initial+"/failure.json")
    portfolio = read("campaign-code/theory362/discovery-prep/prospective-portfolio-v1.json")
    request = portfolio["requests"][len(failure["completed_request_ids"])]
    ast = {"op":"guarded-source-retrieval","question":request["query"],"explicit_intent":request.get("explicit_intent_arguments",{})}
    records.append({"schema":"AtlasTrajectory-v1","trajectory_id":digest({"ast":ast,"failure":failure["reason"]}),
        **plan["context"],"origin_class":"portfolio-prospective-API-hostile","mathematical_family":"question-parent-set:"+digest(request["target_parent_ids"]),
        "parent_families":request["target_parent_ids"],"source_sort":"FrozenProspectiveQuestion","target_sort":"GuardedSourceCandidatePortfolio",
        "canonical_construction_ast":ast,"steps":[{"checker_request":ast,"feedback":failure}],
        "terminal_class":"invalid","authority_before":"prospective API request","authority_after":"declared intent rejection only; no mathematical negative",
        "provenance":{"failure":pin(initial+"/failure.json"),"request":request},"training_eligible":False,"model":None,
        "reopening_conditions":["Explicit valid request with guarded intent; separately frozen recorder continuation exists"]})
    assert len(records)==140, (len(records),len(paths))
    return records


def math_export(plan, source_records):
    spec = read("theory362-publication-spec.json")
    names = ["conic-arithmetic","curve-graph","curve-graph","curve-graph","graph-projector","graph-projector",
             "chiral-coefficients","chiral-coefficients","expectation-shadow","nested-poisson","heisenberg-action","gamma-beta"]
    probes = ["campaign-code/theory362/conic-source/exact-receipt-v2.json",
              "campaign-code/theory362/curve-quotients/exact-checks-v3.json",
              "campaign-code/theory362/curve-quotients/reverse-isogeny-exact-v1.json",
              "campaign-code/theory362/curve-quotients/point-projector-exact-v1.json",
              None,None,"campaign-code/theory362/rdic-smooth/exact-v1.json",
              "campaign-code/theory362/rdic-smooth/exact-v1.json","campaign-code/theory362/corpus-reader/exact-v1.json",
              "campaign-code/theory362/corpus-reader/exact-v1.json","campaign-code/theory362/corpus-reader/exact-v1.json",
              "campaign-code/theory362/corpus-reader/exact-v1.json"]
    tokens = ["incidence","quotient","quotient","motive","projector","Hodge","entropy","entropy","entropy","density","filtration","Gamma"]
    records = []
    for i,(work,family,probe,token) in enumerate(zip(spec["works"],names,probes,tokens)):
        component = spec["components"][i]
        relevant = [r["trajectory_id"] for r in source_records if token.casefold() in r["canonical_construction_ast"].get("question","").casefold()]
        ast = {"op":"written-receiver-local-derivation","construction":component["slug"],
               "semantic_executable":False,"result_scope":component["metadata"]["receiver_scope"]}
        evidence = [pin("work-"+str(41736+i)+".md"),pin("evidence/Theory362-work-"+str(41736+i)+"-v1.json"),pin(work["proof"])]
        if probe: evidence.append(pin(probe))
        records.append({"schema":"AtlasTrajectory-v1","trajectory_id":digest(ast),**plan["context"],
            "origin_class":"root-written-receiver-local-adjudication","mathematical_family":family,
            "dependency_group":FAMILIES[family][0],"source_sort":"ActualReceiverWithImportedFoundations",
            "target_sort":"ScopedWrittenMathematicalStatement","canonical_construction_ast":ast,
            "dependency_partial_order":{"nodes":["question","proposal","primary-source","finite-probe","written-proof","root-admission"],
                                        "edges":[["question","proposal"],["proposal","primary-source"],["primary-source","finite-probe"],["finite-probe","written-proof"],["written-proof","root-admission"]]},
            "actual_question_trajectories":relevant,"steps":[{"action":ast,"checker_request":None,
                "feedback":{"root_decision":component["metadata"]["authority"],"residual_ast":{"op":"missing-adapter","debt":component["debt"]},
                            "proof":pin(work["proof"]),"finite_probe":pin(probe) if probe else None,
                            "finite_probe_does_not_prove_written_statement":True}}],
            "terminal_class":"useful-partial" if i==3 else "separator" if i in [7,9,10] else "validated",
            "authority_before":"source-scoped inputs and candidate proposal",
            "authority_after":component["metadata"]["authority"],"authority_classes_separate":["source-scoped","candidate","finite-computational","written-proof-under-foundations"],
            "manual_decision":"root-adjudicated in pinned publication; no new decision made by exporter",
            "semantic_executable":False,"native_executor":None,"model":None,"training_eligible":False,
            "provenance":{"title":work["title"],"companion_receipts":evidence,"root_component_pointer":"/components/"+str(i),
                          "root_specification":pin("theory362-publication-spec.json")},
            "companion_receipt_quotient_size":len(evidence),"reopening_conditions":[component["debt"]]})
    return records


def metrics(order, feedback, by_id):
    accepted = [aid for aid in order if feedback[aid]["accepted"]]
    rejected = [aid for aid in order if not feedback[aid]["accepted"]]
    prefix = {}
    for k in [1,4,8,16,32]:
        useful = [aid for aid in order[:k] if feedback[aid]["accepted"]]
        prefix[str(k)] = {"checker_calls":k,"finite_useful_partials":len(useful),
                         "covered_families":len({by_id[aid]["mathematical_family"] for aid in useful}),
                         "exact_guard_abstentions":k-len(useful)}
    return {"checker_budget":32,"actual_checker_calls":32,"accepted_finite_partials":len(accepted),
            "exact_hostile_abstentions":len(rejected),"valid_action_rate":len(accepted)/32,
            "first_useful_checker_call":next(i for i,aid in enumerate(order,1) if feedback[aid]["accepted"]),
            "family_coverage":len({by_id[aid]["mathematical_family"] for aid in accepted}),
            "prefix_equal_budget":prefix,"complete_written_or_broad_routes":0,
            "native_checker_calls":0,"automatic_promotions":0}


def execute():
    plan = read("campaign-code/theory362/trajectory/questions-actions-freeze-v1.json")
    freeze_ref = read("campaign-code/theory362/trajectory/freeze-v1.json")["plan"]
    assert pin(freeze_ref["path"]) == freeze_ref
    for path, ref in plan["pins"].items():
        assert pin(path)==ref, "Changed frozen input: "+path
    rep = representation()
    by_id = {a["action_id"]:a for a in plan["actions"]}
    transcripts, feedbacks, all_by_action, arm_metrics = [], {}, {}, {}
    for policy,order in plan["orders"].items():
        current = {}
        for call,aid in enumerate(order,1):
            action = by_id[aid]
            state = {"source_sort":action["source_sort"],"target_sort":action["target_sort"],
                "current_ast":{"op":"unprobed"},"coefficient":action["canonical_action_ast"]["input"]["coefficient"],
                "guards":action["ingress_constraints"],"residual_ast":action["residual_ast"],
                "native_realization_debt":action["residual_ast"],"remaining_checker_budget":33-call,
                "context_digest":digest(plan["context"]),"environment_digest":digest(plan["environment"])}
            try:
                output = finite_check(deepcopy(action["canonical_action_ast"]["input"]),action["ingress_constraints"],rep)
                feedback = {"accepted":True,"status":"finite-computational-partial","output":output,
                            "terminal_class":"useful-partial","authority_after":"exact finite shadow only; analytic/geometric proof and native realization separate"}
            except (ValueError,TypeError) as error:
                feedback = {"accepted":False,"status":"exact-typed-guard-abstention","reason":str(error),
                            "terminal_class":"invalid","authority_after":"literal finite guard rejection; no global impossibility"}
            after = {**state,"current_ast":action["canonical_action_ast"],"remaining_checker_budget":32-call,
                     "feedback_digest":digest(feedback)}
            row = {"policy":policy,"checker_call":call,"action_id":aid,"state_before":state,
                   "state_before_sha256":digest(state),"action":action["canonical_action_ast"],
                   "checker_request":{"scope":"finite-shadow-only","input":action["canonical_action_ast"]["input"]},
                   "feedback":feedback,"state_after":after,"state_after_sha256":digest(after)}
            transcripts.append(row)
            current[aid] = feedback
            all_by_action.setdefault(aid,[]).append(row)
        arm_metrics[policy] = metrics(order,current,by_id)
        feedbacks.update(current)
    assert len(transcripts)==64 and all(len(v)==2 and digest(v[0]["feedback"])==digest(v[1]["feedback"]) for v in all_by_action.values())
    finite_records = []
    for action in plan["actions"]:
        row = all_by_action[action["action_id"]][0]
        finite_records.append({"schema":"AtlasTrajectory-v1","trajectory_id":digest({"ast":action["canonical_action_ast"],"context":plan["context"]}),
            **plan["context"],"origin_class":"fresh-finite-shadow-policy-environment","mathematical_family":action["mathematical_family"],
            "dependency_group":action["dependency_group"],"source_sort":action["source_sort"],"target_sort":action["target_sort"],
            "canonical_construction_ast":action["canonical_action_ast"],"dependency_partial_order":{"nodes":["literal-input","typed-guard","finite-calculation","named-residual"],
                                                                                                      "edges":[["literal-input","typed-guard"],["typed-guard","finite-calculation"],["finite-calculation","named-residual"]]},
            "steps":[row],"terminal_class":row["feedback"]["terminal_class"],"authority_before":"conditioned finite probe proposal",
            "authority_after":row["feedback"]["authority_after"],"manual_decision":"Advisory lane packet for root review; no new mathematical admission",
            "raw_receipt_quotient_size":2,"model":None,"retrieval":True,"blindness":False,"decoding_budget":32,
            "training_eligible":False,"reopening_conditions":["changed coefficient/domain/receiver","missing actual native or written adapter"],
            "provenance":{"plan":pin(freeze_ref["path"]),"environment":plan["environment"],"note":action["provenance_note"]}})
    sources = source_export(plan)
    math = math_export(plan,sources)
    records = sources + math + finite_records
    (OUT/"canonical-trajectories-v1.jsonl").write_text("".join(canonical(r)+"\n" for r in records))
    write("finite-checker-transcripts-v1.json", {"schema":"Theory362FiniteShadowEqualBudgetExecution-v1","calls":transcripts,"native_checker_calls":0,"automatic_promotions":0})
    holdouts = {}
    for family,orders in plan["family_holdout_orders"].items():
        # Counterfactual reordering of freshly checked deterministic feedback;
        # no extra checker calls, training or successful-output retrieval.
        holdouts[family] = {p:metrics(order,feedbacks,by_id)["prefix_equal_budget"] for p,order in orders.items()}
    groups = {dep:[f for f,v in FAMILIES.items() if v[0]==dep] for dep in sorted({v[0] for v in FAMILIES.values()})}
    parent_ids = {p for r in sources for p in r.get("parent_families",[])}
    assert len(parent_ids)==63, len(parent_ids)
    evaluation = {"schema":"Theory362AdvisoryVerifierConstrainedTrajectoryLane-v1","automatic_promotions":0,
        "lane_actions":["export canonical actual question/proposal/probe/root-feedback trajectories","bounded exact typed shadow execution","cheap equal-budget symbolic and ingress-retrieval diagnostics"],
        "context":plan["context"],"environment":plan["environment"],"metrics":arm_metrics,
        "counts":{"portfolio_attempts":135,"portfolio_successful_source_calls":134,"portfolio_API_intent_rejections":1,
                  "root_prospective_calls":5,"source_event_records":140,"covered_full_parent_questions":len(parent_ids),
                  "root_written_claim_trajectories":12,"root_written_mathematical_families":len(set(r["mathematical_family"] for r in math)),
                  "fresh_finite_raw_order_receipts":64,"fresh_finite_canonical_actions":32,
                  "fresh_finite_mathematical_families":9,"conservative_shared_dependency_groups":len(groups),
                  "all_canonical_records":len(records),"canonical_finite_action_steps":32,
                  "root_companion_receipts_grouped":sum(r["companion_receipt_quotient_size"] for r in math),
                  "actual_finite_checker_calls":64,"native_checker_calls":0,"native_rules_added":0},
        "canonicalization":{"alpha_renaming":"No variables with free presentation names in finite AST; exact parameter differences retained",
                            "addresses":"Global work/file identifiers remain only provenance; excluded from scored AST",
                            "commuting_orders":"Two equal-budget order receipts quotient to one literal action; exact feedback digests agree",
                            "companion_grouping":"Result/work/evidence/guard/proof receipts and parameter profiles grouped by mathematical family; source hits are not new independent truth labels"},
        "independent_training_effective_sample_size":0,"effective_sample_boundary":"At most five shared dependency groups in the new finite portfolio; independence unestablished. 184 canonical records are not 184 independent learning examples.",
        "holdouts":{"temporal":{"learned_holdout_evaluated":False,"learned_gain_claimed":False,
                    "frozen_representation_transfer":"Theory358 generic ingress scorer frozen unchanged and used on new362 literal finite shadow packets",
                    "boundary":"New exact operations and conditioned families were manually specified; this is not genuine learned temporal generalization"},
                    "whole_family":{"learned_holdout_evaluated":False,"learned_gain_claimed":False,
                    "retrieval_template_exclusion_diagnostic":holdouts,
                    "boundary":"All siblings removed from retrieval templates together. Fixed exact checker remains available. Metrics reuse fresh exact feedback under frozen permutations; zero extra checker calls."},
                    "masked_route":{"evaluated":False,"reason":"New written analytic/geometric actions have no native typed execution; no executable route recovery asserted"}},
        "hostile_abstention":{"malformed_or_overclaim_cases_examined":15,"rejected_in_both_arms":15,"unexamined_negative_labels":0,
                              "retained_guards":["coefficient localization","torsion-free target","rational degree inverse","faithful amplitude","commuting expectations","channel not expectation","nested derivative order","integral flagged action","Koszul primitivity","Gamma positive shapes and eta mismatch"]},
        "useful_partials":{"finite_accepted_actions":17,"families_covered":9,"broad_or_native_routes_completed":0,
                           "manual_usefulness":"Connects each exact finite fact/guard to already pinned root proof and named missing adapter; no independent mathematical promotion"},
        "leakage_audit":{"ranking_uses_outputs":False,"training_performed":False,"feature_masks":plan["feature_masks"],
                        "conditioning":"Campaign362 conclusions/proofs were already visible; no blind discovery credit",
                        "shared_source_and_proof_families_grouped":True,"whole_family_siblings_excluded_together":True,
                        "result_and_authority_metadata":"Provenance only; excluded from scoring", "fitted_model":None},
        "readiness":{"supervised_learning":"No update justified: small dependent source-conditioned shadow portfolio and zero independently admitted training labels",
                     "return_conditioned_or_reinforcement":"closed","temporal_or_lineage_learned_gain":False,"calibration_available":False,
                     "root_mathematical_authority":"Only existing pinned root adjudication; advisory new finite probe packet awaits root review"},
        "learned_policy":None,"weights_written":False,"model_features_saved":False,"automatic_atlas_mutation":False,
        "no_path_boundary":"No global no-path labels. All missing routes bounded by frozen atlas/grammar, explicit finite operations, preactivation Source slice, absent learned model and32 finite checker calls per arm; changed producer/guard/native adapter reopens.",
        "nonclaims":["No learned ranking advantage","No native analytic/geometric executor","No theorem from a shadow","No hard benchmark discharge","No current362 activation inference","No source proximity promotion"],
        "artifacts":{"frozen_plan":pin(freeze_ref["path"]),"canonical_dataset":pin("campaign-code/theory362/trajectory/canonical-trajectories-v1.jsonl"),
                     "finite_execution":pin("campaign-code/theory362/trajectory/finite-checker-transcripts-v1.json")},
        "next_action":"Root review bounded packet; seek actual new typed producer/receiver actions and independent temporal/lineage evidence before any learned update"}
    assert all(v["accepted_finite_partials"]==17 and v["exact_hostile_abstentions"]==15 for v in arm_metrics.values())
    write("family-groups-v1.json",{"schema":"Theory362TrajectoryFamilyQuotient-v1","finite_families":FAMILIES,"dependency_groups":groups,
                                 "source_parent_ids":sorted(parent_ids),"training_effective_sample_size":0,"automatic_promotions":0})
    write("evaluation-v1.json",evaluation)
    compact = {"schema":"Theory362RootReviewPolicyLaneReceipt-v1","review_status":"advisory-pending-root-review",
        "automatic_promotions":0,"evaluation":pin("campaign-code/theory362/trajectory/evaluation-v1.json"),
        "canonical_dataset":evaluation["artifacts"]["canonical_dataset"],"counts":evaluation["counts"],"equal_checker_budget_metrics":arm_metrics,
        "native_rule_count":420,"native_rules_added":0,"native_checker_calls":0,"learned_policy":None,
        "independent_training_effective_sample_size":0,"readiness_gate":"closed","training_performed":False,
        "temporal_and_whole_family_learned_gains_claimed":False,"automatic_atlas_mutation":False,
        "authority_boundary":"Actual source outcomes, root written proofs and exact finite shadows separate; root is sole mathematical authority",
        "runtime_activation_observed":False,"no_path_boundary":evaluation["no_path_boundary"]}
    target = ROOT/"theory362-policy-lane.json"
    assert not target.exists()
    target.write_text(json.dumps(compact,indent=2,sort_keys=True)+"\n")
    for path,ref in plan["pins"].items():
        assert pin(path)==ref, "Changed frozen input during execution: "+path
    write("manifest-v1.json",{"schema":"Theory362TrajectoryLaneManifest-v1","automatic_promotions":0,
         "artifacts":[pin(str(p.relative_to(ROOT))) for p in sorted(OUT.iterdir()) if p.is_file()],
         "compact_root_review_receipt":pin("theory362-policy-lane.json")})
    print(canonical({"counts":evaluation["counts"],"metrics":arm_metrics,"readiness":"closed"}))


if __name__ == "__main__":
    if sys.argv[1:]==["freeze"]:
        freeze()
    elif sys.argv[1:]==["execute"]:
        execute()
    else:
        raise SystemExit("Use freeze, then execute in a separate invocation")
