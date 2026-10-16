"""Concrete publication/closure role templates. Nulls block execution."""
from common_v1 import *
from input_contract_v1 import FILES
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--version',type=int,default=1);args=ap.parse_args()
s=Store();records={}
for role,fs in FILES.items():
 p=D+fs['records']
 if(ROOT/p).is_file():
  for r in s.read(p)['records']:records[r['ordinal']]=r
I=s.read(D+'root/opening/inventory-v1.json');old=s.read('theory424-search-current-v1.json');oldregistry=s.checked(old['checked_source_services']['manifest'])
def optional(path):return pin(path)if(ROOT/path).is_file()else None
rows=[]
for number,(role,ns)in enumerate(I['role_test_ordinals'].items(),42589):
 rows.append(dict(number=number,title={'analytic':'Actual octic periods, entropy domains and physical-flow obstructions','geometry':'Crystalline operators, theta sections and guarded geometric comparisons','integral-history':'Work2 phase, integral filling and retained state history','root-marking':'Geometric old-loop lattice, saturation and order-four quotient','root-octic':'Integral localization and unprojected octic class obstruction','root-runtime':'Current producer contracts and guarded public execution'}[role],record_ids=[records[n]['id']for n in ns if n in records]))
a=dict(schema='Theory425CompactPublicationAdmission-v1',root_adjudicated=False,adjudicated_by=None,automatic_promotions=0,implementation=pin(OWN+'publish_admitted_v1.py'),selected_records=None,receiver_qualifications=None,service_receiver_qualifications=oldregistry['receiver_qualifications'],new_service_contracts=optional(D+'runtime/candidate-service-contract-proposals-v1.json'),mathematical_adjudication=None,continuity_assembly=None,effort=None,trajectory=None,halo=None,source_context=None,manual_input=None,local_debt_lifecycle=s.checked(I['complete_inputs']['complete_successor_scope'])['local_debt_lifecycle'],runtime_review=None,independent_reviews=[pin(p)for p in [D+'review-root/advisory-packet-v1.json',D+'review-lanes/advisory-review-v1.json',D+'review-analytic/advisory-review-v1.json',D+'review-runtime/advisory-review-v1.json']if(ROOT/p).is_file()],lane_advisories=[pin(p)for p in [D+'analytic/advisory-v1.json',D+'integral-history/advisory-v1.json',D+'geometry/sealed-packet-v1.json']if(ROOT/p).is_file()],new_native_rules=0,new_native_interfaces=0,new_whole_binding_closures=0,coordinates=[],work_groups=rows,roadmap_append=None,roadmap_prefix=pin('global-relation-complex-roadmap.md'),synthesis=None,successor_narrative=None)
pub=write_owned(OWN+'publication-admission-template-v'+str(args.version)+'.json',a)
c=dict(schema='Theory425CompactClosureAdmission-v1',root_adjudicated=False,adjudicated_by=None,automatic_promotions=0,implementation=pin(OWN+'close_segmented_v1.py'),opening_scope=pin(D+'root/execution-scope-v1.json'),continuity_assembly=None,selected_records=None,publication=None,public_execution_review=None,effort=None,actual_effort_reconciled=False,local_debt_lifecycle=a['local_debt_lifecycle'],new_configuration=None,new_manual=None,root_publication_admission=None,root_continuity_admission=None,new_whole_binding_closures=0,all_original_parents_pending=True,change_reason=None,successor_primary_frontier=None,prospective_search=[],source_mechanisms=[])
cl=write_owned(OWN+'closure-admission-template-v'+str(args.version)+'.json',c)
print(json.dumps(dict(publication=pub,closure=cl),indent=2));s.finish()
