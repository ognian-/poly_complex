"""Independent bounded final opening review; no installation or authority writes."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import gzip,importlib.util,json,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;INPUTS={}
def need(ok,why):
    if not ok:raise ValueError(why)
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(ref):
    if isinstance(ref,str):ref=pin(ref)
    need(pin(ref['path'])==ref,'Changed input: '+ref['path']);INPUTS[ref['path']]=ref
    b=(R/ref['path']).read_bytes();return json.loads(gzip.decompress(b)if ref['path'].endswith('.gz')else b)
path='campaign-code/theory399-402/engineering/captures-v3/theory401/activation-preview-manifest-v1.json'
need(pin(path)['sha256']=='337fb0c65edcfbcd6a9e8e709641c97296994d38e73938403792627937d0bd9d','Unexpected activation preview')
preview=read(path);capture_manifest=read(path.replace('activation-preview-manifest','capture-manifest'))
need(preview['campaign']==401 and preview['automatic_promotions']==0 and preview['authoritative_writes_performed']is False,'Preview authority differs')
for destination,row in preview['outputs'].items():
    need(pin(row['preview']['path'])==row['preview'],'Changed staged output')
    INPUTS[row['preview']['path']]=row['preview']
    need(row['destination_pin']==dict(row['preview'],path=destination),'Destination pin differs')
for destination,row in capture_manifest['outputs'].items():
    need(preview['outputs'][destination]==row,'Reviewed captured engine changed')
need(set(preview['outputs'])-set(capture_manifest['outputs'])=={'campaign-code/theory401/execution-scope-v1.json','theory401-baseline.json','discovery-frontier/manifest-v82.json','research-frontier-current.json'},'Unexpected opening outputs')
def staged(destination):return read(preview['outputs'][destination]['preview'])
c=staged('campaign-code/theory401/prep/predecessor-capture-v1.json')
scope=staged('campaign-code/theory401/execution-scope-v1.json')
baseline=staged('theory401-baseline.json');pointer=staged('research-frontier-current.json')
old_scope=read(c['complete_predecessor_scope']);old_pointer=read(c['predecessor_pointer']);request=read(preview['request'])
need(request['root_adjudicated']is True and request['automatic_promotions']==0 and request['authorized_campaigns']==[399,400,401,402],'Root request authority differs')
need(scope['opening_evidence']==request and scope['assignments']==request['assignments'],'Scope/request wiring differs')
need(scope['counts']==baseline['counts']==c['counts'],'Scope/baseline counts changed')
for k in ['questions','question_addenda','inherited_complete_scope','operative_binding_view']:
    need(scope[k]==old_scope[k],'Original complete question/annotation/operative view changed: '+k)
need(scope['complete_inputs']==c['inputs'],'Complete captured input role changed')
need(scope['opening_event_count']==baseline['ledger_events']==c['ledger_events']==3014,'Ledger event count changed')
need(scope['opening_prefix']=={k:c['ledger_prefix'][k]for k in ('bytes','sha256')} and pin(c['ledger_prefix']['path'])==c['ledger_prefix'],'Opening ledger prefix changed')
need(baseline['repository_commit']==c['repository_commit']=='b390ddedb4248a5260cd06f0736235ec9a4ff24b','Wrong baseline')
need(baseline['execution_scope']==preview['outputs']['campaign-code/theory401/execution-scope-v1.json']['destination_pin'],'Baseline scope pin differs')
need(pointer['active_baseline']==preview['outputs']['theory401-baseline.json']['destination_pin'] and pointer['active_execution_scope']==baseline['execution_scope'],'Current pointer activation targets differ')
need(pointer['active_campaign']==401 and pointer['enclosing_goal_still_active']is True and pointer['goal_complete']is False and pointer['goal_scope_achieved']is False,'Goal completed by opening')
for key in ['operational_search','current_manual','checked_source_services','current_receiver_coverage','current_validation','current_trajectory','current_local_debt_lifecycle','current_residual_handoff','root_input_versions','active_publication']:
    need(pointer[key]==old_pointer[key],'Opening changed current predecessor authority: '+key)
need(scope['current_search_configuration']==c['current_search'] and scope['current_manual']==c['current_manual'],'Opening search configuration/manual differs')
for key in ['goal','blind_seal','blind_adjudication','baseline_observation','mathematical_scope']:
    need(baseline[key]==request[key],'Baseline request evidence differs: '+key)
root_review=read('campaign-code/theory401/opening-review/root-inputs-review-v1.json')
need(request['mathematical_scope']==root_review['mathematical_scope'],'Unreviewed root scope')
for key,ref in root_review['evidence'].items():need(request[key]==ref,'Unreviewed root evidence: '+key)
route_adjudication=read(request['routing']);route=read(route_adjudication['reviewed_routing']);candidate=read(route['advisory_origin'])
for key in set(candidate)|set(route):
    if key not in {'root_adjudicated','root_adoption_required','authority','adjudicated_by','advisory_origin'}:need(route[key]==candidate[key],'Root adoption changed routing mathematics: '+key)
need(route['root_adjudicated']is True and route['root_adoption_required']is False and route['adjudicated_by']=='root','Routing not root-adopted')
sys.path.insert(0,str(R/'campaign-code/theory399-402/engineering'))
spec=importlib.util.spec_from_file_location('t401_final_renderer',R/'campaign-code/theory399-402/engineering/prepare_opening_v3.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
assignments,counts=module.renderer.assignments(c,route,read(c['inputs']['portfolio']),read(c['inputs']['literal_and_supplemental_sources']),read(c['inputs']['current_coverage']))
need(counts==dict(tests=75,literal_sources=46,supplemental_sources=29,bindings=2288),'Rendered current counts differ')
for lane,assignment in assignments.items():need(read(request['assignments'][lane])==assignment,'Installed root assignment differs from exact reconstruction: '+lane)
budget=module.adapter.base.current_budget(401,request)
need(scope['paper_to_execution_allocation']==budget,'Scope allocation is not current root allocation')
blind=read(request['blind_seal']);adopted=read(request['blind_adjudication']);advisory=read(blind['advisory']);gates=read(blind['all_original_hard_gates']);questions=read(blind['question_freeze']);commands=read('campaign-code/theory401/blind/commands-v1.json')+[read('campaign-code/theory401/blind/condensed-addressed-command.json')]
need(blind['campaign']==401 and blind['complete_blind_packet']is True and blind['automatic_promotions']==0,'Blind packet incomplete')
for ref in blind['artifacts']:
    need(pin(ref['path'])==ref,'Changed frozen blind artifact: '+ref['path']);INPUTS[ref['path']]=ref
need(adopted['seal']==request['blind_seal'] and adopted['advisory']==blind['advisory'] and adopted['root_adjudicated']is True and adopted['automatic_promotions']==0 and adopted['conditioned_research_authorized']is True,'Root blind adoption differs')
need(len(advisory['clients'])==4 and len({r['client_id']for r in advisory['clients']})==4 and gates['count']==gates['open']==15 and gates['discharged']==0,'Client gate conservation differs')
need(commands==advisory['execution']['all_commands'],'Advisory full command list differs')
need(len(commands)==22 and all(r['exit_code']==0 and r['timed_out']is False for r in commands),'Blind command receipt failed')
frozen=datetime.fromisoformat(questions['created_utc']);need(all(frozen<datetime.fromisoformat(r['started_utc'])for r in commands),'Query preceded question freeze')
need(adopted['blindness_qualification']==advisory['blind_boundary'],'Blindness qualification was dropped')
need(advisory['native_sentinel']['checker_calls']==0 and advisory['all_original_gates_open']is True,'Declaration probe acquired theorem/checker authority')
need(adopted['search_followup']['status']=='persistent-campaign-question','Retrieval feedback question dropped')
for p,ref in INPUTS.items():need(pin(p)==ref,'Input changed during bounded review')
report=dict(schema='Theory401FinalOpeningActivationReview-v1',status='PASS-ADVISORY',automatic_promotions=0,implementation=pin(str(Path(__file__).relative_to(R))),activation_preview=pin(path),opening_request=preview['request'],root_scope_review=pin('campaign-code/theory401/opening-review/root-inputs-review-v1.json'),routing_review=pin('campaign-code/theory401/opening-review/routing-review-v1.json'),outputs_verified=len(preview['outputs']),installed_assignments_reconstructed=4,all75_full_tests_and2288_pairs_exact=True,original_questions_annotations_and_operative_view_unchanged=True,ledger_prefix_unchanged=True,same_enclosing_goal_active=True,current_predecessor_search_and_mathematical_authorities_preserved=True,blind_manifest=request['blind_seal'],blind_adjudication=request['blind_adjudication'],blind_files_verified=len(blind['artifacts']),blind_commands=22,standing_clients=4,hard_gates_open=15,hard_gates_discharged=0,questions_frozen_before_all_searches=True,blindness_qualification_preserved=adopted['blindness_qualification'],retrieval_followup_preserved=adopted['search_followup'],engine_input_wiring_errors=[],later_publication_requirement='Install the already reviewed additive finalizer v9 and runner v17 before actual publication; preview correctly retains the original captured v8/v16 bytes.',remaining=['Root installation of the reviewed actual opening preview','Actual campaign execution and all later publication checks'],authority_writes_performed=False,campaign_opened_by_this_review=False,mathematical_research_credit=0,inputs=list(INPUTS.values()))
out=D/'activation-review-v2.json';need(not out.exists(),'Review already exists');out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(pin(str(out.relative_to(R)))));print('PASS final opening preview: no engine input wiring errors; root installation still required')
