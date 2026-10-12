"""Changed-count and hostile controls for the accepted discussion opening."""
from copy import deepcopy
import json
from campaign_context_v1 import ROOT,CAPTURE,read_pinned,validate_capture,load_capture

def main():
    c=json.loads((ROOT/CAPTURE).read_bytes());registry=read_pinned(ROOT,c['checked_service_prefix'])
    works=read_pinned(ROOT,c['previous_work_manifest']);frontier=read_pinned(ROOT,c['previous_frontier_manifest'])
    search=read_pinned(ROOT,c['current_search']);closure=read_pinned(ROOT,c['actual_predecessor_closure'])
    validation=read_pinned(ROOT,closure['validation']);halo=read_pinned(ROOT,validation['halo'])
    pointer=read_pinned(ROOT,c['predecessor_pointer'])
    checks=[]
    actual=load_capture()
    assert actual['first_work_number']==42044 and actual['ledger_events']==2246 and actual['historical_closed_ledger_events']==2245
    checks.append('actual frozen predecessor, historical prefix and accepted discussion suffix accepted')
    for name,mutate in [
        ('wrong campaign',lambda x:x.update(campaign=390)),
        ('goal completed',lambda x:x.update(goal_complete=True)),
        ('automatic promotion',lambda x:x.update(automatic_promotions=1)),
        ('removed accepted discussion',lambda x:x.update(accepted_discussion_supplements=[])),
        ('invented discussion suffix',lambda x:x.update(accepted_discussion_supplements=[{'path':'fake'}])),
        ('different historical events',lambda x:x.update(historical_closed_ledger_events=2244)),
        ('wrong next work',lambda x:x.update(first_work_number=42043)),
        ('stale service count',lambda x:x.update(previous_checked_service_count=134)),
        ('wrong manifest',lambda x:x.update(next_manifest_version=57)),
        ('wrong predecessor pointer',lambda x:x['predecessor_pointer'].update(path='research-frontier-current.json')),
        ('lost supplementary tests',lambda x:x['counts'].update(mandatory_tests=59)),
        ('wrong successor',lambda x:x.update(successor_campaign=389))]:
        z=deepcopy(c);mutate(z)
        try:validate_capture(z,registry,works,frontier,search,halo,pointer)
        except ValueError:checks.append(name+' rejected')
        else:raise AssertionError(name+' accepted')
    z=deepcopy(c);z['previous_checked_service_count']+=1
    rg=deepcopy(registry);rg['services'].append({'id':'engineering-only-service'})
    validate_capture(z,rg,works,frontier,search,halo,pointer);checks.append('consistent changed service count accepted in pure fixture')
    print(json.dumps(dict(status='PASS',checks=checks,automatic_promotions=0,authoritative_writes=0),indent=2))

if __name__=='__main__':main()
