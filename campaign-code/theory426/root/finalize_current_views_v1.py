from pathlib import Path
from hashlib import sha256
import json,copy
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'campaign-code/theory426/root'
def read(p):return json.loads((ROOT/p).read_bytes())
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(n,x):
 p=D/n;b=canonical(x)+b'\n';assert len(b)<100000000
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
 return pin(p)
oldsel=pin(D/'selected-records-input-v1.json');sel=read(oldsel['path']);rows=sel['records'];oldby={r['ordinal']:r for r in read('campaign-code/theory425/root/selected-records-input-v2.json')['records']}
repl={x['previous_guard']:x['current_guard']for x in read('campaign-code/theory426/root/completed-guard-precedence-v1.json')['rows']}
for r in rows:
 r['guards']=[repl.get(g,g)for g in r['guards']]
 if r['id']in ['t426-geometry-support','t426-geometry-conic']:
  r['consumed_test_ordinals']=sorted(set(r['consumed_test_ordinals']+[88]));r['consumer_test_ordinals']=r['consumed_test_ordinals'];r['parents']=sorted(set(r['parents']+oldby[88]['parents']))
sel.update(previous_selection=oldsel,root_change='Explicit separate support/conic consumption by88; current AS3 review guard updated after completed independent review. No new result or original comparison claim.')
sp=put('selected-records-input-v2.json',sel)
prevmeta=pin(D/'completed-scoped-operands-v1.json');meta=read(prevmeta['path']);meta['previous_current_metadata']=prevmeta
for r in meta['rows'][11:]:
 i=next(i for i,x in enumerate(rows)if x['id']==r['operand']);r['qualified_records']=[dict(manifest=sp,json_pointer='/records/'+str(i))];r['guards']=rows[i]['guards'];r['consumer_test_ordinals']=rows[i]['consumed_test_ordinals']
mp=put('completed-scoped-operands-v2.json',meta)
priorq=pin(D/'reviewed-record-receiver-qualifications-v2.json');q=read(priorq['path']);qt={x['record_id']:x for x in q['qualifications']}
tests=read('campaign-code/theory426/root/current-test-decisions-v1.json');bytest={n:[r for r in rows if n in r['consumed_test_ordinals']]for n in range(1,90)}
for t in tests['tests']:
 n=t['ordinal'];rs=bytest[n];t['current_qualified_records']=[dict(manifest=sp,json_pointer='/records/'+str(rows.index(r)),full_record_preserved=True)for r in rs]
 t['current_statement']=' '.join(dict.fromkeys(r['statement']for r in rs));t['actual_receiver']='Distinct current receivers: '+' | '.join(dict.fromkeys(r['actual_receiver']for r in rs))
 oldid=oldby[n]['id'];t['current_guards']=list(dict.fromkeys(qt[oldid]['current_guards']+[g for r in rs for g in r['guards']]+['The exact completed-scoped operand metadata supersedes only named obsolete missing-input/status clauses. Every other original hypothesis, question, coefficient/domain/marking guard and completion condition is retained.']))
 t['completed_scoped_operand_metadata']=mp
tp=put('current-test-decisions-v2.json',tests)
ta=read('campaign-code/theory426/root/test-adjudication-v1.json');ta.update(root_test_decisions=tp,selected_records=sp,completed_scoped_operands=mp,test_overrides=[{k:t[k]for k in ['ordinal','current_statement','actual_receiver','remaining_operand','next_exact_test','current_guards']}for t in tests['tests']])
tap=put('test-adjudication-v2.json',ta)
for r in q['qualifications']:
 proj=r.get('current_receiver_projection',{});n=proj.get('test_ordinal')
 if n:
  t=tests['tests'][n-1];r.update(current_statement=t['current_statement'],current_actual_receiver=t['actual_receiver'],current_guards=t['current_guards']);proj['test_handoff']=dict(manifest=tp,json_pointer='/tests/'+str(n-1),full_record_preserved=True);proj['selected_records']=t['current_qualified_records']
 if r['record_id'].startswith('t426-'):
  i=next(i for i,x in enumerate(rows)if x['id']==r['record_id']);sr=rows[i];r.update(historical_record_sha256=sha256(canonical(sr)).hexdigest(),historical_record_manifest=sp,exact_selected_record=dict(manifest=sp,json_pointer='/records/'+str(i),full_record_preserved=True),current_guards=sr['guards'])
 r['current_completion_precedence']=mp
q.update(previous_qualifications=priorq,current_selection=sp,current_test_decisions=tp,current_completed_scoped_operands=mp)
qp=put('reviewed-record-receiver-qualifications-v3.json',q)
print(json.dumps(dict(selection=sp,tests=tp,test_adjudication=tap,qualifications=qp,completed=mp)))
