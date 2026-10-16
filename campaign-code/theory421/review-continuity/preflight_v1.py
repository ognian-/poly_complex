"""Inventory present consumer packets. Missing inputs are pending, never a pass."""
from common_v1 import *
I,IN,S,B,T,ctx,V,ctxby,op=opening();idx={pair(b):i for i,b in enumerate(B)};roles={};missing=[]
for role,fs in LITERAL_FILES.items():
 present=[]
 for f,key in fs:
  if not (R/f).exists():missing.append(f);continue
  present.extend(r for r,rr in rows(f,key))
 roleview=read(I['roles'][role])['literal_binding_obligations'];must=set(roleview['mandatory_literal_binding_indices']);found={idx[pair(r)]for r in present};assert len(found)==len(present) and found<=must
 roles[role]=dict(present=len(found),required=len(must),missing=len(must-found))
coverage={}
for label,files,expected,fn in [
 ('discovery',DISCOVERY_FILES,{(r['id'],n)for r in read(IN['new_discovery_handoff'])['questions']for n in r['tests']},lambda r:(r.get('discovery_id',r.get('question_id')),r['consumer_test_ordinal'])),
 ('source',SOURCE_FILES,{(*skey(r),r['consumer_test_ordinal'])for r in read(IN['source_consumer_probes'])['rows']},lambda r:(*skey(r),r['consumer_test_ordinal'])),
 ('discussion',DISCUSSION_FILES,{(q['persistent_question_id'],n)for q in read(IN['discussion_supplement'])['commitments']for n in q['consumer_test_ordinals']},lambda r:(discussion_id(r),r['consumer_test_ordinal']))]:
 seen=set();views=0
 for f in files:
  if not (R/f).exists():missing.append(f);continue
  for r,rr in rows(f):seen.add(fn(r));views+=1
 assert seen<=expected,(label,seen-expected)
 coverage[label]=dict(present_pairs=len(seen),required=len(expected),views=views,missing_pairs=sorted(expected-seen,key=str))
print(json.dumps(dict(status='PENDING-INPUTS'if missing else'INPUT-COVERAGE-PASS',roles=roles,coverage=coverage,missing=missing),indent=2))
