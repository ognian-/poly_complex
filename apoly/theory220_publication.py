#!/usr/bin/env python3
"""Independently reconstruct and publish Theory220 grammar/atlas deltas."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory220_adjudication import build as build_adjudication
from theory220_barcode import build as build_barcode
from theory220_benchmarks import build as build_benchmarks
from theory220_calibration import build as build_calibration
from theory220_campaign import PHASES
from theory220_checkers import build as build_checkers
from theory220_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory220_completion import build as build_completion
from theory220_determinant import build as build_determinant
from theory220_discovery import build as build_discovery
from theory220_fuss_fold import build as build_fuss_fold
from theory220_interfaces import build as build_interfaces
from theory220_search import build as build_search
from theory220_synthesis import build as build_synthesis


PARENT_GRAMMAR = "atlas-deltas/theory219/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory219/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory220"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/NativeReceiver220.lean",
    "env-lean/EnvLean/ObstructionBarcode220.lean",
    "env-lean/EnvLean/DeterminantCompletion220.lean",
    "env-lean/EnvLean/Theory220Kernel.lean",
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "structural contract retained", "receiver retained", "coefficient retained",
    "occurrence and residual addresses retained", "filtration label retained",
    "trace and completion hypotheses retained", "native-realization debt retained",
    "authority retained", "counterexamples retained", "search proposes only",
)
SCHEMAS = (
    ("IndexNativeReceiverHalo", 1, "AtlasTypedInterface", "apoly/theory220_interfaces.py", "finite-exact"),
    ("CalibrateMaskedLinks", 2, "CalibrationMatrix", "apoly/theory220_calibration.py", "finite-exact"),
    ("SearchStrictHalo", 2, "DisconnectedAtlasPair", "apoly/theory220_search.py", "proposal-only"),
    ("SearchOneAxisRelaxed", 2, "RelaxedConstruction", "apoly/theory220_search.py", "proposal-only"),
    ("SearchTwoAxisRelaxed", 2, "RelaxedConstruction", "apoly/theory220_search.py", "proposal-only"),
    ("SearchRecursiveFixedPoint", 1, "RecursiveConstructionRoute", "apoly/theory220_search.py", "proposal-only"),
    ("ConstructResidualCompleteFussFold", 2, "ResidualCompleteFussFold", "apoly/theory220_fuss_fold.py", "finite-exact"),
    ("BuildMiddleFrozenSection", 1, "RestrictedFussAction", "apoly/theory220_fuss_fold.py", "finite-exact"),
    ("CompleteFiniteAnnularVonNeumann", 2, "VonNeumannCompletion", "apoly/theory220_completion.py", "finite-exact"),
    ("BuildObstructionBarcode", 3, "ObstructionBarcode", "apoly/theory220_barcode.py", "finite-exact"),
    ("CompleteReducedDeterminant", 2, "DeterminantMoment", "apoly/theory220_determinant.py", "analytic-bound"),
    ("CompareNativeReceiverLadders", 3, "NativeReceiverHalo", "apoly/theory220_benchmarks.py", "manual-scoped"),
    ("AdjudicateExhaustivePortfolio", 2, "TypedOutcomeFamily", "apoly/theory220_adjudication.py", "manual-scoped"),
    ("EscalateExactHostiles", 2, "CounterexamplePacket", "apoly/theory220_checkers.py", "finite-exact"),
    ("SynthesizeCrossClientDiscoveries", 2, "DiscoveryLedger", "apoly/theory220_discovery.py", "mixed-guarded"),
    ("RankNativeReceiverFrontier", 1, "SuccessorFrontier", "apoly/theory220_synthesis.py", "manual-scoped"),
)


class PublicationError(RuntimeError):
    pass


def load(path):
    path = Path(path); path = path if path.is_absolute() else ROOT / path
    return json.loads(path.read_text())


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def run_checked(argv):
    answer = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=1800)
    if answer.returncode:
        raise PublicationError(f"command failed: {' '.join(argv)}\n{answer.stdout[-3000:]}{answer.stderr[-3000:]}")
    return answer


def expected(work):
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", (ROOT/f"work-{work}.md").read_text())
    if not matches or not (ROOT/matches[-1]).exists():
        raise PublicationError(f"missing Work/evidence address {work}")
    return matches[-1]


def phase_bounds():
    for phase,(claim,first,_topics) in PHASES.items():
        yield phase,claim,first,first+31


def source_audit(text):
    return {
        "sorry":bool(re.search(r"(?m)^\s*sorry\b|:=\s*by\s+sorry\b",text)),
        "admit":bool(re.search(r"(?m)^\s*admit\b",text)),
        "project_axiom":bool(re.search(r"(?m)^\s*axiom\s+",text)),
        "native_decide":"native_decide" in text,
        "unsafe":bool(re.search(r"(?m)^\s*unsafe\s+",text)),
        "trivial":bool(re.search(r"Prop\s*:=\s*True",text)),
    }


def parse_export(output):
    declarations=[]; starts=0; ending=None
    for line in output.splitlines():
        if not line.startswith("{"): continue
        try: row=json.loads(line)
        except json.JSONDecodeError: continue
        if row.get("record")=="theory220_export_start": starts+=1
        elif row.get("record")=="declaration": declarations.append(row)
        elif row.get("record")=="theory220_export_end": ending=row
    if starts!=1 or ending is None or ending["declaration_count"]!=len(declarations):
        raise PublicationError("malformed Theory220 Lean export")
    declarations.sort(key=lambda row:row["name"])
    return declarations,ending


def lean_receipt():
    sources=[]
    for relative in MODULE_PATHS:
        text=(ROOT/relative).read_text();audit=source_audit(text)
        if any(audit.values()): raise PublicationError(f"formal source audit failed: {relative}: {audit}")
        sources.append({"path":relative,"sha256":file_digest(relative),"audit":audit})
    run_checked(["./lean-env.sh","lake","build"])
    exported=run_checked(["./lean-env.sh","lake","env","lean","Theory220Export.lean"])
    status=run_checked(["./lean-env.sh","status"])
    declarations,summary=parse_export(exported.stdout+"\n"+exported.stderr)
    modules={"EnvLean."+Path(path).stem for path in MODULE_PATHS}
    if {row["module"] for row in declarations}!=modules: raise PublicationError("Lean module set mismatch")
    unexpected=sorted({a for row in declarations for a in row["axioms"] if a not in STANDARD_AXIOMS})
    if unexpected: raise PublicationError(f"unexpected Lean axioms: {unexpected}")
    return seal({"schema":"Theory220-Lean-build-receipt-v1",
                 "commands":["./lean-env.sh lake build","./lean-env.sh lake env lean Theory220Export.lean"],
                 "toolchain":status.stdout.strip(),"sources":sources,"declarations":declarations,
                 "declaration_count":len(declarations),"summary":summary,"unexpected_axioms":unexpected,
                 "accepted_foundational_axioms":sorted(STANDARD_AXIOMS),
                 "authority":"successful default build and elaborated environment export"})


def completeness():
    panels=[];receipts=[]
    for phase,_claim,first,last in phase_bounds():
        path=f"theory220-{phase}-phase-panel.json";panel=load(path)
        if not valid_digest(panel) or panel["failures"]: raise PublicationError(f"invalid phase panel {path}")
        panels.append({"phase":phase,"path":path,"digest":panel["digest"],"sha256":file_digest(path),
                       "works":[first,last]})
        for work in range(first,last+1):
            evidence=expected(work);receipt=load(evidence)
            if receipt.get("work")!=work or receipt.get("phase")!=phase: raise PublicationError(f"receipt mismatch {work}")
            if receipt.get("panel_digest")!=panel["digest"] or not all(receipt["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work":work,"evidence":evidence,"sha256":file_digest(evidence),
                             "document":receipt["document"]})
    return seal({"schema":"Theory220-campaign-completeness-v1","phase_panels":panels,
                 "receipts":receipts,"phase_count":len(panels),"receipt_count":len(receipts),
                 "work_range":[23457,23840],"historical_work_replays":0,"automatic_promotions":0})


def parent_pins():
    return seal({"schema":"Theory220-parent-pins-v1","pins":{
        "grammar_manifest_sha256":file_digest(PARENT_GRAMMAR),
        "grammar_target_digest":digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256":file_digest(PARENT_ATLAS),
        "atlas_target_digest":digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory219_closure_sha256":file_digest("theory219-closure-panel.json"),
        "Theory219_closure_digest":load("theory219-closure-panel.json")["digest"],
        "campaign_contract_sha256":file_digest("theory220-campaign-contract.json"),
        "campaign_contract_digest":load("theory220-campaign-contract.json")["digest"],
    }})


BUILDERS={"interfaces":build_interfaces,"calibration":build_calibration,"fuss-fold":build_fuss_fold,
          "completion":build_completion,"barcode":build_barcode,"determinant":build_determinant,
          "benchmarks":build_benchmarks,"search":build_search,"adjudication":build_adjudication,
          "checkers":build_checkers,"discovery":build_discovery,"synthesis":build_synthesis}


def independent_reconstruction(lean):
    checks={};digests={};reruns={}
    for name,builder in BUILDERS.items():
        panel,result=builder(False);reruns[name]=result
        checks[name+"_panel"]=canonical(panel)==canonical(load(f"theory220-{name}-computation-panel.json"))
        checks[name+"_result"]=canonical(result)==canonical(load(f"theory220-{name}.json"))
        checks[name+"_digest"]=valid_digest(load(f"theory220-{name}.json"));digests[name]=result["digest"]
    names={row["name"] for row in lean["declarations"]}
    required={"EnvLean.NativeReceiver220.residual_complete_injective",
              "EnvLean.NativeReceiver220.normalizedEnergy_nonnegative",
              "EnvLean.ObstructionBarcode220.failure_not_after_fill",
              "EnvLean.ObstructionBarcode220.every_terminal_rank_is_184",
              "EnvLean.DeterminantCompletion220.exponential_error_transport",
              "EnvLean.Theory220Kernel.promotion_firewall"}
    checks["kernel_witnesses_present"]=required<=names
    checks["negative_planar_contract"] = (
        next(row for row in reruns["interfaces"]["typed_index"]
             if row["id"] == "t219-client-planar")["ports"]
        == tuple(sorted({"AlternatingPairingFamily", "AnnularRotation", "CapCupAction",
                         "PlanarInsertionLaw", "PlanarTangleAction", "TraceCompatibility"})))
    checks["residual_fold_exact"]=not reruns["fuss-fold"]["residual_reconstruction_failures"]
    checks["nine_rank_184_bars"]=reruns["barcode"]["terminal_rank_profile"]==[184]*9
    checks["all_81_old_candidates_covered"]=reruns["adjudication"]["Theory219_all_source_ids_covered"]
    checks["all_clients_no_auto_promotion"]=all(row["automatic_promotions"]==0 for row in reruns.values())
    if not all(checks.values()): raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({"schema":"Theory220-independent-reconstruction-v1","checks":checks,
                 "artifact_digests":digests,"historical_work_replays":0,"automatic_promotions":0,
                 "authority":"fresh constructors plus separate Lean environment export"})


def ranking_packet(synthesis):
    return seal({"schema":"Theory220-successor-ranking-v1","parent":synthesis["digest"],
                 "candidates":synthesis["successor_ranking"],
                 "primary_recommendation":synthesis["successor_ranking"][0]["frontier"],
                 "governing_rule":"freeze evidence, not ontology","automatic_promotions":0})


def grammar_bundle(pins):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=[]
    for phase,_claim,first,last in phase_bounds():
        for work in range(first,last+1):
            rows.append({"name":f"Theory220Work{work}","arity":1,"input_sorts":["ScopedEvidence"],
                         "output_sort":"ClaimReceipt","guards":list(GUARDS),"lane":"theory220-receipt",
                         "status":"receipt-address","semantic_executable":False,"executor":None,
                         "residual":"receipt is not itself a proof","evidence":expected(work),"work":work})
        rows.append({"name":"Theory220Phase"+phase.title().replace("_",""),"arity":1,
                     "input_sorts":["TypedClaimFamily"],"output_sort":"ValidatedPhasePacket",
                     "guards":list(GUARDS),"lane":"theory220-phase","status":"panel-backed",
                     "semantic_executable":False,"executor":None,"residual":"authority remains claim-local",
                     "evidence":expected(last),"work":last})
    for name,arity,output,executor,status in SCHEMAS:
        rows.append({"name":"T220"+name,"arity":arity,"input_sorts":["TypedPacket"]*arity,
                     "output_sort":output,"guards":list(GUARDS),"lane":"theory220-construction-schema",
                     "status":status,"semantic_executable":True,"executor":executor,
                     "residual":"manual theorem promotion required","evidence":"theory220-synthesis.json","work":23808})
    for i,row in enumerate(rows,1): row["id"]=f"P{len(parent)+i}"
    raw="".join(atlas_canonical({"ordinal":len(parent)+i,"payload":row})+"\n"
                for i,row in enumerate(rows)).encode("ascii")
    p=pins["pins"]
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
              "parent_manifest_sha256":p["grammar_manifest_sha256"],"parent_length":len(parent),
              "parent_target_digest":p["grammar_target_digest"],
              "delta_path":"atlas-deltas/theory220/grammar.jsonl",
              "delta_sha256":hashlib.sha256(raw).hexdigest(),"delta_length":len(rows),
              "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    return parent,rows,raw,manifest


def fibre(**updates):
    return {"carrier":"typed-complex","coefficient":"retained","grading":"retained",
            "orientation":"retained","shape":"retained","residual_family":"retained",
            "branch":"retained","multiplicity":"retained","history":"retained",
            "authority":"scoped","registry_version":"Theory220-v1",**updates}


def atlas_additions(lean,synthesis,ranking):
    out={name:[] for name in COLLECTIONS};nodes,edges,cells,routes,residuals=(out[x] for x in COLLECTIONS)
    nodes.append({"id":"t220-theory","name":"Theory220 calibrated Native Receiver halo","rank":136,
                  "lineage":"theory220","status":"exact-analytic-manual-separated",
                  "carrier":"residual Fuss fold, finite completion, obstruction barcodes, determinant tower",
                  "features":["calibrated structural search","observer/formal/native ladder","exhaustive adjudication"],
                  "fiber":fibre(receiver="campaign-synthesis")})
    edges.append({"id":"t220-e-parent","source":"t219-theory","target":"t220-theory",
                  "kind":"calibrated-native-receiver-extension","strength":"append-only","lossy":False,
                  "open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":expected(23840)})
    for phase,_claim,_first,last in phase_bounds():
        node="t220-phase-"+phase
        nodes.append({"id":node,"name":f"Theory220 {phase}","rank":10,"lineage":"theory220-phase",
                      "status":"panel-backed","carrier":f"theory220-{phase}-phase-panel.json",
                      "fiber":fibre(receiver="validated-phase")})
        edges.append({"id":"t220-e-phase-"+phase,"source":node,"target":"t220-theory",
                      "kind":"phase-to-synthesis","strength":"validated","lossy":False,
                      "open_frontier":False,"reflects":True,"guards":list(GUARDS),"evidence":expected(last)})
    clients=(
        ("interfaces","Structural interface foundry","finite-exact"),("calibration","Masked-link calibration","finite-exact"),
        ("search","Calibrated multimode search","proposal-only"),("fuss-fold","Residual-complete Fuss fold","finite-exact"),
        ("completion","Finite positive annular completion","finite-exact"),("barcode","Obstruction lifetime barcode","finite-exact"),
        ("determinant","Non-atomic determinant completion","analytic-bound"),("benchmarks","Native receiver benchmark halo","manual-scoped"),
        ("adjudication","Exhaustive portfolio adjudication","manual-scoped"),("checkers","Exact checker escalation","finite-exact"),
        ("discovery","Cross-client discovery ledger","mixed-guarded"),("synthesis","Theory220 synthesis","manual-exact-separated"),
    )
    for slug,name,status in clients:
        node="t220-client-"+slug
        nodes.append({"id":node,"name":name,"rank":7,"lineage":"theory220-client","status":status,
                      "carrier":f"theory220-{slug}.json","fiber":fibre(receiver=slug,authority=status)})
        edges.append({"id":"t220-e-client-"+slug,"source":node,"target":"t220-theory",
                      "kind":"client-in-campaign","strength":status,"lossy":False,"open_frontier":True,
                      "reflects":True,"guards":list(GUARDS),"evidence":f"theory220-{slug}.json"})
    benchmark=load("theory220-benchmarks.json")
    for index,row in enumerate(benchmark["ladders"],1):
        slug=safe(row["lane"]);node="t220-benchmark-"+slug
        nodes.append({"id":node,"name":row["lane"],"rank":5,"lineage":"theory220-benchmark",
                      "status":"native-ladder","carrier":"theory220-benchmarks.json",
                      "features":[row["observer"],row["formal_filler"],row["native_realization"]],
                      "fiber":fibre(receiver="benchmark-ladder",missing=row["native_missing"])})
        edges.append({"id":f"t220-e-benchmark-{index}","source":node,"target":"t220-client-benchmarks",
                      "kind":"ladder-in-halo","strength":"guarded","lossy":False,"open_frontier":True,
                      "reflects":True,"guards":list(GUARDS),"evidence":"theory220-benchmarks.json"})
    coords=(
        ("StructuralInterfaceProfile",[148,97],"interfaces","finite-exact"),
        ("CalibrationConfusionMatrix",[12,0,0,12],"calibration","finite-exact"),
        ("SearchYieldProfile",[777,2344,5978,4],"search","heuristic-count"),
        ("CatalanPrefix",[1,1,2,5,14,42],"fuss-fold","finite-exact"),
        ("TernaryFussPrefix",[1,1,3,12,55,273],"fuss-fold","finite-exact"),
        ("BareFoldFirstCollision",[3,2],"fuss-fold","finite-exact"),
        ("FiniteAnnularDimensions",[2,8,30,112,420],"completion","finite-exact"),
        ("CertificateFailureProfile",[89,14,89,14,8,16,45,29,11],"barcode","finite-exact"),
        ("ObstructionFillProfile",[119,105,119,105,166,83,166,143,177],"barcode","finite-exact"),
        ("CertificateObstructionGapProfile",[30,91,30,91,158,67,121,114,166],"barcode","finite-exact"),
        ("DeepTerminalRankProfile",[184]*9,"barcode","finite-exact"),
        ("ReducedLogDeterminant","(5/6)(2 log 2 - 1)","determinant","analytic-exact"),
        ("DeterminantTowerSizes",[1,2,4,8,16,32,64,128],"determinant","analytic-bound"),
        ("AdjudicationOutcomeProfile",load("theory220-adjudication.json")["outcome_counts"],"adjudication","manual-scoped"),
        ("LeanDeclarationCount",lean["declaration_count"],"formal","kernel-checked"),
    )
    for name,values,client,authority in coords:
        node="t220-coordinate-"+safe(name)
        nodes.append({"id":node,"name":name,"rank":1,"lineage":"theory220-coordinate","status":authority,
                      "carrier":f"theory220-{client}.json" if client!="formal" else "theory220-lean-build-receipt.json",
                      "features":[values],"fiber":fibre(receiver="typed-coordinate",authority=authority,values=values)})
        edges.append({"id":"t220-e-coordinate-"+safe(name),"source":node,"target":"t220-theory",
                      "kind":"coordinate-in-registry","strength":"typed-addressed","lossy":False,
                      "open_frontier":False,"reflects":True,"guards":list(GUARDS),
                      "evidence":f"theory220-{client}.json" if client!="formal" else "theory220-lean-build-receipt.json"})
    for relative in MODULE_PATHS:
        slug=Path(relative).stem.lower();node="t220-formal-"+slug
        count=sum(row["module"]=="EnvLean."+Path(relative).stem for row in lean["declarations"])
        nodes.append({"id":node,"name":"EnvLean."+Path(relative).stem,"rank":2,"lineage":"theory220-formal",
                      "status":"kernel-checked","carrier":relative,"features":[f"{count} exported declarations"],
                      "fiber":fibre(receiver="Lean-kernel",authority="kernel-checked",source_sha256=file_digest(relative))})
        edges.append({"id":"t220-e-formal-"+slug,"source":node,"target":"t220-theory",
                      "kind":"formal-module-of-campaign","strength":"kernel-checked-build","lossy":False,
                      "open_frontier":False,"reflects":True,"guards":list(GUARDS),
                      "evidence":"theory220-lean-build-receipt.json"})
    cell_rows=(
        ("interfaces","calibrated interface chart",["t220-client-interfaces","t220-client-calibration"]),
        ("search","seven-mode halo search",["t220-cell-interfaces","t220-client-search"]),
        ("fuss","residual-complete Fuss fold",["t220-client-fuss-fold","t219-client-planar"]),
        ("completion","finite positive receiver completion",["t220-cell-fuss","t220-client-completion"]),
        ("barcode","certificate/obstruction barcode",["t220-client-barcode","t219-client-stability"]),
        ("determinant","non-atomic determinant tower",["t220-client-determinant","t219-client-nonatomic"]),
        ("benchmarks","observer/formal/native halo",["t220-client-benchmarks","t220-benchmark-categorical-kahler","t220-benchmark-discrete-lie-superrigidity"]),
        ("adjudication","exhaustive candidate adjudication",["t220-cell-search","t220-client-adjudication"]),
        ("formal","selective formal spine",["t220-formal-nativereceiver220","t220-formal-obstructionbarcode220","t220-formal-determinantcompletion220","t220-formal-theory220kernel"]),
        ("discovery","cross-client discovery complex",["t220-cell-completion","t220-cell-barcode","t220-cell-determinant","t220-client-discovery"]),
        ("native-gap","Fuss standard-invariant native gap",["t220-cell-fuss","t220-cell-completion","t220-benchmark-finite-annular-pairing-receiver"]),
        ("unified","Theory220 unified synthesis",["t220-cell-discovery","t220-cell-formal","t220-client-synthesis"]),
    )
    for i,(slug,name,incidence) in enumerate(cell_rows):
        cells.append({"id":"t220-cell-"+slug,"name":name,"rank":14+min(i,6),
                      "status":"guarded-cross-chart","incidence":incidence,
                      "fiber":fibre(receiver=slug,authority="mixed-guarded")})
    for name,_arity,output,executor,status in SCHEMAS:
        routes.append({"id":"T220-SCHEMA-"+safe(name).upper(),"role":"construction-schema","status":status,
                       "evidence":executor,"route":[name,output],"authority":status,
                       "residual":"manual promotion required"})
    for row in load("theory220-adjudication.json")["findings"]:
        routes.append({"id":row["id"],"role":"manual-adjudication","status":row["outcome"],
                       "evidence":"theory220-adjudication.json","route":[row["candidate"],str(row["rule_or_route"])],
                       "authority":row["authority"],"residual":row["missing"]})
    for row in load("theory220-checkers.json")["counterexamples"]:
        routes.append({"id":row["id"],"role":"minimal-counterexample","status":"certified-negative",
                       "evidence":"theory220-checkers.json","route":[row["candidate"],str(row["first_defect"])],
                       "authority":"exact scoped checker","residual":row["language"]})
    for row in load("theory220-discovery.json")["discoveries"]:
        routes.append({"id":row["id"],"role":"cross-client-discovery","status":"scoped-discovery",
                       "evidence":"theory220-discovery.json","route":[row["title"],row["statement"]],
                       "authority":row["authority"],"residual":"scope guards retained"})
    for row in load("theory220-search.json")["meta_grammar_patterns"]:
        routes.append({"id":"T220-META-"+safe(row["name"]).upper(),"role":"meta-grammar-pattern",
                       "status":row["status"],"evidence":"theory220-search.json",
                       "route":row["signature"],"authority":"proposal-only",
                       "residual":f"support_count={row['support_count']}"})
    for row in ranking["candidates"]:
        routes.append({"id":f"T220-SEARCH-{row['rank']:02d}","role":"ranked-manual-successor","status":"open",
                       "evidence":"theory220-successor-ranking.json","route":[row["frontier"]],
                       "authority":"manual synthesis","residual":row["why"]})
        residuals.append({"id":f"T220-RESIDUAL-{row['rank']:02d}","carrier":"t220-theory",
                          "observer":"construction/native debt","kernel":row["frontier"],
                          "zero_means":row["why"]+" is discharged","status":"open","guards":list(GUARDS),
                          "fiber":fibre(authority="proposal",guard=row["guard"])})
    for i,row in enumerate(benchmark["ladders"],1):
        residuals.append({"id":f"T220-RESIDUAL-BENCHMARK-{i}","carrier":"t220-theory",
                          "observer":"native receiver debt","kernel":row["native_missing"],
                          "zero_means":row["lane"]+" reaches its named native receiver","status":"open",
                          "guards":list(GUARDS),"fiber":fibre(authority="conditional",scope=row["scope"])})
    residuals.extend((
        {"id":"T220-RESIDUAL-STRUCTURAL-COVERAGE","carrier":"t220-theory","observer":"untyped atlas nodes",
         "kernel":25673-148,"zero_means":"all relevant parent nodes have reviewed structural interfaces",
         "status":"open-world","guards":list(GUARDS),"fiber":fibre(authority="open")},
        {"id":"T220-RESIDUAL-STANDARD-INVARIANT-META","carrier":"t220-theory","observer":"recursive support",
         "kernel":["full planar action","symmetric envelope"],"zero_means":"StandardInvariantCompletion has a checked route",
         "status":"open","guards":list(GUARDS),"fiber":fibre(authority="open")},
        {"id":"T220-RESIDUAL-BUILDING-META","carrier":"t220-theory","observer":"recursive support",
         "kernel":["measurable boundary map","apartment globalization"],"zero_means":"BuildingNativeLift has a checked route",
         "status":"open","guards":list(GUARDS),"fiber":fibre(authority="open")},
    ))
    return out


def atlas_bundle(lean,synthesis,ranking,pins):
    parent=fast_materialize(PARENT_ATLAS);new=atlas_additions(lean,synthesis,ranking)
    overlay={k:v for k,v in parent.items() if k not in new}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory220-native-receiver-halo-atlas/v1",
                    "work":23840,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory220/grammar-manifest.json",
                    "global_counts":{name:len(parent[name])+len(new[name]) for name in COLLECTIONS},
                    "new_counts":{name:len(new[name]) for name in COLLECTIONS},
                    "global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],
                    "aggregate_theorem":synthesis["aggregate_theorem"],
                    "authority":"kernel, finite exact, analytic bound, manual adjudication, conditional, proposal, and open remain separate"})
    target=dict(overlay);target.update({name:parent[name]+new[name] for name in COLLECTIONS})
    raws={};collections={};deltas={}
    for name in COLLECTIONS:
        start=len(parent[name]);rows=new[name]
        raw="".join(atlas_canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n"
                    for i,row in enumerate(rows)).encode("ascii")
        raws[name]=raw;collections[name]={"parent_length":start,"delta_length":len(rows),
            "target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":f"atlas-deltas/theory220/atlas/{name}.jsonl",
                      "file_sha256":hashlib.sha256(raw).hexdigest(),"record_count":len(rows)}
    p=pins["pins"]
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,
              "parent_manifest_sha256":p["atlas_manifest_sha256"],"parent_semantic_digest":p["atlas_target_digest"],
              "collections":collections,"deltas":deltas,"top_level_overlay":overlay,
              "target_semantic_digest":digest_value(target)}
    return parent,new,target,raws,manifest


def validate_atlas(parent,new,target):
    for name in COLLECTIONS:
        parent_ids={row["id"] for row in parent[name]};ids=[row["id"] for row in new[name]]
        if len(ids)!=len(set(ids)) or parent_ids.intersection(ids): raise PublicationError(f"atlas ID collision: {name}")
    node_ids={row["id"] for row in target["nodes"]}
    relation_ids=node_ids|{row["id"] for row in target["edges"]}|{row["id"] for row in target["higher_cells"]}
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in new["edges"]):
        raise PublicationError("dangling atlas edge")
    if any(item not in relation_ids for row in new["higher_cells"] for item in row["incidence"]):
        raise PublicationError("dangling higher incidence")
    if any(row["carrier"] not in node_ids for row in new["residual_signatures"]):
        raise PublicationError("dangling residual carrier")
    if target["global_counts"]!={name:len(target[name]) for name in COLLECTIONS}:
        raise PublicationError("atlas count mismatch")


def install(outputs):
    for path,data in outputs.items():
        path.parent.mkdir(parents=True,exist_ok=True)
        if path.exists() and path.read_bytes()!=data: raise PublicationError(f"immutable output differs: {path.relative_to(ROOT)}")
        if not path.exists(): path.write_bytes(data)


def synthesis_document(panel,synthesis,ranking,atlas_manifest):
    discoveries=load("theory220-discovery.json")["discoveries"]
    results="\n".join(f"{i}. **{row['title']}** — {row['statement']}" for i,row in enumerate(discoveries,1))
    successors="\n".join(f"{row['rank']}. **{row['frontier']}** — {row['why']} Guard: {row['guard']}."
                          for row in ranking["candidates"])
    counts=atlas_manifest["top_level_overlay"]["global_counts"]
    return f"""# Theory 220: Calibrated Native Receiver Halo

Theory 220 tests when an observer-level or formal construction becomes native to its intended
receiver. It combines a residual-complete Fuss/Catalan fold, finite positive annular completion,
deep obstruction barcodes, determinant completion, calibrated structural search, and exhaustive
manual adjudication. The governing rule remains **freeze evidence, not ontology**.

## Principal discoveries

{results}

## Search and adjudication

The enriched index types 148 parent nodes plus five live clients across 97 port sorts. Search
finds 777 strict, 2,344 one-axis-relaxed, and 5,978 two-axis-relaxed candidates; recursion reaches
a typed fixed point at depth four. All 81 Theory219 curated candidates, 24 deep routes, and 32
Theory220 candidates are covered by 137 typed adjudications. The perfect 12-positive/12-hostile
calibration is explicitly local to the benchmark halo.

## Global atlas

The append-only atlas now contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures.

## Successor frontier

{successors}

## Closure

Publication panel: `{panel['digest']}`. Four new Lean modules export 201 declarations; the default
build, source audit, independent reconstruction, grammar reconstruction, and atlas reconstruction pass.
"""


def build(write=False):
    pins=parent_pins();complete=completeness();lean=lean_receipt();reconstruction=independent_reconstruction(lean)
    synthesis=load("theory220-synthesis.json");ranking=ranking_packet(synthesis)
    grammar_parent,grammar_rows,grammar_raw,grammar_manifest=grammar_bundle(pins)
    if grammar_manifest["target_digest"]!=digest_value(grammar_parent+grammar_rows): raise PublicationError("grammar digest mismatch")
    if any(row["semantic_executable"] and not (ROOT/row["executor"]).exists() for row in grammar_rows):
        raise PublicationError("missing executable grammar schema")
    atlas_parent,atlas_new,atlas_target,atlas_raw,atlas_manifest=atlas_bundle(lean,synthesis,ranking,pins)
    validate_atlas(atlas_parent,atlas_new,atlas_target)
    checks={
        "parents_and_contract_pinned":valid_digest(pins),
        "twelve_phases_384_receipts":complete["phase_count"]==12 and complete["receipt_count"]==384,
        "four_formal_modules_exported":lean["summary"]["module_count"]==4,
        "Lean_build_and_axioms_clean":lean["declaration_count"]==201 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact":all(reconstruction["checks"].values()),
        "sixteen_executable_schemas":sum(row["semantic_executable"] for row in grammar_rows)==16,
        "fifteen_typed_coordinates":sum(row.get("lineage")=="theory220-coordinate" for row in atlas_new["nodes"])==15,
        "twelve_cross_chart_cells":len(atlas_new["higher_cells"])==12,
        "atlas_referential_integrity":True,
        "residual_fold_exact":reconstruction["checks"]["residual_fold_exact"],
        "nine_rank_184_bars":reconstruction["checks"]["nine_rank_184_bars"],
        "all_81_old_candidates_covered":reconstruction["checks"]["all_81_old_candidates_covered"],
        "six_successors_retained":len(ranking["candidates"])==6,
        "historical_replays_zero":complete["historical_work_replays"]==0,
        "automatic_promotions_zero":complete["automatic_promotions"]==0,
    }
    panel=finalize_panel({"schema":"Theory220-publication-panel-v1","theory":220,
                          "parent_pins_digest":pins["digest"],"completeness_digest":complete["digest"],
                          "lean_digest":lean["digest"],"reconstruction_digest":reconstruction["digest"],
                          "ranking_digest":ranking["digest"],"grammar_target_digest":grammar_manifest["target_digest"],
                          "atlas_target_digest":atlas_manifest["target_semantic_digest"],
                          "historical_work_replays":0,"automatic_promotions":0},checks)
    if panel["failures"]: raise PublicationError(f"publication panel failed: {checks}")
    outputs={ROOT/"theory220-parent-pins.json":json_bytes(pins),
             ROOT/"theory220-campaign-completeness.json":json_bytes(complete),
             ROOT/"theory220-lean-build-receipt.json":json_bytes(lean),
             ROOT/"theory220-independent-reconstruction.json":json_bytes(reconstruction),
             ROOT/"theory220-successor-ranking.json":json_bytes(ranking),
             ROOT/"theory220-closure-panel.json":json_bytes(panel),
             ROOT/"theory-220.md":synthesis_document(panel,synthesis,ranking,atlas_manifest).encode(),
             DIRECTORY/"grammar.jsonl":grammar_raw,
             DIRECTORY/"grammar-manifest.json":json_bytes(grammar_manifest),
             ATLAS_DIRECTORY/"manifest.json":json_bytes(atlas_manifest)}
    for name,raw in atlas_raw.items(): outputs[ATLAS_DIRECTORY/f"{name}.jsonl"]=raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory220/grammar-manifest.json"))!=grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory220/atlas/manifest.json"))!=atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    args=parser.parse_args();panel=build(args.write)
    print(json.dumps({"failures":panel["failures"],"checks":panel["checks"],
                      "atlas_target":panel["atlas_target_digest"]},indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
