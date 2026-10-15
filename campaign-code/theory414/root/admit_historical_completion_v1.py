"""Serialize root's explicit12 historical literal-predicate recoveries.

The mathematics was separately read and adjudicated. This verifies identity and
exact independent scope; it does not discover a proof from a receipt.
"""
import gzip,hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory414/';H=D+'root/'
sys.path.insert(0,str(R/D/'publication-engineering'))
from whole_binding_closure_v1 import validate_admission

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def check(x):assert pin(x['path'])=={k:x[k]for k in ('path','bytes','sha256')},x['path']
reviewp=D+'review-publication/local-binding-review-v1.json';review=read(reviewp)
assert review['status']=='PASS-ADVISORY'and review['recommendation']=='ACCEPT-EXACT-LITERAL-BINDINGS'
selected=pin(H+'selected-records-input-v2.json');opening=read(H+'execution-scope-v1.json')['operative_binding_view'];rows=review['accepted_bindings'];assert len(rows)==12
assert review['selected_records']==selected and review['opening_operative_view']==opening
assert {r['facet_id']for r in rows}=={'t365-finite-FoxH-pole-multiplicity-question','t365-selected-compact-score-question'}
assert all(r['record_ids']==(['t414-analytic-8']if r['facet_id']=='t365-finite-FoxH-pole-multiplicity-question'else['t414-analytic-11'])and r['new_mathematical_proof_credit']==r['new_execution_credit']==0 for r in rows)
p=H+'binding-completion-admission-v1.json'
j=dict(schema='Theory414ExactBindingCompletionAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,all_broad_original_parents_pending=True,selected_records=selected,opening_operative_view=opening,literal_questions=review['literal_questions'],independent_review=pin(reviewp),completed_bindings=rows,mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),completion_kind='historical-written-proof-recovery',new_mathematical_proof_credit=0,new_execution_credit=0,selected_metadata_qualification='The generic selected original_completion_tests_pending flag describes broader residual predicates. This exact12-row admission governs the completed literal predicates, which cannot remain pending because of that generic metadata.',all_historical_contexts_preserved=True,completed_prefix_verbatim=True)
b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
def virtual_read(x):return j if x==p else read(x)
def virtual_pin(x):return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())if x==p else pin(x)
def virtual_check(x):assert virtual_pin(x['path'])=={k:x[k]for k in ('path','bytes','sha256')},x['path']
d=dict(new_whole_binding_closures=12,new_exact_local_discharges=12,binding_completion_admission=virtual_pin(p))
validate_admission(d,selected,opening,virtual_read,virtual_check)
f=R/p
if f.exists():assert f.read_bytes()==b,'Frozen admission'
else:f.write_bytes(b)
print(json.dumps(dict(status='PASS',admission=pin(p),recovered_bindings=12,new_proof_credit=0)))
