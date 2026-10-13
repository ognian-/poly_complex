"""Bounded transition preparation: stage bytes only; never open a campaign.

Capture runs the predecessor's actual final verifier before creating evidence.
Preview requires fresh root opening evidence. Root reviews and installs the
manifest destinations. Historical JSON is never passed through substitutions.
"""
from pathlib import Path
from hashlib import sha256
import argparse,ast,io,json,re,subprocess,sys,tokenize

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
AUTHORIZED=list(range(390,395))
ENGINE_FILES=['publication-prep/'+n for n in (
 'publication_io_v1.py','input_versions_v1.py','root_contract_v1.py',
 'campaign_context_v1.py','compact_questions_v1.py','native_admission_v1.py',
 'preflight_v3.py','run_publication_v12.py','publish_scoped_math_v8.py',
 'assemble_records_v9.py','finalize_continuity_v5.py')]+['closure-prep/finish_campaign_v4.py']

def need(ok,why):
    if not ok:raise ValueError(why)

def encode(x):return (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()

def pin(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p
    need(p.resolve().is_relative_to(ROOT) and not p.is_symlink(),'Contained literal file required')
    b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())

def read(x):
    if isinstance(x,dict):
        need(pin(x['path'])==x,'Changed evidence: '+x['path']);x=x['path']
    return json.loads((ROOT/x).read_bytes())

def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()

def store(path,raw):
    p=(OUT/path).resolve();need(p.is_relative_to(OUT),'Engineering staging only')
    need(len(raw)<1_000_000,'Engineering compact artifact cap')
    need(not p.exists() or p.read_bytes()==raw,'Immutable engineering output differs: '+path)
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw);return pin(p)

def campaign(n):need(type(n) is int and n in AUTHORIZED[1:],'Only unopened Theory391–394 supported')

def translate(source,n,source_campaign=390):
    """Simultaneous campaign-token translation; source bases are explicit."""
    campaign(n);need(type(source_campaign)is int and source_campaign in(390,391,392,393),'Unsupported engine source base')
    mapping={source_campaign-1:n-1,source_campaign:n,source_campaign+1:n+1};result=[]
    numbers={str(k)for k in mapping};pattern='|'.join(map(str,sorted(mapping)))
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        text=token.string
        if token.type==tokenize.NUMBER and text in numbers:text=str(mapping[int(text)])
        elif token.type in(tokenize.STRING,tokenize.COMMENT,tokenize.NAME,getattr(tokenize,'FSTRING_MIDDLE',-1)):
            text=re.sub(r'(?i)(theory)('+pattern+r')(?![0-9])',lambda m:m[1]+str(mapping[int(m[2])]),text)
            text=re.sub(r'\bt'+str(source_campaign)+r'(?=[-_])','t'+str(n),text)
        result.append(token._replace(string=text))
    output=tokenize.untokenize(result);ast.parse(output)
    for runtime in re.findall(r'apoly/[A-Za-z0-9_]+\.py',source):
        need(output.count(runtime)==source.count(runtime),'Historical runtime identity changed: '+runtime)
    return output

def engine(n):
    inventory=read(str((OUT/'engine-sources-v11.json').relative_to(ROOT)));result={}
    for row in inventory['sources']:
        item=row['source'];need(pin(item['path'])==item,'Pinned engine source changed')
        role=row['destination_role'];need(role in ENGINE_FILES,'Unknown engine role')
        destination=f'campaign-code/theory{n}/'+role
        need(destination not in result,'Duplicate engine role')
        result[destination]=translate((ROOT/item['path']).read_text(),n,row['source_campaign']).encode()
    need(len(result)==len(ENGINE_FILES),'Incomplete engine role inventory')
    return result

def predecessor_verifier(n,pointer):
    receipt=read(pointer['actual_clean_closure']);validation=read(receipt['validation'])
    implementation=validation['closure_implementation'];need(pin(implementation['path'])==implementation,'Predecessor closure implementation changed')
    need(re.fullmatch(r'campaign-code/theory'+str(n-1)+r'/closure-prep/finish_campaign_v[0-9]+\.py',implementation['path']) is not None,'Unexpected predecessor verifier location')
    return implementation['path']

def state_gate(n,state,pointer):
    campaign(n)
    need(state['status']=='PASS' and state['campaign']==n-1 and state['successor_campaign']==n,'Wrong predecessor final phase')
    need(state['clean_tree'] is True and state['head']==state['upstream_head']==state['remote_head'],'Predecessor not clean and pushed')
    for key in ('actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor'):
        need(state[key] is True,'Missing predecessor final predicate: '+key)
    need(pointer['active_campaign']==n-1 and pointer['active_campaign_status']=='actual-clean-closed','Predecessor is not actually closed')
    need(pointer['next_campaign_opened'] is False and pointer['pending_discussion_supplements']==[],'Opened successor or unresolved discussion')
    need(pointer['goal_complete'] is False and pointer['enclosing_goal_still_active'] is True,'Enclosing goal is not active')
    need(state['automatic_promotions']==0,'Promotion boundary')

def compact_successor(previous,n,request,current_inputs,predecessor_scope):
    campaign(n)
    need(previous['question_storage']=='pinned-complete-records-with-exact-core-projection','Expected compact predecessor')
    need(previous['successor_campaign']==n and previous['successor_opened'] is False,'Wrong or opened successor')
    scope=dict(previous)
    need(current_inputs['portfolio']==previous['complete_current_inputs']['portfolio'],'Opening portfolio must be the actual current predecessor portfolio')
    need(current_inputs['current_root_roles']==previous['complete_current_inputs']['root_input_versions'],'Opening complete role map differs')
    scope['historical_predecessor_complete_inputs']=dict(manifest=predecessor_scope,json_pointer='/complete_inputs',full_record_preserved=True)
    scope['complete_inputs']=current_inputs
    scope.update(campaign=f'Theory{n}',campaign_index=n,successor_campaign=n+1,scope_id=f'theory{n}-complete-execution-scope-v1',execution_status='active-complete-scope',root_adopted=True,successor_opened=False,goal_complete=False,goal_scope_achieved=False,active_goal=request['goal'],opening_evidence=request,mathematical_scope=request['mathematical_scope'],assignments=request['assignments'],root_routing_adjudication=request['routing'],enclosing_goal_still_active=True,requested_campaign_count=len(AUTHORIZED),authorized_campaigns=AUTHORIZED)
    scope.update(campaign_scope_achieved=False,campaign_goal_status='active-under-enclosing-five-campaign-goal',root_finalization_pending=True,complete_successor_freeze_pending=True)
    need(scope['questions'] is previous['questions'] and scope['inherited_complete_scope']==previous['inherited_complete_scope'],'Original compact question references changed')
    need(scope.get('question_addenda',[])==previous.get('question_addenda',[]),'Prior addendum prefix changed')
    need(scope['complete_current_inputs']==previous['complete_current_inputs'],'Complete current roles dropped')
    need(len(encode(scope))<1_000_000,'Compact successor expanded')
    return scope

def dynamic_counts(scope,view,coverage,portfolio,sources,life,records):
    live=set(map(tuple,view['operative_pairs']));done=set(map(tuple,view['completed_local_pairs']));historical=set(map(tuple,view['all_historical_pairs']))
    need(len(live)==len(view['operative_pairs']) and len(done)==len(view['completed_local_pairs']) and not live&done and live|done==historical,'Whole-binding partition differs')
    need(len({q['commitment_id'] for q in scope['questions']})==len(scope['questions']) and {q['commitment_id'] for q in scope['questions']}=={p for p,_ in historical},'Parent inventory differs')
    need({(x['commitment_id'],x['facet_id']) for x in life['completed_bindings']}==done,'Completed lifecycle differs')
    need(len(coverage['rows'])==len(live) and {(x['commitment_id'],x['facet_id']) for x in coverage['rows']}==live,'Pending coverage differs')
    tests=portfolio['tests'];ids={r['id'] for r in records}
    need([t['ordinal'] for t in tests]==list(range(1,len(tests)+1)) and len({t['id'] for t in tests})==len(tests),'Test order/identity differs')
    mapping=portfolio['complete_consumption_mapping']
    need(len(mapping)==len(ids) and {r['record_id'] for r in mapping}==ids,'Complete clause consumption differs')
    for row in mapping:
        need(row['successor_test_ordinals'] and all(1<=i<=len(tests) and row['record_id'] in tests[i-1]['consumes_record_ids'] for i in row['successor_test_ordinals']),'Clause consumer missing')
    need(coverage['active_contexts']+coverage['completed_input_contexts']==coverage['historical_contexts'],'Context partition differs')
    return dict(parents=len(scope['questions']),facets=len({f for _,f in live}),bindings=len(live),source_actions=len(sources['source_actions']),contexts=coverage['historical_contexts'],completed_inputs=len(done),inherited_clauses=len(records),mandatory_tests=len(tests),additional_source_followups=len(sources['additional_source_followups']))

def stage(n,outputs):
    result={}
    for destination,raw in outputs.items():
        preview=store(f'staging-v10/theory{n}/'+destination,raw)
        result[destination]=dict(preview=preview,destination_pin=dict(preview,path=destination))
    return result

def capture(n):
    campaign(n);need(not git('status','--porcelain'),'Capture requires actual clean predecessor; commit/push authorized work first')
    pointer=read('research-frontier-current.json');verifier=predecessor_verifier(n,pointer)
    result=subprocess.run([sys.executable,verifier,'verify-final'],cwd=ROOT,capture_output=True,text=True,check=True)
    final=json.loads(result.stdout);pointer=read('research-frontier-current.json');state_gate(n,final,pointer)
    need(not git('status','--porcelain') and git('rev-parse','HEAD')==final['head'],'Predecessor changed during capture')
    scope=read(pointer['commitment_scope']);roles=read(pointer['root_input_versions']);inputs=roles['inputs']
    portfolio=read(inputs['successor_portfolio']);sources=read(portfolio['source_followups']);coverage=read(pointer['current_receiver_coverage'])
    view=read(scope['operative_binding_view']);life=read(inputs['local_debt_lifecycle']);records=read(inputs['selected_records'])['records']
    need(portfolio['root_adjudicated'] is True and portfolio['root_adoption_required'] is False,'Unadopted successor portfolio')
    need(scope['complete_current_inputs']['root_input_versions']==pointer['root_input_versions'] and scope['complete_current_inputs']['portfolio']==inputs['successor_portfolio'],'Complete current successor roles differ')
    counts=dynamic_counts(scope,view,coverage,portfolio,sources,life,records)
    ledger=pin('discovery-frontier/commitments-v1.jsonl');events=len((ROOT/ledger['path']).read_bytes().splitlines())
    need(scope['opening_event_count']==events and scope['opening_prefix']=={k:ledger[k] for k in ('bytes','sha256')},'Inherited ledger prefix differs')
    works_pin=pin(f'theory{n-1}-work-evidence-manifest-v1.json');works=read(works_pin)
    numbers=[int(re.fullmatch(r'work-([0-9]+)\.md',w['path'])[1]) for w in works['works']]
    need(numbers and len(set(numbers))==len(numbers),'Previous work range missing')
    for alias,key in [('search-current.json','operational_search'),('search-manual.md','current_manual')]:
        need((ROOT/alias).read_bytes()==(ROOT/pointer[key]['path']).read_bytes(),'Current alias differs from frozen predecessor')
    outputs=engine(n)
    # Everything above is observed before this helper's first write.
    pointer_ref=store(f'captures-v10/theory{n}/predecessor-pointer-v1.json',encode(pointer))
    final_ref=store(f'captures-v10/theory{n}/predecessor-final-verification-v1.json',encode(final))
    common=dict(scope.get('complete_inputs',{}));common.update(full_scope=pointer['commitment_scope'],portfolio=inputs['successor_portfolio'],literal_and_supplemental_sources=portfolio['source_followups'],current_coverage=pointer['current_receiver_coverage'],current_root_roles=pointer['root_input_versions'],operative_binding_view=scope['operative_binding_view'],local_debt_lifecycle=inputs['local_debt_lifecycle'],full_clause_consumption=dict(manifest=inputs['successor_portfolio'],json_pointer='/complete_consumption_mapping',full_record_preserved=True))
    captured=dict(schema=f'Theory{n}AdvisoryPredecessorCapture-v1',campaign=n,previous_campaign=n-1,successor_campaign=n+1,repository_commit=final['head'],predecessor_pointer=pointer_ref,actual_predecessor_final_verification=final_ref,complete_predecessor_scope=pointer['commitment_scope'],actual_predecessor_closure=pointer['actual_clean_closure'],previous_frontier_manifest=pointer['frontier_manifest'],ledger_prefix=ledger,ledger_events=events,counts=counts,inputs=common,current_search=pointer['operational_search'],current_manual=pointer['current_manual'],checked_service_prefix=pointer['checked_source_services'],previous_publication=pointer['active_publication'],predecessor_root_inputs=inputs,previous_work_manifest=works_pin,first_work_number=max(numbers)+1,previous_checked_service_count=len(read(pointer['checked_source_services'])['services']),accepted_discussion_supplements=[],previous_ledger_suffix_events=0,root_adoption_required=True,automatic_promotions=0)
    outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)
    staged=stage(n,outputs)
    manifest=dict(schema='SequentialCampaignEngineeringCapture-v1',campaign=n,repository_commit=final['head'],actual_clean_predecessor=final_ref,outputs=staged,authoritative_writes_performed=False,automatic_promotions=0)
    ref=store(f'captures-v10/theory{n}/capture-manifest-v1.json',encode(manifest))
    return dict(status='ADVISORY-CAPTURED-NOT-OPENED',capture_manifest=ref,counts=counts,root_review_and_install_required=True)

def preview(n,request_path):
    campaign(n);manifest=read(str((OUT/f'captures-v10/theory{n}/capture-manifest-v1.json').relative_to(ROOT)))
    need(git('rev-parse','HEAD')==manifest['repository_commit'],'Opening baseline HEAD changed; recapture after reviewed clean closure')
    capture_item=manifest['outputs'][f'campaign-code/theory{n}/prep/predecessor-capture-v1.json'];c=read(capture_item['preview'])
    old=read(c['predecessor_pointer']);need(read('research-frontier-current.json')==old,'Predecessor current pointer changed')
    need(pin('discovery-frontier/commitments-v1.jsonl')==c['ledger_prefix'],'Ledger changed after capture')
    for alias,key in [('search-current.json','current_search'),('search-manual.md','current_manual')]:
        need(pin(c[key]['path'])==c[key] and (ROOT/alias).read_bytes()==(ROOT/c[key]['path']).read_bytes(),'Frozen predecessor alias changed after capture')
    request=read(request_path)
    need(request['root_adjudicated'] is True and request['automatic_promotions']==0,'Root opening adjudication required')
    need(request['requested_campaign_count']==len(AUTHORIZED) and request['authorized_campaigns']==AUTHORIZED,'Enclosing authorization changed')
    for key in ('goal','blind_seal','blind_adjudication','mathematical_scope','baseline_observation'):
        need(pin(request[key]['path'])==request[key],'Changed opening evidence: '+key)
    goal=read(request['goal'])['goal'];oldgoal=read(old['campaign_goal'])['goal']
    need(goal['status']=='active' and all(goal[k]==oldgoal[k] for k in ('threadId','objective')),'Actual same active enclosing goal required')
    observation=read(request['baseline_observation'])
    need(observation.get('baseline_commit',observation.get('head'))==c['repository_commit'],'Baseline observation names another commit')
    need(observation.get('clean_tree_observed_before_campaign_writes',observation.get('clean_tree')) is True,'Baseline was not observed clean')
    need(request['assignments'] and request['routing'],'Complete root routing required')
    for ref in request['assignments'].values():read(ref)
    if isinstance(request['routing'],dict) and 'path' in request['routing']:read(request['routing'])
    previous=read(c['complete_predecessor_scope']);scope=compact_successor(previous,n,request,c['inputs'],c['complete_predecessor_scope'])
    portfolio=read(c['inputs']['portfolio'])
    scope['historical_predecessor_search_snapshots']=dict(
        manual=scope.get('current_manual'),configuration=scope.get('current_search_configuration'),
        predecessor_scope=c['complete_predecessor_scope'])
    scope['current_manual']=c['current_manual']
    scope['current_search_configuration']=c['current_search']
    scope.update(actual_clean_baseline_commit=c['repository_commit'],counts=c['counts'],paper_to_execution_allocation=portfolio['protected_paper_implementation_budget'],required_lanes=portfolio['mandatory_recurrent_lanes'])
    outputs={};staged=dict(manifest['outputs'])
    def put(path,value):
        raw=encode(value);outputs[path]=raw
        return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
    scope_ref=put(f'campaign-code/theory{n}/execution-scope-v1.json',scope)
    baseline=put(f'theory{n}-baseline.json',dict(schema=f'Theory{n}CampaignBaseline-v1',campaign=n,repository_commit=c['repository_commit'],goal=request['goal'],predecessor_capture=capture_item['destination_pin'],complete_predecessor_scope=c['complete_predecessor_scope'],actual_predecessor_closure=c['actual_predecessor_closure'],execution_scope=scope_ref,counts=c['counts'],ledger_prefix=c['ledger_prefix'],ledger_events=c['ledger_events'],current_policy=pin('AGENTS.md'),current_search=c['current_search'],current_manual=c['current_manual'],written_atlas=pin(f'atlas-deltas/theory{n-1}/atlas/manifest.json'),written_grammar=pin(f'atlas-deltas/theory{n-1}/grammar-manifest.json'),coordinates=pin(f'theory{n-1}-coordinate-delta.json'),checked_services=c['checked_service_prefix'],root_input_versions=old['root_input_versions'],mathematical_scope=request['mathematical_scope'],blind_seal=request['blind_seal'],blind_adjudication=request['blind_adjudication'],baseline_observation=request['baseline_observation'],protected_effort=dict(manifest=scope_ref,json_pointer='/paper_to_execution_allocation',full_record_preserved=True),automatic_promotions=0))
    version=int(re.fullmatch(r'discovery-frontier/manifest-v([0-9]+)\.json',c['previous_frontier_manifest']['path'])[1])+1
    frontier=put(f'discovery-frontier/manifest-v{version}.json',dict(schema='ResearchFrontierManifest-v1',version=version,campaign=n,status='active',previous=c['previous_frontier_manifest'],event_log=c['ledger_prefix']['path'],event_prefix=c['ledger_prefix'],event_count=c['ledger_events'],scope=scope_ref,baseline=baseline,counts=c['counts'],root_adjudicated=True,automatic_promotions=0))
    current={k:old[k] for k in ('active_publication','checked_source_services','current_manual','operational_search','current_validation','current_trajectory','current_receiver_coverage','current_local_debt_lifecycle','current_residual_handoff','root_input_versions')}
    current.update(schema='ResearchFrontierCurrent-v1',active_campaign=n,active_campaign_status='active',active_baseline=baseline,active_execution_scope=scope_ref,active_goal=request['goal'],current_goal=request['goal'],campaign_goal=request['goal'],enclosing_five_campaign_goal=request['goal'],goal_complete=False,goal_scope_achieved=False,campaign_scope_achieved=False,enclosing_goal_still_active=True,requested_campaign_count=len(AUTHORIZED),authorized_campaigns=AUTHORIZED,commitment_scope=scope_ref,scope=request['mathematical_scope'],frontier_manifest=frontier,predecessor_pointer=c['predecessor_pointer'],historical_current_fields=c['predecessor_pointer'],current_blind_adjudication=request['blind_adjudication'],pending_discussion_supplements=[],incorporated_discussion_supplements=[],next_scope_refresh_required=False,next_campaign_opened=False,automatic_promotions=0)
    put('research-frontier-current.json',current);staged.update(stage(n,outputs))
    ref=store(f'captures-v10/theory{n}/activation-preview-manifest-v1.json',encode(dict(schema='SequentialCampaignActivationPreview-v1',campaign=n,request=pin(request_path),outputs=staged,authoritative_writes_performed=False,root_review_and_install_required=True,automatic_promotions=0)))
    return dict(status='ADVISORY-OPENING-PREVIEW-ONLY',manifest=ref,repository_authority_writes=0)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('stage',choices=['plan','capture','preview']);p.add_argument('--campaign',type=int,required=True);p.add_argument('--request');a=p.parse_args();campaign(a.campaign)
    if a.stage=='plan':result=dict(status='ENGINE-PLAN-ONLY',campaign=a.campaign,generated_paths=list(engine(a.campaign)),clean_predecessor_required=True,automatic_promotions=0,repository_writes=0)
    elif a.stage=='capture':result=capture(a.campaign)
    else:need(a.request,'Root request required');result=preview(a.campaign,a.request)
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=='__main__':main()
