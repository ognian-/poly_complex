"""Independent integration-contract checks, separate from mathematical re-review."""
from pathlib import Path
from hashlib import sha256
import json,argparse,importlib.util
R=Path(__file__).resolve().parents[3];P=Path(__file__).resolve().parent
def read(path):return json.loads((R/path).read_text())
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def pin(path):
 b=(R/path).read_bytes();return dict(path=str(path),bytes=len(b),sha256=sha256(b).hexdigest())
def check_pin(p):
 assert type(p['bytes']) is int and p==pin(p['path']),p['path']
def audit(qualpath):
 records=read('campaign-code/theory439/root/selected-records-v2.json')['records']
 admission=read('campaign-code/theory439/root/mathematical-adjudication-v1.json')
 decisions={r['id']:r for r in admission['decisions']};assert len(decisions)==len(records)==11
 routing=read('campaign-code/theory439/root/atlas-parent-routing-v1.json')
 for p in routing['evidence']:check_pin(p)
 services=read('campaign-code/theory439/root/selected-services-v1.json')['services'];sids={s['id'] for s in services}
 assert len(sids)==3
 baseline=read('theory438-search-current-v2.json')['reviewed_frontier'];libraries=read(baseline['manifest']['path'])['libraries']
 oldrecords={r['id']:r for l in libraries for r in read(l['records']['path'])['records']}
 oldquals={q['record_id']:q for q in read(baseline['current_receiver_qualifications']['path'])['qualifications']}
 for p in baseline.get('qualification_overlays',[]):oldquals.update((q['record_id'],q) for q in read(p['path'])['qualifications'])
 knownparents={p for r in read('atlas-deltas/theory438/reviewed-records-v1.json')['records'] for p in r['parents']}
 parents={'hodge-kuga-satake-tensor','compiler-definable-algebraization'}; assert parents<=knownparents
 commitment={'k3':'paper-detour-k3-explicit-nikulin-abelian-bridge','octic':'paper-detour-octic-orbit-lattice-marking','moving':'paper-detour-curved-octic-integral-descent-extension'}
 for row in records:
  d=decisions[row['id']]; lane=row['id'].split('-')[1]
  assert row['statement']==d['statement'] and row['guards']==d['guards'] and row['remaining_operand']==d['remaining']
  assert set(row['parents'])==parents and row['canonical_family']==f't435-{lane}-paper-family'
  assert row['paper_commitment_id']==commitment[lane] and row['paper_commitment_id'] in row['paper_commitment_ids']
  assert set(row['paper_commitment_ids'])<=set(commitment.values())
  assert row['full_parent_closed'] is False and row['semantic_executable'] is False and row['root_adjudicated'] is True
  assert type(row['native_ports']) is int and row['native_ports']==0
  assert type(row['automatic_promotions']) is int and row['automatic_promotions']==0
  assert set(row['callable_services'])<=sids
  for p in row['evidence']:check_pin(p)
 qualification=read(qualpath);qs=qualification['qualifications'];assert len(qs)==11
 spec=importlib.util.spec_from_file_location('theory439_review_frontend',R/'apoly/reviewed_frontier_qualified_435.py')
 frontend=importlib.util.module_from_spec(spec);spec.loader.exec_module(frontend)
 owner=frontend.QualifiedReviewedFrontier.__new__(frontend.QualifiedReviewedFrontier)
 owner._qualifications={q['record_id']:q for q in qs}
 assert len({q['record_id'] for q in qs})==11
 issues=[]
 for q in qs:
  i=q['record_id'];row=oldrecords[i];old=oldquals.get(i,{})
  assert q['historical_record_sha256']==sha256(canonical(row)).hexdigest(),i
  assert old.get('current_statement',row['statement']) in q['current_statement'],i
  oldguards=old.get('current_guards',row['guards']);assert set(oldguards)<=set(q['inherited_guard_context']),i
  assert old.get('current_actual_receiver',row['actual_receiver']) in q['current_actual_receiver'],i
  assert q['native_execution'] is False and type(q['automatic_promotions']) is int and q['automatic_promotions']==0
  for p in q['evidence']:check_pin(p)
  for field in ('current_remaining_operand','current_next_exact_test'):
   if type(q.get(field)) is not str or not q[field].strip():issues.append({'record_id':i,'missing_field':field,'effect':'Frontend replacement falls back to historical record, potentially erasing an intervening qualification or exposing solved obligations.'})
  if all(q.get(f) for f in ('current_remaining_operand','current_next_exact_test')):
   view=owner.current_view(row)
   assert view['remaining_operand']==q['current_remaining_operand'] and view['next_exact_test']==q['current_next_exact_test']
   assert view['current_receiver_qualification']['inherited_guard_context']==q['inherited_guard_context']
 return dict(status='PASS' if not issues else 'BLOCKED',automatic_promotions=0,records=11,qualifications=11,
  canonical_families=sorted({r['canonical_family'] for r in records}),atlas_parents=sorted(parents),
  full_parent_closures=0,new_native_rules=0,independently_compared_mathematical_decisions=11,
  actual_frontend_current_view_method_checked=True,configured_owner_or_cli_execution_claimed=False,
  issues=issues,input_pins=[pin(p) for p in ('campaign-code/theory439/root/selected-records-v2.json',qualpath,'campaign-code/theory439/root/atlas-parent-routing-v1.json','campaign-code/theory439/root/mathematical-adjudication-v1.json','theory438-search-current-v2.json')])
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--qualifications',required=True);a.add_argument('--output',required=True);args=a.parse_args()
 result=audit(args.qualifications);(P/args.output).write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'status':result['status'],'issues':len(result['issues'])}))
