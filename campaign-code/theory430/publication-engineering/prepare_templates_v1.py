"""Concrete review inputs; missing root decisions prevent publication/closure."""
from common_v1 import *
from campaign_config_v1 import *
import argparse

def prepare(version):
 s=Store();scope=s.read(OPENING);groups=[]
 titles={'root':'Polarized C49 envelope, full elliptic maps and integral octic norm lattice','analytic':'Selected periods, fractional Gamma, entropy, cable and exact transition guards','geometry':'Conductor integration, theta rigidifier and germwise octic algebraic classes','integral-history':'Original affine Q8, metric bounds, moving choice and energy-adapted cable'}
 for i,(role,files)in enumerate(FILES.items(),43095):groups.append(dict(number=i,title=titles[role],record_ids=[r['id']for r in s.read(D+files['records'])['records']]))
 a=dict(schema='Theory430CompactPublicationAdmission-v1',root_adjudicated=False,adjudicated_by=None,automatic_promotions=0,implementation=pin(OWN+'publish_admitted_v1.py'),selected_records=None,receiver_qualifications=None,service_receiver_qualifications=None,new_service_contracts=None,mathematical_adjudication=None,continuity_assembly=None,effort=None,trajectory=None,halo=None,source_context=None,manual_input=None,local_debt_lifecycle=scope['local_debt_lifecycle'],runtime_review=None,receiver_field_policy=None,reviewed_search_frontend=None,combined_search_frontend=None,independent_reviews=[],lane_advisories=[pin(D+p)for p in ['analytic/advisory-v1.md','geometry/advisory-packet-v1.json','integral-history/advisory-packet-v1.json']],new_native_rules=0,new_native_interfaces=0,new_whole_binding_closures=0,coordinates=[],work_groups=groups,roadmap_append=None,roadmap_prefix=pin('global-relation-complex-roadmap.md'),synthesis=None,successor_narrative=None)
 pub=write_owned(OWN+f'publication-admission-template-v{version}.json',a)
 c=dict(schema='Theory430CompactClosureAdmission-v1',root_adjudicated=False,adjudicated_by=None,automatic_promotions=0,implementation=pin(OWN+'close_segmented_v1.py'),opening_scope=pin(OPENING),continuity_assembly=None,selected_records=None,publication=None,public_execution_review=None,effort=None,actual_effort_reconciled=False,local_debt_lifecycle=scope['local_debt_lifecycle'],new_configuration=None,new_manual=None,root_publication_admission=None,root_continuity_admission=None,new_whole_binding_closures=0,all_original_parents_pending=True,current_completed_scoped_operands=None,change_reason=None,successor_primary_frontier=None,successor_headers=None,successor_addenda=scope.get('mandatory_successor_addenda',[]),prospective_search=[],source_mechanisms=[])
 closure=write_owned(OWN+f'closure-admission-template-v{version}.json',c);s.finish();return dict(publication=pub,closure=closure)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
