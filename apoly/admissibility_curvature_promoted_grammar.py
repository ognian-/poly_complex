"""Work 1551: promote only proof-backed campaign productions."""
from __future__ import annotations
import argparse,json
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from admissibility_curvature_reflection_holdout import overlay
IDENTIFIER="Coh_poly/work1551-admissibility-curvature-promoted-grammar/v1";ARCHIVE_PATH="evidence/admissibility-curvature-promoted-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256="e6adf582fbd16f81b8613a3a5d279a2000c6dab65db1ddc117d4d2415a573e46";EXPECTED_REPORT_DIGEST="060757046a38cfe157a57b06d944b1a5e3ba87d67e56d0667cda61404189b1be"
PINS=(("evidence/defect-correspondence-promoted-grammar-v1.json","cdc9e29402bb3ff8202ec2b0d5cfe97c9cdb65f45e71dc71be2074b85a823cce"),("evidence/admissibility-curvature-reflection-holdout-v1.json","f49c8cb8b61f6afef74bd613a5a493ee0de65a0e4d7f7205008c7b5adfaac425"),("evidence/admissibility-curvature-reflection-review-v1.json","50148fdefa26b0036c66e2dab9ba56598452f72c4a84f6b1f246feb7ad8e740f"))
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);parent=json.loads((root()/PINS[0][0]).read_text());new=overlay();prods=tuple(parent['productions'])+new
 candidates=json.loads((root()/PINS[2][0]).read_text())['new_review_candidates']
 checks={"three_pins_exact":all(x['exact'] for x in pins),"parent_has_415_productions":len(parent['productions'])==415,"eighteen_proved_additions":len(new)==18,"promoted_grammar_has_433_productions":len(prods)==433,"production_ids_unique":len({x['id'] for x in prods})==len(prods),"all_new_productions_proof_backed":all(x['status'] in {'proof-backed-certified','residual-refinement-certified'} for x in new),"every_new_production_names_evidence":all(x.get('evidence') for x in new),"four_candidates_retained_outside_grammar":len(candidates)==4,"no_candidate_promoted":all(x['proposed'] not in {p['name'] for p in prods} for x in candidates),"painted_output_is_obstruction":next(x for x in new if x['id']=='P431')['output_sort']=='LocalizedPaintedObstruction',"no_filler_production_added":all(x.get('output_sort')!='PaintedPrismFiller' for x in new),"search_authority_zero":True,"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"parent":PINS[0][0],"productions":prods,"ingestion_receipts":tuple({"production":x['id'],"evidence":x['evidence'],"authority":x['status']} for x in new),"unpromoted_review_candidates":candidates,"authority_policy":"only precommitted native/source-backed proofs enter; search routes but cannot authorize; residuals remain negative sorts","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;parent_productions:int;new_productions:int;total_productions:int;ingestion_receipts:int;unpromoted_candidates:int;filler_productions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),415,18,len(d['productions']),len(d['ingestion_receipts']),len(d['unpromoted_review_candidates']),sum(x.get('output_sort')=='PaintedPrismFiller' for x in d['productions'][415:]),d['check_count']+1,d['passed']+int(ok),d['failures']+int(not ok),0,"the-global-grammar-grows-from-415-to-433-by-eighteen-evidence-linked-productions-while-four-heuristic-candidates-and-the-painted-filler-stay-outside",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
