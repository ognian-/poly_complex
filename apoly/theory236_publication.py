#!/usr/bin/env python3
"""Append-only publication of Theory 236 atlas, grammar, coordinate, and halo deltas."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory236_campaign import PHASES
from theory236_common import (FIRST_WORK, LAST_WORK, ROOT, digest, file_digest,
                              finalize_panel, load, safe, seal, valid_digest, write_json)
from theory236_search import RULES


PARENT_GRAMMAR = "atlas-deltas/theory235/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory235/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory236"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory236"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = ("carrier, coefficient, branch, multiplicity, direction, response order, and authority retained",
          "learned score ranks only; exact verifier and manual adjudication retain authority",
          "kernel, finite, analytic, computational, source, conditional, proposal, and negative statuses separated")


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def evidence_for(work):
    match = re.search(r"\((evidence/Theory236-[^)]+\.json)\)",
                      (ROOT / f"work-{work}.md").read_text())
    if not match or not (ROOT / match.group(1)).is_file():
        raise PublicationError(f"missing work/evidence address {work}")
    return match.group(1)


def phase_bounds():
    for index, (name, *_rest) in enumerate(PHASES):
        first = FIRST_WORK + 32*index
        yield name, first, first+31


def completeness():
    phases, receipts = [], []
    for name, first, last in phase_bounds():
        path = f"theory236-{name}-phase-panel.json"; panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        phases.append({"phase": name, "path": path, "digest": panel["digest"],
                       "sha256": file_digest(path), "work_range": [first,last]})
        for work in range(first,last+1):
            evidence = evidence_for(work); row = load(evidence)
            if not valid_digest(row) or row["work"] != work or row["phase"] != name:
                raise PublicationError(f"receipt mismatch {work}")
            if row["panel_digest"] != panel["digest"] or not all(row["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence, "sha256": file_digest(evidence),
                             "document": row["document"]})
    return seal({"schema": "Theory236-campaign-completeness-v1", "phase_panels": phases,
                 "receipts": receipts, "phase_count": len(phases), "receipt_count": len(receipts),
                 "work_range": [FIRST_WORK,LAST_WORK], "historical_work_replays": 0,
                 "automatic_promotions": 0})


def benchmark_bundle():
    parent, halo = load("benchmark-clients/manifest-v13.json"), load("theory236-halo.json")
    by_client = {}
    for row in halo["obligations"]:
        by_client.setdefault(row["client"], []).append(row)
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"]); packet = copy.deepcopy(old); packet.pop("digest", None)
        rows = by_client[entry["client_id"]]
        packet.update({"schema": "BenchmarkClientSpec-v14", "spec_version": 14,
                       "previous_packet_digest": old["digest"],
                       "campaign_state": {"campaign": "Theory236",
                           "authority": "append-only response-arithmetic and shadow-policy delta; all hard obligations remain open",
                           "bounded_advances": [r["Theory236_gain"] for r in rows],
                           "remaining_native_inputs": [r["remaining_native_input"] for r in rows],
                           "hard_discharges": [],
                           "next_exact_input": next((r["remaining_native_input"] for r in rows
                                                       if r["conditioned_status"] != "no-discharge"),
                                                      rows[0]["remaining_native_input"])}})
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory236_governance_digest": load("theory236-governance.json")["digest"],
                                  "parent_v13_manifest_digest": parent["digest"],
                                  "policy_model_sha256": load("theory236-trajectory-policy.json")["training"]["model_sha256"],
                                  "automatic_promotions": 0}
        packet = seal(packet); path = f"benchmark-clients/{entry['client_id']}-v14.json"
        packets[path] = packet
        entries.append({"client_id": entry["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 14})
    manifest = seal({"schema": "BenchmarkClientManifest-v14", "registry_version": 14,
                     "previous_manifest_path": "benchmark-clients/manifest-v13.json",
                     "previous_manifest_digest": parent["digest"], "clients": entries,
                     "policy": parent["policy"], "hard_discharge_count": 0,
                     "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first,last+1):
            rows.append({"name": f"Theory236Work{work}", "arity": 1,
                         "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                         "guards": list(GUARDS), "lane": "theory236-receipt", "status": "receipt-address",
                         "semantic_executable": False, "executor": None,
                         "residual": "receipt is not itself a proof", "evidence": evidence_for(work), "work": work})
        rows.append({"name": "Theory236Phase" + safe(name).title().replace("-", ""), "arity": 1,
                     "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
                     "guards": list(GUARDS), "lane": "theory236-phase", "status": "panel-backed",
                     "semantic_executable": False, "executor": None, "residual": "authority remains claim-local",
                     "evidence": evidence_for(last), "work": last})
    for rule in RULES:
        rows.append({"name": "T236"+rule.name, "arity": len(rule.inputs),
                     "input_sorts": list(rule.inputs), "output_sort": rule.output,
                     "guards": list(GUARDS), "lane": "theory236-construction-schema",
                     "status": rule.authority, "semantic_executable": True,
                     "executor": "apoly/theory236_search.py",
                     "residual": ", ".join(rule.residuals) or "manual theorem promotion required",
                     "evidence": "theory236-search.json", "work": LAST_WORK})
    for index,row in enumerate(rows,1):
        row["id"] = f"P{len(parent)+index}"
    raw = "".join(atlas_canonical({"ordinal":len(parent)+i,"payload":row})+"\n"
                  for i,row in enumerate(rows)).encode("ascii")
    manifest = {"format_version":2, "kind":"grammar-delta", "parent_manifest":PARENT_GRAMMAR,
                "parent_manifest_sha256":file_digest(PARENT_GRAMMAR), "parent_length":len(parent),
                "parent_target_digest":digest_value(parent), "delta_path":"atlas-deltas/theory236/grammar.jsonl",
                "delta_sha256":hashlib.sha256(raw).hexdigest(), "delta_length":len(rows),
                "target_length":len(parent)+len(rows), "target_digest":digest_value(parent+rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, labels, observer, authority, evidence, guards=()):
    source = load(evidence); typed = {"carrier":carrier,"coefficient":"Z or exact count",
                                     "coordinate_type":kind,"observer":observer,"values":values,
                                     "axes":[{"name":"component","labels":labels}]}
    return {"schema":"Theory236-coordinate-object-v1","id":identifier,"coordinate_type":kind,
            "carrier":carrier,"coefficient":"Z or exact count","values":values,"axes":typed["axes"],
            "shape":[len(values)],"normalization":"literal","observer":observer,"authority":authority,
            "guards":list(guards),"symmetry":[],"provenance":{"extractor":"Theory236TypedCoordinate/v1",
            "path":evidence,"source_digest":source["digest"]},"raw_value_hash":digest(values),
            "shape_hash":digest([len(values)]),"typed_value_hash":digest(typed),
            "semantic_hash":digest({"typed":typed,"guards":list(guards),"authority":authority})}


def coordinate_bundle():
    rows = [
        coordinate("coord-t236-response", "HigherDeckResponseProfile", "order-eight exponent-response jet", [8,9,7], ["order","dimension","sheet-clients"], "Pascal deck representation", "finite-exact", "theory236-response.json"),
        coordinate("coord-t236-eml-dag", "FoldedEMLDAGProfile", "nested EML finite Taylor jet", [6,0], ["jet-order","shared-unfolded-error"], "sharing fold", "analytic-finite", "theory236-response.json"),
        coordinate("coord-t236-aks", "BoundedAKSProfile", "integers 2 through 200", [199,0,3], ["clients","mismatches","one-fold-passers"], "guard-complete bounded AKS", "finite-exact", "theory236-arithmetic.json"),
        coordinate("coord-t236-monoid", "MonoidZeroProfile", "residue monoids through 200", [199,4,2], ["clients","idempotents-mod15","nontrivial-mod15"], "CRT idempotents", "finite-exact", "theory236-arithmetic.json"),
        coordinate("coord-t236-power", "PowerOrbitProfile", "residue power maps", [22673,80,8], ["clients","modulus-bound","exponent-bound"], "tail-period and support idempotent", "finite-exact", "theory236-arithmetic.json"),
        coordinate("coord-t236-append", "DirectedAppendProfile", "full-digit residue automata", [869,126,4641,810], ["graph-clients","characteristic-clients","reversibility-clients","nonreversible"], "Fourier functional graph", "finite-exact", "theory236-dynamics.json"),
        coordinate("coord-t236-syndrome", "QuotientEntropyProfile", "binary syndrome quotient walks", [2,5,0,2], ["kernel-size","hidden-increments","zero-loss-numerator","two-fifths-numerator"], "static/dynamic response", "finite-exact", "theory236-dynamics.json"),
        coordinate("coord-t236-u27", "CongruenceFibreProfile", "U(Z/27) to U(Z/9)", [531441,6561,81], ["source","target","fibre"], "second congruence stage", "finite-exact", "theory236-dynamics.json"),
        coordinate("coord-t236-cyclotomic", "CyclotomicValuationProfile", "Phi_n(2), 2<=n<=120", [119,11,1], ["clients","factor-from-341","hostile-n15"], "two-adic valuation", "finite-exact", "theory236-arithmetic.json", ["not an efficient factorization algorithm"]),
        coordinate("coord-t236-circulant", "SpectralCountingProfile", "six integral-circulant orders", [6,168,1], ["orders","divisor-subsets","radius-collision"], "multiplicity-aware spectrum", "finite-exact", "theory236-corpus.json"),
        coordinate("coord-t236-cdga", "StrictCDGALengthProfile", "six-generator m^4 quotient", [1,6,17,32], ["length0","length1","length2","length3"], "native strictification", "finite-exact", "theory236-corpus.json"),
        coordinate("coord-t236-tangent", "PolicyTangentResidualProfile", "four-coordinate equality chart", [2,0], ["hostile-normal-square","valid-residual"], "typed tangent gate", "finite-exact", "theory236-corpus.json"),
        coordinate("coord-t236-semidirect", "ObserverTransferProfile", "direct versus dihedral law fixtures", [2,1], ["preserved-clients","hostile-failures"], "difference multiset", "finite-exact", "theory236-corpus.json"),
        coordinate("coord-t236-trajectories", "TrajectoryDatasetProfile", "Theories 228-235", [306,1108,368,241,65], ["records","steps","rules","valid-records","invalid-preserved"], "canonical exporter", "computational", "theory236-trajectories.json"),
        coordinate("coord-t236-policy", "TrajectoryPolicyProfile", "Theory235 temporal holdout", [208,163,181,106,106,8,2], ["examples","baseline-top5","learned-top5","baseline-top1","learned-top1","oracle-clients","max-regret"], "structural reranker", "computational", "theory236-trajectory-policy.json", ["ranking only; no authority"]),
        coordinate("coord-t236-search", "RecursiveSearchProfile", "Theory236 grammar", [479,63,542,61,18], ["inherited","new","total","candidates","hostiles"], "policy-ranked saturation", "checked-proposal", "theory236-search.json"),
        coordinate("coord-t236-adjudication", "CandidateDecisionProfile", "search and literature portfolio", [61,12,45,16,28], ["search","literature","admitted-search","retained-search","false-identifications"], "manual adjudication", "manual-scoped", "theory236-adjudication.json"),
        coordinate("coord-t236-halo", "BenchmarkHaloProfile", "four standing benchmark clients", [15,6,0], ["obligations","structural-advances","hard-discharges"], "blind-first halo", "manual-advisory", "theory236-halo.json"),
        coordinate("coord-t236-lean", "FormalAuthorityProfile", "Theory236 Lean kernel", [87,41,0], ["declarations","theorems","unexpected-axioms"], "declaration export", "kernel-checked", "theory236-lean-build-receipt.json"),
        coordinate("coord-t236-campaign", "CampaignProfile", "Theory236 append-only ledger", [24,768,0], ["phases","works","automatic-promotions"], "campaign completeness", "protocol-exact", "theory236-campaign-ledger.json"),
    ]
    raw = "".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii")
    parent_count = load("theory235-coordinate-delta.json")["target_count"]
    meta = seal({"schema":"Theory236-coordinate-delta-v1","parent_count":parent_count,
                 "parent_delta":"theory235-coordinate-delta.jsonl","new_count":len(rows),
                 "target_count":parent_count+len(rows),"jsonl":"theory236-coordinate-delta.jsonl",
                 "jsonl_sha256":hashlib.sha256(raw).hexdigest(),"records":rows})
    return rows, raw, meta


def fibre(**updates):
    return {"carrier":"typed-complex","coefficient":"retained","grading":"retained",
            "orientation":"retained","occurrence":"retained","action":"retained",
            "observer_family":"retained","receiver":"retained","source_version":"retained",
            "residual_family":"retained","authority":"scoped","registry_version":"Theory236-v1",**updates}


def node(slug,name,status,carrier,rank=8,lineage="theory236-client",features=None):
    row={"id":"t236-"+slug,"name":name,"rank":rank,"lineage":lineage,"status":status,
         "carrier":carrier,"fiber":fibre(authority=status,receiver=slug)}
    if features is not None: row["features"]=[features]
    return row


def atlas_additions(coordinates):
    out={name:[] for name in COLLECTIONS}; nodes,edges,cells,routes,residuals=(out[n] for n in COLLECTIONS)
    nodes.append(node("theory","Theory236 verifier-constrained response arithmetic synthesis","mixed-authority","theory236-synthesis.json",151,"theory236"))
    edges.append({"id":"t236-e-parent","source":"t235-theory","target":"t236-theory","kind":"response-arithmetic-policy-extension","strength":"append-only","lossy":False,"open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":"theory236-synthesis.json"})
    clients=(("governance","pinned governance","protocol-exact","theory236-governance.json"),
             ("response","higher response and EML DAG","mixed-exact","theory236-response.json"),
             ("arithmetic","AKS and monoid arithmetic","finite-exact","theory236-arithmetic.json"),
             ("dynamics","directed and entropy dynamics","finite-exact","theory236-dynamics.json"),
             ("trajectory","canonical trajectories","computational","theory236-trajectories.json"),
             ("policy","shadow trajectory policy","computational","theory236-trajectory-policy.json"),
             ("corpus","read-only corpus intake","source-audit","theory236-corpus.json"),
             ("search","recursive search","checked-proposal","theory236-search.json"),
             ("adjudication","manual adjudication","manual-scoped","theory236-adjudication.json"),
             ("halo","benchmark halo","manual-advisory","theory236-halo.json"),
             ("formal","selective Lean kernel","kernel-checked","theory236-lean-build-receipt.json"),
             ("reconstruction","independent reconstruction","independent-review","theory236-independent-reconstruction.json"),
             ("review","authority review","independent-review","theory236-review.json"))
    for slug,name,status,carrier in clients:
        nodes.append(node("client-"+slug,name,status,carrier))
        edges.append({"id":"t236-e-client-"+slug,"source":"t236-client-"+slug,"target":"t236-theory","kind":"validated-client-of-campaign","strength":status,"lossy":False,"open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":carrier})
    for row in coordinates:
        slug=row["id"].removeprefix("coord-t236-")
        nodes.append(node("coord-"+slug,row["coordinate_type"],row["authority"],row["provenance"]["path"],9,"theory236-coordinate",row["semantic_hash"]))
        edges.append({"id":"t236-e-coord-"+slug,"source":"t236-coord-"+slug,"target":"t236-theory","kind":"typed-coordinate-of-campaign","strength":row["authority"],"lossy":False,"open_frontier":False,"reflects":True,"guards":list(GUARDS),"evidence":row["provenance"]["path"]})
    for slug,path in (("blind-report","theory236-blind-baseline.md"),("corpus-report","theory236-corpus-report.md")):
        nodes.append(node(slug,slug.replace("-"," "),"advisory",path,7,"theory236-reader",file_digest(path)))
        edges.append({"id":"t236-e-"+slug,"source":"t236-"+slug,"target":"t236-theory","kind":"reader-report-of-campaign","strength":"advisory","lossy":False,"open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":path})
    cell_rows=(("response","higher jets and folded EML",["t236-client-response"]),
               ("arithmetic","AKS, monoid, and cyclotomic observers",["t236-client-arithmetic","t236-client-corpus"]),
               ("dynamics","Fourier, entropy, and congruence responses",["t236-client-dynamics"]),
               ("policy","trajectory export, reranking, exact oracle, and tangent gate",["t236-client-trajectory","t236-client-policy","t236-client-corpus"]),
               ("foundry","search plus manual adjudication",["t236-client-search","t236-client-adjudication"]),
               ("halo","blind and conditioned benchmark/corpus",["t236-client-halo","t236-client-corpus"]),
               ("assurance","formal, reconstruction, and review",["t236-client-formal","t236-client-reconstruction","t236-client-review"]))
    for i,(slug,title,incidence) in enumerate(cell_rows):
        cells.append({"id":"t236-cell-"+slug,"name":title,"rank":20+i,"status":"guarded-cross-chart","incidence":incidence,"fiber":fibre(authority="mixed-guarded",receiver=slug)})
    cells.append({"id":"t236-cell-unified","name":"Theory236 guarded synthesis","rank":34,"status":"guarded-cross-chart","incidence":[r["id"] for r in cells],"fiber":fibre(authority="mixed-guarded",receiver="unified")})
    by_id={r["candidate_id"]:r for r in load("theory236-search.json")["retained_candidates"]}
    for i,decision in enumerate(load("theory236-adjudication.json")["decisions"],1):
        candidate=by_id[decision["candidate_id"]]
        routes.append({"id":f"T236-ADJ-{i:03d}","role":"manual-adjudication","status":decision["decision"],"evidence":"theory236-adjudication.json","route":[decision["candidate_id"]]+candidate["rules"],"authority":candidate["authority"],"residual":decision["missing"]+decision["residuals"]})
    for i,row in enumerate(load("theory236-halo.json")["obligations"],1):
        routes.append({"id":f"T236-HALO-{i:02d}","role":"benchmark-halo","status":row["conditioned_status"],"evidence":"theory236-halo.json","route":[row["client"],row["obligation_id"]],"authority":"manual-advisory","residual":row["remaining_native_input"]})
    for rule in RULES:
        routes.append({"id":"T236-SCHEMA-"+safe(rule.name).upper(),"role":"construction-schema","status":rule.authority,"evidence":"apoly/theory236_search.py","route":[rule.name,rule.output],"authority":rule.authority,"residual":", ".join(rule.residuals) or "manual theorem promotion required"})
    for i,item in enumerate(load("theory236-synthesis.json")["successor_frontier"],1):
        routes.append({"id":f"T236-SUCCESSOR-{i:02d}","role":"ranked-successor","status":"open","evidence":"theory236-synthesis.json","route":[item],"authority":"manual-scoped","residual":item})
        residuals.append({"id":f"T236-RESIDUAL-SUCCESSOR-{i:02d}","carrier":"t236-theory","observer":"successor native debt","kernel":item,"zero_means":item+" is discharged","status":"open","guards":list(GUARDS),"fiber":fibre(authority="proposal-only")})
    for entry in load("benchmark-clients/manifest-v13.json")["clients"]:
        for obligation in load(entry["path"])["hard_obligations"]:
            residuals.append({"id":"T236-RESIDUAL-BENCHMARK-"+safe(obligation["id"]).upper(),"carrier":"t236-theory","observer":entry["client_id"],"kernel":obligation["id"],"zero_means":"standing hard obligation has a native proof","status":obligation["status"],"guards":list(GUARDS),"fiber":fibre(authority="open",receiver=entry["client_id"])})
    return out


def atlas_bundle(coordinates,coordinate_meta):
    parent=fast_materialize(PARENT_ATLAS); new=atlas_additions(coordinates)
    overlay={key:value for key,value in parent.items() if key not in new}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory236-response-policy-atlas/v1","work":LAST_WORK,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory236/grammar-manifest.json","halo":"halo-deltas/theory236/manifest.json","benchmark_registry":"benchmark-clients/manifest-v14.json","coordinate_registry":{"parent_count":coordinate_meta["parent_count"],"delta":coordinate_meta["jsonl"],"count":coordinate_meta["target_count"]},"global_counts":{name:len(parent[name])+len(new[name]) for name in COLLECTIONS},"new_counts":{name:len(new[name]) for name in COLLECTIONS},"global_frontiers":list(parent.get("global_frontiers",[]))+[r["id"] for r in new["residual_signatures"]],"aggregate_theorem":load("theory236-synthesis.json")["central_theorem"],"authority":"learned ranking never mutates mathematical authority; all authority tiers remain separate"})
    target=dict(overlay); target.update({name:parent[name]+new[name] for name in COLLECTIONS})
    raws,collections,deltas={},{},{}
    for name in COLLECTIONS:
        start,rows=len(parent[name]),new[name]
        raw="".join(atlas_canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows)).encode("ascii")
        raws[name]=raw; collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":f"atlas-deltas/theory236/atlas/{name}.jsonl","file_sha256":hashlib.sha256(raw).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":file_digest(PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    return parent,new,target,raws,manifest


def validate_atlas(parent,new,target):
    for name in COLLECTIONS:
        ids=[r["id"] for r in new[name]]
        if len(ids)!=len(set(ids)) or set(ids).intersection(r["id"] for r in parent[name]): raise PublicationError(f"atlas ID collision {name}")
    node_ids={r["id"] for r in target["nodes"]}
    for row in new["edges"]:
        if row["source"] not in node_ids or row["target"] not in node_ids: raise PublicationError(f"missing endpoint {row['id']}")
    relation_ids=node_ids|{r["id"] for r in target["edges"]}|{r["id"] for r in target["higher_cells"]}
    for row in new["higher_cells"]:
        if any(value not in relation_ids for value in row.get("incidence",[])): raise PublicationError(f"missing incidence {row['id']}")


def halo_manifest():
    packets=[]
    for path,kind in (("theory236-halo.json","packet"),("theory236-halo-computation-panel.json","packet"),("theory236-blind-baseline.md","role-report"),("theory236-corpus-report.md","role-report"),("theory236-corpus.json","packet")):
        value=load(path) if path.endswith(".json") else None
        packets.append({"path":path,"kind":kind,"sha256":file_digest(path),"digest":value.get("digest") if value else None})
    return seal({"schema":"Theory236-halo-delta-manifest-v1","campaign":"Theory236","parent_manifest":"halo-deltas/theory235/manifest.json","parent_manifest_sha256":file_digest("halo-deltas/theory235/manifest.json"),"blind_input_manifest":"benchmark-clients/manifest-v13.json","published_registry_manifest":"benchmark-clients/manifest-v14.json","blind_isolation":"logical input boundary with content pins; not process sandboxing","packet_count":len(packets),"packets":packets,"automatic_promotions":0})


def install(outputs,mutable=()):
    mutable=set(mutable)
    for path,raw in outputs.items():
        path.parent.mkdir(parents=True,exist_ok=True); relative=str(path.relative_to(ROOT))
        if path.exists() and relative not in mutable and path.read_bytes()!=raw: raise PublicationError(f"append-only output differs: {relative}")
        path.write_bytes(raw)


def build(write=False):
    complete=completeness(); benchmark_packets,benchmark_manifest=benchmark_bundle()
    grammar_rows,grammar_raw,grammar_manifest=grammar_bundle(); coordinates,coordinate_raw,coordinate_meta=coordinate_bundle()
    parent,new,target,atlas_raw,atlas_manifest=atlas_bundle(coordinates,coordinate_meta); validate_atlas(parent,new,target)
    halo=halo_manifest(); replay=load("theory236-replay.json")
    assurance=seal({"schema":"Theory236-publication-assurance-v1","Lean_digest":load("theory236-lean-build-receipt.json")["digest"],"reconstruction_digest":load("theory236-independent-reconstruction.json")["digest"],"review_digest":load("theory236-review.json")["digest"],"replay_digest":replay["digest"],"checks":{"Lean_clean":not load("theory236-lean-build-receipt.json")["unexpected_axioms"],"reconstruction_green":load("theory236-reconstruction-computation-panel.json")["failures"]==0,"review_green":load("theory236-review-computation-panel.json")["failures"]==0,"replay_green":load("theory236-replay-computation-panel.json")["failures"]==0},"external_model":{"path":load("theory236-trajectory-policy.json")["training"]["external_path"],"sha256":load("theory236-trajectory-policy.json")["training"]["model_sha256"]},"historical_work_replays":0,"automatic_promotions":0})
    checks={"twenty_four_phase_panels":complete["phase_count"]==24,"all_768_receipts":complete["receipt_count"]==768,
            "grammar_parent_exact":grammar_manifest["parent_length"]==len(reconstruct_grammar(PARENT_GRAMMAR)),
            "grammar_delta_855":grammar_manifest["delta_length"]==768+24+len(RULES)==855,
            "grammar_reconstructs":digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows)==grammar_manifest["target_digest"],
            "twenty_coordinates":coordinate_meta["new_count"]==20,"coordinate_parent_319":coordinate_meta["parent_count"]==319,
            "atlas_parent_exact":atlas_manifest["parent_semantic_digest"]==digest_value(parent),"atlas_target_exact":atlas_manifest["target_semantic_digest"]==digest_value(target),
            "v14_registry":benchmark_manifest["registry_version"]==14,"all_benchmark_obligations_open":all(ob["status"]=="open" for packet in benchmark_packets.values() for ob in packet["hard_obligations"]),
            "halo_five_packets":halo["packet_count"]==5,"assurance_green":all(assurance["checks"].values()),
            "zero_replays_promotions":complete["historical_work_replays"]==complete["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory236-publication-panel-v1","theory":236,"completeness_digest":complete["digest"],"assurance_digest":assurance["digest"],"coordinate_delta_digest":coordinate_meta["digest"],"halo_manifest_digest":halo["digest"],"benchmark_manifest_digest":benchmark_manifest["digest"],"grammar_target_digest":grammar_manifest["target_digest"],"atlas_target_digest":atlas_manifest["target_semantic_digest"],"historical_work_replays":0,"automatic_promotions":0},checks)
    if panel["failures"]: raise PublicationError(f"publication checks failed: {checks}")
    outputs={ROOT/"theory236-campaign-completeness.json":json_bytes(complete),ROOT/"theory236-publication-assurance.json":json_bytes(assurance),ROOT/"theory236-coordinate-delta.json":json_bytes(coordinate_meta),ROOT/"theory236-coordinate-delta.jsonl":coordinate_raw,ROOT/"theory236-closure-panel.json":json_bytes(panel),DIRECTORY/"grammar.jsonl":grammar_raw,DIRECTORY/"grammar-manifest.json":json_bytes(grammar_manifest),ATLAS_DIRECTORY/"manifest.json":json_bytes(atlas_manifest),HALO_DIRECTORY/"manifest.json":json_bytes(halo),ROOT/"benchmark-clients/manifest-v14.json":json_bytes(benchmark_manifest),ROOT/"benchmark-clients/manifest.json":json_bytes(benchmark_manifest)}
    for path,packet in benchmark_packets.items(): outputs[ROOT/path]=json_bytes(packet)
    for name,raw in atlas_raw.items(): outputs[ATLAS_DIRECTORY/f"{name}.jsonl"]=raw
    if write:
        install(outputs,mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory236/grammar-manifest.json"))!=grammar_manifest["target_digest"]: raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory236/atlas/manifest.json"))!=atlas_manifest["target_semantic_digest"]: raise PublicationError("installed atlas reconstruction failed")
    return panel


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    args=parser.parse_args(); panel=build(args.write)
    print(json.dumps({"failures":panel["failures"],"checks":panel["checks"],"atlas_target":panel["atlas_target_digest"]},indent=2))
    raise SystemExit(bool(panel["failures"]))
