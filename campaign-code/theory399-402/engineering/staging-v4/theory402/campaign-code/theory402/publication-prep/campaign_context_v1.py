"""Pinned actual Theory402 opening; no pending discussion suffix is inferred."""
from pathlib import Path
from hashlib import sha256
import json,re,gzip
ROOT=Path(__file__).resolve().parents[3]
CAMPAIGN=402
PREVIOUS=401
CAPTURE='campaign-code/theory402/prep/predecessor-capture-v1.json'

def require(ok,message):
    if not ok:raise ValueError(message)

def read_pinned(root,ref):
    root=Path(root).resolve();path=(root/ref['path']).resolve()
    require(path.is_relative_to(root),'Captured input escapes repository')
    raw=path.read_bytes()
    require(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'Changed captured input: '+ref['path'])
    return json.loads(gzip.decompress(raw) if ref['path'].endswith('.gz') else raw)

def validate_baseline(baseline,capture):
    require(baseline['campaign']==CAMPAIGN,'Wrong campaign baseline')
    for key in ('repository_commit','ledger_events','ledger_prefix','complete_predecessor_scope','counts','current_search','current_manual'):
        require(baseline[key]==capture[key],'Baseline capture differs: '+key)
    require(baseline['checked_services']==capture['checked_service_prefix'],'Baseline service prefix differs')
    require(baseline['predecessor_capture']['path']==CAPTURE,'Wrong predecessor capture')
    return True

def load_capture(root=ROOT):
    root=Path(root);baseline=json.loads((root/f'theory{CAMPAIGN}-baseline.json').read_bytes())
    capture=read_pinned(root,baseline['predecessor_capture']);validate_baseline(baseline,capture)
    require(capture['campaign']==CAMPAIGN and capture['previous_campaign']==PREVIOUS and capture['successor_campaign']==CAMPAIGN+1,'Wrong campaign succession')
    require(type(capture['automatic_promotions']) is int and capture['automatic_promotions']==0,'Capture promotion boundary')
    goal=read_pinned(root,baseline['goal']);require(goal['goal']['status']=='active','Enclosing opening goal was not active')
    pointer=read_pinned(root,capture['predecessor_pointer'])
    require(capture['accepted_discussion_supplements']==pointer['pending_discussion_supplements']==[] and capture['previous_ledger_suffix_events']==0,'Unexpected pending discussion or suffix')
    ledger=(root/'discovery-frontier/commitments-v1.jsonl').read_bytes();ref=capture['ledger_prefix'];prefix=ledger[:ref['bytes']]
    require(ref['path']=='discovery-frontier/commitments-v1.jsonl' and len(prefix)==ref['bytes'] and sha256(prefix).hexdigest()==ref['sha256'] and len(prefix.splitlines())==capture['ledger_events'],'Opening ledger prefix changed')
    registry=read_pinned(root,capture['checked_service_prefix']);require(len(registry['services'])==capture['previous_checked_service_count'],'Inherited service count differs')
    works=read_pinned(root,capture['previous_work_manifest']);numbers=[]
    for row in works['works']:
        match=re.fullmatch(r'work-([0-9]+)\.md',row['path']);require(match is not None,'Invalid work identity');numbers.append(int(match[1]))
    require(numbers and len(numbers)==len(set(numbers)) and max(numbers)+1==capture['first_work_number'],'First new work differs')
    frontier=read_pinned(root,capture['previous_frontier_manifest'])
    require(frontier['event_count']==capture['ledger_events'] and frontier['event_prefix']==capture['ledger_prefix'] and frontier['successor']==capture['complete_predecessor_scope'],'Closed predecessor frontier differs')
    closure=read_pinned(root,capture['actual_predecessor_closure']);validation=read_pinned(root,closure['validation']);halo=read_pinned(root,validation['halo'])
    require(halo['hard_gates_closed']==0,'Standing gate policy differs')
    search=read_pinned(root,capture['current_search']);native=search['runtime_revision'];extension=search.get('native_composition_extension',{})
    match=re.fullmatch(r'discovery-frontier/manifest-v([0-9]+)\.json',capture['previous_frontier_manifest']['path']);require(match is not None,'Frontier manifest version missing')
    return dict(capture,campaign_goal=baseline['goal'],native_rules=native['native_rules'],native_interfaces=native['native_interfaces'],current_entrypoint=search['entrypoint'],current_entrypoint_rule_union=extension.get('current_entrypoint_rule_union',native['native_rules']),current_entrypoint_interface_union=extension.get('current_entrypoint_interface_union',native['native_interfaces']),native_composition_extension=extension,hard_gates=halo['hard_gates'],next_manifest_version=int(match[1])+1)

def predecessor_input_path(role,root=ROOT):
    from input_versions_v1 import ROLE_STEMS,validate_role_map
    root=Path(root);baseline=json.loads((root/f'theory{CAMPAIGN}-baseline.json').read_bytes());capture=read_pinned(root,baseline['predecessor_capture'])
    old=read_pinned(root,baseline['root_input_versions']);validate_role_map(old,root,campaign=PREVIOUS,minimum_versions={k:1 for k in ROLE_STEMS})
    require(old['inputs']==capture['predecessor_root_inputs'],'Historical root role map changed')
    return old['inputs'][role]['path']
