"""Append a disjoint action projection; preserve the original correlated export."""
import json
from copy import deepcopy
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    old=json.loads((ROOT/'theory298-policy.json').read_text());new=deepcopy(old)
    for row in new['trajectories']:
        if row['family'] not in ('rdic','kahler'):continue
        actions=[s['action'] for s in row['steps']]
        assert len(actions)==6
        chosen=actions[:4] if row['family']=='rdic' else actions[4:]
        row['steps']=[]
        for i,action in enumerate(chosen):
            prior=next(s for r in old['trajectories'] if r['family']==row['family'] for s in r['steps'] if s['action']==action)
            state=deepcopy(prior['state']);state['completed_prefix']=chosen[:i+1]
            row['steps'].append({'action':action,'state':state,'state_hash':digest_value(state),
              'depends_on':[] if i==0 else [i-1],'checker_calls':None})
    left={s['action'] for r in new['trajectories'] if r['family']=='rdic' for s in r['steps']}
    right={s['action'] for r in new['trajectories'] if r['family']=='kahler' for s in r['steps']}
    assert len(left)==4 and len(right)==2 and not left&right
    new.update(schema='Theory298DisjointPolicyExport-v1',supersedes_for_future_training_projection=pin('theory298-policy.json'),
      correction=pin('theory298-policy-correction.md'),
      action_membership_disjoint=True,shared_mathematical_dependency_groups=[['rdic','kahler']],
      effective_independent_sample_size=None,independent_families_asserted=False,
      correction_builder=pin('apoly/theory298_policy_correction.py'))
    install('theory298-policy-disjoint.json',json_data(new))
    print('PASS disjoint4+2 action projection; historical export preserved; no training')
if __name__=='__main__':build()
