"""Isolated admission-boundary controls; no scope preparation or ledger write."""
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import importlib.util,json,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;O=D.parent/'opening-engineering'
s=importlib.util.spec_from_file_location('opening429_v2_review',O/'opening_v2.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def ref(label):return dict(path=label,bytes=0,sha256='0'*64)
a=json.loads((O/'opening-admission-template-v2.json').read_text());a.update(root_adjudicated=True,adjudicated_by='root',successor=ref(m.CFG['source_scope']),all_complete_successor_obligations_admitted=True,mandatory_addenda_complete=True,predecessor_clean_push_verified=True,baseline_commit='closed428',complete_counts=m.CFG['expected_counts'],predecessor_pointer=ref('campaign-code/theory429/root/frozen-predecessor.json'))
for k in ['clean_closure','baseline_observation','blind_admission','prospective_contract','helper_review','active_goal','projection_coverage']:a[k]=ref('synthetic-'+k)
old=dict(counts=m.CFG['expected_counts'],current_search_configuration=ref('current-search'),current_manual=ref('current-manual'),current_execution_test_portfolio=ref('current-portfolio'),current_execution_test_materializer=ref('materializer'),complete_current_inputs={'current_qualifications':ref('current-qualifications')},mandatory_successor_addenda=[])
contract=json.loads((O/'prospective-contract-template-v2.json').read_text());contract.update(root_adjudicated=True,adjudicated_by='root',complete_scope=a['successor'],complete_counts=old['counts'],baseline=a['baseline_observation'],blind_admission=a['blind_admission'],active_goal=a['active_goal'],mandatory_addenda=[],current_search=old['current_search_configuration'],current_manual=old['current_manual'],current_qualifications=old['complete_current_inputs']['current_qualifications'],inherited_test_portfolio=old['current_execution_test_portfolio'],materializer=old['current_execution_test_materializer'])
freeze=dict(freeze_kind='conditioned-dependency-rebase',root_adjudicated=True,adjudicated_by='root',this_is_not_a_new_blind_pass=True,original_blind_history_preserved=True,corpus_read_before_rebase=False,repository_commit='closed428',client_count=4,automatic_promotions=0,original_blind_manifest=ref('original-blind'),original_blind_advisory=ref('original-advisory'),original_exposure_commit='exposed427',artifacts=[])
docs={'synthetic-baseline_observation':dict(baseline_commit='closed428',complete_scope=a['successor'],clean_before_campaign_opening=True,HEAD_upstream_live_remote_equal=True),'synthetic-active_goal':dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,authorized_campaigns=m.CFG['authorized_campaigns'],tool_goal={'status':'active'},completed_campaigns=[428]),'synthetic-blind_admission':dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,campaign=429,four_clients=True,corpus_may_now_be_read=True,manifest=ref('rebased-freeze'),advisory=ref('original-advisory')),'rebased-freeze':freeze,'original-blind':dict(repository_commit='exposed427',client_count=4,corpus_read_before_freeze=False,automatic_promotions=0,artifacts=[]),'synthetic-helper_review':dict(status='PASS',implementation=m.pin(m.SELF),configuration=m.pin(m.CONFIG),independent_of_implementation_author=True),'synthetic-projection_coverage':dict(status='PASS-PREPARATION-ONLY',scope=a['successor'],implementation=m.pin(m.SELF),configuration=m.pin(m.CONFIG),counts=old['counts'],outputs={}), 'synthetic-prospective_contract':contract}
class BoundaryStore:
 def read(self,p):return a
 def observe(self,p):return p
 def checked(self,p):return docs[p['path']]
results=[]
with patch.object(m,'scope_inputs',return_value=(old,{},[])):
 m.admission(BoundaryStore(),'synthetic-admission')
 results.append(dict(case='conditioned-rebase-empty-comparison-evidence',accepted_by_v2=True,artifacts=freeze['artifacts']))
 a['predecessor_pointer']=ref(str(R/'research-frontier-current.json'))
 assert m.location(a['predecessor_pointer']['path'])[1]=='research-frontier-current.json'
 m.admission(BoundaryStore(),'synthetic-admission')
 results.append(dict(case='absolute-live-predecessor-alias',accepted_by_v2=True,normalized_path=m.location(a['predecessor_pointer']['path'])[1]))
 a['predecessor_pointer']=ref('research-frontier-current.json')
 try:m.admission(BoundaryStore(),'synthetic-admission')
 except ValueError as e:results.append(dict(case='literal-live-predecessor-alias',rejected_by_v2=True,reason=str(e)))
 else:raise AssertionError('literal live alias unexpectedly accepted')
report=dict(schema='Theory429IndependentOpeningBoundaryReview-v1',status='REPAIRS-REQUIRED',implementation=pin(O/'opening_v2.py'),configuration=pin(O/'configuration-v1.json'),controls=results,method='Mocked scope and pinned-document store isolate actual admission predicates. No actual successor scope, projection, ledger, root admission or campaign opening created.',automatic_promotions=0,root_adjudicated=False,chronology_note='opening_event reason unconditionally says fresh blind freeze, although v2 permits conditioned dependency rebase. Wording must preserve that distinction.',effort=dict(campaign=429,prospective_engineering_only=True,substantive_review_minutes_estimate=3,protected_paper_execution_minutes=0,count_in_428=False))
(D/'boundary-review-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(pin(D/'boundary-review-v1.json')))
