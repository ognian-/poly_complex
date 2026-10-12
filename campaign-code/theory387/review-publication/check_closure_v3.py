"""Independent read-only audit of the two v3 closure evidence-routing corrections."""
import ast
import hashlib
import importlib.util
import json
from pathlib import Path
R=Path(__file__).resolve().parents[3]
OUT=R/'campaign-code/theory387/review-publication'
def pin(path):
    b=(R/path).read_bytes()
    return {'path':path,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def read(path): return json.loads((R/path).read_bytes())
def pinned(ref):
    assert pin(ref['path']) == {k:ref[k] for k in ('path','bytes','sha256')}
    return read(ref['path'])
v2='campaign-code/theory387/closure-prep/finish_campaign_v2.py'
v3='campaign-code/theory387/closure-prep/finish_campaign_v3.py'
old=(R/v2).read_text(); new=(R/v3).read_text()
normalized=new.replace('Version3 selects','Version2 selects').replace('local-binding-completion-v2.json','local-binding-completion-v1.json').replace('local-binding-closure-review-v2.json','local-binding-closure-review-v1.json')
assert normalized == old, 'Nonrouting change in v3'
assert ast.dump(ast.parse(normalized),include_attributes=False)==ast.dump(ast.parse(old),include_attributes=False)
prior=read('campaign-code/theory387/review-publication/closure-v2-review-v1.json')
assert prior['status']=='PASS' and prior['current_helper']==pin(v2)
spec=importlib.util.spec_from_file_location('closure_v3_reviewed',R/v3)
helper=importlib.util.module_from_spec(spec); spec.loader.exec_module(helper)
baseline=read('theory387-baseline.json')
conservation=read('campaign-code/theory387/root/continuity-conservation-v1.json')
rolemap=read('campaign-code/theory387/root/input-versions-v1.json')['inputs']
completion_path='campaign-code/theory387/root/local-binding-completion-v2.json'
review_path='campaign-code/theory387/review-publication/local-binding-closure-review-v2.json'
completion=read(completion_path)
refs=[ref for ref in completion['evidence'] if ref['path']==review_path]
assert len(refs)==1 and refs[0]==completion['independent_review']==pin(review_path)
review=pinned(refs[0])
counts=helper.derive_local_counts(baseline,conservation,pinned(rolemap['local_debt_lifecycle']),pinned(baseline['local_debt_lifecycle']),pinned(baseline['operative_binding_view']),pinned(conservation['operative_view']),pinned(rolemap['residual_decisions']),completion,review)
assert counts==read('campaign-code/theory387/review-publication/actual-exact-set-closure-check-v1.json')['actual_counts']
receipt={'schema':'Theory387IndependentClosureV3PointerReview-v1','status':'PASS','automatic_promotions':0,'old_helper':pin(v2),'current_helper':pin(v3),'prior_routing_review':pin('campaign-code/theory387/review-publication/closure-v2-review-v1.json'),'local_completion':pin(completion_path),'independent_completion_review':pin(review_path),'exact_changes':['Version3 documentation label','Two literal evidence filenames in validation and its pin manifest: local-binding-completion-v2 and local-binding-closure-review-v2'],'normalized_source_identical':True,'normalized_ast_identical':True,'pure_exact_set_accounting_actually_rechecked':True,'actual_counts':counts,'unique_current_independent_review_pin_verified':True,'actual_closure_mutation':False,'official_closure_checks_not_substituted':True,'global_goal_completion_claimed':False}
target=OUT/'closure-v3-review-v1.json'
b=(json.dumps(receipt,sort_keys=True,indent=2)+'\n').encode()
assert not target.exists() or target.read_bytes()==b
target.write_bytes(b)
print(json.dumps({'status':'PASS','receipt':pin(str(target.relative_to(R))),'actual_counts':counts},indent=2))
