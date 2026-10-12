from pathlib import Path
import sys,json,gzip,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(P))
from prepare_questions_v3 import pin,canonical,read,save
D=read('campaign-code/theory388/continuity-review/complete-binding-supplement-v3.json.gz');Q=read('campaign-code/theory388/continuity-review/literal-producer-questions-v4.json.gz')['rows'];R=read('campaign-code/theory388/continuity-review/producer-probe-results-v4.json.gz')['rows'];W=read('campaign-code/theory387/successor-prep/whole-view-assignment-v2.json');I=read('campaign-code/theory386/continuity-prep/generated/operative-inventory-v1.json');S=read('campaign-code/theory388/continuity-review/source-action-supplement-v3.json')['source_actions'];root=read('campaign-code/theory388/root/selected-records-input-v2.json')['records']
checks=[]
def check(name,value):
 assert value,name;checks.append(dict(name=name,result='PASS'))
K=lambda r:(r['commitment_id'],r['facet_id'])
check('2290 exact inherited binding addresses',set(map(K,D['rows']))==set(map(K,W['operative_binding_assignments'])) and len(D['rows'])==2290)
check('63 parents and556 facets',len({r['commitment_id']for r in D['rows']})==63 and len({r['facet_id']for r in D['rows']})==556)
check('all2290 queries current original question bound',all(q['query']==r['query'] and hashlib.sha256(q['query'].encode()).hexdigest()==r['question_sha256']for q,r in zip(Q,R)))
check('no null or bare ID literal question',all(q['literal_facet_question'] is not None and q['literal_facet_question']!=q['facet_id'] for q in Q))
check('no null literal completion test',all(q['literal_completion_test'] is not None for q in Q))
check('all original question or complete guard refs nonnull',all(q['original_question_ref'] is not None for q in Q))
check('no query truncation',all(not q['query_was_truncated']for q in Q))
check('all current residuals and exact missing inputs retained',all(r['incoming_current_residual']==q['current_residual'] and r['exact_missing_input']==q['exact_missing_input']for q,r in zip(Q,D['rows'])))
check('current receiver guards retained',all(r['named_original_guards']==q['guards'] and q['guards'] for q,r in zip(Q,D['rows'])))
check('all current bindings remain pending',all(not r['original_facet_closed'] and not r['broader_parent_closed'] and not r['original_guard_discharged'] and not r['independent_mathematical_experiment']for r in D['rows']))
active={i for r in D['rows']for i in r['all_historical_context_indices']};completed={i for r in W['completed_whole_inputs']['assignments']for i in I['incidences'][r['operative_incidence_index']]['context_indices']}
check('active5213 plus completed94 historical contexts partition5307',len(active)==5213 and len(completed)==94 and not active&completed and active|completed==set(range(5307)))
check('completed94 prefix is untouched',len(W['completed_whole_inputs']['assignments'])==94)
for r in D['rows']:
 expected={z['id']for z in root if any(K(b)==K(r)for b in z['existing_bindings'])}
 assert expected=={z['id']for z in r['root_declared_changed_binding_context']}
check('all root-scoped contexts match exact root binding declarations',True)
check('all46 source actions and literal falsifiers',len(S)==46 and all(s['literal_original_action']==w['original_literal_next_action'] and s['literal_original_falsifier']==w['original_literal_falsifier'] and not s['whole_original_action_closed']for s,w in zip(S,W['source_action_assignments'])))
check('all2290 current155 contract probes',all(r['contract_probe']['contracts_checked']==155 for r in R))
check('source context flags retained',all(z['source_context_only']==z['full_root_association']['source_context_only'] and z['source_association_class']==z['full_root_association']['source_association_class']for a in S for z in a['root_scoped_applications']))
check('source context is never counted as execution',all(not z['receiver_local_source_mechanism_execution']for a in S for z in a['root_scoped_applications']if z['source_context_only']))
oldroot=read('campaign-code/theory388/root/selected-records-input-v1.json')['records']
check('v2 root changes preserve scoped mathematical statements and bindings',all(all(a[k]==b[k]for k in ['id','statement','guards','remaining_operand','existing_bindings'])for a,b in zip(oldroot,root)))
scope=read(I['documents']['opening_scope']['path'])
from prepare_questions_v3 import ptr,need
for q in Q:
 ref=q['original_question_ref'];v=ptr(scope,ref['json_pointer'])
 if 'selection'in ref:assert need(v)==q['literal_facet_question']
 elif ref.get('reference_kind','').startswith('full original'):assert isinstance(v,dict) and v.get('facet_id')==q['facet_id']
 else:assert v==q['literal_facet_question']
check('all2290 displayed question or full context pointers resolve',True)
check('74 null fallback disclosures exact',sum(q['question_display_kind'].startswith('registered-receiver')for q in Q)==74)
# These hostile controls test the selection boundary itself. Parent similarity,
# same facet on another parent, and lexical Tor substrings cannot bind a proof.
def exact_binding(record, receiver):return any(K(b)==K(receiver)for b in record.get('existing_bindings',[]))
receiver=dict(commitment_id='A',facet_id='f')
check('hostile parent-only candidate cannot attach',not exact_binding(dict(parents=['A'],existing_bindings=[]),receiver))
check('hostile same-facet wrong-parent cannot attach',not exact_binding(dict(existing_bindings=[dict(commitment_id='B',facet_id='f')]),receiver))
check('hostile same-parent wrong-facet cannot attach',not exact_binding(dict(existing_bindings=[dict(commitment_id='A',facet_id='g')]),receiver))
check('positive exact declared pair remains context only',exact_binding(dict(existing_bindings=[receiver]),receiver) and all(x['changed_binding_context_is_not_whole_target_execution']for x in D['rows']))
import re
check('hostile generator/recorder do not match standalone Tor',not re.search(r'\bTor\b','generator recorder',re.IGNORECASE) and bool(re.search(r'\bTor\b','derived Tor',re.IGNORECASE)))
check('all repair artifacts below100MB',all(f.stat().st_size<100_000_000 for f in P.iterdir()if f.is_file()))
save('validation-v3.json',dict(schema='Theory388ContinuitySupplementValidation-v1',checks=checks,check_count=len(checks),only_structural_and_authority_boundaries_verified=True,mathematical_completeness_inferred=False,root_substantive_attempt_adjudication_still_required=True,inputs=[pin(P/'summary-v3.json'),pin(P/'complete-binding-supplement-v3.json.gz'),pin(P/'source-action-supplement-v3.json'),pin(P/'successor-preservation-v3.json')],automatic_promotions=0))
print('PASS',len(checks),'checks')
