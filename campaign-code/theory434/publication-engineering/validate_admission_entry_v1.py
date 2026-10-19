"""Full admission-entry function regression with actual pinned staged files.
The in-memory fixture is test data, never written as a root admission. Only the
frontend destination names are mapped to staged source files pending root install.
"""
from common_v1 import *
from publish_admitted_v1 import validate_admission

def run():
 contract=parse((ROOT/OWN/'admission-input-contract-v1.json').read_bytes());dummy=pin(OWN+'common_v1.py')
 a={k:dummy for k in contract['required_exact_pin_roles']}
 aliases={}
 for field,filename in [('reviewed_search_frontend','reviewed_frontier_qualified_434.py'),('combined_search_frontend','current_atlas_search_qualified_434.py')]:
  staged=pin(OWN+'frontend-staging/apoly/'+filename);dest=dict(staged,path='apoly/'+filename);a[field]=dest;aliases[dest['path']]=staged
 a.update(schema='Theory434CompactPublicationAdmission-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,expected_records=1,expected_new_services=5,implementation=pin(OWN+'publish_admitted_v1.py'),independent_reviews=[dummy],new_native_rules=0,new_native_interfaces=0,new_whole_binding_closures=0)
 class FixtureStore(Store):
  def __init__(self,fixture):super().__init__();self.fixture=fixture
  def read(self,path):need(path=='IN_MEMORY_TEST_FIXTURE','No persisted root admission fixture');return self.fixture
  def observe(self,p):return super().observe(aliases.get(p['path'],p))
 s=FixtureStore(a);need(validate_admission(s,'IN_MEMORY_TEST_FIXTURE')==a,'Full entry changed');s.finish();checks=[dict(test='full-entry-with-real-staged-pins',status='PASS',mapped_frontend_destinations_only=True)]
 for role in contract['required_exact_pin_roles']:
  broken=dict(a);broken.pop(role)
  try:validate_admission(FixtureStore(broken),'IN_MEMORY_TEST_FIXTURE')
  except (KeyError,ValueError):checks.append(dict(test='missing-'+role,status='PASS',result='refused'))
  else:raise AssertionError('Missing role accepted: '+role)
 for key in ['expected_records','expected_new_services','automatic_promotions','new_native_rules','new_native_interfaces','new_whole_binding_closures']:
  broken=dict(a);broken[key]=False
  try:validate_admission(FixtureStore(broken),'IN_MEMORY_TEST_FIXTURE')
  except ValueError:checks.append(dict(test='boolean-'+key,status='PASS',result='refused'))
  else:raise AssertionError('Boolean count accepted')
 return dict(schema='Theory434FullAdmissionEntryValidation-v1',status='PASS',checks=checks,implementation=pin(OWN+'publish_admitted_v1.py'),root_admission_synthesized=False,authority='Full function regression only; final actual root admission and installed runtime still required',automatic_promotions=0)
if __name__=='__main__':print(json.dumps(write_owned(OWN+'admission-entry-validation-v1.json',run()),indent=2))
