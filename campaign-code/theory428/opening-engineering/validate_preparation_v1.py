#!/usr/bin/env python3
"""Implementer checks of prepared references; no independent authority or installs."""
import argparse,copy,json,subprocess,sys
from pathlib import Path
from transport_v1 import *

def main(output):
    before={p:pin(p)for p in ['discovery-frontier/commitments-current-v1.json',
        'research-frontier-current.json','search-current.json','search-manual.md',SOURCE_SCOPE['path']]}
    s=Store();old=s.checked(SOURCE_SCOPE);validate_operands(s,old)
    effective=merge_addenda(s,old,None,require_root=False)
    need(effective['counts']==old['counts'],'Preparation changed counts')
    need(effective['complete_current_inputs']==old['complete_current_inputs'],'Preparation changed complete inputs')
    # Synthetic in-memory fixture exercises exact campaign headers without
    # creating or installing a root admission.
    fixture=s.read(OWN+'prospective-contract-template-v3.json')
    fixture=copy.deepcopy(fixture)
    fixture.update(root_adjudicated=True,adjudicated_by='root')
    projected=copy.deepcopy(effective)
    current_headers(projected,old,fixture,pin(OWN+'prospective-contract-template-v3.json'))
    need(projected['campaign_opened'] is True and projected['authorized_campaigns']==list(range(428,434)) and
         projected['requested_campaign_count']==6 and projected['successor_campaign']==429 and
         projected['current_goal_authorization']['campaign_index']==1,
         'Synthetic current header reconstruction failed')
    hostile=[]
    for label,callback in [
        ('wrong campaign758',lambda:current_headers({},old,dict(fixture,campaign=758),{})),
        ('wrong successor759',lambda:current_headers({},old,dict(fixture,successor_campaign=759),{})),
        ('unauthorized batch expansion',lambda:current_headers({},old,dict(fixture,authorized_campaigns=list(range(428,435))),{})),
        ('unadmitted template',lambda:admission(Store(),OWN+'admission-template-v3.json')),
        ('missing root registry',lambda:merge_addenda(Store(),old,None)),
        ('missing inherited mandatory addendum',lambda:merge_addenda(Store(),dict(old,mandatory_successor_addenda=[]),None,require_root=False)),
        ('changed inherited count',lambda:merge_addenda(Store(),dict(old,counts=dict(old['counts'],tests=88)),None,require_root=False))]:
        try:callback()
        except ValueError as exc:hostile.append(dict(case=label,rejected=True,reason=str(exc)))
        else:raise AssertionError('Hostile input accepted: '+label)
    argv=[sys.executable,'-B',OWN+'check_projection_v1.py','--root',str(ROOT),
          '--projection-dir',str(ROOT/OWN/'projection-v2')]
    run=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True)
    need(run.returncode==0,'Reference reconstruction failed: '+run.stderr)
    exact=json.loads(run.stdout)
    s.finish();need(before=={p:pin(p)for p in before},'Authoritative input changed during checks')
    result=dict(schema='Theory428OpeningPreparationImplementerChecks-v1',
        status='PASS-PREPARATION-ONLY',independent_review=False,
        implementation=pin(SELF),validator=pin(OWN+'validate_preparation_v1.py'),
        complete_counts=effective['counts'],completed_scoped_operands=75,
        exact_reference_reconstruction=exact,hostile_controls=hostile,
        synthetic_header_fixture='In-memory only, not an admission; verifies428/429 and exact428–433 authorization',
        authoritative_inputs_unchanged=before,mandatory_addenda=effective['mandatory_successor_addenda'],
        root_opening_and_installation_still_required=True,
        mathematical_execution_credit=0,paper_to_execution_credit=0,automatic_promotions=0)
    if output:write(output,result)
    return dict(status=result['status'],hostile_rejections=len(hostile),
                exact_reference_status=exact['status'],automatic_promotions=0)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output');a=p.parse_args()
    print(json.dumps(main(a.output),indent=2))
