#!/usr/bin/env python3
"""Append-only publication of Theory 237 atlas, grammar, coordinate, and halo deltas."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_campaign import PHASES
from theory237_common import (FIRST_WORK, LAST_WORK, ROOT, digest, file_digest,
                              finalize_panel, load, safe, seal, valid_digest, write_json)
from theory237_search import RULES


PARENT_GRAMMAR = "atlas-deltas/theory236/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory236/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory237"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory237"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = ("carrier, coefficient, branch, multiplicity, direction, response order, and authority retained",
          "learned score ranks only; exact verifier and manual adjudication retain authority",
          "kernel, finite, analytic, computational, source, conditional, proposal, and negative statuses separated")


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def evidence_for(work):
    match = re.search(r"\((evidence/Theory237-[^)]+\.json)\)",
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
        path = f"theory237-{name}-phase-panel.json"; panel = load(path)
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
    return seal({"schema": "Theory237-campaign-completeness-v1", "phase_panels": phases,
                 "receipts": receipts, "phase_count": len(phases), "receipt_count": len(receipts),
                 "work_range": [FIRST_WORK,LAST_WORK], "historical_work_replays": 0,
                 "automatic_promotions": 0})


def benchmark_bundle():
    parent, halo = load("benchmark-clients/manifest-v14.json"), load("theory237-halo.json")
    by_client = {}
    for row in halo["obligations"]:
        by_client.setdefault(row["client"], []).append(row)
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"]); packet = copy.deepcopy(old); packet.pop("digest", None)
        rows = by_client[entry["client_id"]]
        packet.update({"schema": "BenchmarkClientSpec-v15", "spec_version": 15,
                       "previous_packet_digest": old["digest"],
                       "campaign_state": {"campaign": "Theory237",
                           "authority": "append-only hierarchical-planner and exact-local-mathematics delta; all hard obligations remain open",
                           "bounded_advances": [r["Theory237_gain"] for r in rows],
                           "remaining_native_inputs": [r["remaining_native_input"] for r in rows],
                           "hard_discharges": [],
                           "next_exact_input": next((r["remaining_native_input"] for r in rows
                                                       if r["conditioned_status"] != "no-discharge"),
                                                      rows[0]["remaining_native_input"])}})
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory237_governance_digest": load("theory237-governance.json")["digest"],
                                  "parent_v14_manifest_digest": parent["digest"],
                                  "hierarchy_model_sha256": load("theory237-hierarchical-evaluation.json")["model"]["sha256"],
                                  "automatic_promotions": 0}
        packet = seal(packet); path = f"benchmark-clients/{entry['client_id']}-v15.json"
        packets[path] = packet
        entries.append({"client_id": entry["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 15})
    manifest = seal({"schema": "BenchmarkClientManifest-v15", "registry_version": 15,
                     "previous_manifest_path": "benchmark-clients/manifest-v14.json",
                     "previous_manifest_digest": parent["digest"], "clients": entries,
                     "policy": parent["policy"], "hard_discharge_count": 0,
                     "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first,last+1):
            rows.append({"name": f"Theory237Work{work}", "arity": 1,
                         "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                         "guards": list(GUARDS), "lane": "theory237-receipt", "status": "receipt-address",
                         "semantic_executable": False, "executor": None,
                         "residual": "receipt is not itself a proof", "evidence": evidence_for(work), "work": work})
        rows.append({"name": "Theory237Phase" + safe(name).title().replace("-", ""), "arity": 1,
                     "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
                     "guards": list(GUARDS), "lane": "theory237-phase", "status": "panel-backed",
                     "semantic_executable": False, "executor": None, "residual": "authority remains claim-local",
                     "evidence": evidence_for(last), "work": last})
    for rule in RULES:
        rows.append({"name": "T237"+rule.name, "arity": len(rule.inputs),
                     "input_sorts": list(rule.inputs), "output_sort": rule.output,
                     "guards": list(GUARDS), "lane": "theory237-construction-schema",
                     "status": rule.authority, "semantic_executable": True,
                     "executor": "apoly/theory237_search.py",
                     "residual": ", ".join(rule.residuals) or "manual theorem promotion required",
                     "evidence": "theory237-search.json", "work": LAST_WORK})
    for index,row in enumerate(rows,1):
        row["id"] = f"P{len(parent)+index}"
    raw = "".join(atlas_canonical({"ordinal":len(parent)+i,"payload":row})+"\n"
                  for i,row in enumerate(rows)).encode("ascii")
    manifest = {"format_version":2, "kind":"grammar-delta", "parent_manifest":PARENT_GRAMMAR,
                "parent_manifest_sha256":file_digest(PARENT_GRAMMAR), "parent_length":len(parent),
                "parent_target_digest":digest_value(parent), "delta_path":"atlas-deltas/theory237/grammar.jsonl",
                "delta_sha256":hashlib.sha256(raw).hexdigest(), "delta_length":len(rows),
                "target_length":len(parent)+len(rows), "target_digest":digest_value(parent+rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, labels, observer, authority, evidence, guards=()):
    source = load(evidence); typed = {"carrier":carrier,"coefficient":"Z or exact count",
                                     "coordinate_type":kind,"observer":observer,"values":values,
                                     "axes":[{"name":"component","labels":labels}]}
    return {"schema":"Theory237-coordinate-object-v1","id":identifier,"coordinate_type":kind,
            "carrier":carrier,"coefficient":"Z or exact count","values":values,"axes":typed["axes"],
            "shape":[len(values)],"normalization":"literal","observer":observer,"authority":authority,
            "guards":list(guards),"symmetry":[],"provenance":{"extractor":"Theory237TypedCoordinate/v1",
            "path":evidence,"source_digest":source["digest"]},"raw_value_hash":digest(values),
            "shape_hash":digest([len(values)]),"typed_value_hash":digest(typed),
            "semantic_hash":digest({"typed":typed,"guards":list(guards),"authority":authority})}


def coordinate_bundle():
    rows = [
        coordinate("coord-t237-trajectories", "MultiscaleTrajectoryProfile", "Theories 228 through 236 canonical trajectories", [367,1312,431,294], ["records","steps","rules","environment-valid"], "censor-preserving trajectory export", "computational", "theory237-trajectories.json", ["censored outcomes are not negative labels"]),
        coordinate("coord-t237-hierarchy", "HierarchicalPlannerProfile", "Theory236 temporal holdout", [61,179,50,51,-1], ["frontier-examples","local-rule-examples","hierarchy-recovered","flat-recovered","recovery-delta"], "four-component planner under equal checker budget", "computational-negative-mixed", "theory237-hierarchical-evaluation.json", ["negative recovery delta retained; ranking has no theorem authority"]),
        coordinate("coord-t237-state", "RichStateAdequacyProfile", "typed construction state", [10,1,2], ["state-fields","rich-verifier-accuracy","hostile-alias-fixtures"], "projection-alias audit", "finite-exact", "theory237-state-adequacy.json", ["projected optimizer is exact only on its projected graph"]),
        coordinate("coord-t237-append", "AppendPseudospectrumProfile", "R(2,4) full-digit append automaton", [4,8,2], ["matrix-order","resolvent-Frobenius-square","operator-norm-square-lower-bound"], "exact rational resolvent", "finite-exact", "theory237-mathematics.json", ["one nonnormal client; no uniform pseudospectral theorem"]),
        coordinate("coord-t237-monoid", "FiniteCommutativeMonoidDynamicsProfile", "four finite commutative monoid clients", [4,4,1], ["clients","stable-image-permutations","noncommutative-hostile-controls"], "power endomorphism and stable image", "finite-exact", "theory237-mathematics.json"),
        coordinate("coord-t237-kpi", "DerivedKPiProfile", "K(3) tensor-derived special fibre over F3", [1,1,1], ["H0-dimension","H1-dimension","Tor1-dimension"], "derived-versus-underived comparison", "algebraic-exact", "theory237-mathematics.json", ["algebraic precursor; no solid or L-eta comparison claimed"]),
        coordinate("coord-t237-u27", "CongruenceActionChainProfile", "second congruence fibre (F3)^4", [81,324,80,244], ["vertices","oriented-edges","boundary-rank","H1-dimension"], "deck-equivariant chain complex", "finite-exact", "theory237-mathematics.json", ["not an affine-flag or global-building client"]),
        coordinate("coord-t237-response", "FlatResponseLocalSystemProfile", "rank-six Pascal response local system", [6,49,1,1], ["rank","deck-pair-checks","circle-H0","circle-H1"], "Pascal translation holonomy", "finite-exact", "theory237-mathematics.json", ["not a flat connection for arbitrary EML DAGs"]),
        coordinate("coord-t237-spectral", "SpectralMultiplicityTransportProfile", "six integral-circulant coordinates and a disjoint cover", [6,3,1], ["typed-coordinate-clients","cover-degree","radius-collision-witnesses"], "multiplicity-aware spectral counting measure", "finite-exact", "theory237-mathematics.json", ["disjoint covers only"]),
        coordinate("coord-t237-work2", "NativeStrictificationLengthProfile", "six-generator strict m^4 quotient", [1,6,17,32], ["length0","length1","length2","length3"], "observer/free/native filler separation", "finite-exact", "theory237-mathematics.json"),
        coordinate("coord-t237-corpus", "PostBlindCorpusProfile", "exact, adapter, and surprise readers", [14,16,5], ["source-pins","guarded-candidates","exact-local-pilots"], "post-blind corpus intake", "source-plus-finite", "theory237-corpus.json"),
        coordinate("coord-t237-search", "RichStateSearchProfile", "Theory237 construction grammar", [431,60,491,59,57], ["inherited-rules","new-rules","total-rules","retained-candidates","complete-routes"], "hierarchical rich-state saturation", "checked-proposal", "theory237-search.json", ["scores order proposals only"]),
        coordinate("coord-t237-adjudication", "ManualAdjudicationProfile", "search candidates and retrospective planner routes", [59,53,1,2], ["candidate-decisions","route-reviews","flat-only-counterexamples","unrecovered-routes"], "manual authority firewall", "manual-scoped", "theory237-adjudication.json"),
        coordinate("coord-t237-halo", "BenchmarkHaloProfile", "four standing benchmark clients", [15,5,0], ["obligations","local-advances","hard-discharges"], "blind-first conditioned halo", "manual-advisory", "theory237-halo.json"),
        coordinate("coord-t237-lean", "FormalAuthorityProfile", "Theory237 selective Lean kernel", [42,21,0], ["declarations","theorems","unexpected-axioms"], "declaration export", "kernel-checked", "theory237-lean-build-receipt.json"),
        coordinate("coord-t237-campaign", "CampaignProfile", "Theory237 append-only ledger", [28,896,0], ["phases","works","automatic-promotions"], "campaign completeness", "protocol-exact", "theory237-campaign-ledger.json"),
    ]
    raw = "".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii")
    parent_count = load("theory236-coordinate-delta.json")["target_count"]
    meta = seal({"schema":"Theory237-coordinate-delta-v1","parent_count":parent_count,
                 "parent_delta":"theory236-coordinate-delta.jsonl","new_count":len(rows),
                 "target_count":parent_count+len(rows),"jsonl":"theory237-coordinate-delta.jsonl",
                 "jsonl_sha256":hashlib.sha256(raw).hexdigest(),"records":rows})
    return rows, raw, meta


def fibre(**updates):
    return {"carrier":"typed-complex","coefficient":"retained","grading":"retained",
            "orientation":"retained","occurrence":"retained","action":"retained",
            "observer_family":"retained","receiver":"retained","source_version":"retained",
            "residual_family":"retained","authority":"scoped","registry_version":"Theory237-v1",**updates}


def node(slug,name,status,carrier,rank=8,lineage="theory237-client",features=None):
    row={"id":"t237-"+slug,"name":name,"rank":rank,"lineage":lineage,"status":status,
         "carrier":carrier,"fiber":fibre(authority=status,receiver=slug)}
    if features is not None: row["features"]=[features]
    return row


def atlas_additions(coordinates):
    out={name:[] for name in COLLECTIONS}; nodes,edges,cells,routes,residuals=(out[n] for n in COLLECTIONS)
    nodes.append(node("theory","Theory237 rich-state hierarchical search and exact local mathematics synthesis","mixed-authority","theory237-synthesis.json",152,"theory237"))
    edges.append({"id":"t237-e-parent","source":"t236-theory","target":"t237-theory","kind":"rich-state-hierarchical-planner-extension","strength":"append-only","lossy":False,"open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":"theory237-synthesis.json"})
    clients=(("governance","pinned governance","protocol-exact","theory237-governance.json"),
             ("trajectory","censor-preserving multiscale trajectories","computational","theory237-trajectories.json"),
             ("state","rich construction state and alias theorem","finite-exact","theory237-state-adequacy.json"),
             ("hierarchy","four-component hierarchical planner","computational-negative-mixed","theory237-hierarchical-evaluation.json"),
             ("deck","frozen prospective deck","protocol-exact","theory237-prospective-deck.json"),
             ("mathematics","exact local frontier mathematics","mixed-exact","theory237-mathematics.json"),
             ("corpus","read-only corpus intake","source-audit","theory237-corpus.json"),
             ("search","rich-state hierarchical grammar search","checked-proposal","theory237-search.json"),
             ("adjudication","manual adjudication","manual-scoped","theory237-adjudication.json"),
             ("halo","benchmark halo","manual-advisory","theory237-halo.json"),
             ("formal","selective Lean kernel","kernel-checked","theory237-lean-build-receipt.json"),
             ("reconstruction","independent reconstruction","independent-review","theory237-independent-reconstruction.json"),
             ("review","authority review","independent-review","theory237-review.json"))
    for slug,name,status,carrier in clients:
        nodes.append(node("client-"+slug,name,status,carrier))
        edges.append({"id":"t237-e-client-"+slug,"source":"t237-client-"+slug,"target":"t237-theory","kind":"validated-client-of-campaign","strength":status,"lossy":False,"open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":carrier})
    for row in coordinates:
        slug=row["id"].removeprefix("coord-t237-")
        nodes.append(node("coord-"+slug,row["coordinate_type"],row["authority"],row["provenance"]["path"],9,"theory237-coordinate",row["semantic_hash"]))
        edges.append({"id":"t237-e-coord-"+slug,"source":"t237-coord-"+slug,"target":"t237-theory","kind":"typed-coordinate-of-campaign","strength":row["authority"],"lossy":False,"open_frontier":False,"reflects":True,"guards":list(GUARDS),"evidence":row["provenance"]["path"]})
    for slug,path in (("blind-report","theory237-blind-baseline.md"),("corpus-report","theory237-corpus-report.md")):
        nodes.append(node(slug,slug.replace("-"," "),"advisory",path,7,"theory237-reader",file_digest(path)))
        edges.append({"id":"t237-e-"+slug,"source":"t237-"+slug,"target":"t237-theory","kind":"reader-report-of-campaign","strength":"advisory","lossy":False,"open_frontier":True,"reflects":True,"guards":list(GUARDS),"evidence":path})
    cell_rows=(("architecture","trajectory, rich state, hierarchy, and frozen deck",["t237-client-trajectory","t237-client-state","t237-client-hierarchy","t237-client-deck"]),
               ("mathematics","pseudospectrum, monoids, derived fibre, congruence, response, spectrum, and strictification",["t237-client-mathematics"]),
               ("foundry","corpus, search, and manual adjudication",["t237-client-corpus","t237-client-search","t237-client-adjudication"]),
               ("halo","blind and conditioned benchmark/corpus",["t237-client-halo","t237-client-corpus"]),
               ("assurance","formal, reconstruction, and review",["t237-client-formal","t237-client-reconstruction","t237-client-review"]))
    for i,(slug,title,incidence) in enumerate(cell_rows):
        cells.append({"id":"t237-cell-"+slug,"name":title,"rank":20+i,"status":"guarded-cross-chart","incidence":incidence,"fiber":fibre(authority="mixed-guarded",receiver=slug)})
    cells.append({"id":"t237-cell-unified","name":"Theory237 guarded synthesis","rank":34,"status":"guarded-cross-chart","incidence":[r["id"] for r in cells],"fiber":fibre(authority="mixed-guarded",receiver="unified")})
    by_id={r["candidate_id"]:r for r in load("theory237-search.json")["retained_candidates"]}
    for i,decision in enumerate(load("theory237-adjudication.json")["candidate_adjudications"],1):
        candidate=by_id[decision["candidate_id"]]
        routes.append({"id":f"T237-ADJ-{i:03d}","role":"manual-adjudication","status":decision["decision"],"evidence":"theory237-adjudication.json","route":[decision["candidate_id"]]+candidate["rules"],"authority":candidate["authority"],"residual":decision["missing"]+decision["residuals"]})
    for i,row in enumerate(load("theory237-halo.json")["obligations"],1):
        routes.append({"id":f"T237-HALO-{i:02d}","role":"benchmark-halo","status":row["conditioned_status"],"evidence":"theory237-halo.json","route":[row["client"],row["obligation_id"]],"authority":"manual-advisory","residual":row["remaining_native_input"]})
    for rule in RULES:
        routes.append({"id":"T237-SCHEMA-"+safe(rule.name).upper(),"role":"construction-schema","status":rule.authority,"evidence":"apoly/theory237_search.py","route":[rule.name,rule.output],"authority":rule.authority,"residual":", ".join(rule.residuals) or "manual theorem promotion required"})
    for i,item in enumerate(load("theory237-synthesis.json")["successor_frontier"],1):
        routes.append({"id":f"T237-SUCCESSOR-{i:02d}","role":"ranked-successor","status":"open","evidence":"theory237-synthesis.json","route":[item],"authority":"manual-scoped","residual":item})
        residuals.append({"id":f"T237-RESIDUAL-SUCCESSOR-{i:02d}","carrier":"t237-theory","observer":"successor native debt","kernel":item,"zero_means":item+" is discharged","status":"open","guards":list(GUARDS),"fiber":fibre(authority="proposal-only")})
    for entry in load("benchmark-clients/manifest-v14.json")["clients"]:
        for obligation in load(entry["path"])["hard_obligations"]:
            residuals.append({"id":"T237-RESIDUAL-BENCHMARK-"+safe(obligation["id"]).upper(),"carrier":"t237-theory","observer":entry["client_id"],"kernel":obligation["id"],"zero_means":"standing hard obligation has a native proof","status":obligation["status"],"guards":list(GUARDS),"fiber":fibre(authority="open",receiver=entry["client_id"])})
    residuals.append({"id":"T237-RESIDUAL-PROJECTED-STATE-ALIAS","carrier":"t237-client-state","observer":"projection sufficiency","kernel":"type-set-only state aliases tangent-valid and tangent-invalid constructions","zero_means":"a proposed state quotient is Markov-sufficient on the audited grammar","status":"nonzero-exact","guards":list(GUARDS),"fiber":fibre(authority="negative-exact",receiver="hierarchy")})
    return out


def atlas_bundle(coordinates,coordinate_meta):
    parent=fast_materialize(PARENT_ATLAS); new=atlas_additions(coordinates)
    overlay={key:value for key,value in parent.items() if key not in new}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory237-response-policy-atlas/v1","work":LAST_WORK,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory237/grammar-manifest.json","halo":"halo-deltas/theory237/manifest.json","benchmark_registry":"benchmark-clients/manifest-v15.json","coordinate_registry":{"parent_count":coordinate_meta["parent_count"],"delta":coordinate_meta["jsonl"],"count":coordinate_meta["target_count"]},"global_counts":{name:len(parent[name])+len(new[name]) for name in COLLECTIONS},"new_counts":{name:len(new[name]) for name in COLLECTIONS},"global_frontiers":list(parent.get("global_frontiers",[]))+[r["id"] for r in new["residual_signatures"]],"aggregate_theorem":load("theory237-synthesis.json")["central_theorem"],"authority":"learned ranking never mutates mathematical authority; all authority tiers remain separate"})
    target=dict(overlay); target.update({name:parent[name]+new[name] for name in COLLECTIONS})
    raws,collections,deltas={},{},{}
    for name in COLLECTIONS:
        start,rows=len(parent[name]),new[name]
        raw="".join(atlas_canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows)).encode("ascii")
        raws[name]=raw; collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":f"atlas-deltas/theory237/atlas/{name}.jsonl","file_sha256":hashlib.sha256(raw).hexdigest(),"record_count":len(rows)}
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
    for path,kind in (("theory237-halo.json","packet"),("theory237-halo-computation-panel.json","packet"),("theory237-blind-baseline.md","role-report"),("theory237-corpus-report.md","role-report"),("theory237-corpus.json","packet")):
        value=load(path) if path.endswith(".json") else None
        packets.append({"path":path,"kind":kind,"sha256":file_digest(path),"digest":value.get("digest") if value else None})
    return seal({"schema":"Theory237-halo-delta-manifest-v1","campaign":"Theory237","parent_manifest":"halo-deltas/theory236/manifest.json","parent_manifest_sha256":file_digest("halo-deltas/theory236/manifest.json"),"blind_input_manifest":"benchmark-clients/manifest-v14.json","published_registry_manifest":"benchmark-clients/manifest-v15.json","blind_isolation":"logical input boundary with content pins; not process sandboxing","packet_count":len(packets),"packets":packets,"automatic_promotions":0})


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
    halo=halo_manifest(); hierarchy=load("theory237-hierarchical-evaluation.json")
    assurance=seal({"schema":"Theory237-publication-assurance-v1","Lean_digest":load("theory237-lean-build-receipt.json")["digest"],"reconstruction_digest":load("theory237-independent-reconstruction.json")["digest"],"review_digest":load("theory237-review.json")["digest"],"campaign_digest":load("theory237-campaign-ledger.json")["digest"],"checks":{"Lean_clean":not load("theory237-lean-build-receipt.json")["unexpected_axioms"],"reconstruction_green":load("theory237-independent-reconstruction-computation-panel.json")["failures"]==0,"review_green":load("theory237-review-computation-panel.json")["failures"]==0,"campaign_green":load("theory237-campaign-computation-panel.json")["failures"]==0,"negative_hierarchy_delta_retained":hierarchy["assessment"]["hierarchical-recovery-delta-versus-flat"]==-1,"prospective_deck_untouched":all(client["outcome"] is None and client["manual_decision"] is None for client in load("theory237-prospective-deck.json")["clients"])},"external_model":{"path":hierarchy["model"]["path"],"sha256":hierarchy["model"]["sha256"]},"historical_work_replays":0,"automatic_promotions":0})
    checks={"twenty_eight_phase_panels":complete["phase_count"]==28,"all_896_receipts":complete["receipt_count"]==896,
            "grammar_parent_exact":grammar_manifest["parent_length"]==len(reconstruct_grammar(PARENT_GRAMMAR)),
            "grammar_delta_984":grammar_manifest["delta_length"]==896+28+len(RULES)==984,
            "grammar_reconstructs":digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows)==grammar_manifest["target_digest"],
            "sixteen_coordinates":coordinate_meta["new_count"]==16,"coordinate_parent_339":coordinate_meta["parent_count"]==339,
            "atlas_parent_exact":atlas_manifest["parent_semantic_digest"]==digest_value(parent),"atlas_target_exact":atlas_manifest["target_semantic_digest"]==digest_value(target),
            "v15_registry":benchmark_manifest["registry_version"]==15,"all_benchmark_obligations_open":all(ob["status"]=="open" for packet in benchmark_packets.values() for ob in packet["hard_obligations"]),
            "halo_five_packets":halo["packet_count"]==5,"assurance_green":all(assurance["checks"].values()),
            "zero_replays_promotions":complete["historical_work_replays"]==complete["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory237-publication-panel-v1","theory":237,"completeness_digest":complete["digest"],"assurance_digest":assurance["digest"],"coordinate_delta_digest":coordinate_meta["digest"],"halo_manifest_digest":halo["digest"],"benchmark_manifest_digest":benchmark_manifest["digest"],"grammar_target_digest":grammar_manifest["target_digest"],"atlas_target_digest":atlas_manifest["target_semantic_digest"],"historical_work_replays":0,"automatic_promotions":0},checks)
    if panel["failures"]: raise PublicationError(f"publication checks failed: {checks}")
    outputs={ROOT/"theory237-campaign-completeness.json":json_bytes(complete),ROOT/"theory237-publication-assurance.json":json_bytes(assurance),ROOT/"theory237-coordinate-delta.json":json_bytes(coordinate_meta),ROOT/"theory237-coordinate-delta.jsonl":coordinate_raw,ROOT/"theory237-closure-panel.json":json_bytes(panel),DIRECTORY/"grammar.jsonl":grammar_raw,DIRECTORY/"grammar-manifest.json":json_bytes(grammar_manifest),ATLAS_DIRECTORY/"manifest.json":json_bytes(atlas_manifest),HALO_DIRECTORY/"manifest.json":json_bytes(halo),ROOT/"benchmark-clients/manifest-v15.json":json_bytes(benchmark_manifest),ROOT/"benchmark-clients/manifest.json":json_bytes(benchmark_manifest)}
    for path,packet in benchmark_packets.items(): outputs[ROOT/path]=json_bytes(packet)
    for name,raw in atlas_raw.items(): outputs[ATLAS_DIRECTORY/f"{name}.jsonl"]=raw
    if write:
        install(outputs,mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory237/grammar-manifest.json"))!=grammar_manifest["target_digest"]: raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory237/atlas/manifest.json"))!=atlas_manifest["target_semantic_digest"]: raise PublicationError("installed atlas reconstruction failed")
    return panel


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    args=parser.parse_args(); panel=build(args.write)
    print(json.dumps({"failures":panel["failures"],"checks":panel["checks"],"atlas_target":panel["atlas_target_digest"]},indent=2))
    raise SystemExit(bool(panel["failures"]))
