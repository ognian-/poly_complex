"""Freeze exact binding needs before the bounded producer search.
Only reads predecessor evidence; never turns facet context into execution.
"""
from pathlib import Path
import gzip,json,hashlib,datetime,collections
P=Path(__file__).resolve().parent; ROOT=P.parents[2]
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 p=ROOT/p;return json.load(gzip.open(p,'rt') if p.suffix=='.gz' else p.open())
def save(name,x,compressed=False):
 b=json.dumps(x,sort_keys=True,ensure_ascii=False,indent=None if compressed else 2,allow_nan=False).encode()+b'\n'
 if compressed:
  with (P/name).open('wb')as f:
   with gzip.GzipFile(filename='',mode='wb',fileobj=f,mtime=0)as g:g.write(b)
 else:(P/name).write_bytes(b)
def ptr(x,p):
 for k in p.strip('/').split('/'):
  k=k.replace('~1','/').replace('~0','~');x=x[int(k)] if isinstance(x,list) else x[k]
 return x
def decode(x):
 if isinstance(x,str) and x[:1] in ['{','[']:
  try:return json.loads(x)
  except Exception:pass
 return x
def need(x):
 x=decode(x)
 if isinstance(x,dict):
  for k in ['exact_primary_remaining_operand','exact_prepared_pending_mathematics','inherited_typed_remaining_operand','required_operand','current_remaining_operand']:
   if k in x:return need(x[k])
 return x
def prepare():
 wholep='campaign-code/theory387/successor-prep/whole-view-assignment-v2.json';covp='campaign-code/theory387/root/complete-receiver-coverage-v1.json';invp='campaign-code/theory386/continuity-prep/generated/operative-inventory-v1.json';contextp='campaign-code/theory386/continuity-prep/generated/all-context-occurrences-v1.json'
 W=read(wholep);C=read(covp);I=read(invp);H=read(contextp)
 sp=I['documents']['opening_scope']['path'];S=read(sp)
 assert pin(sp)==I['documents']['opening_scope']
 for x in H['contexts']:
  v=ptr(S,x['json_pointer']);b=canonical(v)
  assert len(b)==x['canonical_bytes'] and hashlib.sha256(b).hexdigest()==x['canonical_sha256'],x['json_pointer']
 ints=read('campaign-code/theory388/integral-history/all750-receiver-prospective-questions-v1.json.gz')
 anas=read('campaign-code/theory388/analytic/literal-binding-questions-v1.json')['rows']
 geos=read('campaign-code/theory388/geometry/binding-reviews-v1.json.gz')['rows']
 bykey={}
 for r in ints:bykey[(r['commitment_id'],r['facet_id'])]=('integral-history',r)
 for r in anas:bykey[(r['commitment_id'],r['facet_id'])]=('analytic',r)
 for r in geos:bykey[(r['commitment_id'],r['facet_id'])]=('geometry',r)
 assert len(bykey)==2290
 parent={r['commitment_id']:r for r in I['parent_records']}
 registered_questions={}
 def collect(x,p=''):
  if isinstance(x,dict):
   ident=x.get('facet_id',x.get('id'))
   if isinstance(ident,str) and isinstance(x.get('question'),str) and ident not in registered_questions:registered_questions[ident]=(p,x)
   for k,v in x.items():collect(v,p+'/'+k.replace('~','~0').replace('/','~1'))
  elif isinstance(x,list):
   for i,v in enumerate(x):collect(v,p+'/'+str(i))
 collect(S)
 rows=[];extraction_debt=[];question_repairs=[]
 for wi,w in enumerate(W['operative_binding_assignments']):
  idx=w['operative_incidence_index'];key=(w['commitment_id'],w['facet_id']);r=I['incidences'][idx];lane,a=bykey[key];v=ptr(S,r['latest_context_ref']['json_pointer']);cr=ptr(C,w['current_residual_ref']['json_pointer']);old=ptr(C,w['current_receiver_review_ref']['json_pointer']);pr=parent[key[0]]
  assert tuple(old[k]for k in ['commitment_id','facet_id'])==key
  if lane=='integral-history':q=a['original_request'];original_guards_ref='full_historical_qualifications'
  elif lane=='analytic':q=a['original_question'];original_guards_ref='original_context'
  else:q=a['literal_original_and_latest_context'].get('pending_question_statement',a['literal_original_and_latest_context'].get('explicit_prospective_request',a['original_completion_test']));original_guards_ref='original_guards'
  original_question_ref=None;registered_tests=None
  if key[1] in registered_questions:
   qp,qr=registered_questions[key[1]]
   if q!=qr['question']:question_repairs.append(dict(binding_index=wi,old_question=q,correct_original_question=qr['question'],original_was_bare_id=q==key[1],source_json_pointer=qp+'/question'))
   registered_tests={k:qr[k] for k in ['completion_test','test','tests','next_exact_test','next_test','falsifier'] if k in qr}
   q=qr['question'];original_question_ref=dict(manifest=I['documents']['opening_scope'],json_pointer=qp+'/question',canonical_sha256=hashlib.sha256(canonical(q)).hexdigest())
  assert q!=key[1],key
  completion=v.get('literal_registered_completion_test',v.get('direction_completion_test',registered_tests if registered_tests else q))
  guards=v.get('literal_registered_guards',v.get('current_receiver_guards',v.get('guards')))
  if guards is None:extraction_debt.append(dict(binding_index=wi,reason='no named guard field in latest context'))
  required=need(cr)
  request=' '.join([key[1],key[0],str(q),json.dumps(required,ensure_ascii=False) if not isinstance(required,str) else required])
  query=request if len(request)<=4096 else request[:4096]
  rows.append(dict(binding_index=wi,operative_incidence_index=idx,commitment_id=key[0],facet_id=key[1],lane=lane,original_parent_question=pr['original_question'],original_parent_completion_test=pr['original_completion_test'],literal_facet_question=q,original_question_ref=original_question_ref,original_registered_test_payload=registered_tests,literal_completion_test=completion,literal_context_ref=r['latest_context_ref'],all_historical_context_indices=w['all_historical_context_indices'],original_binding_ref=w['full_literal_binding_ref'],current_residual=cr,current_residual_ref=w['current_residual_ref'],exact_missing_input=required,registered_producer_obligation=dict(commitment_id=key[0],facet_id=key[1],full_original_question_retained=True),guards=guards,guards_authority='Frozen original receiver guards, not current candidate or source proximity',prior_completed_clauses=old.get('current_completed_clause_inputs',[]),query=query,full_query_sha256=hashlib.sha256(request.encode()).hexdigest(),query_was_truncated=len(request)>4096,query_authority='prospective written/contract producer search only; no mathematical transfer or first-origin claim'))
 assert len(rows)==2290 and len(set(x['commitment_id']for x in rows))==63 and len(set(x['facet_id']for x in rows))==556
 assert not extraction_debt,extraction_debt
 sources=[wholep,covp,invp,contextp,sp,'campaign-code/theory388/integral-history/all750-receiver-prospective-questions-v1.json.gz','campaign-code/theory388/analytic/literal-binding-questions-v1.json','campaign-code/theory388/geometry/binding-reviews-v1.json.gz','search-current.json','atlas-deltas/theory387/checked-source-services-v1.json']
 save('literal-producer-questions-v3.json.gz',dict(schema='Theory388ContinuityLiteralProducerQuestions-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0,root_adjudicated=False,rows=rows),True)
 save('question-freeze-v3.json',dict(schema='Theory388ContinuityQuestionFreeze-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),inputs=[pin(p)for p in sources],questions=pin(P/'literal-producer-questions-v3.json.gz'),counts=dict(bindings=len(rows),parents=63,facets=556,all_contexts_verified=5307,completed_whole_input_prefix=len(W['completed_whole_inputs']['assignments']),source_actions=len(W['source_action_assignments'])),extraction_debt=extraction_debt,query_truncations=sum(r['query_was_truncated']for r in rows),authority='Prospective bounded missing-producer investigations; completion requires subsequent root mathematics.'))
 save('search-configuration-v3.json',read('search-current.json'))
 save('question-repairs-v3.json',dict(schema='Theory388LiteralQuestionRepairs-v2',repairs=question_repairs,bare_id_repairs=sum(x['original_was_bare_id']for x in question_repairs),all_earlier_probes_retained=True,earlier_probes_not_used_as_final_literal_evidence=True))
 print('frozen',len(rows),'questions, all5307 context digests verified, completed prefix',len(W['completed_whole_inputs']['assignments']))

if __name__=='__main__':prepare()
