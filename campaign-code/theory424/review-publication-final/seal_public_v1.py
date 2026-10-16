"""Read-only actual closure-consumer check, followed by own immutable review seal."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def put(name,value):
 p=O/name;b=(json.dumps(value,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
 assert not p.exists()or p.read_bytes()==b,'Immutable seal differs'
 if not p.exists():p.write_bytes(b)
 return pin(p)
helper=R/'campaign-code/theory424/publication-engineering/finish_campaign_v9.py'
spec=importlib.util.spec_from_file_location('actual424_closure_consumer',helper)
closure=importlib.util.module_from_spec(spec);spec.loader.exec_module(closure)
review=read('campaign-code/theory424/review-publication-final/review-v1.json')
publication=read('theory424-scoped-math-publication-v1.json')
current=read('atlas-deltas/theory424/checked-source-services-v1.json')['services']
old=read('atlas-deltas/theory423/checked-source-services-v1.json')['services']
assert len(current)==311 and current[:308]==old
result=closure.public_review_counts(review,{x['id']for x in current[len(old):]},publication)
closure.checked_pin_tree(review)
assert len(review['native_invocations'])==4
assert {x['case_class']for x in review['native_invocations']}=={'positive','changed','partial','hostile'}
assert all(x['passed']for x in review['native_invocations'])
assert review['historical_Source_info_executed'] is False and review['successor_binding_sets_checked'] is False
assert not (R.parent/'poly_complex-theory424-search-view').exists()
assert (R/'search-current.json').read_bytes()==(R/'theory424-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory424-search-manual-v1.md').read_bytes()
consumer=put('closure-consumer-check-v1.json',dict(schema='Theory424ActualPublicClosureConsumerCheck-v1',status='PASS',automatic_promotions=0,review=pin(O/'review-v1.json'),helper=pin(helper),implementation=pin(__file__),actual_public_review_counts=result,all_review_pins_checked=True,native_classes_checked=True,aliases_still_exact=True,view_absent=True,closure_not_invoked=True,repository_global_writes=0))
files=sorted(p for p in O.rglob('*')if p.is_file()and p.name!='seal-v1.json')
assert all(not p.is_symlink()and p.stat().st_size<100_000_000 for p in files)
seal=put('seal-v1.json',dict(schema='Theory424ActualPublicFrontendReviewSeal-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,operative_plan=pin(O/'plan-v2.json'),review=pin(O/'review-v1.json'),closure_consumer_check=consumer,files=[pin(p)for p in files],preparation_v1_executed=False,current_configuration=pin('theory424-search-current-v1.json'),current_manual=pin('theory424-search-manual-v1.md'),literal_manual_commands=13,actual_checked_service_calls=9,actual_native_calls=4,selected_current_records=89,view_removed=True,substantive_research_effort=0,protected_paper_to_execution_effort=0,limits=['Public wiring and bounded current receiver checks; no new mathematical proof or independent family credit.','No historical Source info execution; inherited count provenance is explicit in the review.','Successor coverage belongs to the separate continuity review.']))
print(json.dumps(dict(status='PASS',closure_consumer=result,seal=seal,files=len(files))))
