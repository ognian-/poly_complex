"""Literal guard/context/source audit, independently of author's coverage checker."""
from pathlib import Path
import json,gzip,hashlib,datetime,collections
P=Path(__file__).resolve().parent; A=P.parent/'geometry'
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def load(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def checked(p):
 b=Path(p['path']).read_bytes();assert len(b)==p['bytes'];assert hashlib.sha256(b).hexdigest()==p['sha256'];return b
seal=load(A/'seal-v1.json');sealed=[]
for x in seal['artifact_pins']:
 checked(x);sealed.append(x)
checked(seal['advisory'])
inv=load(A/'inventory-exposure-v1.json')
fs=load(A/'193-individually-authored-facet-tests-v1.json')['facets']
bs=load(A/'575-complete-literal-binding-passes-v1.json.gz')['bindings']
hs=load(A/'1398-complete-paired-history-contexts-v1.json.gz')['contexts']
ps=load(A/'16-complete-primary-parent-passes-v1.json')['parents']
acts=load(A/'12-complete-literal-GLOBAL-action-passes-v1.json')['actions']
assert [len(fs),len(bs),len(hs),len(ps),len(acts)]==[193,575,1398,16,12]
assert len({f['authored_new_receiver_test']for f in fs})==193
iby={(i['commitment_id'],i['facet_id']):i for i in inv['incidences']}
bby={(i['commitment_id'],i['facet_id']):i for i in bs}
assert set(iby)==set(bby) and len(iby)==575
fb={i['facet_id']:i for i in fs};assert len(fb)==193
hist=collections.defaultdict(list)
for h in hs:
 ref=h['paired_reference'];assert ref['document_pin']['sha256']
 assert hashlib.sha256(canon(h['full_literal_payload'])).hexdigest()==h['payload_sha256']==ref['canonical_sha256']
 hist[h['binding_index']].append(h)
for key,i in iby.items():
 b=bby[key];f=fb[key[1]]
 assert b['current_context']==i['current_context']
 assert b['original_operative_row']==i['original_operative_row']
 assert b['original_operative_reconstruction_chain']==i['original_operative_reconstruction_chain']
 assert b['literal_current_guards']==i['current_context'].get('literal_registered_guards')
 assert any('guard' in k and v is not None for k,v in i['current_context'].items()),key
 assert b['literal_original_guards']==i['original_operative_row']['guards']
 assert b['new_literal_receiver_pass']==f['authored_new_receiver_test']
 assert b['original_completion_test']==i['current_context'].get('original_parent_completion_test')
 assert b['automatic_promotions']==b['nativeports']==0 and not b['full_parent_closed']
 refs=[h['paired_reference']for h in hist[b['binding_index']]]
 # The author's saved current-row history refs carry their own document pins.
 assert refs==[h['paired_reference']for h in b['complete_history_refs']]
 assert len(refs)==len(i['all_context_refs'])
 for r0,r1 in zip(i['all_context_refs'],refs):
  for field in ['document','json_pointer','canonical_sha256','canonical_bytes','commitment_id','facet_id','occurrence_index']:
   assert r0[field]==r1[field]
 assert b['question_proposal_probe_feedback']['question']==i['current_context']['current_remaining_operand']
 assert b['question_proposal_probe_feedback']['actual_query_id']==f"binding-{b['binding_index']}"
parent_by={r['commitment_id']:r for r in inv['questions']}
assert set(parent_by)=={r['commitment_id']for r in ps}
for r in ps:
 i=parent_by[r['commitment_id']]
 for k in ['question','completion_test','next_action','full_question_ref','all_literal_parent_fields_ref']:
  assert r[k]==i[k]
 assert not r['full_parent_closed']
all_source_actions=load(P.parent/'continuity-prep/generated/all-literal-source-actions-v1.json')['source_actions']
global_ordinals={r['inventory_ordinal']for r in acts}
assert global_ordinals=={0,1,2,9,10,11,31,35,36,37,41,42}
action_by={r['commitment_id']:r for r in inv['source_actions']};assert len(action_by)==12
for r in acts:
 assert r['full_literal_action']==all_source_actions[r['inventory_ordinal']]
 assert r['full_literal_action']==action_by[r['full_literal_action']['commitment_id']]

q=load(A/'questions-before-constructor-v1.json.gz');assert not q['constructors_selected']
questions=q['queries'];assert len(questions)==609
qid={r['id']for r in questions};assert len(qid)==609
assert {f'binding-{i}'for i in range(575)}<=qid
orders=load(A/'physical-query-orders-v1.json.gz')['orders'];assert len(orders)==1218
assert set(r['question_id']for r in orders)==qid
assert all(sum(r['question_id']==qid0 for r in orders)==2 for qid0 in qid)
before=load(A/'before-constructor-primary-reads-v1.json.gz')
profiles=load(A/'authored-source-profiles-and-primary-reads-v1.json.gz')
original=load(A/'literal-action-original-primary-reads-v1.json.gz')
after=load(A/'after-feedback-source-search-and-primary-reads-v1.json.gz')
assert len(before['reads'])==516 and before['missing']==[]
assert len(profiles['actual_primary_reads'])==58
assert len(original['actual_primary_reads'])==32 and len(original['actual_resolved_source_cards'])==14
assert len(after['actual_primary_reads'])==39 and len(after['actual_reviewed383_queries'])==6
source_cache={};spanchecks=[]
for phase,rows in [('before',before['reads']),('authored',profiles['actual_primary_reads']),('literal-actions',original['actual_primary_reads']),('after',after['actual_primary_reads'])]:
 for r in rows:
  pin0=r['source'];key=(pin0['path'],pin0['sha256'])
  if key not in source_cache:source_cache[key]=checked(pin0).decode(errors='replace').splitlines()
  literal=source_cache[key][r['start_line']-1:r['end_line']]
  assert literal==r['literal_lines'],(phase,pin0['path'],r['start_line'])
  spanchecks.append({'phase':phase,'path':pin0['path'],'start_line':r['start_line'],'end_line':r['end_line'],'source_sha256':pin0['sha256'],'literal_bytes_verified':True})
assert all(not x['source_theorem_imported']for x in profiles['profiles'].values())
assert before['mirror_mutations']==profiles['mirror_mutations']==original['mirror_mutations']==after['mirror_mutations']==0
assert after['actual_Source_instances']==after['native_checker_calls']==0
beforeseal=load(A/'before-constructor-seal-v1.json')
advice=load(A/'advisory-v1.json');assert beforeseal['utc']<advice['utc']
checks=load(P/'independent-checks-v1.json');assert checks['status']=='PASS'
out={'schema':'Theory375FreshGeometryLiteralCoverageSourceAudit-v1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS',
 'advisory':pin(A/'advisory-v1.json'),'author_seal':pin(A/'seal-v1.json'),'sealed_pins_verified':len(sealed),
 'facets':193,'individually_authored_distinct_tests':193,'bindings':575,'paired_history_occurrences':1398,'parents':16,'literal_global_ordinals':sorted(global_ordinals),
 'all_full_current_contexts_and_original_operative_guards_exact':True,'all_parent_completion_records_exact':True,'history_each_document_pin_preserved':True,
 'convenience_field_qualification':{'null_facet_current_guards':77,'null_binding_literal_current_guards':269,'null_binding_summary_original_completion_test':260,'reason':'The author convenience projections only select literal_registered_guards/original_parent_completion_test; historical context variants carry differently named guard fields and complete parent records. No omitted full context is inferred from the null projections. Root must resolve full current_context and parent question records.',
 'resolved_guard_locations':[{'binding_index':r['binding_index'],'commitment_id':r['commitment_id'],'facet_id':r['facet_id'],'full_context_guard_field_names':[k for k,v in r['current_context'].items()if 'guard' in k and v is not None],'full_context_canonical_sha256':hashlib.sha256(canon(r['current_context'])).hexdigest(),'actual_parent_completion_test':parent_by[r['commitment_id']]['completion_test']}for r in bs]},
 'before_physical_questions':609,'before_two_pool_orders':1218,'source_spans':spanchecks,'distinct_source_files':len(source_cache),
 'source_reading_boundary':'All stored selected spans are exact primary bytes; full paper/theorem verification is not inferred from source exposure or counts. Role applicability rejects unavailable receiver premises.',
 'semantic_review':'Reviewer read every authored facet test in TSV, every source-role applicability/guard list, all twelve original-action receiver passes, full new geometry proof and record statements. Independent exact arithmetic covers core admitted candidate families; source-import claims stay imports.',
 'root_qualifications':[{'facet_index':149,'facet_id':fs[149]['facet_id'],'qualification':'Author packet says entropy minimum remains pending; fresh integral result answers only declared compact ray/unit-period Shannon question. Root should integrate the exact specialized completion without closing broader VN/RDIC/Work2 parents.'},
 {'record_id':'t375-native-uncentered-fine-grid-radial-power-square','qualification':'Physical C5 H1 period marking is supplied in the separate new marked-comparison record. Preserve old sealed wording and qualify root current remaining debt to Fermat/SNC/forcing/choice variance.'}],
 'blocking_issues':[],'automatic_promotions':0,'nativeports':0,'root_adjudication_required':True}
(P/'source-coverage-audit-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','facets':193,'bindings':575,'contexts':1398,'source_spans':len(spanchecks),'source_files':len(source_cache)}))
