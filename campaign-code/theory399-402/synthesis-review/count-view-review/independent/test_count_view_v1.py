"""Bounded count-projection fixtures; no mathematical/campaign replay."""
import copy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]
HELPER=ROOT/'campaign-code/theory402/review-publication/review_count_view_v1.py'
spec=importlib.util.spec_from_file_location('independent_count_view',HELPER)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
REVIEW=json.loads((ROOT/m.REVIEW).read_text())
OPENING_PATH=REVIEW['opening_operative_view']['path']
SELECTED_PATH=REVIEW['selected_records']['path']
OPENING=json.loads((ROOT/OPENING_PATH).read_text())
SELECTED=json.loads((ROOT/SELECTED_PATH).read_text())
results=[]

def raw(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def actual_pin(path):
    b=(ROOT/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())

def run(name,fn,reject=False):
    try:
        fn();rejected=False;error=None
    except (ValueError,KeyError,TypeError) as e:
        rejected=True;error=type(e).__name__+': '+str(e)
    results.append(dict(name=name,expected_rejection=reject,rejected=rejected,
                        passed=rejected==reject,error=error))

def actual():
    before={p:(ROOT/p).read_bytes()for p in [m.REVIEW,OPENING_PATH,SELECTED_PATH]}
    r=copy.deepcopy(REVIEW)
    out,projection=m.review_count_view(r,actual_pin(m.REVIEW),REVIEW['opening_operative_view'],REVIEW['selected_records'],lambda p:json.loads((ROOT/p).read_text()),actual_pin)
    assert r==REVIEW and all((ROOT/p).read_bytes()==v for p,v in before.items())
    assert out['old_completed_inputs']==125 and out['total_completed_inputs']==128
    assert all(out[k]==v for k,v in REVIEW.items())
    assert set(out)-set(REVIEW)=={'old_completed_inputs','total_completed_inputs'}
    assert projection['new_completed_bindings']==3 and projection['mathematical_authority_expansion'] is False
    return projection

run('actual exact pinned review derives125/128 without changing any input',actual)

def fixture(change=None,pin_change=None):
    docs={m.REVIEW:copy.deepcopy(REVIEW),OPENING_PATH:copy.deepcopy(OPENING),SELECTED_PATH:copy.deepcopy(SELECTED)}
    r,o=docs[m.REVIEW],docs[OPENING_PATH]
    if change:change(r,o)
    def pin(p):
        b=raw(docs[p]);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
    r['opening_operative_view']=pin(OPENING_PATH);r['selected_records']=pin(SELECTED_PATH)
    rr,oo,ss=pin(m.REVIEW),pin(OPENING_PATH),pin(SELECTED_PATH)
    if pin_change:pin_change(rr,oo,ss)
    before=raw(docs)
    out,projection=m.review_count_view(r,rr,oo,ss,lambda p:docs[p],pin)
    assert raw(docs)==before
    assert all(out[k]==v for k,v in r.items())
    return out,projection

run('consistent pre-existing count headers remain unchanged',lambda:fixture(lambda r,o:r.update(old_completed_inputs=125,total_completed_inputs=128)))

for name,change in [
    ('wrong review schema',lambda r,o:r.update(schema='Unknown')),
    ('wrong opening schema',lambda r,o:o.update(schema='Unknown')),
    ('review not independent',lambda r,o:r.update(independent_of_primary=False)),
    ('review promotion boolean instead of integer zero',lambda r,o:r.update(automatic_promotions=False)),
    ('opening promotion enabled',lambda r,o:o.update(automatic_promotions=1)),
    ('broad parent closure',lambda r,o:r.update(broad_parent_closures=1)),
    ('historical preservation removed',lambda r,o:o.update(historical_contexts_preserved=False)),
    ('completed input retention removed',lambda r,o:r.update(preserve_completed_binding_as_input_and_reopen_after_dependency_change=False)),
    ('duplicate accepted binding',lambda r,o:r['accepted_bindings'].append(copy.deepcopy(r['accepted_bindings'][0]))),
    ('duplicate old completed binding',lambda r,o:o['completed_local_pairs'].append(copy.deepcopy(o['completed_local_pairs'][0]))),
    ('duplicate pending binding',lambda r,o:o['operative_pairs'].append(copy.deepcopy(o['operative_pairs'][0]))),
    ('duplicate historical binding',lambda r,o:o['all_historical_pairs'].append(copy.deepcopy(o['all_historical_pairs'][0]))),
    ('history partition omitted pair',lambda r,o:o['all_historical_pairs'].pop()),
    ('old and pending overlap',lambda r,o:o['completed_local_pairs'].append(copy.deepcopy(o['operative_pairs'][0]))),
    ('accepted binding is not registered',lambda r,o:r['accepted_bindings'][0].update(facet_id='not-registered')),
    ('accepted count is wrong',lambda r,o:r.update(new_whole_binding_closures=4)),
    ('accepted count is boolean',lambda r,o:r.update(new_whole_binding_closures=True)),
    ('literal predicate not proved',lambda r,o:r['accepted_bindings'][0].update(full_literal_predicate_proved=False)),
    ('accepted row closes broad parent',lambda r,o:r['accepted_bindings'][0].update(full_parent_closed=True)),
    ('contradictory existing old header',lambda r,o:r.update(old_completed_inputs=124)),
    ('contradictory existing total header',lambda r,o:r.update(total_completed_inputs=129)),
    ('existing old header has wrong type',lambda r,o:r.update(old_completed_inputs='125')),
    ('existing total header has wrong type',lambda r,o:r.update(total_completed_inputs=True)),
    ('malformed historical pair',lambda r,o:o['all_historical_pairs'][0].append('extra')),
]:
    run(name,lambda c=change:fixture(c),True)

def accepted_completed(r,o):
    row=r['accepted_bindings'][0];pair=[row['commitment_id'],row['facet_id']]
    o['operative_pairs'].remove(pair);o['completed_local_pairs'].append(pair)
run('accepted already-completed pair rejected even with otherwise valid partition',lambda:fixture(accepted_completed),True)

for name,change in [
    ('wrong review digest',lambda r,o,s:r.update(sha256='0'*64)),
    ('wrong opening digest',lambda r,o,s:o.update(sha256='0'*64)),
    ('wrong selected digest',lambda r,o,s:s.update(sha256='0'*64)),
    ('wrong review byte count',lambda r,o,s:r.update(bytes=r['bytes']+1)),
    ('opening bytes is boolean',lambda r,o,s:o.update(bytes=True)),
    ('extra selected pin metadata',lambda r,o,s:s.update(json_pointer='/records')),
]:
    run(name,lambda c=change:fixture(pin_change=c),True)

def substituted_review():
    r=copy.deepcopy(REVIEW);r['decision']='substituted prose'
    m.review_count_view(r,actual_pin(m.REVIEW),REVIEW['opening_operative_view'],REVIEW['selected_records'],lambda p:json.loads((ROOT/p).read_text()),actual_pin)
run('input review object differs from pinned bytes',substituted_review,True)

projection=actual()
report=dict(schema='Theory402CountViewIndependentReview-v1',checks=len(results),
            passed=all(r['passed']for r in results),results=results,
            helper=actual_pin(str(HELPER.relative_to(ROOT))),
            closure_implementation=actual_pin('campaign-code/theory402/publication-engineering/finish_campaign_v10.py'),
            source_review=actual_pin(m.REVIEW),opening_view=actual_pin(OPENING_PATH),
            actual_projection=projection,original_review_modified=False,
            full_campaign_replay=False,automatic_promotions=0)
print(json.dumps(report,indent=2,sort_keys=True))
