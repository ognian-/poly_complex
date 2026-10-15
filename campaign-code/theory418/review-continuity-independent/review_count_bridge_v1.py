"""Execute the installed exact no-closure count bridge and meaningful hostiles."""
import copy, hashlib, importlib.util, json
from pathlib import Path

R=Path(__file__).resolve().parents[3]
D='campaign-code/theory418/'
O=Path(__file__).resolve().parent
helper=D+'publication-engineering/review_count_view_v2.py'
spec=importlib.util.spec_from_file_location('independent_count_bridge',R/helper)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
review_path=D+'review-continuity-independent/local-binding-review-v1.json'
review=read(review_path)
view,projection=module.review_count_view(review,pin(review_path),review['opening_operative_view'],review['selected_records'],read,pin)
assert view['old_completed_inputs']==view['total_completed_inputs']==158
assert view['new_whole_binding_closures']==0 and view['pending_bindings']==2272
assert view['recommendation']=='PRESERVE-EXACT-COMPLETED-PREFIX'
assert projection['mathematical_claims_and_exact_binding_partition_unchanged']
assert projection['original_review_bytes_unchanged']
cases={
    'hidden-completed-binding':lambda x:x.update(accepted_bindings=[{'commitment_id':'new','facet_id':'fake'}]),
    'hidden-whole-binding-producer':lambda x:x.update(new_producers=['fake']),
    'dropped-pending-binding':lambda x:x.update(pending_bindings=2271),
    'broad-parent-closure':lambda x:x.update(broad_parent_closures=1),
    'automatic-promotion':lambda x:x.update(automatic_promotions=1),
    'changed-selected-digest':lambda x:x['selected_records'].update(sha256='0'*64),
}
hostiles=[]
for name,mutate in cases.items():
    changed=copy.deepcopy(review);mutate(changed)
    b=json.dumps(changed,sort_keys=True).encode()
    changed_ref=dict(path=review_path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    fake_read=lambda p:changed if p==review_path else read(p)
    fake_pin=lambda p:changed_ref if p==review_path else pin(p)
    try:module.review_count_view(changed,changed_ref,review['opening_operative_view'],review['selected_records'],fake_read,fake_pin)
    except (ValueError,AssertionError,KeyError) as e:hostiles.append(dict(case=name,rejected=True,reason=str(e)))
    else:raise AssertionError('Hostile accepted: '+name)
out=dict(schema='Theory418IndependentNoClosureCountBridgeReview-v1',status='PASS-ADVISORY',automatic_promotions=0,
    exact_review=pin(review_path),installed_helper=pin(helper),projection=projection,
    old_completed_inputs=158,total_completed_inputs=158,pending_bindings=2272,new_whole_binding_closures=0,
    hostiles=hostiles,scope='Actual installed count projection only; publication, original mathematics and final successor remain separate obligations.')
(O/'count-bridge-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
