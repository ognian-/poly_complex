"""Fresh actual419 public owner and complete successor equality check; read only."""
from pathlib import Path
from hashlib import sha256
import collections,json,sys
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
cfg=read('theory419-search-current-v1.json');ref=read('campaign-code/theory419/root/input-versions-v1.json')['inputs']['selected_records'];assert pin(ref['path'])==ref
selected=read(ref['path'])['records'];published=read('atlas-deltas/theory419/reviewed-records-v1.json')['records'];assert selected==published
owner=QualifiedReviewedFrontier(cfg)
try:
 info=owner.info();actual={r['id']:r for r in owner._records};assert len(actual)==len(owner._records)==len(info['ids']);assert set(actual)==set(info['ids']);assert len(selected)==89
 qref=cfg['reviewed_frontier']['current_receiver_qualifications'];assert pin(qref['path'])==qref;qualifications={q['record_id']:q for q in read(qref['path'])['qualifications']}
 rows=[]
 for row in selected:
  assert actual[row['id']]==row
  view=owner.current_view(row);q=qualifications[row['id']]
  assert all(view[k]==v for k,v in row.items())
  extra={'current_receiver_qualification':q,'historical_statement':row['statement'],'historical_guards':row['guards'],'historical_remaining_operand':row['remaining_operand'],'historical_next_exact_test':row['next_exact_test'],'record_representation':'current-qualified-view; original bytes bound by historical_record_sha256'}
  assert set(view)==set(row)|set(extra) and all(view[k]==v for k,v in extra.items())
  assert q['current_actual_receiver']==row['actual_receiver'] and q['current_statement']==row['statement'] and q['current_guards']==row['guards'] and q['current_remaining_operand']==row['remaining_operand'] and q['current_next_exact_test']==row['next_exact_test']
  assert q['historical_record_sha256']==sha256(canonical(row)).hexdigest()
  rows.append(dict(id=row['id'],exact_current_record_and_guards=True,record_sha256=sha256(canonical(row)).hexdigest()))
 owner.verify();counts=collections.Counter(r['record_kind']for r in actual.values())
 opening=read('campaign-code/theory419/root/execution-scope-v1.json')['operative_binding_view'];assert pin(opening['path'])==opening
 before=read(opening['path']);afterp='campaign-code/theory419/root/operative-successor-view-v1.json';after=read(afterp)
 def pairs(x,k):return {tuple(p) for p in x[k]}
 for k in ['all_historical_pairs','operative_pairs','completed_local_pairs']:assert pairs(before,k)==pairs(after,k),(k,'Unexpected lost or promoted binding')
 assert len(pairs(after,'operative_pairs'))==len(pairs(before,'operative_pairs')) and len(pairs(after,'completed_local_pairs'))==len(pairs(before,'completed_local_pairs'))
 print(json.dumps(dict(schema='Theory419ActualPublicInventory-v1',status='PASS',automatic_promotions=0,selected_records=ref,selected_count=len(rows),selected=rows,library_counts=dict(total=len(actual),scoped_results=counts['scoped-result'],pending_questions=counts['pending-question']),public_API='QualifiedReviewedFrontier.info/current_view/verify',qualification_manifest=qref,qualification_envelope_checked_exactly=True,opening_operative=opening,successor_operative=pin(afterp),pending_bindings=len(pairs(after,'operative_pairs')),completed_bindings=len(pairs(after,'completed_local_pairs')),exact_binding_sets_preserved=True,checker_calls=0)))
finally:owner.close()
