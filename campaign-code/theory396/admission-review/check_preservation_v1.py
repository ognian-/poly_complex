from pathlib import Path
import json,gzip,hashlib,collections
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent; B=R/'campaign-code/theory396'
def read(p):
 p=R/p if not isinstance(p,Path) else p
 return json.loads(gzip.open(p,'rt').read() if p.suffix=='.gz' else p.read_text())
def pin(p):
 p=R/p if not isinstance(p,Path)else p;b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def via(ref):assert pin(ref['path'])=={k:ref[k]for k in ['path','bytes','sha256']};return read(ref['path'])
s=read(B/'execution-scope-v1.json');A=read(B/'continuity-review/advisory-packet-v1.json');c=via(A['root_selected']);v=via(A['complete_binding_supplement']);pa=via(A['current_parent_passes']);po=via(A['successor_test_portfolio']);sf=via(A['source_followups']);nd=via(A['new_discovery_handoff']);ic=via(A['inherited_discovery_complete_consumers']);pr=via(A['current_binding_probes']);lc=via(A['local_debt_lifecycle'])
old=via(s['complete_inputs']['current_coverage']);osf=via(s['complete_inputs']['literal_and_supplemental_sources']);olc=via(s['local_debt_lifecycle']);op=via(s['complete_inputs']['portfolio']);ds=read(B/'scope-inventory/discovery-consumers-v1.json')
checks=[]
def ck(name,x):checks.append(dict(name=name,passed=bool(x)));assert x,name
ck('all binding indices exact predecessor order',[x['binding_index']for x in v['rows']]==[x['binding_index']for x in old['rows']]==list(range(2290)))
keys=['commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref']
ck('every literal question/predicate/context prefix exact',all(all(r[k]==p[k]for k in keys)for r,p in zip(v['rows'],old['rows'])))
ck('all literal46 source actions unchanged',sf['source_actions']==osf['source_actions']and len(sf['source_actions'])==46)
ck('all supplemental20 prefix unchanged and3 appended',sf['additional_source_followups'][:20]==osf['additional_source_followups']and len(sf['additional_source_followups'])==23)
ck('completed94 exact and no new whole closure',lc['completed_bindings']==olc['completed_bindings']and len(lc['completed_bindings'])==94 and not lc['new_exact_local_discharges']and all(not r['facet_closed']and not r['broader_parent_closed']for r in v['rows']))
ck('63 parents556 facets5213 active context coordinates',len(pa['parents'])==len({r['commitment_id']for r in v['rows']})==63 and len({r['facet_id']for r in v['rows']})==556 and len({n for r in v['rows']for n in r['all_context_indices']})==5213)
ck('3311 exact literal subclause probe slots',sum(len(r['literal_subclause_probes'])for r in pr['rows'])==3311)
ck('74 original inherited tests retained',len(po['tests'])==len(op['tests'])==len(c['records'])==74 and all(t['full_inherited_question_and_guards_ref']['manifest']==s['complete_inputs']['portfolio']for t in po['tests']))
expected={(d['id'],n)for d in ds['discoveries']for n in d['consumer_test_ordinals']};actual={(r['discovery_id'],r['consumer_test_ordinal'])for r in ic['rows']}
ck('77 accepted discovery consumer pairs exact',expected==actual and len(actual)==77)
ck('26 new accepted discoveries have every successor consumer',len(nd['questions'])==26 and all(all(any(q['id']==d['id']and q['next_exact_test']==d['next_exact_test']for q in po['tests'][n-1]['additional_discovery_questions'])for n in d['tests'])for d in nd['questions']))
ck('no independent execution per binding asserted',v['independent_binding_experiment_claims']==0 and all(not r['independent_experiment_per_binding']and not r['original_literal_guard_executed']for r in v['rows']))
# Every parent first facet, plus widest context in each parent and each primary lane,
# used for semantic stratification; assertions above independently cover all rows.
groups=collections.defaultdict(list)
for r in v['rows']:groups[r['commitment_id']].append(r)
indices={rs[0]['binding_index']for rs in groups.values()}|{max(rs,key=lambda r:len(r['all_context_indices']))['binding_index']for rs in groups.values()}
for lane in sorted({r['lane']for r in v['rows']}):indices.add(max([r for r in v['rows']if r['lane']==lane],key=lambda r:len(r['changed_binding_context']))['binding_index'])
sample=[dict(binding_index=r['binding_index'],commitment_id=r['commitment_id'],facet_id=r['facet_id'],lane=r['lane'],original_completion_test=r['original_completion_test'],context_count=len(r['all_context_indices']),current_parent_argument=r['receiver_local_argument'],current_primary_argument=r['receiver_local_primary_argument'],whole_binding_closed=False)for r in v['rows']if r['binding_index']in indices]
# Count actual problematic visible text independently, not by trusting aggregate flags.
primary_log=[r['binding_index']for r in v['rows']if 'effective log Calabi-Yau boundary for this U' in str(r['receiver_local_primary_argument'])]
primary_family=[r['binding_index']for r in v['rows']if 'Only this positive three-scale family is excluded as the whole law' in str(r['receiver_local_primary_argument'])]
(O/'stratified-binding-sample-v1.json').write_text(json.dumps(dict(schema='Theory396IndependentStratifiedBindingReviewSample-v1',selection='First facet of every parent, maximal-context facet of every parent, maximal donor-context facet per primary lane; distinct by binding index.',input=A['complete_binding_supplement'],rows=sample,independent_original_experiments=0),ensure_ascii=False,indent=2)+'\n')
receipt=dict(schema='Theory396IndependentPreservationReview-v1',status='PASS-STRUCTURE; CURRENT-MATHEMATICAL-TEXT-CORRECTIONS-REQUIRED',input_packet=pin(B/'continuity-review/advisory-packet-v1.json'),checks=checks,structural_bindings_checked=2290,parent_arguments_read=63,selected_guard_residual_records_read=74,stratified_bindings=len(sample),sample=pin(O/'stratified-binding-sample-v1.json'),copied_primary_unqualified_logCY=dict(count=len(primary_log),indices=primary_log),copied_primary_overbroad_mixture_exclusion=dict(count=len(primary_family),indices=primary_family),authority='Reference/prefix conservation and stratified semantic review only. Not 2290 independent mathematical experiments. No admission, no closure and no automatic promotion.',automatic_promotions=0)
(O/'preservation-review-v1.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status=receipt['status'],checks=len(checks),sample=len(sample),copied_log=len(primary_log),copied_mixture=len(primary_family))))
