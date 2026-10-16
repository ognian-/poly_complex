"""Exact root-adopted publication support for the immutable Theory424 opening.

The original baseline records the pre-opening ledger; the support contract
separately pins the accepted discussion suffix and complete execution scope.
No published record, question projection, baseline or ledger is rewritten here.
"""
from pathlib import Path
from hashlib import sha256
import json,re,gzip
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
CAMPAIGN=424
PREVIOUS=423
SUPPORT='campaign-code/theory424/root/publication-support-v1.json'
BASELINE='theory424-baseline.json'

def require(ok,message):
    if not ok:raise ValueError(message)

def read_pinned(root,ref):
    root=Path(root).resolve();path=(root/ref['path']).resolve()
    require(path.is_relative_to(root) and not (root/ref['path']).is_symlink(),'Captured input escapes repository')
    raw=path.read_bytes()
    if ref['path']=='discovery-frontier/commitments-v1.jsonl':raw=raw[:ref['bytes']]
    require(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'Changed captured input: '+ref['path'])
    return json.loads(gzip.decompress(raw) if ref['path'].endswith('.gz') else raw)

def read_pinned_bytes(root,ref):
    require(exact_pin(root,ref['path'])==ref,'Pinned implementation changed: '+ref['path'])
    return (Path(root)/ref['path']).read_bytes()

def exact_pin(root,path):
    raw=(Path(root)/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def load_support(root=ROOT):
    root=Path(root);support=json.loads((root/SUPPORT).read_bytes())
    require(support.get('schema')=='Theory424PublicationSupport-v1' and support.get('root_adjudicated')is True and support.get('adjudicated_by')=='root','Root publication support adoption required')
    require(type(support.get('automatic_promotions'))is int and support['automatic_promotions']==0,'Support promotion boundary')
    require(support['baseline']==exact_pin(root,BASELINE),'Immutable opening baseline changed')
    require(support['implementation']==exact_pin(root,'campaign-code/theory424/publication-prep/campaign_context_v1.py'),'Support context implementation changed')
    return support

def validate_baseline(baseline,capture):
    require(baseline['schema']=='Theory424CampaignBaseline-v1','Wrong original baseline schema')
    require(baseline['repository_commit']==capture['repository_commit'],'Captured repository baseline differs')
    require(baseline['goal']==capture['goal'],'Captured goal differs')
    require(baseline['predecessor_scope']==capture['complete_predecessor_scope'],'Captured predecessor scope differs')
    require(baseline['ledger_prefix']==capture['pre_opening_ledger_prefix'],'Pre-opening ledger differs')
    for key in ('current_search','current_manual'):
        require(all(baseline[key][k]==capture[key][k]for k in ('bytes','sha256')),'Opening alias did not equal immutable snapshot: '+key)
    require(baseline['pending_discussion_supplements']==capture['prebaseline_pending_discussion_supplements'],'Pre-baseline discussion prefix differs')
    return True

def load_capture(root=ROOT):
    root=Path(root);support=load_support(root);capture=read_pinned(root,support['capture'])
    require(capture.get('schema')=='Theory424PublicationOpeningCapture-v1','Wrong actual424 capture schema')
    baseline=json.loads((root/BASELINE).read_bytes());validate_baseline(baseline,capture)
    require((capture['campaign'],capture['previous_campaign'],capture['successor_campaign'])==(CAMPAIGN,PREVIOUS,CAMPAIGN+1),'Wrong captured campaign succession')
    require(type(capture['automatic_promotions'])is int and capture['automatic_promotions']==0,'Capture promotion boundary')
    goal=read_pinned(root,capture['goal']);require(goal['schema']=='Theory424To427ActiveGoalCapture-v1' and goal['observed_active_goal']['goal']['status']=='active','Opening goal was not active')
    scope=read_pinned(root,capture['execution_scope']);pointer=read_pinned(root,capture['predecessor_pointer'])
    require(pointer['pending_discussion_supplements']==capture['prebaseline_pending_discussion_supplements'],'Predecessor pending discussion differs')
    require(capture['accepted_discussion_supplements']==scope['consumed_discussion_supplements'],'Actual adopted discussion differs')
    registration=read_pinned(root,capture['discussion_registration'])
    require(capture['historical_consumed_discussion_supplements']==scope['historical_consumed_discussion_supplements'],'Inherited accepted discussion lineage differs')
    require(registration['supplement'] in capture['accepted_discussion_supplements']+capture['historical_consumed_discussion_supplements'],'Historical/current discussion registration differs')
    require(scope['pending_discussion_supplements']==[],'Opening discussion remains unconsumed')
    from campaign_authorization_v1 import validate_batch_authorization
    validate_batch_authorization(scope,capture,baseline)
    raw=(root/'discovery-frontier/commitments-v1.jsonl').read_bytes()
    for ref,count in [(capture['pre_opening_ledger_prefix'],capture['pre_opening_ledger_prefix']['events']),(capture['ledger_prefix'],capture['ledger_events'])]:
        prefix=raw[:ref['bytes']]
        require(len(prefix)==ref['bytes'] and sha256(prefix).hexdigest()==ref['sha256'] and len(prefix.splitlines())==count,'Frozen ledger prefix changed')
    require(scope['opening_event_count']==capture['ledger_events'] and scope['opening_prefix']=={k:capture['ledger_prefix'][k]for k in ('bytes','sha256')},'Execution opening ledger differs')
    suffix=raw[capture['pre_opening_ledger_prefix']['bytes']:capture['ledger_prefix']['bytes']]
    require(len(suffix.splitlines())==capture['opening_ledger_suffix_events'] and sha256(suffix).hexdigest()==capture['opening_ledger_suffix_sha256'],'Accepted opening suffix differs')
    require(read_pinned(root,capture['opening_validation'])['status']=='PASS','Opening validation not passed')
    execution=read_pinned(root,capture['actual_opening_execution'])
    require(execution['status']=='PASS' and execution['root_adjudicated'] is True and execution['execution_scope']==capture['execution_scope'] and execution['opening_ledger_events']==capture['ledger_events'],'Actual424 root opening execution differs')
    adoption=read_pinned(root,capture['opening_qualification'])
    require(adoption['root_adjudicated'] is True and adoption['adjudicated_by']=='root' and type(adoption['automatic_promotions'])is int and adoption['automatic_promotions']==0,'Exact root opening helper adoption required')
    require(adoption['status']=='PASS' and adoption['execution_scope']==capture['execution_scope'],'Exact current opening qualification required')
    for key in ('opening_engineering_validation','opening_independent_review'):
        read_pinned(root,capture[key])
    require(capture['authoritative_opening_roles']['path']=='campaign-code/theory424/root/opening/seal-v1.json','Advisory opening cannot replace actual root opening')
    read_pinned(root,capture['authoritative_opening_roles'])
    registry=read_pinned(root,capture['checked_service_prefix']);require(len(registry['services'])==capture['previous_checked_service_count'],'Inherited service count differs')
    works=read_pinned(root,capture['previous_work_manifest']);numbers=[]
    for row in works['works']:
        match=re.fullmatch(r'work-([0-9]+)\.md',row['path']);require(match is not None,'Invalid work identity');numbers.append(int(match[1]))
    require(numbers and len(numbers)==len(set(numbers)) and max(numbers)+1==capture['first_work_number'],'First new work differs')
    frontier=read_pinned(root,capture['previous_frontier_manifest'])
    require(frontier['successor']==capture['complete_predecessor_scope'],'Predecessor frontier successor differs')
    oldprefix=frontier['event_prefix'];prefix=raw[:oldprefix['bytes']]
    require(sha256(prefix).hexdigest()==oldprefix['sha256'] and len(prefix.splitlines())==frontier['event_count'],'Predecessor publication prefix changed')
    require(capture['previous_ledger_suffix_events']==capture['ledger_events']-frontier['event_count'],'Predecessor-to-opening suffix differs')
    closure=read_pinned(root,capture['actual_predecessor_closure']);validation=read_pinned(root,closure['validation']);halo=read_pinned(root,validation['halo'])
    require(halo['hard_gates_closed']==0,'Standing gate policy differs')
    search=read_pinned(root,capture['current_search']);read_pinned(root,capture['current_manual']) if capture['current_manual']['path'].endswith('.json') else require(exact_pin(root,capture['current_manual']['path'])==capture['current_manual'],'Frozen manual changed')
    native=search['runtime_revision'];extension=search.get('native_composition_extension',{})
    match=re.fullmatch(r'discovery-frontier/manifest-v([0-9]+)\.json',capture['previous_frontier_manifest']['path']);require(match is not None,'Frontier manifest version missing')
    return dict(capture,campaign_goal=capture['goal'],native_rules=native['native_rules'],native_interfaces=native['native_interfaces'],current_entrypoint=search['entrypoint'],current_entrypoint_rule_union=extension.get('current_entrypoint_rule_union',native['native_rules']),current_entrypoint_interface_union=extension.get('current_entrypoint_interface_union',native['native_interfaces']),native_composition_extension=extension,hard_gates=halo['hard_gates'],next_manifest_version=int(match[1])+1)

def load_baseline(root=ROOT):
    """Explicit operational view; original serialized baseline stays immutable."""
    root=Path(root);capture=load_capture(root);original=json.loads((root/BASELINE).read_bytes())
    return dict(original,campaign=CAMPAIGN,predecessor_capture=load_support(root)['capture'],publication_support=exact_pin(root,SUPPORT),complete_predecessor_scope=capture['complete_predecessor_scope'],ledger_events=capture['ledger_events'],ledger_prefix=capture['ledger_prefix'],counts=capture['counts'],checked_services=capture['checked_service_prefix'],root_input_versions=capture['inputs']['current_root_roles'],execution_scope=capture['execution_scope'],current_search=capture['current_search'],current_manual=capture['current_manual'],written_atlas=capture['written_atlas'],written_grammar=capture['written_grammar'],coordinates=capture['coordinates'])

def execution_scope_path(root=ROOT):return load_capture(root)['execution_scope']['path']

def predecessor_input_path(role,root=ROOT):
    from input_versions_v1 import ROLE_STEMS,validate_role_map
    root=Path(root);capture=load_capture(root)
    old=read_pinned(root,capture['inputs']['current_root_roles']);validate_role_map(old,root,campaign=PREVIOUS,minimum_versions={k:1 for k in ROLE_STEMS})
    require(old['inputs']==capture['predecessor_root_inputs'],'Historical root role map changed')
    return old['inputs'][role]['path']
