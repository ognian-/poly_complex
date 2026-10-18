"""Root prospective admission from the actual closed432 inputs and fresh433blind freeze."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;O=D.parent/'opening-engineering'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def rd(p):return json.loads(Path(p).read_text())
def put(p,v):
 assert not p.exists(),p;p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n');return pin(p)
def main():
 old=rd(R/'planning/after-theory432/scope-v1.json');b=rd(D/'baseline-observation-v1.json')
 manifest=D/'blind-freeze-v1.json';adv=D.parent/'blind-halo/advisory-v1.json';f=rd(manifest)
 assert f['repository_commit']==b['baseline_commit'] and f['client_count']==4 and not f['corpus_read_before_freeze']
 blind=put(D/'blind-adjudication-v1.json',dict(schema='Theory433BlindRootAdjudication-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,campaign=433,four_clients=True,corpus_may_now_be_read=True,manifest=pin(manifest),advisory=pin(adv),root_decision='Admit bounded fresh baseline retrieval and unchanged hard-gate receipts. Typed triggers or inherited actual questions determine deep work; retrieval does not establish mathematical constructions. Manual introductory count defect is recorded separately under the existing search question.'))
 c=rd(R/'campaign-code/theory432/root/prospective-contract-v1.json')
 c.update(campaign=433,campaign_index=6,completed_campaigns=list(range(428,433)),baseline=pin(D/'baseline-observation-v1.json'),blind_admission=blind,active_goal=pin(D/'goal-v1.json'),complete_scope=pin('planning/after-theory432/scope-v1.json'),complete_counts=old['counts'],mandatory_addenda=old['mandatory_successor_addenda'],current_search=old['current_search_configuration'],current_manual=old['current_manual'],current_qualifications=old['complete_current_inputs']['current_qualifications'],inherited_test_portfolio=old['current_execution_test_portfolio'],materializer=old['current_execution_test_materializer'],primary_frontier=pin(D/'campaign-plan-v1.md'),successor_campaign=434,successor_authorized_in_current_batch=False,successor_requires_new_authorization=True,campaign_goal='Advance actual marked cycle equations, surface sections and integral cover actions while strengthening the complete cross-line frontier and completing the six-campaign batch.')
 c['mathematical_scope']=dict(campaign_plan=pin(D/'campaign-plan-v1.md'),complete_frontier=c['complete_scope'],complete_projection=pin(O/'projection-v1/coverage-v1.json'),independent_projection_review=pin(D/'opening-helper-review-v1.json'),prospective_questions=pin(D/'prospective-questions-v1.json'),all89_tests_and_complete_consumers_required=True,CM15_direction_inherited_once=True,completed260_local_operands_preserved=True,manual_erratum=pin(D/'inherited-manual-erratum-v1.json'))
 c['campaign_success_criteria']=copy.deepcopy(old['campaign_success_criteria'])
 c['campaign_success_criteria'] += ['Measure and address exact-ID latency while retaining all digest/authority/receiver checks; render actual manual counts and preserve historical snapshots.']
 c['campaign_hostile_controls']=copy.deepcopy(old['campaign_hostile_controls'])
 c['goal_continuation']=dict(campaign=433,campaign_index=6,completed_campaigns=list(range(428,433)),goal_campaigns=list(range(428,434)),goal_complete=False,remaining_after_campaign=['Independent aggregate428–433 review','Complete unopened434successor','Final clean HEAD=upstream=live remote'])
 c['paper_to_execution_allocation']['denominator']='Substantive mathematical research, source adaptation, software implementation and necessary review/validation; pure administrative attention is separately itemized. Estimated actual active agent minutes, concurrent agents separate.'
 c['paper_to_execution_allocation']['protected_portfolio'][0]='Root: source-based actual geometric marked-class, finite-cover and integral comparison constructions; actual guarded cross-line execution.'
 contract=put(D/'prospective-contract-v1.json',c)
 a=rd(R/'campaign-code/theory432/root/opening-admission-v1.json')
 a.update(active_goal=c['active_goal'],baseline_commit=b['baseline_commit'],baseline_observation=c['baseline'],blind_admission=blind,clean_closure=b['closed_predecessor'],complete_counts=old['counts'],completed_campaigns=list(range(428,433)),completed_scoped_operands=260,configuration=pin(O/'configuration-v1.json'),helper_review=pin(D/'opening-helper-review-v1.json'),independent_actual_projection=pin(D/'opening-helper-review-v1.json'),implementation=pin(O/'opening_v2.py'),predecessor_pointer=pin(D/'preopening-frontier-pointer-v1.json'),projection_coverage=c['mathematical_scope']['complete_projection'],prospective_contract=contract,successor=c['complete_scope'])
 print(json.dumps(put(D/'opening-admission-v1.json',a),indent=2))
if __name__=='__main__':main()
