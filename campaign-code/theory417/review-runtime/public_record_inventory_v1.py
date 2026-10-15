"""Actual current public retrieval owner census and exact selected-record check."""
from pathlib import Path
from hashlib import sha256
import collections,json,sys
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
cfg=json.loads((R/'theory417-search-current-v1.json').read_bytes());roles=json.loads((R/'campaign-code/theory417/root/input-versions-v1.json').read_bytes())
ref=roles['inputs']['selected_records'];raw=(R/ref['path']).read_bytes();assert len(raw)==ref['bytes']and sha256(raw).hexdigest()==ref['sha256'];selected=json.loads(raw)['records']
owner=QualifiedReviewedFrontier(cfg)
try:
 info=owner.info();actual={x['id']:x for x in owner._records};assert len(actual)==len(owner._records)==len(info['ids']);assert set(info['ids'])==set(actual)
 assert len(selected)==89;rows=[]
 for row in selected:
  assert actual[row['id']]==row and owner.current_view(row)==row
  rows.append(dict(id=row['id'],exact_current_record_and_guards=True,record_sha256=sha256(canonical(actual[row['id']])).hexdigest()))
 counts=collections.Counter(x['record_kind']for x in actual.values());owner.verify()
 out=dict(schema='Theory417ActualPublicRecordInventory-v1',status='PASS',automatic_promotions=0,public_API='QualifiedReviewedFrontier.info/current_view/verify',info=info,selected_records=ref,selected_count=len(rows),selected=rows,library_counts=dict(total=len(actual),scoped_results=counts['scoped-result'],pending_questions=counts['pending-question']),checker_calls=0,new_mathematical_authority=False)
 print(json.dumps(out,sort_keys=True,ensure_ascii=False))
finally:owner.close()
