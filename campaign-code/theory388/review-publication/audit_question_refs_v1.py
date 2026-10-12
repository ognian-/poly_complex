import json,gzip,hashlib,collections
from pathlib import Path
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
p='campaign-code/theory388/continuity-review/complete-binding-supplement-v3.json.gz'
S=json.loads(gzip.decompress((R/p).read_bytes()))['rows'];cache={};pins={};counts=collections.Counter();fail=[]
def canonical(v):return json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def doc(ref):
 p=ref['path']
 if p not in cache:
  b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest());cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 assert ref==pins[p]
 return cache[p]
def pointer(x,p):
 for s in p.split('/')[1:]:
  s=s.replace('~1','/').replace('~0','~');x=x[int(s)]if isinstance(x,list)else x[s]
 return x
def need(x):
 if isinstance(x,str)and x[:1]in '[{':
  try:x=json.loads(x)
  except json.JSONDecodeError:pass
 if isinstance(x,dict):
  for k in ['exact_primary_remaining_operand','exact_prepared_pending_mathematics','inherited_typed_remaining_operand','required_operand','current_remaining_operand']:
   if k in x:return need(x[k])
 return x
for r in S:
 try:
  q=r['original_question_ref'];v=pointer(doc(q['manifest']),q['json_pointer'])
  if 'canonical_sha256'in q:assert hashlib.sha256(canonical(v)).hexdigest()==q['canonical_sha256'];counts['canonical_original_question_pointers']+=1
  elif 'selected_value_sha256'in q:
   v=need(v);assert v==r['literal_original_question'];assert hashlib.sha256(canonical(v)).hexdigest()==q['selected_value_sha256'];assert r['question_display_kind'].startswith('registered-receiver');counts['disclosed_registered_request_fallbacks']+=1
  else:
   assert q['reference_kind'];assert v is not None;counts['full_original_context_refs']+=1
  assert r['literal_completion_test']is not None and r['original_parent_question']is not None and r['original_parent_completion_test']is not None
  if r['completion_display_kind'].startswith('current-root'):
   z=r['literal_completion_test_ref'];assert need(pointer(doc(z['manifest']),z['json_pointer']))==r['literal_completion_test'];counts['disclosed_current_operand_fallbacks']+=1
 except Exception as e:fail.append(dict(row=r['binding_index'],error=repr(e)))
assert counts['canonical_original_question_pointers']==1399 and counts['disclosed_registered_request_fallbacks']==74 and counts['full_original_context_refs']==817 and counts['disclosed_current_operand_fallbacks']==54
report=dict(schema='Theory388IndependentQuestionReferenceAudit-v1',root_adjudicated=False,automatic_promotions=0,status='PASS'if not fail else'FAIL',counts=dict(counts),failures=fail,all2290_direct_or_context_pointers_checked=True,input=dict(path=p,sha256=hashlib.sha256((R/p).read_bytes()).hexdigest(),bytes=(R/p).stat().st_size),pinned_documents=list(pins.values()),interpretation='The74 fallback displays are registered completion requests, not recovered original wording. Their exact registered source values and full parent questions remain pinned. The54 completion displays select the exact missing operand from decoded current residual containers using the fixed need() key-priority convention; full raw containers are pinned, and no completed target is inferred.')
(O/'question-reference-audit-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k]for k in ['status','counts','failures']},indent=2))
