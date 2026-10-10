"""Read-only full reference intake, no Source/search construction or promotion."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import sys
sys.dont_write_bytecode = True
R=Path(__file__).resolve().parents[3]
O=Path(__file__).resolve().parent
A=R/'campaign-code/theory368/scope-design/assignment-view-v1.json'
S=R/'campaign-code/theory368/execution-scope-v1.json'
C=R/'campaign-code/theory368/scope-design/geometry-context-v1.json'

def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def ptr(x,p):
 for k in p.split('/')[1:]:
  k=k.replace('~1','/').replace('~0','~');x=x[int(k)] if isinstance(x,list) else x[k]
 return x

def walk(x):
 if isinstance(x,dict):
  yield x
  for v in x.values():yield from walk(v)
 elif isinstance(x,list):
  for v in x:yield from walk(v)

raws={str(p.relative_to(R)):p.read_bytes() for p in (A,S,C)}
data={p:json.loads(b) for p,b in raws.items()}
a=data[str(A.relative_to(R))];s=data[str(S.relative_to(R))];c=data[str(C.relative_to(R))]
refs=set();values=[]
def resolve(r):
 p=r.get('manifest',a['scopes'].get(r.get('scope_key')))['path'];m=r.get('manifest',a['scopes'].get(r.get('scope_key')))
 if p not in raws:
  raws[p]=(R/p).read_bytes();data[p]=json.loads(raws[p])
 b=raws[p]
 assert sha256(b).hexdigest()==m['sha256'] and len(b)==m['bytes']
 key=(p,r['json_pointer'],r['canonical_sha256'])
 v=ptr(data[p],r['json_pointer']);assert sha256(canon(v)).hexdigest()==r['canonical_sha256']
 if key not in refs:refs.add(key);values.append(v)
 return v
for r in walk(c):
 if {'json_pointer','canonical_sha256'}<=r.keys() and ('manifest'in r or 'scope_key'in r):resolve(r)
# Consult every assigned variant; retain its whole record, not an excerpt.
facets=sorted(set(c['operative_facet_records'])|set(c['all_other_historical_facet_records']))
variant_count=0
for fid in facets:
 for v in a['facet_records'][fid]['variants']:resolve(v['full_record']);variant_count+=1
for cid in c['parent_records']:resolve(a['parents'][cid]['full_parent'])
for fid in c['pending_candidate_records']:
 for v in a['pending_candidates'][fid]['variants']:resolve(v['full_record'])
for ident in c['inherited_manual_source_action_records']:resolve(a['inherited_manual_source_actions'][ident]['full_action'])
for ident in c['auxiliary_test_route_action_records']:
 for rr in walk(a['auxiliary_requests'][ident]):
  if {'json_pointer','canonical_sha256'}<=rr.keys() and ('manifest'in rr or 'scope_key'in rr):resolve(rr)
# All1508 variants remain present in the complete assignment. This check does
# not assert that all are this owner's active incidences.
all_variants=sum(len(v['variants']) for v in a['facet_records'].values())
assert all_variants==1508
summary=[]
for fid in facets:
 guards=[];tests=[]
 for vv in a['facet_records'][fid]['variants']:
  v=resolve(vv['full_record'])
  for row in walk(v):
   for k in ['guards','tests','completion_test','remaining_operand','current_remaining_operand','original_tests']:
    if k in row and row[k]:
     (guards if k=='guards' else tests).append({'field':k,'value':row[k]})
 summary.append({'facet_id':fid,'full_variant_refs':[v['full_record'] for v in a['facet_records'][fid]['variants']],'preserved_guard_occurrences':guards,'preserved_tests_and_operands':tests})
result={'schema':'Theory368GeometryCompleteReferenceConsultation-v1','frozen_at_utc':datetime.now(timezone.utc).isoformat(),'automatic_promotions':0,'Source_owner_started':False,'constructor_selected':False,'full_assignment_variants_preserved':all_variants,'geometry_facet_ids':len(facets),'geometry_variants_consulted':variant_count,'unique_refs_checked':len(refs),'operative_receiver_incidences':sum(len(f['owner_receiver_interpretations']) for f in c['operative_facet_records'].values()),'parent_count':len(c['parent_records']),'candidate_count':len(c['pending_candidate_records']),'auxiliary_count':len(c['auxiliary_test_route_action_records']),'manual_action_count':len(c['inherited_manual_source_action_records']),'facet_context':summary,'authority':'Reference conservation/intake only; no mathematical construction, coverage attempt, or promotion.'}
with (O/'complete-reference-consultation-v1.json').open('x') as f:json.dump(result,f,indent=2,ensure_ascii=False);f.write('\n')
print({k:v for k,v in result.items() if k not in ['facet_context']})
