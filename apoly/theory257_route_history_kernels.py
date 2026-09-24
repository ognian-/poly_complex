"""Source-grounded proposal/history and residual-kernel adjudication for Theory257.

A successful role disposition is not a native constructor proof. Every selected
payload is bound to original bytes, its native generation template and actual
query. Hash scores, token coverage and label classifiers stay nonauthoritative.
"""
from __future__ import annotations
import argparse
import ast
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import re
from theory257_role_kernels import SnapshotSources, require
from theory257_adjudication import digest

ROOT=Path(__file__).resolve().parents[1]
PINS={
  "apoly/nonlinear_coefficiented_descent_blind_search.py": "7c16bf36f2b36a028db645f133d5c82392afeb932298e1f9e115cda5e8fe3150",
  "apoly/nonlinear_coefficiented_descent_promoted_atlas.py": "dfbef1982e147cc90b140d74e751e35c25d0a6c8f164555ab1f16d12029c07c2",
  "apoly/coefficiented_native_lift_blind_search.py": "84291207c3e5822789b192ac01d9a4e559b666da9ccf980f25d32a46f6563914",
  "apoly/coefficiented_native_lift_promoted_atlas.py": "5154cf9c1c5a883003a39a21ffd463ec66619cdb8fbb3e85f0503ae4845eeb75",
  "apoly/toric_observer_kan_blind_search.py": "2c81e20d4358a003ba9a5de4cf0a05e9dfe83c560af6fd6f2b26cebd14de2688",
  "apoly/toric_observer_kan_promoted_atlas.py": "2881a04d3c387add84c11b932be749709fa0c8ae5edd8bd6e10d9258f2ddc10f",
  "apoly/natural_correspondence_blind_search.py": "8013c48970e7b03482f6a1a78613649326ff6c8c75c05efbecda472ff67f6acc",
  "apoly/natural_correspondence_promoted_atlas.py": "5739e5c9c731a799c087a425a9bb3a67b94d6489d6574e7d473b6855e2cc6c49",
  "apoly/valuation_coset_answer_blind_search.py": "e7a5625ad2c19e0e9f50860e4793474958c368dd5eb45cdec40851b06e591cfa",
  "apoly/valuation_coset_independent_reconstruction.py": "831046bc4fc728fa90a7d0d050b08b74da1e90adec54e758069097f52201d185",
  "apoly/valuation_coset_promoted_global_relation.py": "a34ebfc4fa52d2e7b6ff3ee15c0a38a7742e93890124abf671dab740ebd19f41",
  "apoly/valued_apartment_reflective_search.py": "6a60a066981d91da36b9affc6b42e6ab1f967e7022bca991924aea6b859fe84d",
  "apoly/valued_apartment_independent_reconstruction.py": "1c5d19a94b52a71ecfae5350f84e6c4eb4d59fa664aacccfc6bfefd1dd556b49",
  "apoly/valued_apartment_global_relation_ingestion.py": "73a27bb365265e98d46cd5d5603a581f44e6f170e54f5894759d76b2432f48e9",
  "apoly/witt_cech_receivers_reflection.py": "95d1e76281897172cac461e3cff6ab730fba7820f010c43e3b7f9a46b13b3f25",
  "apoly/witt_cech_global_relation_ingestion.py": "da86bcb839181ddc4440c15732d2717379526ff8e642ce719d3ba1cb128488f0",
  "apoly/residual_relift_higher_search.py": "3608fe7329e0322faf316b64c20b54a189948bcb8a5c996113f4b916f96dd450",
  "apoly/residual_relift_reflection_grammar.py": "bd4edae179a9e5eebe67bbbfe3c38c7db3eab58be5f63790697bf05197d7db8a",
  "apoly/residual_relift_atlas.py": "4e91b69147a9e672cc3f352efe39ce72c2c6d6d0e40f79a8fb12a0ff96b8d41e",
  "apoly/residual_tower_coherence.py": "d9599e23d36d12bd95013b9e9f3f4ab8e8760b08383128c87edc02879a5ebfae",
  "evidence/Nonlinear-coefficiented-descent-blind-search-v1.json": "9b2b883fba65cf9afd9e50431b2c6eb3da1875a0a4d0540117927096eb6ef529",
  "evidence/Nonlinear-coefficiented-descent-prospective-queries-v1.json": "5e59012a83c8f4cc3b91cfb527593b7739b9d08bb03f7e47abde638c36ad9c89",
  "evidence/Coefficiented-native-lift-blind-search-v1.json": "bc403662623f1280150a21fff1c2a4b05fa033f96190bd048a596be85d8e83ce",
  "evidence/Coefficiented-native-lift-prospective-queries-v1.json": "db1e66560ecb0dabe0af8254e48e05fc1d4319f8c5f1833fd70fc4a2a36744b6",
  "evidence/Toric-observer-Kan-blind-search-v1.json": "c418b7e733aba4e954d6a4b582021200ec86fb106fc20386a76823b5297d69ce",
  "evidence/Toric-observer-Kan-prospective-queries-v1.json": "440e08f1ae4d0372dcebbfd4a345759b29c15ea8350919a971ad568c035dfa10",
  "evidence/Natural-correspondence-answer-blind-search-v1.json": "30796ba11634859eaa80ad288a429e1e123036fb139c40c6c2578566a6d1b0a5",
  "evidence/Natural-correspondence-prospective-query-suite-v1.json": "da18c4bee05d1b4baad2bce79e69e32ffa84022d4826f6d425b0e6f5ee1429cf",
  "evidence/Witt-Cech-reflective-search-v1.json": "e89ea9454108c7d8259aa83272970b3c757a319932a065a64dd36dcb17324871",
  "evidence/Witt-Cech-independent-reconstruction-v1.json": "43eefd3e440605c970c0d3b9b66a7b1a6091b00c056169edcf07346e81162b80",
  "evidence/Witt-Cech-strong-Morse-prospective-questions-v1.json": "d5890c3bc64638247d821faee85739b8c04545385b2feb8b8cba2ad78f509d5c",
  "evidence/Valuation-coset-answer-blind-search-v1.json": "77a4c86cba34965e82a03359781bedc1cc41ff94ea666c0fb1c53b19e0feaad4",
  "evidence/Valuation-coset-independent-reconstruction-v1.json": "9c50d58cfc8f032a6b181e991407001d2e53d9d606f09412ee36d8682f34b954",
  "evidence/Valuation-coset-prospective-queries-v1.json": "84a2266f560c683cdc6ef178a4c6bd157245778d0728f65e0bac778337d50a11",
  "evidence/Valued-apartment-reflective-search-v1.json": "700c7c904bfcc9768a63b9ee929655da42ace1e585f0d75aeed09a8ca33b667d",
  "evidence/Valued-apartment-independent-reconstruction-v1.json": "2c66c9fed9b895d88d35d7166eb6af96ecda7c26ab0a672872d101cd66500525",
  "evidence/Valued-apartment-prospective-questions-v1.json": "a395c9b62469cd9b9c5f9bd9f6946b66b57d8b74f65327ab6ffba5d24f916ecb",
  "evidence/Residual-relift-heldout-higher-search-v1.json": "11c3df6c526a324ef94ebbb7e5531641491e98c96f25aa318296f491dbf6304f",
  "evidence/Residual-tower-coherence-v1.json": "778302bd486de2073712c858a37cb0a34bb4200316f54d5429737508938134a1"
}

def ev(name):return "evidence/"+name+"-v1.json"
NCD=ev("Nonlinear-coefficiented-descent-blind-search")
CNL=ev("Coefficiented-native-lift-blind-search")
TOK=ev("Toric-observer-Kan-blind-search")
NC=ev("Natural-correspondence-answer-blind-search")
VC=ev("Valuation-coset-answer-blind-search")
VCR=ev("Valuation-coset-independent-reconstruction")
VA=ev("Valued-apartment-reflective-search")
VAR=ev("Valued-apartment-independent-reconstruction")
WCS=ev("Witt-Cech-reflective-search")
WCSR=ev("Witt-Cech-independent-reconstruction")
RRSJ=ev("Residual-relift-heldout-higher-search")
RESIDUAL=ev("Residual-tower-coherence")
QUERIES={
 NCD:ev("Nonlinear-coefficiented-descent-prospective-queries"),
 CNL:ev("Coefficiented-native-lift-prospective-queries"),
 TOK:ev("Toric-observer-Kan-prospective-queries"),
 NC:ev("Natural-correspondence-prospective-query-suite"),
 VC:ev("Valuation-coset-prospective-queries"),
 VA:ev("Valued-apartment-prospective-questions"),
 WCS:ev("Witt-Cech-strong-Morse-prospective-questions"),
}
GEN={
 NCD:("nonlinear_coefficiented_descent_blind_search","nonlinear_coefficiented_descent_promoted_atlas"),
 CNL:("coefficiented_native_lift_blind_search","coefficiented_native_lift_promoted_atlas"),
 TOK:("toric_observer_kan_blind_search","toric_observer_kan_promoted_atlas"),
 NC:("natural_correspondence_blind_search","natural_correspondence_promoted_atlas"),
 VC:("valuation_coset_answer_blind_search","valuation_coset_promoted_global_relation"),
 VCR:("valuation_coset_independent_reconstruction","valuation_coset_promoted_global_relation"),
 VA:("valued_apartment_reflective_search","valued_apartment_global_relation_ingestion"),
 VAR:("valued_apartment_independent_reconstruction","valued_apartment_global_relation_ingestion"),
 WCS:("witt_cech_receivers_reflection","witt_cech_global_relation_ingestion"),
 WCSR:("witt_cech_receivers_reflection","witt_cech_global_relation_ingestion"),
 RRSJ:("residual_relift_higher_search","residual_relift_atlas"),
 RESIDUAL:("residual_tower_coherence","retrospective_wave_three_promoted_atlas"),
}
SEARCH_OF={VCR:VC,VAR:VA,WCSR:WCS}
BASE_DEBT=[
 "Source-role adjudication only: a stored proposal or classifier output is not a native receiver construction.",
 "Actual carrier, coefficient, variance, occurrence, realization and comparison maps must be supplied before mathematical reuse.",
 "Visibility score, source proximity and input sort names have zero promotion authority."
]

def subset_equal(actual,expected):
    require(all(actual.get(k)==v for k,v in expected.items()),"native projection fields differ")

def literal(text,name):
    tree=ast.parse(text)
    for node in tree.body:
        if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id==name for t in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError("missing literal source contract: "+name)

class RouteHistoryKernels:
    def __init__(self,root=ROOT):
        self.sources=SnapshotSources(root)
        for path,sha in PINS.items():self.sources.raw(path,sha)
        self.indices={};self.node_cache={}

    def data(self,path):return self.sources.data(path,PINS.get(path))

    def query(self,search,qid):
        path=QUERIES[search];d=self.data(path)
        rows=d.get("queries",d.get("questions",[]))
        matches=[q for q in rows if q["id"]==qid]
        require(len(matches)==1,"query identity absent or ambiguous")
        return matches[0],self.sources.ref(path)

    def row_index(self,p,source,field="routes",zero_based=False):
        i=int(p["id"].split("-")[-1])-(0 if zero_based else 1)
        rows=self.data(source)[field]
        require(0<=i<len(rows),"native index outside source")
        return i,rows[i]

    def node_addresses(self,p,row):
        if "nodes" not in p:return
        native=self.data(row["source_address"]["path"])
        if not isinstance(native,dict) or "nodes" not in native:return
        key=row["source_address"]["path"]
        if key not in self.node_cache:self.node_cache[key]={n["id"]:n for n in native["nodes"]}
        require(all(n in self.node_cache[key] for n in p["nodes"]),"route contains missing atlas node address")

    def generic_blind(self,p,row,source):
        i,r=self.row_index(p,source)
        if source==NCD:
            expected={"id":p["id"],"role":"answer-blind-candidate","status":"search-only",
                      **{k:r[k] for k in ("query","nodes","edges","operator","visibility_position","visibility_score")}}
            require(p==expected,"NCD native projection mismatch")
            edges=r["edges"];score=2*len(r["matched"])+3*edges.count("exact-old-sort-incidence")+4*edges.count("typed-pair")+5*edges.count("typed-triad")+len(set(edges))
        elif source==CNL:
            subset_equal(p,{"role":"blind-route","status":"search-only-no-promotion","works":[2178],"evidence":source,
                            "witness":{"route":r,"visibility_score_has_no_authority":True}})
            self.node_addresses(p,row);edges=r["edges"]
            score=2*len(r["matched"])+3*edges.count("exact-old-sort-incidence")+4*edges.count("typed-meta")+5*edges.count("typed-triad")+len(set(edges))
        else:
            subset_equal(p,{"role":"blind-route","status":"search-only-no-promotion","works":[2144],"evidence":source,
                            "witness":{**r,"visibility_score_has_no_authority":True}})
            self.node_addresses(p,row);edges=r["edge_kinds"]
            score=2*len(r["matched_tokens"])+2*edges.count("exact-old-sort-incidence")+3*edges.count("typed-meta-candidate")+len(set(edges))
        require(score==r["visibility_score"],"native visibility score arithmetic mismatch")
        q,qref=self.query(source,r["query"])
        operator=r.get("operator",r.get("meta_operator"))
        grammar=self.data(source).get("search_grammar",self.data(source).get("bounded_search_grammar"))
        operators=set(grammar.get("pair_operators",[])+grammar.get("triad_operators",[])+grammar.get("meta_operators",[]))
        require(operator is None or operator in operators,"operator absent from source meta grammar")
        return "blind-public-port-proposal",{
            "query":q,"source_route_index":i,"route_nodes":r["nodes"],"edge_kinds":edges,
            "operator":operator,"visibility_score":score,
            "operative_scope":"historical candidate over public capabilities/old sort incidences; no new native receipt consumed",
            "source_has_native_constructor_evidence":False},False,BASE_DEBT+[
                "Typed-pair/triad applicability uses unions containing query tokens; passing its feature gate is not a producer for the requested mathematics.",
                "Lexical bridges and old-sort incidence must be replaced by actual receiver-local maps."],[qref]

    def natural(self,p,row):
        allrows=[(q["id"],r) for q in self.data(NC)["query_routes"] for r in q["routes"]]
        i=int(p["id"].split("-")[-1])-1
        require(0<=i<len(allrows),"natural route index out of source")
        qid,r=allrows[i]
        expected={"query":qid,"commitment":r["route_commitment"],"unmet_source":r["unmet_source_phrases"],
                  "unmet_receiver":r["unmet_receiver_phrases"],"loss_warnings":r["loss_warning_overlap"]}
        subset_equal(p,{"role":"blind-route","status":"search-only-no-promotion","works":[2112],"evidence":NC,"witness":expected})
        require(digest({"query":qid,"capabilities":r["capabilities"]})==r["route_commitment"],
                "query-capability commitment mismatch")
        self.node_addresses(p,row);q,qref=self.query(NC,qid)
        caps={c["id"]:c for c in self.data(NC)["capabilities"]}
        require(all(c in caps for c in r["capabilities"]),"missing source capability")
        losses={c:caps[c]["losses"] for c in r["capabilities"]}
        return "natural-correspondence-capability-proposal",{
            "query":q,"capabilities":r["capabilities"],"unmet_source":r["unmet_source_phrases"],
            "unmet_receiver":r["unmet_receiver_phrases"],"capability_losses":losses,
            "operative_scope":"visibility-ranked combination of one or two source capability descriptions"},False,BASE_DEBT+[
                "A capability's proof_backed flag refers to its own bounded source claim, not the proposed composite.",
                "Half-token phrase coverage is not naturality, pullback, equivalence or same-carrier comparison."],[qref]

    def valuation(self,p,source):
        review=source==VCR
        i,r=self.row_index(p,source,"route_reviews" if review else "routes")
        if review:
            expected={"id":p["id"],"role":"score-free-route-disposition","status":r["disposition"],
                      "candidate":r["id"],"query":r["query"],"rules":r["rules"],"evidence":source}
            rules=set(r["rules"])
            disposition=("legacy-mixed-deferred" if any(x.startswith("P") for x in rules) else
                         "open-extension" if rules&{"VC19","VC20"} else
                         "native-negative-gate" if "VC17" in rules else
                         "native-bounded-route" if rules and rules<={f"VC{j:02d}" for j in range(1,19)}
                         else "unknown-rule-rejected")
            require(r["disposition"]==disposition,"score-free valuation classifier disagrees")
            parent=next(x for x in self.data(VC)["routes"] if x["id"]==r["id"])
            require({k:parent[k] for k in ("id","query","rules")}=={k:r[k] for k in ("id","query","rules")},
                    "valuation score-free projection differs from parent")
        else:
            expected={"id":p["id"],"role":"answer-blind-candidate","status":"search-only","query":r["query"],
                      "rules":r["rules"],"visibility_position":r["visibility_position"],"heuristic":r["heuristic"],"evidence":source}
            disposition="search-only"
        require(p==expected,"valuation atlas projection mismatch")
        q,qref=self.query(VC,r["query"]);draft={x["id"]:x for x in self.data(VC)["draft_rules"]}
        norm=lambda words:{str(w).lower().replace("-","") for w in words}
        qtags=norm(q["tags"]);covered=set()
        for rid in r["rules"]:
            if rid in draft:covered|=norm(draft[rid]["tags"])
            else:require(rid.startswith("P"),"unknown valuation rule")
        if not review:
            heuristic=10*len(qtags-covered)+len(r["rules"])+3*int("address" in qtags and "VC05" not in r["rules"])+2*int("VC13" in r["rules"] and not {"VC05","VC14"}&set(r["rules"]))
            require(heuristic==r["heuristic"] and sorted(covered&qtags)==r["visible_tags"],"valuation heuristic mismatch")
        return "valuation-coset-score-free-classifier" if review else "valuation-coset-tag-proposal",{
            "query":q,"rules":r["rules"],"historical_disposition":disposition,
            "actual_draft_rule_names":{rid:draft[rid]["name"] for rid in r["rules"] if rid in draft},
            "operative_scope":"exact source classifier/proposal record, not execution of a valuation-coset route"},False,BASE_DEBT+[
                "native-bounded-route is produced by membership in VC01–VC18; it does not check intermediate maps.",
                "Legacy P-rules, VC19/20 open ports and VC17 Work2 negative gate remain distinct."],[qref]

    def signature(self,p,source):
        search=SEARCH_OF.get(source,source);review=source in SEARCH_OF
        i,r=self.row_index(p,source)
        wide=search==WCS
        expected={"id":p["id"],"role":"score-free-disposition" if review else "heuristic-candidate",
                  "status":r["verdict"] if review else "search-only","signature":r["signature"],
                  "question":r["question"],"evidence":source}
        if wide and not review:expected["strategy_profile"]=r["strategy_profile"]
        require(p==expected,"signature route projection mismatch")
        parent=next(x for x in self.data(search)["routes"] if x["id"]==r["id"])
        if review:require({k:v for k,v in parent.items() if k!="score"}=={k:v for k,v in r.items() if k!="verdict"},
                          "score-free parent projection mismatch")
        pieces=[r["question"],r["source"],r["operator"],r["target"],r["lens"]]
        if wide:pieces.append(r["strategy_profile"])
        require("::".join(pieces)==r["signature"],"signature does not bind its source/target/operator")
        digits,modulus=(14,1000000) if wide else (12,100000)
        require(int(hashlib.sha256(r["signature"].encode()).hexdigest()[:digits],16)%modulus==parent["score"],
                "historical hash visibility score mismatch")
        d=self.data(search)
        require(r["source"] in d["carriers"] and r["target"] in d["carriers"]
                and r["operator"] in d["operators"] and r["lens"] in d["lenses"],"signature port outside source grammar")
        if review:
            if wide:
                native={"Transition","IsotropyCarry","Effectivity","SmithClass","SpectralPage","PartialFan","MetricTensor","Holonomy","Completion","WittRank","AngularCarry","HenselLift","StrategySM","ProofFibre","Poly","Factorization","ETP"}
                verdict=("negative-gate" if r["lens"]=="hostile-control" else
                         "bounded-native" if r["source"] in native and r["target"] in native else
                         "source-guarded" if r["lens"]=="receiver-firewall" or "Port" in r["source"] or "Port" in r["target"] else
                         "diversify-only" if r["strategy_profile"] in ("cyclic-C6","dense-K4") else "open-extension")
            else:
                finite={"Chart","Transition","Isotropy","Metric","ClipExcess","CoefficientHeight","AngularTower","CechDegree","IncidenceBoundary","Homology","RamificationTower","ProofFibre"}
                verdict=("negative-gate" if r["lens"]=="hostile-control" and r["operator"] in ("Quotient","Complete","Totalize","Lift") else
                         "bounded-native" if r["source"] in finite and r["target"] in finite else
                         "source-guarded" if "Port" in r["source"] or "Port" in r["target"] else "open-extension")
            require(r["verdict"]==verdict,"native signature classifier mismatch")
        else:verdict="search-only"
        q,qref=self.query(search,r["question"])
        return ("witt-cech" if wide else "valued-apartment")+("-score-free-classifier" if review else "-signature-proposal"),{
            "query":q,"source":r["source"],"operator":r["operator"],"target":r["target"],"lens":r["lens"],
            "signature":r["signature"],"historical_disposition":verdict,
            "operative_scope":"cyclic-index carrier proposal and hash visibility order, then label-based source review"},False,BASE_DEBT+[
                "Independent finite source calculations and the separate promotions list do not certify every labelled route.",
                "A negative-gate label is a research rejection policy, not an explicit counterexample for every proposed receiver.",
                "Coefficients, integral fillability, effectivity, completion and finite/infinite scope remain separate."],[qref]

    def rrsj(self,p):
        from residual_relift_reflection_grammar import INITIAL,apply,state_dict,OPERATIONS
        i,r=self.row_index(p,RRSJ,"attempts",zero_based=True)
        expected={"id":p["id"],"role":"exhaustive prospectively frozen higher route",
            "status":"typed-first-failure" if "first_failure" in r else "type-correct-search-only",
            "works":[2588,2590,2592],"route":r["route"],
            "endpoint_or_failure":r.get("endpoint",r.get("first_failure")),"evidence":RRSJ}
        require(p==expected,"RRSJ source attempt projection mismatch")
        require(len(set(r["route"]))==len(r["route"]) and set(r["route"])<=set(OPERATIONS),"not a partial operation permutation")
        state=INITIAL;failure=None
        for j,op in enumerate(r["route"]):
            target=apply(op,state)
            if target is None:failure={"index":j,"operation":op,"source":state_dict(state)};break
            state=target
        result=failure if failure is not None else state_dict(state)
        require(digest(result)==digest(p["endpoint_or_failure"]),"fresh typed execution differs from recorded first boundary")
        return "residual-relift-frozen-typed-attempt",{
            "route":r["route"],"fresh_grammar_execution":result,"type_correct":failure is None,
            "operative_scope":"exact six-operation symbolic state machine; first failure and sidecar ledger retained"},False,BASE_DEBT+[
                "The state machine asserts feature prerequisites; it proves no matrix, jet, Fitting or metric identity.",
                "Failure is bounded by this frozen grammar/ordering, not absence of a mathematical route."],[
                self.sources.ref("apoly/residual_relift_reflection_grammar.py")]

    def minimality(self,p):
        require(p.get("role")=="residual-minimality" and p.get("works")==[2072],"not a residual alphabet instance")
        index=p.get("witness",{}).get("index")
        rows=self.data(RESIDUAL)["minimality_panels"]
        require(type(index) is int and 0<=index<len(rows),"minimality panel missing")
        r=rows[index];shadow=r["shadow"];nx,ny=r["X_size"],r["Y_size"]
        require(len(shadow)==nx and 1<=nx<=5 and 1<=ny<=3 and all(type(x) is int and 0<=x<ny for x in shadow),"native finite carrier mismatch")
        counts=Counter(shadow);width=max(counts.values());seen=Counter();res=[]
        for x in shadow:res.append(seen[x]);seen[x]+=1
        require(res==r["constructed_residual"] and width==r["maximum_fibre"]
                and len(set(zip(shadow,res)))==nx and r["constructed_pair_injective"] is True,"fresh residual construction mismatch")
        require(r["smaller_alphabet_exists_bruteforce"] in (None,False),"source lower bound contradicts pigeonhole kernel")
        return "finite-residual-alphabet-minimum",{
            "panel_index":index,"shadow":shadow,"constructed_residual":res,"minimum_uniform_alphabet":width,
            "operative_claim":"largest shadow fibre is the necessary and sufficient residual alphabet size",
            "proof":"injectivity requires distinct labels on each fibre; per-fibre enumeration realizes the maximum size"},True,[
                "Minimal cardinality need not give a canonical, equivariant or coherently transported residual.",
                "Naturality and cocycle compatibility are separate gates from pointwise reconstruction."],[]

    def matches(self,row):
        p=row["payload"]
        if row["collection"]!="proof_routes":return False
        return bool(re.match(r"^(NCD-SEARCH|CNL-BLIND-ROUTE|TOK-BLIND-ROUTE|NC-BLIND-ROUTE|VC-SEARCH|VC-REVIEW|VA-SEARCH|VA-REVIEW|WCS-SEARCH|WCS-REVIEW|RRSJ-SEARCH)-",p["id"])) or p.get("evidence")==RESIDUAL and p.get("role")=="residual-minimality"

    def adjudicate(self,row):
        out={"record_id":row["record_id"],"collection":row["collection"],"payload_sha256":row["payload_sha256"],
             "record_role_verified":False,"mathematical_claim_verified":False,"automatic_promotions":0,
             "authority":"manual source argument/schema plus exact selected binding; no automatic promotion"}
        if not self.matches(row):
            out["disposition"]="outside-reviewed-history-kernels";return out
        try:
            p,ref=self.sources.selected_occurrence(row);source=p.get("evidence")
            if p["id"].startswith("NCD-SEARCH"):source=NCD
            if source in (NCD,CNL,TOK):k,w,math,debt,refs=self.generic_blind(p,row,source)
            elif source==NC:k,w,math,debt,refs=self.natural(p,row)
            elif source in (VC,VCR):k,w,math,debt,refs=self.valuation(p,source)
            elif source in (VA,VAR,WCS,WCSR):k,w,math,debt,refs=self.signature(p,source)
            elif source==RRSJ:k,w,math,debt,refs=self.rrsj(p)
            elif source==RESIDUAL:k,w,math,debt,refs=self.minimality(p)
            else:raise ValueError("unreviewed source")
            out.update(record_role_verified=True,mathematical_claim_verified=math,kernel_id=k,source_ref=ref,
                retained_claim=w,retained_debt=debt,target_test=w.get("query",{}),
                disposition="supported-native-finite-kernel" if math else "supported-source-scoped-history",
                support_sources=[self.sources.ref(source)]+[self.sources.ref("apoly/"+g+".py") for g in GEN[source]]+refs)
        except (ValueError,KeyError,IndexError,TypeError,StopIteration) as e:
            out.update(disposition="requires-separate-history-review",reason=str(e))
        return out


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--output",required=True);args=ap.parse_args()
    rs=[json.loads(x) for x in gzip.open(ROOT/"adjudication/theory257/selected-records-v1.jsonl.gz","rt")]
    k=RouteHistoryKernels();out=[k.adjudicate(r) for r in rs if k.matches(r)]
    require(all(k.sources.verify_unchanged().values()),"source changed during history audit")
    dst=ROOT/args.output
    require(dst.parent.resolve()==(ROOT/"adjudication/theory257").resolve() and not dst.exists(),"output outside scope or already exists")
    result={"schema":"theory257-route-history-review/v1","checker_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "source_pins":k.sources.pins,"records":out,"counts":dict(Counter(x["disposition"] for x in out)),
        "kernel_counts":dict(Counter(x.get("kernel_id","unsupported") for x in out)),"automatic_promotions":0}
    dst.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps({"records":len(out),"counts":result["counts"],"kernel_counts":result["kernel_counts"],
        "unsupported":{x["record_id"]:x.get("reason") for x in out if not x["record_role_verified"]}}))


if __name__=="__main__":main()
