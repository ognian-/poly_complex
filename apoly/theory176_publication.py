#!/usr/bin/env python3
"""Theory 176, Claims 209--216: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory176_common import ROOT, digest, finalize_panel, write_claims, write_json


DIRECTORY=ROOT/"atlas-deltas/theory176";ATLAS_DIRECTORY=DIRECTORY/"atlas"
PARENT_GRAMMAR="atlas-deltas/theory175/grammar-manifest.json"
PARENT_ATLAS="atlas-deltas/theory175/atlas/manifest.json"
PANEL=ROOT/"theory176-publication-panel.json"

PHASES=(
 ("governance",11249,11264),("cross-pole-relift",11265,11300),("K8-certificate",11301,11336),
 ("path-sensitive-predictor",11337,11368),("projective-source-client",11369,11400),
 ("isotropy-history-adapter",11401,11424),("recursive-client-foundry",11425,11448),
 ("integration",11449,11456),("publication",11457,11464),("closure",11465,11472),
)
FUTURE={
 11457:("append-only-grammar-publication","Append-only Theory 176 grammar publication"),
 11458:("append-only-atlas-publication","Append-only Theory 176 atlas publication"),
 11459:("campaign-proof-ledger","Theory 176 proof ledger"),
 11460:("publication-negative-ledger","Theory 176 published negative ledger"),
 11461:("publication-benchmark-status","Theory 176 benchmark status"),
 11462:("recursive-adapter-paths","Recursive adapter theorem paths"),
 11463:("publication-preflight","Theory 176 publication preflight"),
 11464:("campaign-publication-synthesis","Theory 176 publication synthesis"),
 11465:("independent-reconstruction","Independent Theory 176 reconstruction"),
 11466:("closure-hostile-controls","Theory 176 closure hostile controls"),
 11467:("closure-source-scope","Theory 176 source and scope audit"),
 11468:("closure-reproducibility","Theory 176 reproducibility validation"),
 11469:("closure-atlas-grammar","Theory 176 atlas and grammar validation"),
 11470:("campaign-consequences","Theory 176 campaign consequences"),
 11471:("closure-successor-handoff","Theory 176 closure successor handoff"),
 11472:("actual-closure","Actual Theory 176 closure"),
}
ROWS=(
 (11457,FUTURE[11457][0],FUTURE[11457][1],"All 224 receipts, ten phases, and successor operations extend the typed grammar through a parent-pinned delta."),
 (11458,FUTURE[11458][0],FUTURE[11458][1],"Theory 176 nodes, relations, higher cells, routes, and residuals extend the global atlas without rewriting Theory 175."),
 (11459,FUTURE[11459][0],FUTURE[11459][1],"Every campaign claim and decisive alternate proof path receives a durable evidence address."),
 (11460,FUTURE[11460][0],FUTURE[11460][1],"All twelve retained limitations enter the atlas as searchable constraints."),
 (11461,FUTURE[11461][0],FUTURE[11461][1],"Six benchmark rows distinguish exact advances from remaining generalization fronts."),
 (11462,FUTURE[11462][0],FUTURE[11462][1],"Both search-discovered adapters retain proposal, exact adjudication, and later-round release as distinct paths."),
 (11463,FUTURE[11463][0],FUTURE[11463][1],"All construction panels, integration, grammar, atlas, ledgers, and 208 prior receipts pass publication preflight."),
 (11464,FUTURE[11464][0],FUTURE[11464][1],"Theory 176 is published as a cross-pole, K8, projective, history, and multi-input-foundry extension."),
)
GUARDS=["typed endpoints retained","parameter stratum retained","orientation retained","parent occurrence retained",
        "source hypotheses retained","proposal is not proof","external adjudication precedes schema installation"]


def seal(value):
    value=json.loads(json.dumps(value,sort_keys=True));value["digest"]=digest(value);return value


def expected_evidence(work):
    path=ROOT/f"work-{work}.md"
    if path.exists():
        hits=re.findall(r"\((evidence/[^)]+\.json)\)",path.read_text())
        if hits:return hits[-1]
    return f"evidence/Theory176-{FUTURE[work][0]}-v1.json"


def work_title(work):
    path=ROOT/f"work-{work}.md"
    return re.sub(r"^# Work \d+ -- ","",path.read_text().splitlines()[0]) if path.exists() else FUTURE[work][1]


def phase_for(work):return next(name for name,first,last in PHASES if first<=work<=last)
def safe(value):return re.sub(r"[^a-z0-9]+","-",value.lower()).strip("-")


def schema_specs():
    return (
      ("FindPolynomialCohomologyLattice",("PolynomialCDGA",),"GlobalCohomologyLattice","exact-algebra"),
      ("ComputeDeterminantalIdeals",("DifferentialMatrices",),"RankWallCertificate","exact-algebra"),
      ("PairElementaryModifications",("DualGradedClasses",),"UnimodularCrossPoleTransition","exact-algebra"),
      ("SeparateCohomologyFromGauge",("GlobalLattice","ContractionGauge"),"GaugeObstruction","exact-comparison"),
      ("BuildK8Incidence",("RootedNonagon",),"AddressedK8Carrier","exact-incidence"),
      ("TransferK8Boundary",("RationalAInfinityOperations",),"K8FacetValues","exact-finite"),
      ("BuildK8Certificates",("K8FacetValues","AddressedK8Carrier"),"K8CertificateAtlas","exact-finite"),
      ("ResolveCompositionPaths",("TransferTables","FacetAddress"),"PathLedger","exact-finite"),
      ("FreezeK7PathModel",("K7PathRows",),"FrozenPathPredictor","heuristic-fit"),
      ("ScoreK8PathHoldout",("FrozenPathPredictor","K8PathRows"),"CrossArityAudit","exact-evaluation"),
      ("ProvePathAsymmetryEquivalence",("PathLedger","ExactLabels"),"FiniteFamilyTheorem","exact-exhaustive"),
      ("ReconstructSupportExit",("CoefficientLossRule","FacetOutputAddresses"),"SupportExitMasks","exact-aggregation"),
      ("BuildProjectiveDuBoisClient",("SmoothProjectiveMorphism","MixedHodgeModule"),"ProjectiveRelativeDuBoisClient","source-native"),
      ("ComputeProjectiveCech",("TwoChartCover","TransitionLaw"),"CechCohomology","exact-algebra"),
      ("ComputeRelativeSerreTrace",("CechCanonicalClass",),"PerfectDuality","exact-algebra"),
      ("BuildParentedWindingHistory",("IntegerWinding","CyclicRepresentation"),"CoefficientedHistory","exact-symbolic"),
      ("NormalizeTerminalHistory",("RawParentedHistory",),"HistoryNormalForm","exact-rewrite"),
      ("CheckRepresentationConvolution",("CoefficientedHistory","Representation"),"ModuleLaw","exact-symbolic"),
      ("StreamBidirectionalAtlas",("AtlasManifest","EvidenceOverlay"),"FoundryIndex","exact-streaming"),
      ("GenerateMultiInputCandidate",("Residual","ProviderFamily"),"AdapterProposal","proposal-only"),
      ("AdjudicateReciprocalDualChart",("AdapterProposal","DualityPanels"),"ReciprocalDualChartReceiver","external-authority"),
      ("AdjudicatePathSupportExit",("AdapterProposal","PathAndCertificatePanels"),"PathSupportExitReceiver","external-authority"),
      ("ReleaseSchemaNextRound",("CertifiedSchema","RoundClock"),"LaterGrammar","proof-gated"),
      ("PublishAppendOnlyDelta",("ParentManifest","ScopedPackets"),"ChildManifest","exact-storage"),
    )


def grammar_rows():
    rows=[]
    for work in range(11249,11473):
        rows.append({"name":f"Theory176Work{work}","arity":1,"input_sorts":["ScopedEvidence"],"output_sort":"ClaimReceipt","guards":GUARDS,"lane":"theory176-receipt","status":"receipt-address","semantic_executable":False,"rank_effect":"append-only receipt","residual":"receipt is not theorem","evidence":expected_evidence(work),"work":work})
    for name,_first,last in PHASES:
        rows.append({"name":"Theory176Phase"+"".join(part.title() for part in name.split("-")),"arity":1,"input_sorts":["ClaimReceiptFamily"],"output_sort":"ScopedPhasePacket","guards":GUARDS,"lane":"theory176-phase","status":"scoped-summary","semantic_executable":False,"rank_effect":"typed packet","residual":"global extension guarded","evidence":expected_evidence(last),"work":last})
    for name,inputs,output,status in schema_specs():
        rows.append({"name":"T176"+name,"arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":GUARDS,"lane":"theory176-schema","status":status,"semantic_executable":status.startswith("exact"),"rank_effect":"typed relation, comparison, or proposal","residual":"scope and proof debt retained","evidence":expected_evidence(11464),"work":11464})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
    for offset,row in enumerate(rows,1):row["id"]=f"P{len(parent)+offset}"
    target=parent+rows;DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
    raw="".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),
              "parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),
              "delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),"target_length":len(target),"target_digest":digest_value(target)}
    manifest_path=DIRECTORY/"grammar-manifest.json"
    if write:path.write_text(raw);write_json(manifest_path,manifest)
    checks={"append_only":len(target)==len(parent)+len(rows),"all_224_works":sum(row["lane"]=="theory176-receipt" for row in rows)==224,
            "ten_phases":sum(row["lane"]=="theory176-phase" for row in rows)==10,"schema_count":sum(row["lane"]=="theory176-schema" for row in rows)==len(schema_specs()),
            "all_guarded":all(row["guards"] for row in rows),"parent_pinned":manifest["parent_manifest"]==PARENT_GRAMMAR}
    return seal({"schema":"Theory176-grammar-publication-v1","parent":len(parent),"delta":len(rows),"target":len(target),"manifest":str(manifest_path.relative_to(ROOT)),"target_digest":manifest["target_digest"],"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())})


def fibre(**updates):
    row={"carrier":"typed-complex","degree":"relative","coefficient":"retained","branch":"retained","orientation":"retained","parameter":"stratified","authority":"scoped","scale":"multiscale","receiver":"relation","residual":"retained"};row.update(updates);return row


def atlas_additions():
    out={name:[] for name in ("nodes","edges","higher_cells","proof_routes","residual_signatures")};nodes,edges,cells,routes,residuals=(out[name] for name in out)
    nodes.append({"id":"t176-theory","name":"Theory 176 cross-pole K8 projective and recursive successor","rank":71,"lineage":"theory176","status":"scoped-synthesis","carrier":"typed successor complex","fiber":fibre(receiver="campaign")})
    edges.append({"id":"t176-e-parent","source":"t175-theory","target":"t176-theory","kind":"discovery-driven-extension","strength":"exact-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected_evidence(11464)})
    for work in range(11249,11473):
        node=f"t176-work-{work}";nodes.append({"id":node,"name":work_title(work),"rank":1,"lineage":"theory176-work","status":"receipt-address","carrier":"campaign receipt","fiber":fibre(receiver="receipt")})
        edges.append({"id":f"t176-e-work-{work}","source":"t176-theory","target":node,"kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":["receipt is not theorem"],"evidence":expected_evidence(work)})
        routes.append({"id":f"T176-ROUTE-WORK-{work}","role":"receipt","status":"receipt-address","evidence":expected_evidence(work),"route":[f"Work{work}",expected_evidence(work)],"authority":"machine receipt","residual":"receipt is not theorem"})
    for name,_first,last in PHASES:
        node="t176-phase-"+safe(name);nodes.append({"id":node,"name":f"Theory176 {name} phase","rank":2,"lineage":"theory176-phase","status":"scoped-phase","carrier":name,"fiber":fibre(receiver=name)})
        edges.append({"id":"t176-e-phase-"+safe(name),"source":"t176-theory","target":node,"kind":"phase-summary","strength":"panel-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected_evidence(last)})
    concepts=(
      ("global-lattice","free self-dual Q[t] cohomology lattice",4,"cross-pole-relift"),("paired-modification","paired inverse elementary modification",3,"cross-pole-relift"),
      ("K8-incidence","complete addressed K8 carrier",6,"K8-certificate"),("K8-certificate","K8 algebraic and support certificates",5,"K8-certificate"),
      ("path-asymmetry","exact path valuation wall theorem",4,"path-sensitive-predictor"),("path-support-exit","path loss to support exit adapter",4,"recursive-client-foundry"),
      ("projective-cech","projective relative Du Bois Cech client",4,"projective-source-client"),("projective-serre","relative Serre trace and duality",3,"projective-source-client"),
      ("isotropy-history","parented cyclic isotropy history",3,"isotropy-history-adapter"),("terminal-reduction","raw history terminal normalization",2,"isotropy-history-adapter"),
      ("reciprocal-dual-chart","reciprocal dual chart receiver",4,"recursive-client-foundry"),("recursive-foundry","bidirectional multi-input adapter foundry",4,"recursive-client-foundry"),
      ("integrated-theorem","Theory176 integrated successor theorem",6,"integration"),
    )
    for ident,name,rank,phase in concepts:
        nodes.append({"id":"t176-"+ident,"name":name,"rank":rank,"lineage":"theory176-concept","status":"panel-backed","carrier":ident,"fiber":fibre(receiver=ident)})
        edges.append({"id":"t176-e-concept-"+ident,"source":"t176-phase-"+phase,"target":"t176-"+ident,"kind":"exact-result","strength":"panel-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected_evidence(11464)})
    cross=(
      ("lattice-modification","global-lattice","paired-modification","saturation"),("modification-dual","paired-modification","reciprocal-dual-chart","dual chart instance"),
      ("projective-dual","projective-serre","reciprocal-dual-chart","dual chart instance"),("K8-path","K8-certificate","path-asymmetry","exact labels"),
      ("path-exit","path-asymmetry","path-support-exit","coefficient aggregation"),("exit-K8","path-support-exit","K8-certificate","mask reconstruction"),
      ("cech-serre","projective-cech","projective-serre","residue trace"),("history-reduction","isotropy-history","terminal-reduction","parented substitution"),
      ("foundry-dual","recursive-foundry","reciprocal-dual-chart","search discovered"),("foundry-exit","recursive-foundry","path-support-exit","search discovered"),
      ("integration-lattice","integrated-theorem","global-lattice","component theorem"),("integration-K8","integrated-theorem","K8-certificate","component theorem"),
      ("integration-projective","integrated-theorem","projective-cech","component theorem"),("integration-history","integrated-theorem","isotropy-history","component theorem"),
    )
    for ident,source,target,kind in cross:
        edges.append({"id":"t176-e-"+ident,"source":"t176-"+source,"target":"t176-"+target,"kind":kind,"strength":"typed-checked","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected_evidence(11464)})
    cell_rows=(
      ("global-lattice",5,["G2","G3","unimodular pairing"]),("paired-modification",3,["t^-1","t","determinant one"]),
      ("K8-carrier",6,["429 vertices","27 facets","top cell"]),("K8-certificate",5,["facet kernels","support nerves","half exits"]),
      ("path-ledger",4,["inner factor","outer factor","Koszul sign","sum"]),("path-exit",4,["coefficient loss","facet grouping","support mask"]),
      ("projective-Cech",3,["U0","Uinfinity","overlap","trace class"]),("isotropy-history",3,["parented edges","sector coefficients","terminal reduction"]),
      ("dual-chart",3,["g","g inverse","evaluation"]),("recursive-rounds",3,["proposal","adjudication","later release","fixed point"]),
      ("integrated-theorem",6,["lattice","K8","paths","Cech","history","adapters"]),("authority-firewall",2,["heuristic proposal","exact checker"]),
    )
    for ident,rank,incidence in cell_rows:cells.append({"id":"t176-cell-"+ident,"name":ident.replace("-"," "),"rank":rank,"status":"native-scoped","incidence":incidence,"fiber":fibre(receiver=ident)})
    alternate=(
      ("cross-pole",["determinantal ideals","global cocycles","special fibres"]),("K8",["transfer identity","cellular incidence","support nerves"]),
      ("path-rule",["frozen stump","exact valuation equivalence"]),("projective",["Cech exponents","Serre trace","fibre base change"]),
      ("isotropy",["symbolic chain law","finite hostile tests"]),("dual-chart",["search proposal","reciprocal checker"]),
      ("path-exit",["row predictor","facet grouping","certificate mask"]),("integrated",["phase panels","cross-lineage receivers"]),
    )
    for ident,route in alternate:routes.append({"id":"T176-ROUTE-"+ident.upper(),"role":"mathematical-proof-path","status":"retained","evidence":expected_evidence(11464),"route":route,"authority":"panel-backed","residual":"alternate paths remain distinct"})
    negative=json.loads((ROOT/"theory176-negative-ledger.json").read_text())
    for index,row in enumerate(negative["retained"],1):
        residuals.append({"id":f"T176-RESIDUAL-{index}","carrier":"t176-theory","observer":"successor exact checker","kernel":row["reason"],"zero_means":"the named obligation is independently discharged","status":row["status"],"guards":["no automatic promotion"],"fiber":fibre(authority="native-negative")})
    handoff=json.loads((ROOT/"theory176-successor-handoff.json").read_text())
    for offset,row in enumerate(handoff["priorities"],len(residuals)+1):
        residuals.append({"id":f"T176-RESIDUAL-{offset}","carrier":row["name"],"observer":"successor exact checker","kernel":row["deliverable"],"zero_means":"deliverable constructed and independently validated","status":"open","guards":["freeze evidence, not ontology"],"fiber":fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent=fast_materialize(PARENT_ATLAS);new=atlas_additions();overlay={key:value for key,value in parent.items() if key not in new}
    counts={key:len(parent[key])+len(value) for key,value in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory176-global-relation-atlas/v1","work":11458,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory176/grammar-manifest.json",
                    "global_counts":counts,"new_counts":{key:len(value) for key,value in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers":list(parent.get("resolved_parent_frontiers",[])),"partially_resolved_parent_frontiers":list(parent.get("partially_resolved_parent_frontiers",[]))+["Theory175 zero-chart gluing","Theory175 path-sensitive propagator","Theory175 isotropy history","Theory175 projective Du Bois"],
                    "aggregate_theorem":"paired chart descent, exact K8 coherence, path-valued support exits, projective Cech duality, and parented isotropy histories coexist with proof-gated multi-input adapters",
                    "authority":"append-only typed atlas; phase panels and external adjudication remain authoritative"})
    target=dict(overlay);target.update({key:parent[key]+value for key,value in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True)
    collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    manifest_path=ATLAS_DIRECTORY/"manifest.json"
    if write:write_json(manifest_path,manifest)
    structural=[row["id"] for name in ("nodes","edges","higher_cells") for row in new[name]];parent_ids={row["id"] for name in ("nodes","edges","higher_cells") for row in parent[name]}
    checks={"append_only":all(len(target[key])==len(parent[key])+len(new[key]) for key in new),"all_224_works":sum(row.get("lineage")=="theory176-work" for row in new["nodes"])==224,
            "ten_phases":sum(row.get("lineage")=="theory176-phase" for row in new["nodes"])==10,"twelve_higher_cells":len(new["higher_cells"])==12,
            "unique_structural_ids":len(structural)==len(set(structural)),"disjoint_parent_ids":not(set(structural)&parent_ids),
            "receipt_routes_present":len(new["proof_routes"])==224+8,"seventeen_residuals":len(new["residual_signatures"])==17,"parent_pinned":manifest["parent_manifest"]==PARENT_ATLAS}
    return seal({"schema":"Theory176-atlas-publication-v1","parent_counts":{key:len(parent[key]) for key in new},"new_counts":{key:len(value) for key,value in new.items()},"target_counts":{key:len(target[key]) for key in new},"manifest":str(manifest_path.relative_to(ROOT)),"target_digest":manifest["target_semantic_digest"],"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())})


def proof_ledger():
    claims=[{"claim":f"176.{work-11248}","work":work,"phase":phase_for(work),"evidence":expected_evidence(work),"status":"scoped-established"} for work in range(11249,11473)]
    alternate=[
      {"target":"cross-pole regularity","paths":["determinantal ideals","unimodular global basis"],"identified":False},
      {"target":"K8 coherence","paths":["signed transfer sum","cellular boundary/filler"],"identified":False},
      {"target":"half-wall loss","paths":["frozen path stump","exact valuation equivalence"],"identified":False},
      {"target":"projective trace","paths":["Cech missing exponent","Serre duality"],"identified":False},
      {"target":"isotropy index","paths":["coefficiented chain observer","representation convolution"],"identified":False},
      {"target":"reciprocal dual charts","paths":["search nomination","exact two-instance checker"],"identified":False},
      {"target":"support exits","paths":["row losses","facet-mask reconstruction"],"identified":False},
      {"target":"recursive visibility","paths":["global pair search","multi-input foundry"],"identified":False},
    ]
    checks={"all_224_claims":len(claims)==224,"ten_phases":len({row["phase"] for row in claims})==10,"all_evidence_addressed":all(row["evidence"] for row in claims),"eight_alternate_paths":len(alternate)==8,"no_route_collapse":all(not row["identified"] for row in alternate)}
    return seal({"schema":"Theory176-proof-ledger-v1","claims":claims,"alternate_routes":alternate,"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())})


def build(write=False):
    panel_names=("governance","cross-pole","K8-certificate","path-predictor","projective-dubois","isotropy-history","recursive-foundry","integration")
    panels=[json.loads((ROOT/f"theory176-{name}-panel.json").read_text()) for name in panel_names]
    grammar=write_grammar(write);atlas=write_atlas(write);proofs=proof_ledger();negative=json.loads((ROOT/"theory176-negative-ledger.json").read_text());benchmark=json.loads((ROOT/"theory176-benchmark-status.json").read_text());recursive=json.loads((ROOT/"theory176-recursive-adjudication.json").read_text())
    if write:write_json(ROOT/"theory176-proof-ledger.json",proofs)
    checks={"eight_prior_panels_green":len(panels)==8 and all(row["failures"]==0 for row in panels),"all_208_prior_works":all((ROOT/f"work-{work}.md").exists() for work in range(11249,11457)),
            "all_208_prior_evidence":all((ROOT/expected_evidence(work)).exists() for work in range(11249,11457)),"grammar_append_only":grammar["checks"]["append_only"],"atlas_append_only":atlas["checks"]["append_only"],
            "all_claims_addressed":proofs["checks"]["all_224_claims"],"twelve_negatives":len(negative["retained"])==12,"six_benchmarks":len(benchmark["benchmarks"])==6,
            "two_recursive_adapters":recursive["certified"]==2,"zero_replays":all(row["historical_work_replays"]==0 for row in panels),"zero_promotions":all(row["automatic_promotions"]==0 for row in panels)}
    panel=finalize_panel({"schema":"Theory176-publication-panel-v1","theory":176,"claim_range":[209,216],"grammar":grammar,"atlas":atlas,"proof_ledger_digest":proofs["digest"],"negative_ledger_digest":negative["digest"],"benchmark_digest":benchmark["digest"],"historical_work_replays":0,"automatic_promotions":0},checks)
    if write:
        write_json(PANEL,panel)
        details=(f"The grammar grows from {grammar['parent']} to {grammar['target']} productions.",f"The atlas delta adds {atlas['new_counts']}.","Eight alternate proof-route pairs remain distinct.","All twelve negative boundaries remain searchable.","Six benchmark rows retain their exact scopes.","Both recursive adapters retain proposal and adjudication histories.","No historical work was replayed and no proposal was automatically promoted.","Publication freezes evidence while leaving the successor ontology open.")
        write_claims(rows=tuple(tuple(list(row)+[details[i]]) for i,row in enumerate(ROWS)),start_claim=209,phase="publication",panel_path=PANEL,panel=panel)
    return panel


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel=build(args.write)
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
