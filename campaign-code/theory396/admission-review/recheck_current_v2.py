from pathlib import Path
import json,gzip,hashlib
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent;B=R/'campaign-code/theory396'
def read(p):
 p=R/p if not isinstance(p,Path)else p
 return json.loads(gzip.open(p,'rt').read()if p.suffix=='.gz'else p.read_text())
def pin(p):
 p=R/p if not isinstance(p,Path)else p;z=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(z),sha256=hashlib.sha256(z).hexdigest())
def via(ref):assert pin(ref['path'])=={k:ref[k]for k in ['path','bytes','sha256']};return read(ref['path'])
A=read(B/'continuity-review/advisory-packet-v2.json');I=read(O/'required-corrections-v1.json');S=read(B/'execution-scope-v1.json');C=via(A['root_selected']);oldC=read(B/'root/selected-records-input-v3.json');D={k:via(A[k])for k in ['complete_binding_supplement','current_binding_probes','current_donor_decisions','current_parent_passes','inherited_discovery_complete_consumers','new_discovery_handoff','residual_decisions','residual_handoff','source_action_addenda','source_followups','successor_test_portfolio','local_debt_lifecycle']};V=D['complete_binding_supplement'];P=D['successor_test_portfolio'];checks=[]
def ck(n,x):checks.append(dict(name=n,passed=bool(x)));assert x,n
ck('All18 exact proposed guards adopted and old active guard removed',all(z['proposed_current_guard']in C['records'][z['record_ordinal']-1]['guards']and z['old_guard']not in C['records'][z['record_ordinal']-1]['guards']for z in I['corrections']))
ck('Same74 mathematical record identities, authority, statements and parent associations',all(all(c[k]==p[k]for k in ['id','ordinal','statement','authority_class','parents','native_composable','semantic_executable'])for c,p in zip(C['records'],oldC['records']))and len(C['records'])==74)
ck('All previous selected evidence retained as prefix',all(c['evidence'][:len(p['evidence'])]==p['evidence']for c,p in zip(C['records'],oldC['records'])))
ck('Current successor guards/residuals/next tests match exact selected revision',all(t['current_qualified_guards']==c['guards']and t['current_exact_residuals']==[c['remaining_operand']]and t['next_exact_test']==c['next_exact_test']and t['missing_registered_producer']['exact_required_input']==c['remaining_operand']for t,c in zip(P['tests'],C['records'])))
ck('Current donor guards and outcomes match selected revision',all(d['exact_donor_guards']==c['guards']and d['actual_scoped_statement']==c['statement']and d['manual_receiver_boundary']==c['remaining_operand']for d,c in zip(D['current_donor_decisions']['records'],C['records'])))
# Current visible fields, excluding explicit historical/literal inherited contexts.
bad=[z['old_guard']for z in I['corrections']]+['effective log Calabi-Yau boundary for this U']
def active_hits(v,path=''):
 if isinstance(v,str):
  for z in bad:
   if z in v:yield path,z
 elif isinstance(v,list):
  for i,x in enumerate(v):yield from active_hits(x,path+'/'+str(i))
 elif isinstance(v,dict):
  for k,x in v.items():
   if not k.startswith(('historical','original_','inherited_','full_original','previous_')):yield from active_hits(x,path+'/'+k)
roles=['complete_binding_supplement','current_binding_probes','current_donor_decisions','current_parent_passes','inherited_discovery_complete_consumers','new_discovery_handoff','residual_decisions','residual_handoff','source_action_addenda','successor_test_portfolio']
hits={k:list(active_hits(D[k]))for k in roles};ck('No known stale current sentences in ten operative views',not any(hits.values()))
# Local copied statement qualifications and exact declared association boundaries.
math=policy=0
for r in V['rows']:
 a=r['receiver_local_primary_argument'];ns=a['matched_primary_producer_test_ordinals'];assert not a['original_receiver_execution_claimed']and not a['whole_binding_closed']
 assert 'historical_unqualified_primary_argument'in r
 if ns:
  math+=1;assert len(a['current_changed_producers'])==len(ns)
  for z in a['current_changed_producers']:
   c=C['records'][z['ordinal']-1];assert z['current_statement']==c['statement']and z['remaining_operand']==c['remaining_operand']and z['next_exact_test']==c['next_exact_test']
   assert z['current_guard_ref']['manifest']==A['root_selected']
  if 13 in ns:assert any('800' in x and 'other positive three-scale branches remain open' in x for x in a['local_qualifications'])
  if set(ns)&{7,22}:assert any('divisorial/SNC' in x and 'codimension-two' in x for x in a['local_qualifications'])
  if set(ns)&{23,29}:assert any('signature(2,14)'in x and 'algebraic'in x for x in a['local_qualifications'])
 else:
  policy+=1;assert not a['current_changed_producers']and 'no association is invented'in a['association']and 'not ranking superiority'in a['current_source_policy_argument']
ck('2277 exact mathematical associations and13 honest policy rows',math==2277 and policy==13)
old=via(S['complete_inputs']['current_coverage']);keys=['commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref']
ck('2290 original literal binding predicates and context coordinates unchanged',len(V['rows'])==2290 and all(all(r[k]==p[k]for k in keys)for r,p in zip(V['rows'],old['rows'])))
ck('63 parents556 facets5213 active contexts retained',len(D['current_parent_passes']['parents'])==len({r['commitment_id']for r in V['rows']})==63 and len({r['facet_id']for r in V['rows']})==556 and len({n for r in V['rows']for n in r['all_context_indices']})==5213)
ck('3311 literal clause probe slots preserved',sum(len(r['literal_subclause_probes'])for r in D['current_binding_probes']['rows'])==3311)
oldL=via(S['local_debt_lifecycle']);L=D['local_debt_lifecycle'];ck('94 completed inputs and0 new whole discharges',L['completed_bindings']==oldL['completed_bindings']and len(L['completed_bindings'])==94 and not L['new_exact_local_discharges']and all(not r['facet_closed']and not r['broader_parent_closed']for r in V['rows']))
oldSF=via(S['complete_inputs']['literal_and_supplemental_sources']);SF=D['source_followups'];ck('46 literal sources and20 supplemental prefix exact;23 total',SF['source_actions']==oldSF['source_actions']and len(SF['source_actions'])==46 and SF['additional_source_followups'][:20]==oldSF['additional_source_followups']and len(SF['additional_source_followups'])==23)
oldND=read(B/'continuity-review/new-discovery-handoff-v3.json');ND=D['new_discovery_handoff'];ck('26 discoveries retain same IDs and all consumers',[q['id']for q in ND['questions']]==[q['id']for q in oldND['questions']]and len(ND['questions'])==26 and all(q['tests']==p['tests']for q,p in zip(ND['questions'],oldND['questions'])))
for f in I['discovery_action_corrections']:
 q=next(q for q in ND['questions']if q['id']==f['id']);assert q['next_exact_test']==f['next_action']and q['current_completed_inputs']==f['current_completed_inputs']
ck('Two sharpened discovery actions consume completed inputs',True)
for q in ND['questions']:
 for n in q['tests']:assert any(x['id']==q['id']and x['next_exact_test']==q['next_exact_test']for x in P['tests'][n-1]['additional_discovery_questions'])
oldIC=read(B/'continuity-review/inherited-discovery-consumer-results-v1.json');IC=D['inherited_discovery_complete_consumers'];ck('77 exact inherited discovery consumer pairs',[(q['discovery_id'],q['consumer_test_ordinal'])for q in IC['rows']]==[(q['discovery_id'],q['consumer_test_ordinal'])for q in oldIC['rows']]and len(IC['rows'])==77)
for q in IC['rows']:
 c=C['records'][q['consumer_test_ordinal']-1];assert q['receiver_specific_guards']==c['guards']and q['remaining_consumer_operand']==c['remaining_operand']and q['actual_current_result']==c['statement']
ck('Every inherited consumer has exact current guarded result',True)
ck('74 successor tests retain all historical hostile controls',all(t['inherited_hostile_controls']==p['inherited_hostile_controls']for t,p in zip(P['tests'],read(B/'continuity-review/successor-test-portfolio-v5.json')['tests']))and len(P['tests'])==74)
pretty=len((json.dumps(V,indent=2,ensure_ascii=False)+'\n').encode());ck('Projected public coverage below100MB',pretty==86990337 and pretty<100000000)
receipt=dict(schema='Theory396IndependentCurrentAdmissionRecheck-v2',status='PASS',automatic_promotions=0,root_adjudicated=False,current_selected=A['root_selected'],current_continuity=pin(B/'continuity-review/advisory-packet-v2.json'),prior_review=pin(O/'advisory-packet-v1.json'),checks=checks,known_stale_active_sentence_hits=0,operative_documents_scanned=roles,mathematical_association_bindings=math,source_policy_bindings=policy,projected_public_coverage_bytes=pretty,independent_original_binding_experiments=0,unchanged_mathematical_evidence_replayed=False,scope='Current-field precision, exact pin/prefix and continuity recheck. Preserves prior independent mathematical/stratified review; does not authorize automatic promotion, native composition or broad closure.')
(O/'current-recheck-v2.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=len(checks),current_selected_sha256=A['root_selected']['sha256'],projected_bytes=pretty)))
