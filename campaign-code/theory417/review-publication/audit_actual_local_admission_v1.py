#!/usr/bin/env python3
"""Independent exact scope/pin review of the actual root local admission."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,gzip,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
sys.path.insert(0,str(R/D/'publication-engineering'))
import whole_binding_closure_v1 as binding
from review_count_view_v2 import review_count_view
cache={}
def read(p):
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return deepcopy(cache[p])
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def check(ref):assert pin(ref['path'])=={k:ref[k]for k in('path','bytes','sha256')},ref['path']
adpath=D+'root/binding-completion-admission-v1.json';ad=read(adpath);scope=read(D+'root/execution-scope-v1.json');sel=pin(D+'root/selected-records-input-v1.json');op=scope['operative_binding_view']
decisions=dict(new_whole_binding_closures=len(ad['completed_bindings']),new_exact_local_discharges=len(ad['completed_bindings']),binding_completion_admission=pin(adpath))
accepted=binding.validate_admission(decisions,sel,op,read,check)
review=read(ad['independent_review']['path']);counted,counts=review_count_view(review,ad['independent_review'],op,sel,read,pin)
assert counts['new_completed_bindings']==3 and counts['old_completed_inputs']==155 and counts['total_completed_inputs']==158
assert read(ad['independent_review']['path'])==review
literal=read(ad['literal_questions']['path']);seen=[]
for row in accepted['completed_bindings']:
 original=binding.pointer(literal,row['literal_reference']['json_pointer']);assert row['literal_completion_test']==original['literal_completion_test'] and row['literal_guards']==original['guards']
 assert row['record_ids']==['t417-discussion-source-execution-and-retrieval','t417-root-marking-88']
 assert row['full_parent_closed']is False and row['full_literal_predicate_proved']is True
 seen.append((row['commitment_id'],row['facet_id']))
assert len(seen)==len(set(seen))==3
r=dict(schema='Theory417IndependentActualLocalAdmissionReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,actual_root_admission=pin(adpath),selected_records=sel,opening_operative_view=op,independent_literal_review=ad['independent_review'],literal_questions=ad['literal_questions'],independent_execution_scope_review=pin(O+'literal-execution-binding-review-v1.json'),helper=pin(D+'publication-engineering/whole_binding_closure_v1.py'),review_count_helper=pin(D+'publication-engineering/review_count_view_v2.py'),audit_program=pin(O+'audit_actual_local_admission_v1.py'),binding_identities=seen,derived_counts=counts,new_whole_binding_closures=3,broad_parent_closures=0,original_literal_operands_exact=True,original_independent_review_bytes_unchanged=True,scope='Actual root admission satisfies exact full-literal review and selected-producer/pin guards. The caller decision counter was derived from that admission for this read-only probe; the eventual explicit publication decision must still match it.',actual_serialized_lifecycle_and_successor_checked=False,remaining=['Actual publication decision pin matches this admission','Completed155row prefix and admitted3row append in actual lifecycle','Actual residuals/coverage/successor/official closure and final public configuration'],substantive_research_effort=0,protected_paper_to_execution_effort=0)
(R/O/'actual-local-admission-review-v1.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=r['status'],new_whole_binding_closures=3,broad_parent_closures=0)))
