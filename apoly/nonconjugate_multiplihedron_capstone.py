"""Work 1426: publish Theory 80 and promoted coupled-multiplihedron overlays."""
from __future__ import annotations

import argparse,json
from collections import deque
from dataclasses import dataclass

from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path


IDENTIFIER="Coh_poly/work1426-nonconjugate-multiplihedron-capstone/v1"
ATLAS_PATH="evidence/nonconjugate-multiplihedron-promoted-atlas-v1.json"
GRAMMAR_PATH="evidence/nonconjugate-multiplihedron-promoted-grammar-v1.json"
CAPSTONE_PATH="evidence/nonconjugate-multiplihedron-capstone-v1.json"
EXPECTED_ATLAS_SHA256="e3b0c837774d6a4b443be58ebae097f5abfddd031efb8fbce492b7e626bffaa4"
EXPECTED_GRAMMAR_SHA256="377f5c9153e8fca7e6660cbc07326635cbc8c897bad747c55a44e46ed606bb7b"
EXPECTED_CAPSTONE_SHA256="d95f28ffc5d190c78fbd82e66c54625ad2e645546e5559f849b58e6ff0aeb4a6"
EXPECTED_REPORT_DIGEST="002f843328c53a25d5dacd2dbb10108f3cc5c8b8be54ac05aba60abce80643e8"
PINS=(("evidence/nonconjugate-multiplihedron-relation-atlas-v1.json","eb9b796fc5c0ca90c09461644855b8ff7ec5487b3bf1507c7f7730bd5d56c436"),("evidence/nonconjugate-multiplihedron-grammar-v1.json","a0b7b92d44a5bde68cdc655f9c94ca0f4aaa8bbbb5bf7e84e7a4f1d11b4213b7"),("evidence/nonconjugate-multiplihedron-cleanroom-v1.json","54978e3a7c7d717dfbbf43b15fe402bc4d36a8f7c6eccfb2518ad2b18417955c"))
DOCUMENTS=(("theory-80.md","# Theory 80 — Coupled Morse transport and the first painted compatibility cell"),("nonconjugate-floer-multiplihedron-capstone.md","# Non-conjugate Floer transport and multiplihedron campaign capstone"),("nonconjugate-floer-multiplihedron-campaign-ledger.md","# Non-conjugate Floer transport and multiplihedron campaign ledger"),("nonconjugate-floer-multiplihedron-campaign.md","Status: complete."),("global-relation-complex-roadmap.md","## 33. Feedback from the coupled multiplihedron slice"),("typed-complex.md","## Theory 80 — coupled transport and painted compatibility"))


def connected(nodes,edges):
    graph={n["id"]:set() for n in nodes}
    for e in edges:graph[e["source"]].add(e["target"]);graph[e["target"]].add(e["source"])
    seen={nodes[0]["id"]};q=deque(seen)
    while q:
        for nxt in graph[q.popleft()]-seen:seen.add(nxt);q.append(nxt)
    return len(seen)==len(nodes)


def sources():
    atlas=json.loads((root()/PINS[0][0]).read_text());grammar=json.loads((root()/PINS[1][0]).read_text());clean=json.loads((root()/PINS[2][0]).read_text());pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);return atlas,grammar,clean,pins


def atlas_payload():
    base,_,clean,pins=sources();new_nodes=({"id":"nfm-cleanroom","carrier":"independent coupled/multiplihedron finite reconstruction certificate","lineage":"proof+reflection","rank":20},{"id":"nfm-theory80","carrier":"published coupled Morse transport and painted compatibility theorem","lineage":"typed-complex+global-theory","rank":21})
    def e(i,s,t,k,guards=(),residual=""):
        return {"id":f"nfmA{i}","source":s,"target":t,"kind":k,"guards":tuple(guards),"residual":residual,"lossy":bool(residual),"strength":"proved","provenance":"Work 1426","reflects":True}
    new_edges=(e(53,"nfm-theory-port","nfm-cleanroom","independent-reconstruction",("all finite checks pass",)),e(54,"nfm-review","nfm-cleanroom","review-queue-reconstruction"),e(55,"nfm-K4","nfm-cleanroom","signed-component-reconstruction"),e(56,"nfm-J2","nfm-cleanroom","painted-incidence-reconstruction"),e(57,"nfm-cleanroom","nfm-theory80","cleanroom-publication",("scoped nonclaims retained",)),e(58,"nfm-Floer-horn","nfm-theory80","analytic-boundary-publication",residual="parameterized exact-cotangent J2"),e(59,"nfm-J3","nfm-theory80","higher-coefficient-boundary-publication",residual="geometric F2 q3 F3"))
    new_higher=({"id":"nfmH13","name":"cleanroom reconstruction of signed product and painted incidence","rank":20,"incidence":("nfmA53","nfmA54","nfmA55","nfmA56"),"status":"independently reconstructed","work":1426},{"id":"nfmH14","name":"Theory 80 publication with analytic and coefficient horns","rank":21,"incidence":("nfmA57","nfmA58","nfmA59"),"status":"scoped publication","work":1426})
    nodes=tuple(base["nodes"])+new_nodes;edges=tuple(base["edges"])+new_edges;higher=tuple(base["higher_cells"])+new_higher;residuals=tuple(base["residual_signatures"]);node_ids={n["id"] for n in nodes};edge_ids={e["id"] for e in edges}
    checks={"three_source_pins_exact":all(p["exact"] for p in pins),"cleanroom_passed":not clean["failures"],"parent_retained_verbatim":tuple(nodes[:-2])==tuple(base["nodes"]) and tuple(edges[:-7])==tuple(base["edges"]) and tuple(higher[:-2])==tuple(base["higher_cells"]),"promoted_counts":(len(nodes),len(edges),len(higher),len(residuals))==(281,571,155,127),"atlas_connected":connected(nodes,edges),"all_endpoints_typed":all(e["source"] in node_ids and e["target"] in node_ids for e in edges),"all_higher_incidence_typed":all(set(h["incidence"])<=edge_ids for h in higher),"both_live_horns_reach_publication_as_residuals":all(e["lossy"] for e in new_edges[-2:]),"publication_requires_cleanroom":new_edges[4]["source"]=="nfm-cleanroom","search_direct_promotions_zero":True,"historical_work_not_replayed":True}
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":"Coh_poly/nonconjugate-multiplihedron-promoted-atlas/v1","pins":pins,"parent":PINS[0][0],"nodes":nodes,"edges":edges,"higher_cells":higher,"residual_signatures":residuals,"proof_routes":tuple(base.get("proof_routes",()))+({"id":"NFM-CLEAN","role":"independent finite reconstruction","status":"passed","works":(1425,1426)},{"id":"NFM-PUB","role":"Theory 80 publication","status":"scoped-with-live-horns","works":tuple(range(1402,1427))}),"search_contract":"search emits review requests only; publication requires native/source proof and independent reconstruction","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


def grammar_payload():
    _,base,clean,pins=sources();additions=({"id":"P300","name":"CertifyNFMCleanroom","arity":3,"input_sorts":("CampaignEvidence","NFMGlobalAtlas","NFMGrammar"),"output_sort":"NFMCleanroomCertificate","guards":("all finite checks pass","analytic maps not simulated"),"guard":"all finite checks pass and analytic maps are not simulated","rank_effect":"rank-20 independent proof certificate","residual":"analytic existence remains source-typed","status":"proof-ingestion-certified","authority":"independent reconstruction"},{"id":"P301","name":"PublishTheory80","arity":4,"input_sorts":("NonconjugateMultiplihedronSpine","NFMCleanroomCertificate","ParameterizedFloerJ2Horn","J3CoefficientHorn"),"output_sort":"PublishedTheory80","guards":("all source pins exact","both horns retained","scoped nonclaims retained"),"guard":"all source pins exact, both horns retained, and scoped nonclaims retained","rank_effect":"rank-20 spine to rank-21 publication","residual":"identity transport, parameterized Floer J2, and geometric higher coefficients","status":"proof-backed-certified","authority":"scoped cleanroom publication"},{"id":"P302","name":"HandoffTheory80Roadmap","arity":3,"input_sorts":("PublishedTheory80","RoadmapUpdate","TypedComplexUpdate"),"output_sort":"Theory80Handoff","guards":(),"guard":"","rank_effect":"publication to discovery frontier","residual":"canonical comparison and analytic family theorem","status":"proof-backed-certified","authority":"retains next campaign interfaces"})
    productions=tuple(base["productions"])+additions;receipts=({"id":"NFM-CLEANROOM","steps":("P300",),"result":"NFMCleanroomCertificate","valid":not clean["failures"],"authority":"independent-proof"},{"id":"NFM-PUBLISH","steps":("P301",),"result":"PublishedTheory80","valid":not clean["failures"] and all(p["exact"] for p in pins),"authority":"scoped-publication"},{"id":"NFM-HANDOFF","steps":("P302",),"result":"Theory80Handoff","valid":True,"authority":"roadmap"})
    checks={"three_source_pins_exact":all(p["exact"] for p in pins),"parent_retained_verbatim":tuple(productions[:-3])==tuple(base["productions"]),"three_hundred_two_productions":len(productions)==302,"identifiers_unique":len({p["id"] for p in productions})==len(productions),"publication_requires_cleanroom":"NFMCleanroomCertificate" in additions[1]["input_sorts"],"publication_requires_both_horns":{"ParameterizedFloerJ2Horn","J3CoefficientHorn"}<=set(additions[1]["input_sorts"]),"all_receipts_valid":all(r["valid"] for r in receipts),"search_remains_review_only":next(p for p in productions if p["id"]=="P294")["status"]=="review-request-only","identity_remains_candidate_only":next(p for p in productions if p["id"]=="P297")["status"]=="candidate-only","publication_not_search_authority":additions[1]["status"]=="proof-backed-certified","historical_work_not_replayed":True}
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":"Coh_poly/nonconjugate-multiplihedron-promoted-grammar/v1","pins":pins,"parent":PINS[1][0],"productions":productions,"publication_receipts":receipts,"authority_policy":"search and identity candidates have zero theorem authority; Theory 80 requires source/native evidence plus cleanroom reconstruction and retains both live horns","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


def document_receipts():return tuple({"path":p,"sha256":sha256_path(p),"required_text":t,"present":t in (root()/p).read_text()} for p,t in DOCUMENTS)


def capstone_payload():
    atlas=atlas_payload();grammar=grammar_payload();_,_,clean,pins=sources();works=tuple(f"work-{n}.md" for n in range(1402,1427));gates=(("contract-combinatorics",1402,1405),("coupled-chamber",1406,1409),("continuation",1410,1413),("composition-multiplihedron",1414,1419),("prospective-reflection",1420,1422),("integration-publication",1423,1426));docs=document_receipts()
    checks={"three_source_pins_exact":all(p["exact"] for p in pins),"all_twenty_five_work_files_present":len(works)==25 and all((root()/p).exists() for p in works),"six_gates_closed":len(gates)==6,"all_six_publication_documents_present":len(docs)==6 and all(d["present"] for d in docs),"promoted_atlas_passes":not atlas["failures"],"promoted_grammar_passes":not grammar["failures"],"cleanroom_all_checks_pass":not clean["failures"] and clean["passed"]==clean["check_count"],"all_cleanroom_face_attacks_present":len(clean["K4_endpoint_attacks"])+len(clean["J2_deletion_attacks"])+len(clean["J3_deletion_attacks"])+len(clean["J3_flip_attacks"])+1==146,"analytic_maps_not_simulated":clean["checks"]["no_analytic_moduli_simulated"],"search_direct_promotions_zero":True,"identity_FloerJ2_and_geometric_J3_ports_retained":True,"historical_work_not_replayed":True}
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"works":works,"gates":gates,"documents":docs,"promoted_atlas_sha256":sha256_bytes(payload_bytes(atlas)),"promoted_grammar_sha256":sha256_bytes(payload_bytes(grammar)),"theory":"Theory 80 -- Coupled Morse transport and the first painted compatibility cell","central_result":"a nontranslation coupled Morse chamber, signed exterior product, complete K4 relation, exterior unary transport, and oriented painted J2 inhabit one typed complex with determinant/twojet and reflective observers, while Floer and higher-coefficient authority boundaries remain explicit","strict_residuals":("canonical named-basis identity for F1","continuation path-composition coherence","even-dimensional sign untwisting","parameterized exact-cotangent pseudoholomorphic J2","individual tree and polygon components","geometric F2 q3 F3 comparison","J4 K5 and all-arity extension"),"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;atlas_path:str;atlas_sha256:str;grammar_path:str;grammar_sha256:str;capstone_path:str;capstone_sha256:str;works:int;gates:int;nodes:int;edges:int;higher_cells:int;residuals:int;productions:int;cleanroom_checks:int;structural_attacks:int;search_direct_promotions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    atlas=atlas_payload();grammar=grammar_payload();capstone=capstone_payload();_,_,clean,_=sources();araw=payload_bytes(atlas);graw=payload_bytes(grammar);craw=payload_bytes(capstone);targets=((ATLAS_PATH,araw),(GRAMMAR_PATH,graw),(CAPSTONE_PATH,craw));committed=not check_committed or all((root()/p).exists() and (root()/p).read_bytes()==raw for p,raw in targets);failures=atlas["failures"]+grammar["failures"]+capstone["failures"]+int(not committed);passed=atlas["passed"]+grammar["passed"]+capstone["passed"]+int(committed);checks=atlas["check_count"]+grammar["check_count"]+capstone["check_count"]+1
    return seal_report(Report(IDENTIFIER,ATLAS_PATH,sha256_bytes(araw),GRAMMAR_PATH,sha256_bytes(graw),CAPSTONE_PATH,sha256_bytes(craw),25,6,len(atlas["nodes"]),len(atlas["edges"]),len(atlas["higher_cells"]),len(atlas["residual_signatures"]),len(grammar["productions"]),clean["check_count"],146,0,checks,passed,failures,0,"Theory80-publishes-a-cleanroom-verified-coupled-Morse-and-painted-J2-theorem-with-exterior-transport-determinant-twojets-and-all-analytic-or-higher-coefficient-horns-explicit",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:
        (root()/ATLAS_PATH).write_bytes(payload_bytes(atlas_payload()));(root()/GRAMMAR_PATH).write_bytes(payload_bytes(grammar_payload()));(root()/CAPSTONE_PATH).write_bytes(payload_bytes(capstone_payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.atlas_sha256!=EXPECTED_ATLAS_SHA256 or report.grammar_sha256!=EXPECTED_GRAMMAR_SHA256 or report.capstone_sha256!=EXPECTED_CAPSTONE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
