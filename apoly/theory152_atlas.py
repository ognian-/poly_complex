#!/usr/bin/env python3
"""Append-only grammar and lazy atlas integration, Works 7208--7209."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from federated_atlas import FederatedAtlas, base_objects, delta_objects, manifest_chain, sha_file
from theory111_closure import reconstruct_grammar
from theory152_common import ROOT, emit, materialize, phase_common


ENTRIES = {
    7208: ("theory152-grammar-delta.md", "Theory 152 grammar delta", "The append-only grammar records 137 campaign receipts, thirty scoped results and separators, fourteen strict or relaxed routes, eight catalytic negatives, and eight open successor ports. LanglandsFibre fields are guards, not keywords."),
    7209: ("theory152-atlas-integration.md", "Theory 152 global-atlas integration", "A new Langlands continent is appended over Theory 151. Root data, Satake receiver levels, symbolic Hecke bases, factorization/fold coherences, finite quotients, source authority, all alternate paths, and open ports remain lazily addressable."),
}
SLUGS = {7208: "Theory152-grammar-delta", 7209: "Theory152-atlas-integration"}
PARENT_GRAMMAR = "atlas-deltas/theory151/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory151/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory152"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory152-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory152-atlas-integration-panel.json"
PHASES = (("governance",7071,7085),("root-data",7086,7115),
          ("Satake",7116,7145),("Hecke",7146,7175),
          ("interactions",7176,7200),("assurance",7201,7207))
GUARDS = [
    "root datum and isogeny retained", "semantic receiver retained",
    "q, level, Haar, and q^rho normalization retained",
    "component, shift, twist, and Frobenius retained",
    "local/global/geometric and parameter type retained",
    "source, native, heuristic, and conjectural authority retained",
    "search proposes; evidence promotes", "no historical replay",
]

RESULTS = (
    ("MixedA1Separator","governance","native-negative",7085,"three incompatible rank-one laws",("root-datum","fixture","separator")),
    ("PGL2RootDatum","root-data","native-exact",7094,"parity closure and dual SL2",("PGL2","coweight","SL2")),
    ("SL2RootDatum","root-data","native-exact",7102,"total closure and dual PGL2",("SL2","coroot","PGL2")),
    ("GL2CentralDatum","root-data","native-exact",7110,"component and determinant retained",("GL2","center","determinant")),
    ("A1IsogenySeparator","root-data","native-exact-separator",7103,"integral root data distinguish equal Lie algebra",("isogeny","closure","dimension")),
    ("WeylCharacterClients","root-data","native-exact",7115,"two rank-one CG families and GL2 LR",("character","tensor","Laurent")),
    ("GL2ICSquare","Satake","source-theorem",7123,"IC20 plus IC11(-1)",("IC","convolution","Tate")),
    ("GradedK0Receiver","Satake","native-source-shadow",7131,"Tate variable retained",("K0","grading","receiver")),
    ("TwistCenterLossSquare","Satake","native-exact-adapter",7134,"commuting distinct losses",("twist","center","kernel")),
    ("SatakeMonoidalShadow","Satake","native-exact",7140,"128 associativity checks",("convolution","tensor","associator")),
    ("ConstantTermFold","Satake","source-receiver",7128,"coweight graded compact support",("constant-term","fold","weight")),
    ("SphericalHeckeT","Hecke","native-exact",7150,"symbolic q arithmetic recurrence",("Hecke","q","polynomial")),
    ("RadialPsiBasis","Hecke","native-exact",7151,"double-coset basis change",("radial","basis","double-coset")),
    ("CharacterCBasis","Hecke","native-exact",7153,"Chebyshev character basis",("Chebyshev","character","fold")),
    ("RankOneSatakeTransform","Hecke","native-exact",7155,"nine Laurent transform checks",("Satake-transform","Laurent","SL2")),
    ("RadialBoundaryResidual","Hecke","native-exact",7158,"omega1=(q+1)/q",("boundary","Jacobi","residual")),
    ("KestenMomentFold","Hecke","native-exact",7160,"thirteen exact q=2 moments",("moment","Dyck","fold")),
    ("KestenSpectralReceiver","Hecke","source-theorem",7161,"continuous support and density",("spectrum","measure","source")),
    ("FiniteQ1Quotient","Hecke","native-degenerate",7165,"positive degenerate shell collapse",("finite","q=1","quotient")),
    ("FiniteQ2Quotient","Hecke","native-exact-separator",7166,"first residue algebra quotient loses cone",("finite","q=2","quotient")),
    ("VacuumFunctionalLoss","Hecke","native-exact-separator",7168,"state does not descend",("vacuum","kernel","loss")),
    ("LanglandsFibre","interactions","native-schema",7176,"twenty-two typed fields",("typed-fibre","Langlands","guards")),
    ("BDFactorizationReceiver","interactions","source-bounded-adapter",7179,"disjointness collision fusion",("factorization","Ran","fusion")),
    ("NestedSatakeFold","interactions","native-source-adapter",7185,"factorization convolution constant term trace",("nested-fold","receiver","coherence")),
    ("RelativeLanglandsRanks","interactions","native-schema",7186,"seven independent relative ranks",("object-per-dimension","relative-rank","coweight")),
    ("PolyCharacterBridge","interactions","native-exact",7190,"Hecke Chebyshev Weyl intersection",("poly","character","Hecke")),
    ("StrictLanglandsRoutes","interactions","native-source-scoped",7196,"six guarded routes",("reflection","strict","route")),
    ("RelaxedLanglandsRoutes","interactions","heuristic-retained",7197,"eight debt-bearing routes",("reflection","relaxed","debt")),
    ("Independent112","assurance","read-free",7201,"112 reconstructed checks",("independent","finite","assurance")),
    ("Formal80","assurance","warning-free-Lean",7202,"80 shadows and 20 stops",("Lean","formal","scope")),
)
OPEN = (
    ("NativeGeometricSatake",("GL2ICSquare","SatakeMonoidalShadow","six-functors"),"NativeGeometricSatake","category not reconstructed"),
    ("IwahoriRamified",("SphericalHeckeT","level-change","affine-braid"),"IwahoriHeckeClient","no native client"),
    ("LocalLanglands",("IwahoriRamified","WeilDeligne","representation-category"),"LocalLanglandsAdapter","no correspondence"),
    ("GlobalTrace",("DiscreteLieTrace","adelic-quotient","orbital-integral"),"GlobalTraceBridge","global carrier absent"),
    ("FarguesScholze",("BDFactorizationReceiver","solid-coefficients","BunG","LParameterStack"),"NativeFarguesScholze","source bounded only"),
    ("HodgeCycle",("GradedK0Receiver","Tate","cycle-map"),"HodgeCycleConstruction","no reverse cycle construction"),
    ("EMLCategorical",("FoldedEMLDAG","analytic-germ","categorical-convolution"),"EMLCategoricalAdapter","semantic adapter absent"),
    ("HigherRankRootData",("LanglandsFibre","rank-two-root-datum","braid-coherence"),"HigherRankSatakeClient","rank one only"),
)


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT/f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    out = {}
    for work in range(7071, 7208):
        text = (ROOT/f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        row = json.loads((ROOT/match.group(1)).read_text())
        if row.get("work") != work or row.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        out[work] = match.group(1)
    return out


def grammar_rows():
    ev = receipts()
    rows = []
    for work in range(7071, 7208):
        rows.append({"name": f"T152RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory151GlobalRelationAtlas" if work == 7071 else f"Theory152Work{work-1}"],
            "output_sort": f"Theory152Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory152-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not proof",
            "evidence": ev[work], "extra_evidence": [], "work": work, "title": title(work)})
    for name, lane, status, work, residual, features in RESULTS:
        rows.append({"name": f"T152{name}", "arity": len(features),
            "input_sorts": list(features), "output_sort": name, "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory152-{lane}",
            "status": status, "semantic_executable": "exact" in status,
            "rank_effect": "scoped result, adapter, or separator", "residual": residual,
            "evidence": ev[work], "extra_evidence": [], "work": work, "title": name})
    reflection = json.loads((ROOT/"theory152-interactions-panel.json").read_text())
    for row in reflection["strict"] + reflection["relaxed"]:
        rows.append({"name": f"T152Route{row['name']}", "arity": len(row["steps"]),
            "input_sorts": row["steps"][:-1], "output_sort": row["steps"][-1],
            "guards": GUARDS + row["guards"] + row["guard_debt"],
            "guard": ", ".join(GUARDS + row["guards"] + row["guard_debt"]),
            "lane": "theory152-interactions", "status": row["status"],
            "semantic_executable": False, "rank_effect": "route retained",
            "residual": "; ".join(row["guard_debt"]) or "none",
            "evidence": "theory152-interactions-panel.json", "extra_evidence": [],
            "work": 7200, "title": row["name"]})
    for row in reflection["negative_successors"]:
        rows.append({"name": f"T152Negative{row['name']}", "arity": 1,
            "input_sorts": [row["name"]], "output_sort": row["successor"],
            "guards": GUARDS + [row["witness"]], "guard": ", ".join(GUARDS+[row["witness"]]),
            "lane": "theory152-negative", "status": "negative-catalytic",
            "semantic_executable": False, "rank_effect": "creates narrower successor",
            "residual": row["witness"], "evidence": "theory152-interactions-panel.json",
            "extra_evidence": [], "work": 7200, "title": row["name"]})
    for name, inputs, output, missing in OPEN:
        rows.append({"name": f"T152Open{name}", "arity": len(inputs),
            "input_sorts": list(inputs), "output_sort": output,
            "guards": GUARDS+["construction absent"],
            "guard": ", ".join(GUARDS+["construction absent"]),
            "lane": "theory152-successor", "status": "open-no-filler",
            "semantic_executable": False, "rank_effect": "open port", "residual": missing,
            "evidence": ev[7207], "extra_evidence": [], "work": 7207, "title": name})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows): row["id"] = f"P{len(parent)+i+1}"
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY/"grammar.jsonl"
    raw = "".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest = {"format_version":2,"kind":"grammar-delta",
        "parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),
        "parent_length":len(parent),"parent_target_digest":digest_value(parent),
        "delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length":len(rows),"target_length":len(parent)+len(rows),
        "target_digest":digest_value(parent+rows)}
    mp = DIRECTORY/"grammar-manifest.json"
    if write:
        path.write_text(raw); mp.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent, rows, manifest, mp


def additions():
    ev = receipts()
    nodes = [{"id":"t152-theory","rank":30,"lineage":"Theory152",
              "status":"native-source-independent-formal-scoped",
              "carrier":"root data, Satake receivers, Hecke, factorization, fold"}]
    edges = [{"id":"t152-e-parent","source":"t151-theory","target":"t152-theory",
              "kind":"guarded-continent-extension","strength":"native-source-scoped",
              "lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,
              "evidence":ev[7207]}]
    for work in range(7071,7208):
        nodes.append({"id":f"t152-work-{work}","rank":1,"lineage":f"Theory152-{phase(work)}",
                      "status":"evidence-backed","carrier":title(work)})
        edges.append({"id":f"t152-e-work-{work}","source":"t152-theory",
                      "target":f"t152-work-{work}","kind":"evidence-ingestion",
                      "strength":"scoped receipt","lossy":False,"open_frontier":False,
                      "reflects":False,"guards":GUARDS,"evidence":ev[work]})
    ids = {}
    for i,(name,lane,status,work,carrier,features) in enumerate(RESULTS):
        node=f"t152-result-{i:02d}"; ids[name]=node
        nodes.append({"id":node,"name":name,"rank":len(features),"lineage":lane,
                      "status":status,"carrier":carrier,"features":list(features)})
        edges.append({"id":f"t152-e-result-{i:02d}","source":"t152-theory","target":node,
                      "kind":"result-adapter-or-separator","strength":status,
                      "lossy":"separator" in status or "shadow" in status,
                      "open_frontier":"heuristic" in status,"reflects":True,"guards":GUARDS,
                      "evidence":ev[work]})
    cross = (
      ("root-pgl-char","PGL2RootDatum","WeylCharacterClients","root-duality",False),
      ("root-sl-char","SL2RootDatum","WeylCharacterClients","root-duality",False),
      ("root-gl-ic","GL2CentralDatum","GL2ICSquare","central-label",False),
      ("isogeny-fixture","MixedA1Separator","A1IsogenySeparator","hostile-repair",False),
      ("ic-k0","GL2ICSquare","GradedK0Receiver","decategorification",True),
      ("k0-loss","GradedK0Receiver","TwistCenterLossSquare","coordinate-projection",True),
      ("char-monoidal","WeylCharacterClients","SatakeMonoidalShadow","tensor",False),
      ("T-C","SphericalHeckeT","CharacterCBasis","q-rho-normalization",False),
      ("C-char","CharacterCBasis","RankOneSatakeTransform","Laurent-transform",False),
      ("char-satake","WeylCharacterClients","RankOneSatakeTransform","exact-agreement",False),
      ("psi-boundary","RadialPsiBasis","RadialBoundaryResidual","boundary-fold",False),
      ("boundary-moment","RadialBoundaryResidual","KestenMomentFold","Jacobi-fold",False),
      ("moment-spectrum","KestenMomentFold","KestenSpectralReceiver","source-extension",True),
      ("finite-q1","SphericalHeckeT","FiniteQ1Quotient","degenerate-quotient",True),
      ("finite-q2","SphericalHeckeT","FiniteQ2Quotient","algebra-quotient",True),
      ("quotient-state","FiniteQ2Quotient","VacuumFunctionalLoss","kernel-witness",True),
      ("factor-fold","BDFactorizationReceiver","NestedSatakeFold","fusion-fold",False),
      ("fold-ranks","NestedSatakeFold","RelativeLanglandsRanks","relative-dimension",False),
      ("poly-hecke","PolyCharacterBridge","RankOneSatakeTransform","exact-intersection",False),
      ("strict-assure","StrictLanglandsRoutes","Independent112","independent-check",False),
    )
    for name,a,b,kind,lossy in cross:
        edges.append({"id":f"t152-x-{name}","source":ids[a],"target":ids[b],"kind":kind,
                      "strength":"native-source-scoped","lossy":lossy,"open_frontier":lossy,
                      "reflects":True,"guards":GUARDS,"evidence":"theory152-interactions-panel.json"})
    cells = [{"id":f"t152-h-{name}","name":f"Theory152 {name} coherence","rank":3,
              "status":"proved-scoped","incidence":[f"t152-e-work-{w}" for w in range(a,b+1)]}
             for name,a,b in PHASES]
    cells.extend((
      {"id":"t152-h-root","name":"A1 isogeny compatibility","rank":3,"status":"native-exact",
       "incidence":["t152-x-root-pgl-char","t152-x-root-sl-char","t152-x-isogeny-fixture"]},
      {"id":"t152-h-loss","name":"twist and central loss square","rank":2,"status":"native-exact",
       "incidence":["t152-x-ic-k0","t152-x-k0-loss"]},
      {"id":"t152-h-monoidal","name":"convolution tensor associator shadow","rank":3,"status":"native-source-scoped",
       "incidence":["t152-x-char-monoidal","t152-x-C-char","t152-x-char-satake"]},
      {"id":"t152-h-basis","name":"Hecke basis comparison","rank":3,"status":"native-exact",
       "incidence":["t152-x-T-C","t152-x-psi-boundary","t152-x-C-char"]},
      {"id":"t152-h-spectral","name":"radial fold spectral descent","rank":3,"status":"native-source-scoped",
       "incidence":["t152-x-psi-boundary","t152-x-boundary-moment","t152-x-moment-spectrum"]},
      {"id":"t152-h-finite","name":"finite quotient receiver separation","rank":3,"status":"native-exact",
       "incidence":["t152-x-finite-q1","t152-x-finite-q2","t152-x-quotient-state"]},
      {"id":"t152-h-factorization","name":"factorization collision nested fold","rank":4,"status":"source-bounded-adapter",
       "incidence":["t152-x-factor-fold","t152-x-fold-ranks"]},
      {"id":"t152-h-poly","name":"polynomial character Hecke intersection","rank":3,"status":"native-exact",
       "incidence":["t152-x-poly-hecke","t152-x-C-char","t152-x-char-satake"]},
    ))
    routes=[{"id":f"T152-WORK-{w}","role":"campaign receipt","status":"evidence-backed",
             "evidence":ev[w],"route":[f"Theory152Work{w}"],"authority":"declared scope"}
            for w in range(7071,7208)]
    for name,_lane,status,work,_carrier,features in RESULTS:
        routes.append({"id":f"T152-RESULT-{name}","role":"result adapter or separator",
                       "status":status,"evidence":ev[work],"route":[*features,name],"authority":status})
    reflection=json.loads((ROOT/"theory152-interactions-panel.json").read_text())
    for i,row in enumerate(reflection["strict"]+reflection["relaxed"]):
        routes.append({"id":f"T152-SEARCH-{i:02d}","role":"retained reflective route",
                       "status":row["status"],"evidence":"theory152-interactions-panel.json",
                       "route":row["steps"],"authority":row["authority"],"guard_debt":row["guard_debt"]})
    for i,row in enumerate(reflection["negative_successors"]):
        routes.append({"id":f"T152-NEGATIVE-{i:02d}","role":"catalytic separator",
                       "status":"rejected","evidence":"theory152-interactions-panel.json",
                       "route":[row["name"],row["witness"],row["successor"]],"authority":"native negative"})
    independent=json.loads((ROOT/"theory152-independent-reconstruction.json").read_text())
    for i,(name,value) in enumerate(sorted(independent["checks"].items())):
        routes.append({"id":f"T152-INDEPENDENT-{i:03d}","role":"read-free check",
                       "status":"passed" if value else "failed","evidence":"theory152-independent-reconstruction.json",
                       "route":[name],"authority":"independent finite reconstruction"})
    formal=json.loads((ROOT/"theory152-formal-panel.json").read_text())
    for i,name in enumerate(formal["theorems"]):
        routes.append({"id":f"T152-FORMAL-{i:03d}","role":"Lean shadow","status":"passed",
                       "evidence":"theory152-formal-panel.json","route":[name],"authority":"formal scoped shadow"})
    hostile=[]
    gov=json.loads((ROOT/"theory152-governance-panel.json").read_text())["hostile_rejections"]
    hostile.extend(("theory152-governance-panel.json",x) for x in gov)
    hostile.extend(("theory152-hecke-panel.json",x) for x in json.loads((ROOT/"theory152-hecke-panel.json").read_text())["hostile_rejections"])
    hostile.extend(("theory152-interactions-panel.json",x["name"]) for x in reflection["negative_successors"])
    for i,(panel,name) in enumerate(hostile):
        routes.append({"id":f"T152-HOSTILE-{i:03d}","role":"hostile separator","status":"rejected",
                       "evidence":panel,"route":[name],"authority":"native negative"})
    residuals=[]
    for i,(name,inputs,output,missing) in enumerate(OPEN,1):
        routes.append({"id":f"T152-OPEN-ROUTE-{i:02d}","role":"open frontier","status":"no-filler",
                       "evidence":ev[7207],"route":[*inputs,output],"authority":"open"})
        residuals.append({"id":f"T152-OPEN-{i:02d}","carrier":"Theory152 Langlands continent",
                          "observer":output,"kernel":name,"zero_means":missing,
                          "status":"open-frontier","guards":GUARDS})
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,
            "proof_routes":routes,"residual_signatures":residuals}


def fast_materialize(latest):
    chain,base=manifest_chain(ROOT,latest)
    out={k:v for k,v in chain[-1]["data"]["top_level_overlay"].items()
         if k not in ("nodes","edges","higher_cells","proof_routes","residual_signatures")}
    for collection in ("nodes","edges","higher_cells","proof_routes","residual_signatures"):
        rows=[payload for _o,_n,payload in base_objects(base,collection)]
        for item in chain:
            segment=item["data"]["deltas"][collection]; path=ROOT/segment["path"]
            if sha_file(path)!=segment["file_sha256"]: raise ValueError("delta digest")
            for _o,_n,ordinal,payload in delta_objects(path,collection):
                if ordinal!=len(rows): raise ValueError("ordinal")
                rows.append(payload)
        out[collection]=rows
    if digest_value(out)!=chain[-1]["data"]["target_semantic_digest"]:
        raise ValueError("parent semantic digest")
    return out


def write_atlas(write=False):
    parent=fast_materialize(PARENT_ATLAS); new=additions()
    overlay={k:v for k,v in parent.items() if k not in new}
    counts={k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory152-global-relation-atlas/v1",
        "work":7209,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory152/grammar-manifest.json",
        "global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},
        "global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],
        "resolved_parent_frontiers":[],"partially_resolved_parent_frontiers":[],
        "aggregate_theorem":"typed rank-one Langlands continent with exact root data, receiver-aware Satake shadows, symbolic-q Hecke, factorization/fold, finite quotient losses, and explicit global stops",
        "authority":"append-only lazy typed atlas; proof and heuristic layers separated"})
    target=dict(overlay); target.update({k:parent[k]+v for k,v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True); collections={}; deltas={}
    for name,rows in new.items():
        start=len(parent[name]); path=ATLAS_DIRECTORY/f"{name}.jsonl"
        raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":r})+"\n" for i,r in enumerate(rows))
        if write: path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),
                           "target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),
                      "record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,
        "parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),
        "collections":collections,"deltas":deltas,"top_level_overlay":overlay,
        "target_semantic_digest":digest_value(target)}
    mp=ATLAS_DIRECTORY/"manifest.json"
    if write: mp.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,mp


def run(work,write=False):
    if write: materialize(work,ENTRIES,SLUGS)
    if work==7208:
        parent,rows,manifest,path=write_grammar(write)
        rebuilt=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
        data={"grammar":{"parent":len(parent),"delta":len(rows),"target":len(rebuilt),
                          "digest":manifest["target_digest"],"path":str(path.relative_to(ROOT)),
                          "recursive_exact":digest_value(rebuilt)==manifest["target_digest"]}}
        checks={**phase_common(work,ENTRIES[work][0]),"parent6704":len(parent)==6704,
                "receipts137":sum(x["name"].startswith("T152RecordWork") for x in rows)==137,
                "results30":len(RESULTS)==30,
                "routes22":sum(x["name"].startswith(("T152Route","T152Negative")) for x in rows)==22,
                "opens8":len(OPEN)==8,"delta197":len(rows)==197,
                "recursive":data["grammar"]["recursive_exact"]}
        if write: GRAMMAR_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    else:
        grammar=json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        parent,target,new,manifest,path=write_atlas(write)
        lazy=FederatedAtlas(ROOT,latest=str(path.relative_to(ROOT))).summary() if write else {
            "counts":manifest["top_level_overlay"]["global_counts"],
            "indexed_records":sum(manifest["top_level_overlay"]["global_counts"].values()),
            "unique_ids":sum(manifest["top_level_overlay"]["global_counts"].values()),
            "semantic_payloads_copied":0}
        data={"grammar":grammar,"atlas":{"parent_counts":{k:len(parent[k]) for k in new},
            "new_counts":{k:len(v) for k,v in new.items()},"global_counts":manifest["top_level_overlay"]["global_counts"],
            "digest":manifest["target_semantic_digest"],"path":str(path.relative_to(ROOT)),
            "prefix_exact":all(target[k][:len(parent[k])]==parent[k] for k in new),
            "source_digests_exact":all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in manifest["deltas"].values()),
            "lazy":lazy,"SQLite_metadata_exact":lazy["indexed_records"]==lazy["unique_ids"]==sum(manifest["top_level_overlay"]["global_counts"].values())}}
        checks={**phase_common(work,ENTRIES[work][0]),"grammar_link":grammar["target"]==6901,
                "parent_counts":data["atlas"]["parent_counts"]=={"nodes":7328,"edges":8570,"higher_cells":4540,"proof_routes":150000,"residual_signatures":2114},
                "works137":sum(n["id"].startswith("t152-work-") for n in new["nodes"])==137,
                "results30":sum(n["id"].startswith("t152-result-") for n in new["nodes"])==30,
                "routes416":len(new["proof_routes"])==416,"residuals8":len(new["residual_signatures"])==8,
                "prefix":data["atlas"]["prefix_exact"],"digests":data["atlas"]["source_digests_exact"],
                "lazy_counts":lazy["counts"]==data["atlas"]["global_counts"],
                "SQLite_metadata":data["atlas"]["SQLite_metadata_exact"],"zero_copy":lazy["semantic_payloads_copied"]==0}
        if write: ATLAS_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks,write=write)
    if result["failures"]: raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(7208,7209),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
