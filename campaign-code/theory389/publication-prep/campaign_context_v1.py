"""Validate the pinned Theory389 opening, including its accepted discussion suffix.

The capture and predecessor role map supply evidence and counts, never admission.
"""
from pathlib import Path
from hashlib import sha256
import json
import re

ROOT=Path(__file__).resolve().parents[3]
CAMPAIGN=389
PREVIOUS=388
CAPTURE='campaign-code/theory389/continuity-prep/predecessor-capture-v1.json'

def require(ok,message):
    if not ok:raise ValueError(message)

def read_pinned(root,ref):
    p=(root/ref['path']).resolve()
    require(p.is_relative_to(root.resolve()),'Capture reference escapes repository')
    b=p.read_bytes()
    require(len(b)==ref['bytes']and sha256(b).hexdigest()==ref['sha256'],'Changed captured input: '+ref['path'])
    return json.loads(b)

def validate_capture(capture,registry,works,frontier,search,halo,pointer):
    require(capture['campaign']==CAMPAIGN and capture['previous_campaign']==PREVIOUS and capture['successor_campaign']==CAMPAIGN+1,'Wrong consecutive standalone campaign')
    require(type(capture['automatic_promotions'])is int and capture['automatic_promotions']==0 and capture['goal_complete']is False,'Capture authority boundary')
    require(capture['campaign_goal']['path']==f'theory{CAMPAIGN}-goal-v1.json','Different campaign goal')
    require(re.fullmatch('[0-9a-f]{40}',capture['repository_commit'])is not None,'Invalid captured commit')
    require(capture['predecessor_pointer']['path']==f'campaign-code/theory{CAMPAIGN}/predecessor-frontier-pointer-v1.json','Wrong predecessor pointer')
    require(capture['accepted_discussion_supplements']==pointer['pending_discussion_supplements'],'Accepted discussion differs from captured predecessor pointer')
    require(capture['ledger_events']==capture['historical_closed_ledger_events']+1,'Opening must include the exact accepted discussion change event')
    event=pointer['pending_discussion_change_event']
    require(event['sequence']==capture['ledger_events'] and event['ledger_prefix']==capture['ledger_prefix'],'Discussion suffix differs from pointer')
    require(len(registry['services'])==capture['previous_checked_service_count'],'Captured service prefix differs')
    numbers=[]
    for r in works['works']:
        m=re.fullmatch(r'work-([0-9]+)\.md',r['path']);require(m is not None,'Invalid work filename');numbers.append(int(m[1]))
    require(numbers and len(set(numbers))==len(numbers)and capture['first_work_number']==max(numbers)+1,'Invalid first new work')
    m=re.fullmatch(r'discovery-frontier/manifest-v([0-9]+)\.json',capture['previous_frontier_manifest']['path'])
    require(m is not None and capture['next_manifest_version']==int(m[1])+1,'Invalid opening frontier manifest')
    require(frontier['event_count']==capture['historical_closed_ledger_events'] and frontier['event_prefix']==capture['historical_closed_ledger_prefix'] and frontier['successor']==capture['complete_predecessor_scope'],'Historical predecessor closure/capture differ')
    require(all(type(v)is int and v>=0 for v in capture['counts'].values()),'Invalid conservation counts')
    require(capture['counts']['mandatory_tests']==capture['counts']['newest_root_successor_tests']+capture['counts']['accepted_supplementary_tests'],'Incomplete accepted test portfolio')
    native=search['runtime_revision']
    require(type(native['native_rules'])is int and type(native['native_interfaces'])is int,'Invalid native counts')
    require(halo['hard_gates_closed']==0,'Changed standing gate policy needs separate review')
    return dict(capture,native_rules=native['native_rules'],native_interfaces=native['native_interfaces'],hard_gates=halo['hard_gates'])

def load_capture(root=ROOT):
    root=Path(root);capture=json.loads((root/CAPTURE).read_bytes())
    goal=read_pinned(root,capture['campaign_goal'])
    require(goal.get('goal',{}).get('status')=='active'and goal['goal'].get('objective'),'Opening tool goal was not active')
    registry=read_pinned(root,capture['checked_service_prefix']);works=read_pinned(root,capture['previous_work_manifest'])
    frontier=read_pinned(root,capture['previous_frontier_manifest']);search=read_pinned(root,capture['current_search'])
    closure=read_pinned(root,capture['actual_predecessor_closure']);validation=read_pinned(root,closure['validation']);halo=read_pinned(root,validation['halo'])
    pointer=read_pinned(root,capture['predecessor_pointer'])
    for ref in capture['accepted_discussion_supplements']:read_pinned(root,ref)
    ledger=(root/'discovery-frontier/commitments-v1.jsonl').read_bytes()
    for ref,count in [(capture['ledger_prefix'],capture['ledger_events']),(capture['historical_closed_ledger_prefix'],capture['historical_closed_ledger_events'])]:
        require(ref['path']=='discovery-frontier/commitments-v1.jsonl','Wrong commitment ledger')
        raw=ledger[:ref['bytes']]
        require(len(raw)==ref['bytes']and sha256(raw).hexdigest()==ref['sha256']and len(raw.splitlines())==count,'Historical prefix changed')
    suffix=ledger[capture['historical_closed_ledger_prefix']['bytes']:capture['ledger_prefix']['bytes']].splitlines()
    require(len(suffix)==1,'Unexpected accepted discussion event suffix')
    event=json.loads(suffix[0]);expected=pointer['pending_discussion_change_event']
    require(event['event']=='change' and event['sequence']==expected['sequence'] and event['scope_id']==expected['scope_id'] and event['automatic_promotions']==0,'Unrecognized discussion change event')
    return validate_capture(capture,registry,works,frontier,search,halo,pointer)

def predecessor_input_path(role,root=ROOT):
    from input_versions_v1 import ROLE_STEMS,validate_role_map
    root=Path(root);capture=json.loads((root/CAPTURE).read_bytes())
    publication=read_pinned(root,capture['previous_publication']);ref=publication['root_input_versions']
    require(ref['path']==f'campaign-code/theory{PREVIOUS}/root/input-versions-v1.json','Wrong historical role map')
    old=read_pinned(root,ref);validate_role_map(old,root,campaign=PREVIOUS,minimum_versions={k:1 for k in ROLE_STEMS})
    require(old['inputs']==capture['predecessor_root_inputs'],'Historical role pins differ from capture')
    return old['inputs'][role]['path']

def validate_baseline(baseline,capture):
    require(baseline['campaign']==CAMPAIGN,'Wrong baseline campaign')
    for key in ['repository_commit','ledger_events','ledger_prefix','complete_predecessor_scope']:
        require(baseline[key]==capture[key],'Baseline differs: '+key)
    require(baseline['counts']==capture['counts'],'Baseline conservation differs')
    for key,other in [('checked_services','checked_service_prefix'),('current_search','current_search'),('current_manual','current_manual')]:
        require(baseline[key]==capture[other],'Baseline pinned input differs: '+key)
    return True
