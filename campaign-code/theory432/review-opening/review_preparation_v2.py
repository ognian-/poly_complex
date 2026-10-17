"""Independent bounded Theory432 helper/configuration and exact closed-scope review."""
from pathlib import Path
from hashlib import sha256
import gzip,json,subprocess
ROOT=Path(__file__).resolve().parents[3];OWN=Path(__file__).resolve().parent;ENG=OWN.parent/'opening-engineering';PINS={}
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();r=dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest());PINS[r['path']]=r;return r
def read(p):
 p=pin(p);b=(ROOT/p['path']).read_bytes();return json.loads(gzip.decompress(b)if p['path'].endswith('.gz')else b)
def checked(p):assert pin(p['path'])==p;return read(p['path'])
def main():
 cfg=read(ENG/'configuration-v1.json');scope=read(cfg['source_scope']);baseline=read(OWN.parent/'root/baseline-observation-v1.json');head='9ff0c6209d766bea891be86ec9c953f3d5268a53'
 assert baseline['baseline_commit']==baseline['upstream_commit']==baseline['live_remote_commit']==head
 assert baseline['HEAD_upstream_live_remote_equal']and baseline['clean_before_campaign_opening']and baseline['git_status_porcelain']==''
 assert baseline['complete_scope']==pin(cfg['source_scope'])
 oldbytes=subprocess.check_output(['git','show',head+':'+cfg['source_scope']],cwd=ROOT);assert oldbytes==(ROOT/cfg['source_scope']).read_bytes()
 impls=['opening_v1.py','check_v2.py']
 for name in impls:assert (ENG/name).read_bytes()==(ROOT/'campaign-code/theory431/opening-engineering'/name).read_bytes();pin(ENG/name)
 old_target=(ROOT/'campaign-code/theory431/opening-engineering/targeted_controls_v1.py').read_bytes();new_target=(ENG/'targeted_controls_v1.py').read_bytes();assert new_target==old_target.replace(b'campaign-code/theory431/root/forbidden-opening-control.json',b'campaign-code/theory432/root/forbidden-opening-control.json');pin(ENG/'targeted_controls_v1.py')
 for p in cfg['dependencies']:assert pin(p['path'])==p
 assert cfg['campaign']==432 and cfg['predecessor']==431 and cfg['successor']==433 and cfg['campaign_index']==5
 assert cfg['module_directory']=='campaign-code/theory431/publication-engineering'and cfg['source_scope']=='planning/after-theory431/scope-v1.json'
 assert scope['campaign']=='Theory432'and scope['campaign_opened']is False and scope['successor_opened']is False
 assert scope['root_finalization_pending']is False and scope['complete_successor_freeze_pending']is False and scope['goal_complete']is False
 assert scope['completed_campaigns']==cfg['completed_campaigns']==[428,429,430,431]
 assert scope['authorized_campaigns']==cfg['authorized_campaigns']==[428,429,430,431,432,433]
 counts=scope['counts'];assert counts==scope['actual_final_successor_counts']==cfg['preclosure_observation']['counts']
 for k,v in cfg['invariant_counts'].items():assert counts[k]==v
 ins=scope['complete_current_inputs'];q=checked(ins['new_discovery_handoff']);qs=q['questions'];byid={r['id']:r for r in qs};assert len(qs)==len(byid)==1532
 closed={r['id']:r['tests']for r in qs if r['question_closed']};expected={'t428-c49-quotient-towers-and-smaller-envelope':[83,88,89],'t428-octic-six-constant-plane-equations':[79,88],'t429-root-original-quaternion-polarized-carrier-next':[83,88,89]};assert closed==expected
 for r in qs:
  assert type(r['question_closed'])is bool and r['automatic_promotions']==0
  assert not r.get('full_parent_closed',False)and not r.get('broader_parent_closed',False)
  if r['question_closed']:assert r['scoped_completion']and r['reopening_conditions']and r['automatic_reopening']is False and r['successor_research_mode']=='completed-local-operand-and-watched-reopening'
 assert sum(len(r['tests'])for r in qs)==9336 and sum(len(r['tests'])for r in qs if r['question_closed'])==8
 assert len(q['new_discovery_ids'])==48 and all(not byid[i]['question_closed']for i in q['new_discovery_ids'])
 cm='t430-original-doubled-carrier-CM15-direction';assert byid[cm]['tests']==[17,38,60,68,83,88,89]and not byid[cm]['question_closed']
 complete=checked(ins['current_completed_scoped_operands']);quals=checked(ins['current_qualifications']);assert len(complete['rows'])==cfg['completed_scoped_operands']==223 and len(quals['qualifications'])==1027
 assert quals['current_completed_scoped_operands']==ins['current_completed_scoped_operands']==scope['completed_scoped_operand_metadata']
 source=checked(ins['source_consumer_probes'])['rows'];assert len(source)==2142 and len({(r['source_kind'],r['source_id'])for r in source})==259
 bindings=checked(ins['complete_binding_handoff'])['rows'];assert len(bindings)==2272 and len({r['facet_id']for r in bindings})==557
 contexts=checked(scope['current_context_projection']['original_complete_context_inventory'])['contexts'];assert len(contexts)==5353 and len({i for r in bindings for i in r['all_context_indices']})==5067
 sched={k:checked(p)['ordinals']for k,p in cfg['role_schedules'].items()};assert sorted(i for ns in sched.values()for i in ns)==list(range(1,90))
 templates=['opening-admission-template-v1.json','installation-admission-template-v1.json','prospective-contract-template-v1.json']
 for name in templates:
  t=read(ENG/name);assert t['root_adjudicated']is False and t['adjudicated_by']is None
 preflight=read(ENG/'preflight-v1.json');controls=read(ENG/'targeted-controls-v1.json');assert preflight['status'].startswith('PASS')and controls['status'].startswith('PASS')
 for p in list(PINS.values()):assert pin(p['path'])==p
 x=dict(schema='Theory432IndependentOpeningPreparationReview-v1',status='PASS-WITH-EXPLICIT-GUARDS',independent_of_implementation_author=True,implementation=pin(ENG/'opening_v1.py'),configuration=pin(ENG/'configuration-v1.json'),baseline=pin(OWN.parent/'root/baseline-observation-v1.json'),scope=pin(cfg['source_scope']),helper_byte_identical_to_431=True,reviewer_program=pin(__file__),new431_question_ids=q['new_discovery_ids'],completed_local_questions=closed,CM15_consumers=byid[cm]['tests'],counts=counts,completed_scoped_operands=223,qualifications=1027,scope_bytes_equal_clean_baseline_git_object=True,root_preflight=pin(ENG/'preflight-v1.json'),root_targeted_controls=pin(ENG/'targeted-controls-v1.json'),root_control_evidence_read_not_replayed=True,actual_projection_review_pending=True,root_adjudicated=False,automatic_promotions=0,root_authority=False,mathematical_execution_credit=0,paper_to_execution_credit=0,inputs=list(PINS.values()),guards=['Review covers helper/configuration and actual closed431 scope, not canonical opening.','Root clean/pushed baseline observed and scope independently matched to its git object; this review does not establish later working-tree cleanliness.','All mathematical and source authority stays with exact inherited admitted records; no literature exposure or mathematical replay.','Actual432 role projection must be independently reconstructed before root opening admission.'])
 p=OWN/'preparation-review-v2.json';p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n');print(json.dumps(pin(p)))
if __name__=='__main__':main()
