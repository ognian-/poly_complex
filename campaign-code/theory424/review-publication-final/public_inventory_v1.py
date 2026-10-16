"""Direct actual qualified owner reads for every selected424 record; no constructors."""
from pathlib import Path
from hashlib import sha256
import collections, json, sys
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier, canonical
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
cfg=read('theory424-search-current-v1.json')
ref=read('campaign-code/theory424/root/input-versions-v1.json')['inputs']['selected_records']
assert pin(ref['path'])==ref and ref['path']=='campaign-code/theory424/root/selected-records-input-v2.json'
selected=read(ref['path'])['records'];published=read('atlas-deltas/theory424/reviewed-records-v1.json')['records'];assert selected==published
owner=QualifiedReviewedFrontier(cfg)
try:
 info=owner.info();actual={r['id']:r for r in owner._records};assert len(actual)==len(owner._records)==len(info['ids']);assert set(actual)==set(info['ids']);assert len(selected)==89
 qref=cfg['reviewed_frontier']['current_receiver_qualifications'];assert pin(qref['path'])==qref
 qualifications={q['record_id']:q for q in read(qref['path'])['qualifications']}
 assert {r['id']for r in selected}<=set(qualifications)
 rows=[]
 for row in selected:
  assert actual[row['id']]==row
  view=owner.current_view(row);q=qualifications[row['id']]
  assert all(view[k]==v for k,v in row.items())
  extra={'current_receiver_qualification':q,'historical_statement':row['statement'],'historical_guards':row['guards'],'historical_remaining_operand':row['remaining_operand'],'historical_next_exact_test':row['next_exact_test'],'record_representation':'current-qualified-view; original bytes bound by historical_record_sha256'}
  assert set(view)==set(row)|set(extra) and all(view[k]==v for k,v in extra.items())
  assert q['current_actual_receiver']==row['actual_receiver'] and q['current_statement']==row['statement'] and q['current_guards']==row['guards'] and q['current_remaining_operand']==row['remaining_operand'] and q['current_next_exact_test']==row['next_exact_test']
  assert q['historical_record_sha256']==sha256(canonical(row)).hexdigest()
  rows.append(dict(id=row['id'],exact_current_record_and_guards=True,record_sha256=sha256(canonical(row)).hexdigest(),returned_current_view_sha256=sha256(canonical(view)).hexdigest(),inventory_method='Exact admitted record lookup and public current_view method; representative actual CLI queries are separate.'))
 owner.verify();counts=collections.Counter(r['record_kind']for r in actual.values())
 print(json.dumps(dict(schema='Theory424ActualPublicInventory-v1',status='PASS',automatic_promotions=0,selected_records=ref,selected_count=len(rows),exact_selected_API_queries=0,current_receiver_qualification_count=len(qualifications),selected=rows,library_counts=dict(total=len(actual),scoped_results=counts['scoped-result'],pending_questions=counts['pending-question']),public_API='QualifiedReviewedFrontier.info/current_view/verify',qualification_manifest=qref,qualification_envelope_checked_exactly=True,successor_binding_sets_checked=False,checker_calls=0)))
finally:owner.close()
