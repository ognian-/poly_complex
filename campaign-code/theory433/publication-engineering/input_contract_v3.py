"""Exact candidate manifest for a nonadmitted structural rehearsal."""
from common_v1 import *
from campaign_config_v3 import *
import argparse

def prepare(version):
 require_calibrated()
 roles={role:dict({k:pin(D+p)for k,p in files.items()},view=pin(PROJECTION+role+'-view-v1.json'))for role,files in FILES.items()}
 out=dict(schema=f'Theory{CAMPAIGN}PublicationCandidateInputs-v1',opening_scope=pin(OPENING),roles=roles,extras=dict(discovery=[],source=[]),cable_qualification=pin(CABLE_QUALIFICATION),historical_support_qualification=pin(HISTORICAL_SUPPORT),expected_record_count=EXPECTED['records'],current_completed_scoped_operands=None,root_selection=None,root_qualification=None,root_mathematical_adjudication=None,root_test_adjudication=None,root_source_identity_adjudication=None,new_source_identity_aliases={},independent_reviews=[],root_adjudicated=False,automatic_promotions=0,new_whole_binding_closures=0,authority='Structural rehearsal only. No new source/question incorporation or mathematical authority; final admission is blocked.')
 return write_owned(OWN+f'candidate-preview-v{version}.json',out)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
