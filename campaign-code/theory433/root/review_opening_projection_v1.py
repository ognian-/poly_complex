"""Root's independent review of the current opening projection and narrow helper diff."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;O=D.parent/'opening-engineering'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def rd(p):return json.loads(Path(p).read_text())
p=rd(O/'projection-v1/coverage-v1.json');s=rd(R/'planning/after-theory432/scope-v1.json');assert p['counts']==s['counts']
sets={k:set()for k in ['tests','bindings','sources','discoveries','discussion']};actual_special={};closed=set()
for role,r in p['outputs'].items():
 assert pin(r['path'])==r
 v=rd(R/r['path']);sets['tests'].update(t['ordinal']for t in v['tests'])
 sets['bindings'].update((x['commitment_id'],x['facet_id'])for x in v['literal_obligations'])
 sets['sources'].update((x['source_kind'],x['source_id'],x['consumer_test_ordinal'])for x in v['current_source_consumers'])
 sets['discoveries'].update((x['discovery_id'],x['consumer_test_ordinal'])for x in v['current_discovery_consumers'])
 sets['discussion'].update((x['persistent_question_id'],x['consumer_test_ordinal'])for x in v['current_discussion_consumers'])
 for x in v['current_discovery_consumers']:
  if x['discovery_id']in ['t430-original-doubled-carrier-CM15-direction','t432-root-central-theta-DGR-distinct-carrier-method-transfer']:
   actual_special.setdefault(x['discovery_id'],set()).add(x['consumer_test_ordinal'])
  if not x['pending_substantive_pass_required']:closed.add((x['discovery_id'],x['consumer_test_ordinal']))
assert [len(sets[k])for k in sets]==[89,2272,2183,9779,54]
assert sets['tests']==set(range(1,90)) and len(closed)==8
assert len(actual_special['t432-root-central-theta-DGR-distinct-carrier-method-transfer'])==22
assert actual_special['t430-original-doubled-carrier-CM15-direction']=={17,38,60,68,83,88,89}
base=(O/'opening_v1.py').read_text();actual=(O/'opening_v2.py').read_text()
expected=base.replace("SELF = OWN + 'opening_v1.py'","SELF = OWN + 'opening_v2.py'").replace("contract['successor_authorized_in_current_batch'] is True", "contract['successor_authorized_in_current_batch'] is (CFG['successor'] in CFG['authorized_campaigns'])").replace("contract['successor_requires_new_authorization'] is False", "contract['successor_requires_new_authorization'] is (CFG['successor'] not in CFG['authorized_campaigns'])")
assert actual==expected
out=dict(schema='Theory433RootIndependentOpeningReview-v1',status='PASS',root_adjudicated=True,adjudicated_by='root',independent_of_implementation_author=True,implementation=pin(O/'opening_v2.py'),configuration=pin(O/'configuration-v1.json'),projection=pin(O/'projection-v1/coverage-v1.json'),implementer_reconstruction=pin(O/'projection-reconstruction-v1.json'),root_review_script=pin(__file__),union_counts={k:len(v)for k,v in sets.items()},closed_consumers=8,important_consumers={k:sorted(v)for k,v in actual_special.items()},scope_not_narrowed=True,review='Root read admission and header predicates, checked the exact narrow helper diff against the preserved432implementation, and independently reconstructed current projection unions and the two changed/special questions. Existing canonical/transport architecture is unchanged; no old mathematics replay or mathematical authority inferred.',automatic_promotions=0,paper_to_execution_credit=0)
p=D/'opening-helper-review-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(pin(p))
