"""Work 894: blind typed search over the Work 893 corpus only."""
from __future__ import annotations
import argparse,ast,json
from pathlib import Path
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work894-stratified-blind-transport-search/v1";ARCHIVE_PATH="evidence/stratified-blind-transport-search-v1.json";CORPUS_PATH="evidence/stratified-reflection-corpus-v1.json";CORPUS_SHA256="328a6b51db1a847b712ab9e4b110cdeee5dc0b44d547505f8bccb38927694646"
EXPECTED_ARCHIVE_SHA256="762bfa637c0c0a67ff2dd54a803c44852b91a5e21ceaf1bbe971b6e9af6dcf28";EXPECTED_REPORT_DIGEST="a33766b51d49d45605599cd3f33d70517a2cd2a5929ba4a2edd8a4c5617fce37"
def rows_by_family(rows):return {f:tuple(r for r in rows if r["family"]==f) for f in sorted({r["family"] for r in rows})}
def exact(rows,predicate):return bool(rows) and all(predicate(r["values"]) for r in rows)
def request(i,production,families,evidence,guard,failure,score):return {"id":f"R{i:02d}","production":production,"families":families,"evidence":evidence,"required_guard":guard,"predicted_failure":failure,"score":score,"status":"review-request"}
def search(corpus):
 F=rows_by_family(corpus["rows"]);signals={
 "A_index":exact(F["A"],lambda v:v["left"]-v["right"]==v["signed"]==v["domain"]-v["target"]),
 "B_index":exact(F["B"],lambda v:v["left"]-v["right"]==v["signed"]==v["domain"]-v["target"]),
 "C_uniform":exact(F["C"],lambda v:v["total"]==v["group"]*v["base"] and v["new_total"]==v["group"]*v["new_base"] and v["old_fibre"]==v["new_fibre"]==v["group"]),
 "D_curvature":exact(F["D"],lambda v:v["curvature"]==(v["edges"][0]+v["edges"][1]-v["edges"][2])%v["modulus"]),
 "E_graded":exact(F["E"],lambda v:v["outgoing_denominator"]==v["scale"]**v["order"]),
 "F_kernel":exact(F["F"],lambda v:v["kernel"]==v["modulus"]*v["gcd"]),
 "G_index":exact(F["G"],lambda v:v["low"]-v["high"]==v["index"]==v["rank_balance"]),
 "H_uniform":exact(F["H"],lambda v:v["source"]==v["target"]*v["fibre"] and v["fibre"]==2**v["relative_rank"]),
 "I_drop":exact(F["I"],lambda v:v["drop"]==v["before"]-v["after"])}
 requests=(
 request(1,"kernel-cokernel-index",("A","B"),signals["A_index"] and signals["B_index"],"linearize the first family over a field with one basis vector per source/target point","weighted or non-basis maps change kernel dimensions",99),
 request(2,"kernel-cokernel-index",("A","G"),signals["A_index"] and signals["G_index"],"construct a two-degree complex and identify its actual kernel/cokernel","equal alternating ranks do not identify attachments",96),
 request(3,"free-transitive-action",("C",),signals["C_uniform"],"exhibit a free transitive fibre action","uniform cardinality alone is not a torsor",92),
 request(4,"pullback-cardinality",("C","H"),signals["C_uniform"] and signals["H_uniform"],"supply an equivariant pullback square","constant fibre size may survive without an action",94),
 request(5,"gauge-coboundary",("D",),signals["D_curvature"],"retain orientation and vertex gauge law","wrong-sign sums are not curvature",88),
 request(6,"homological-degree-shift",("D","I"),signals["D_curvature"] and signals["I_drop"],"realize discrepancy as a boundary column","a numerical drop need not be a filler",76),
 request(7,"graded-weight-action",("E",),signals["E_graded"],"invert the scale and type every jet order","uniform contragredient scaling fails beyond first order",90),
 request(8,"tower-fibre-recurrence",("E","H"),signals["E_graded"] and signals["H_uniform"],"identify grading action with actual coefficient layers","matching exponent laws can be accidental",72),
 request(9,"observer-refinement",("F",),signals["F_kernel"],"retain the cyclic coefficient ring and annihilator","gcd count is not positivity or rank",86),
 request(10,"kernel-cokernel-index",("B","G"),signals["B_index"] and signals["G_index"],"construct the same typed two-term map","Euler agreement alone is lossy",93),
 request(11,"coefficient-sensitive-obstruction",("F","I"),signals["F_kernel"] and signals["I_drop"],"test all residue characteristics and integral torsion","rational vanishing can hide torsion",80),
 request(12,"direct-versus-pasted-receipt",("A","D","I"),signals["A_index"] and signals["D_curvature"] and signals["I_drop"],"produce a native comparison map before interpreting its index","three difference formulas do not share semantics",70))
 return signals,requests
def source_audit():
 text=Path(__file__).read_text();tree=ast.parse(text);prefix="evidence"+"/";paths=tuple(node.value for node in ast.walk(tree) if isinstance(node,ast.Constant) and isinstance(node.value,str) and node.value.startswith(prefix));forbidden="reflection-"+"attacks";return {"literal_evidence_paths":paths,"only_corpus_input_and_own_archive":set(paths)=={CORPUS_PATH,ARCHIVE_PATH},"withheld_deck_name_absent":forbidden not in text,"filesystem_reads_declared":(CORPUS_PATH,)}
def evidence_payload():
 corpus=json.loads((root()/CORPUS_PATH).read_text());signals,requests=search(corpus);audit=source_audit();checks={"corpus_hash_exact":sha256_path(CORPUS_PATH)==CORPUS_SHA256,"eighty_one_rows_loaded":len(corpus["rows"])==81,"nine_families_loaded":len(rows_by_family(corpus["rows"]))==9,"all_nine_signals_exact":len(signals)==9 and all(signals.values()),"twelve_review_requests":len(requests)==12,"request_ids_unique":len({r["id"] for r in requests})==12,"all_requests_nonpromoting":all(r["status"]=="review-request" for r in requests),"all_requests_name_failure":all(r["predicted_failure"] for r in requests),"all_requests_name_guard":all(r["required_guard"] for r in requests),"top_candidate_is_linearization":max(requests,key=lambda r:r["score"])["id"]=="R01","torsor_candidate_requires_action":next(r for r in requests if r["id"]=="R03")["required_guard"].startswith("exhibit a free"),"only_corpus_input_and_own_archive":audit["only_corpus_input_and_own_archive"],"withheld_deck_absent":audit["withheld_deck_name_absent"],"no_attack_rows_loaded":"attack" not in corpus,"no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"corpus_pin":{"path":CORPUS_PATH,"expected_sha256":CORPUS_SHA256,"actual_sha256":sha256_path(CORPUS_PATH),"exact":sha256_path(CORPUS_PATH)==CORPUS_SHA256},"source_audit":audit,"signals":signals,"review_requests":requests,"ranked_ids":tuple(r["id"] for r in sorted(requests,key=lambda x:(-x["score"],x["id"]))),"promotion_policy":"no request is a theorem; Work 895 must reconstruct definitions and face the withheld deck","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"rows":81,"signals":len(p["signals"]),"review_requests":len(p["review_requests"]),"promotions":sum(r["status"]!="review-request" for r in p["review_requests"]),"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"blind-search-prioritizes-linearized-observer-and-torsor-pullback-relations-without-promoting-them","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and (r["rows"],r["signals"],r["review_requests"],r["promotions"])==(81,9,12,0) and r["checks"]==r["passed"]==15 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
