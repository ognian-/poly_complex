#!/usr/bin/env python3
"""Exact UTF-8 record bindings and append-only current NPT qualification scope."""
from pathlib import Path
from hashlib import sha256
import json,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import canonical

def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
p=D+'root/historical-qualification-admission-v2.json';ad=read(p);proposal=read(ad['adopted_proposal']['path']);assert pin(ad['adopted_proposal']['path'])==ad['adopted_proposal']
assert ad['root_adjudicated']is True
assert all(a==dict(b,root_adjudicated=True,adjudicated_by='root')for a,b in zip(ad['qualifications'],proposal['qualifications']))
rows=ad['qualifications'];assert {r['record_id']for r in rows}=={f't{t}-analytic-{n}'for t in(414,415,416)for n in(9,45)}
checked=[]
for r in rows:
 ref=r['historical_record_manifest'];assert pin(ref['path'])==ref and ref==r['historical_source']
 old=next(x for x in read(ref['path'])['records']if x['id']==r['record_id']);assert sha256(canonical(old)).hexdigest()==r['historical_record_sha256']
 assert old['statement']==r['removed_historical_NPT_clause']+' '+r['unrelated_statement_suffix_retained_exactly']
 assert r['current_statement'].endswith(r['unrelated_statement_suffix_retained_exactly'])
 assert '7200061/7200000'in r['current_statement']and '2.619922939816220471833294268807861080899172795853295984'in r['current_statement']
 assert 'gradient'in r['current_statement'] and 'fixed-direction'in r['current_statement'] and r['native_execution']is False
 assert '411' in r['retained_residual'] and '413'in r['retained_residual']
 checked.append(dict(record_id=r['record_id'],historical_record_sha256=r['historical_record_sha256'],unrelated_statement_suffix_preserved=True))
r=dict(schema='Theory417IndependentHistoricalNormalizationViewReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,actual_root_admission=pin(p),actual_source_proposal=ad['adopted_proposal'],query_adapter=pin('apoly/reviewed_frontier_qualified.py'),analytic_endpoint_repair=pin(D+'review-analytic/historical-normalized-npt-receipt-v1.json'),audit_program=pin(O+'audit_historical_normalization_view_v1.py'),checked_records=checked,historical_raw_records_unchanged=True,normalization_claim='Exact selected414–417 trace-one endpoints and normalized fixed-direction descent only; normalized-objective gradient remains pending.',actual_current_query_returns_checked=False,remaining=['Run old-ID queries through final published qualified backend and verify returned current statement/guards/residuals.'],substantive_research_effort=0,protected_paper_to_execution_effort=0)
(R/O/'historical-normalization-view-review-v1.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=r['status'],record_bindings=len(checked))))
