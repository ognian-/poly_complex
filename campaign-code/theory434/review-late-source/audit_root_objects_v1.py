import json,hashlib,collections
from pathlib import Path
R=Path('/home/ogi-agent/github/poly_complex');D=R/'campaign-code/theory434/review-late-source';B=R/'campaign-code/theory434/root'
def read(n):return json.loads((B/(n+'.json')).read_text())
s=read('selected-records-v1');q=read('receiver-qualifications-v2');p=read('paper-facet-adjudication-v1');t=read('primary89-adjudication-v1');h=read('paper-pending-handoff-v1');issues=[]
ids={x['id'] for x in s['records']};qq={x['record_id']:x for x in q['qualifications']}
assert len(ids)==38 and s['record_count']==38
assert all(not x['native_composable'] and not x['semantic_executable'] and not x['full_parent_closed'] for x in s['records'])
assert all(x in qq for x in ids)
assert all(qq[x['id']]['current_statement']==x['statement'] and qq[x['id']]['current_actual_receiver']==x['actual_receiver'] for x in s['records'])
assert {x['ordinal'] for x in t['tests']}==set(range(1,90))
assert all(x['root_adjudicated'] and not x['full_parent_closed'] and x['remaining_operand'] and x['next_exact_test'] and x['original_remaining_operand_preserved'] for x in t['tests'])
assert len(p['rows'])==270 and p['triage_closed']==195 and p['receiver_facets_pending']==75
assert len(p['bounded_nonmatches'])==39 and len(p['source_followups'])==156
assert len({x['id'] for x in p['source_followups']})==156
assert set(h['pending_facet_ids'])=={x['facet_id'] for x in p['rows'] if x['kind']=='receiver-transfer'}
assert {x['source_facet_id'] for x in p['source_followups']} <= {x['facet_id'] for x in p['rows'] if x['kind']=='source-triage'}
for i in [14,24,34,45,46,71,98,106,173,254]:assert p['rows'][i].get('root_current_correction')
# Validate every explicitly pinned root object and all selected evidence against current bytes.
checks=0
seen=set()
for owner in [s,q,t,h]:
 refs=[]
 def walk(x):
  if isinstance(x,dict):
   if 'path' in x and 'sha256' in x and isinstance(x['path'],str):refs.append(x)
   else:
    for v in x.values():walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
 walk(owner)
 for pin in refs:
  key=(pin['path'],pin['sha256'])
  if key in seen:continue
  seen.add(key)
  f=Path(pin['path']);f=f if f.is_absolute() else R/f
  if not f.exists():issues.append({'missing':str(f)});continue
  b=f.read_bytes();checks+=1
  if hashlib.sha256(b).hexdigest()!=pin['sha256']:issues.append({'changed':str(f)})
out={'schema':'Theory434IndependentRootObjectsAudit-v1','selected38':True,'current_qualification_matches_selected38':True,'no_new_native_or_full_parent_closure':True,'all89_distinct_present_and_pending_residual_retained':True,'paper270_195triage39nonmatch156followup75transfer':True,'all10_current_correction_slots_present':True,'pin_checks':checks,'pin_issues':issues,'pins':[{ 'path':str(B/(n+'.json')),'sha256':hashlib.sha256((B/(n+'.json')).read_bytes()).hexdigest()} for n in ['selected-records-v1','receiver-qualifications-v2','paper-facet-adjudication-v1','primary89-adjudication-v1','paper-pending-handoff-v1']],'automatic_promotions':0,'runtime_validation':'PENDING exact installed434 config and frontend; this receipt is not runtime evidence'}
(D/'root-objects-audit-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='pins'},indent=2))
