"""Changed-count and hostile checks of the actual no-suffix opening adapter."""
from copy import deepcopy
import json
from campaign_context_v1 import ROOT,CAPTURE,read_pinned,validate_capture,load_capture

def main():
    c=json.loads((ROOT/CAPTURE).read_bytes());registry=read_pinned(ROOT,c['checked_service_prefix'])
    works=read_pinned(ROOT,c['previous_work_manifest']);frontier=read_pinned(ROOT,c['previous_frontier_manifest'])
    search=read_pinned(ROOT,c['current_search']);closure=read_pinned(ROOT,c['actual_predecessor_closure'])
    validation=read_pinned(ROOT,closure['validation']);halo=read_pinned(ROOT,validation['halo'])
    checks=[]
    assert load_capture()['first_work_number']==42033
    checks.append('actual frozen predecessor and 2181-event prefix accepted')
    for name,mutate in [
        ('wrong campaign',lambda x:x.update(campaign=389)),
        ('goal completed',lambda x:x.update(goal_complete=True)),
        ('automatic promotion',lambda x:x.update(automatic_promotions=1)),
        ('invented discussion suffix',lambda x:x.update(accepted_discussion_supplements=[{'path':'fake'}])),
        ('different historical events',lambda x:x.update(historical_closed_ledger_events=2180)),
        ('wrong next work',lambda x:x.update(first_work_number=42032)),
        ('stale service count',lambda x:x.update(previous_checked_service_count=109)),
        ('wrong manifest',lambda x:x.update(next_manifest_version=55)),
        ('wrong successor',lambda x:x.update(successor_campaign=390))]:
        z=deepcopy(c);mutate(z)
        try:validate_capture(z,registry,works,frontier,search,halo)
        except ValueError:checks.append(name+' rejected')
        else:raise AssertionError(name+' accepted')
    # Engineering input supports a consistently changed prefix count; it does
    # not silently hardcode134 as authority in the pure validation function.
    z=deepcopy(c);z['previous_checked_service_count']+=1
    rg=deepcopy(registry);rg['services'].append({'id':'engineering-only-service'})
    validate_capture(z,rg,works,frontier,search,halo);checks.append('consistent changed service count accepted in pure fixture')
    print(json.dumps(dict(status='PASS',checks=checks,automatic_promotions=0,authoritative_writes=0),indent=2))

if __name__=='__main__':main()
