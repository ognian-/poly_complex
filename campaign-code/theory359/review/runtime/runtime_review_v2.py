"""Version2 bounded runtime audit after append-only goal-convention repair.

All mutations are advisory receipts under this review directory. Native old
positive ports are never executed. The maintained backend is imported only
after a parent-ready freeze and every byte pin has been verified.
"""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse,gzip,importlib,json,re,shlex,subprocess,time

ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def read(path):return json.loads((ROOT/path).read_text())
def digest(value):return sha256(json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def write(name,value):
    p=OUT/name
    if p.exists():raise ValueError('append-only receipt required: '+name)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n')
    return dict(path=str(p.relative_to(ROOT)),sha256=sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size)
def raw_gzip(name,value):
    p=OUT/name
    if p.exists():raise ValueError('append-only raw receipt required: '+name)
    p.parent.mkdir(parents=True,exist_ok=True)
    raw=json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    p.write_bytes(gzip.compress(raw,mtime=0))
    return dict(path=str(p.relative_to(ROOT)),sha256=sha256(p.read_bytes()).hexdigest(),uncompressed_sha256=sha256(raw).hexdigest(),uncompressed_bytes=len(raw))
def verify_freeze(freeze):
    if freeze.get('parent_ready_received')is not True:raise ValueError('explicit parent ready freeze required')
    for pin in freeze['pins']:
        p=ROOT/pin['path']
        if p.stat().st_size!=pin['bytes']or sha256(p.read_bytes()).hexdigest()!=pin['sha256']:raise ValueError('changed ready input: '+pin['path'])
def rejection(fn):
    try:result=fn()
    except (ValueError,TypeError,KeyError) as e:return dict(rejected=True,exception=type(e).__name__,reason=str(e))
    return dict(rejected=False,result=result)
def compact_binding(result):
    return dict(status=result.get('status'),matches=[r['id']for r in result['matches']],
        registry_record_count=result['registry_record_count'],native_checker_calls=result.get('native_checker_calls',0),
        declared_intent=result.get('declared_intent',{}),conflicting_declarations=result.get('conflicting_declarations',{}),
        candidate_family_count=result.get('candidate_family_count'),candidate_record_count=result.get('candidate_record_count'),
        retained_sibling_refs=sum(len(f['profiles'])for f in result.get('retained_family_profiles',[])),
        automatic_promotions=result['automatic_promotions'])

def revision_boundary_lane(config,profiles,freeze):
    """Check the exact permitted repair, not merely the number of profiles."""
    bindings=importlib.import_module(freeze['adjudication_module'])
    current,current_manifest=bindings.records()
    previous_manifest=read('adjudication/theory359/manifest.json')
    previous=[json.loads(s)for s in (ROOT/previous_manifest['records']['path']).read_text().splitlines()]
    assert len(previous)==len(current)==59 and current[:46]==previous[:46]
    changed=[]
    for old,new in zip(previous[46:],current[46:]):
        revision=new['goal_reference_revision'];restored=deepcopy(new)
        restored.pop('goal_reference_revision')
        restored['native_binding']['goal_path']=old['native_binding']['goal_path']
        assert restored==old and revision['receiver_or_authority_changed']is False
        assert revision['previous']['path']==old['native_binding']['goal_path']
        assert sha256((ROOT/revision['previous']['path']).read_bytes()).hexdigest()==revision['previous']['sha256']
        old_goal=read(old['native_binding']['goal_path']);new_goal=read(new['native_binding']['goal_path'])
        assert old_goal['accepted_statuses']==['constructed']
        assert new_goal['accepted_statuses']==['constructed','obstructed']
        restored_goal=deepcopy(new_goal);restored_goal['accepted_statuses']=old_goal['accepted_statuses']
        assert restored_goal==old_goal
        changed.append(dict(id=new['id'],profile=new['native_binding']['profile'],previous_goal=revision['previous'],current_goal=new['native_binding']['goal_path']))
    assert {r['profile']for r in changed}=={r['profile']for r in profiles}
    module=importlib.import_module(config['backend'])
    corrections=read('theory359-receiver-scope-clarification.json')['corrections']
    assert len(corrections)==23 and len({r['node_id']for r in corrections})==23
    nested=dict(nodes=[dict(id=r['node_id'],receiver_scope=r['frozen_value'],preserved='sentinel')for r in corrections],automatic_promotions=0)
    clarified=module.clarify(nested)
    for row,c in zip(clarified['nodes'],corrections):
        assert c['adjudicated_by']=='root'and type(c['automatic_promotions'])is int and c['automatic_promotions']==0
        assert c['scope_refinement_only']is True
        assert row['receiver_scope']==c['actual_receiver_scope']and row['frozen_receiver_scope']==c['frozen_value']
        assert row['remaining_parent_obligation']==c['remaining_parent_obligation']and row['preserved']=='sentinel'
        assert row['receiver_scope_clarification']['sha256']==sha256((ROOT/'theory359-receiver-scope-clarification.json').read_bytes()).hexdigest()
    class Spy:
        def __init__(self):self.calls=[]
        def query(self,q,*,limit,**intent):
            self.calls.append((q,limit,intent));return dict(source_suggestions=[{'paper':'preserved'}],disagreement={'left':'preserve','right':'preserve'},automatic_promotions=0)
    controls=[]
    for name,q,intent,status in [
        ('conflicting-text','output SortA output SortB',{},'conflicting-declared-intent'),
        ('unknown-output','elliptic',{'output_sort':'GlobalAlgebraicCycleRealization'},'declared-intent-not-visible'),
        ('unknown-input','elliptic',{'input_sort':'SourceCard'},'declared-intent-not-visible'),
        ('unknown-interface','elliptic',{'interface':'unreviewed-constructor'},'declared-intent-not-visible'),
        ('text-keyword-conflict','output ActualSNCEllipticTubeConstruction359',{'output_sort':'GlobalAlgebraicCycleRealization'},'conflicting-declared-intent')]:
        parent=Spy();verifies=[];source=module.Source(parent,lambda:verifies.append('verify'))
        direct=bindings.query(q,limit=4,**intent);assert direct['status']==status and direct['native_checker_calls']==0
        result=rejection(lambda:source.query(q,limit=4,**intent))
        assert result['rejected']and result['reason']==status and not parent.calls and not verifies
        controls.append(dict(case=name,direct_status=status,parent_source_calls=0,live_verify_calls=0,native_checker_calls=0))
    parent=Spy();verifies=[];source=module.Source(parent,lambda:verifies.append('verify'))
    result=source.query('actual elliptic tube',limit=4)
    assert parent.calls==[('actual elliptic tube',4,{})]and len(verifies)==2
    assert result['source_suggestions']==[{'paper':'preserved'}]and result['disagreement']=={'left':'preserve','right':'preserve'}
    assert result['current_manual_receiver_bindings']['registry_record_count']==59
    cli_module=importlib.import_module(Path(config['entrypoint']).stem)
    cli_controls=[]
    variants=[('unknown-revision-backend',dict(config,backend='theory359_live_search_current_v20')),
        ('boolean-backend',dict(config,backend=True)),('missing-data',{k:v for k,v in config.items()if k!='data'}),
        ('boolean-data',dict(config,data=True)),('extra-data-key',dict(config,data=dict(config['data'],source_card='SourceCard'))),
        ('absolute-data-path',dict(config,data=dict(config['data'],atlas='/etc/passwd'))),
        ('escaping-data-path',dict(config,data=dict(config['data'],atlas='../poly-assist/README.md'))),
        ('boolean-data-path',dict(config,data=dict(config['data'],atlas=True)))]
    for name,value in variants:
        ref=write('cli-controls/'+name+'.json',value)
        rejected=rejection(lambda:cli_module.load_config(ROOT/ref['path']))
        assert rejected['rejected']
        cli_controls.append(dict(case=name,input=ref,**rejected))
    return write('revision-boundary-receipt.json',dict(schema='Theory359IndependentRuntimeRevisionBoundary-v2',automatic_promotions=0,
        inherited46_exact_rows_preserved=True,only13_goal_references_changed=True,goal_status_convention_only=True,
        changed_goals=changed,clarified_scope_rows=23,frozen_scope_and_remaining_parent_debt_preserved=True,
        invalid_intent_controls=controls,invalid_parent_source_calls=0,valid_parent_source_calls=1,valid_prepost_verify_calls=2,
        exact_revision_cli_config_controls=cli_controls,
        mathematical_authority_promotions=0,native_constructor_calls=0))

def profiles_lane(config,profiles):
    AtlasObjectBoundSearch=importlib.import_module(config['backend']).AtlasObjectBoundSearch
    # Separate profile instances preserve each literal registry/context exactly.
    records=[];controls=[]
    for profile in profiles:
        given=read(profile['input_path']);request=read(profile['request_path']);goal=read(profile['goal_path'])
        live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=config['data'])
        try:
            discovery=live.interfaces(profile['output_sort'],64)
            assert profile['interface']in discovery['matched_interfaces']and discovery['checker_calls']==0
            env=live.propose(request,max_steps=2)
            assert env['translation']['status']=='bound'and env['translation']['goal']==goal
            assert env['source_retrieval']['status']=='not-requested'
            stopped=live.run(env,goal=goal,reviewer='Theory359 independent runtime review',evidence='literal final profile; zero budget control',checker_budget=0)
            assert stopped['status']=='budget-stop'and stopped['checker_calls']==0 and stopped['certificate']is None
            started=time.monotonic()
            result=live.run(env,goal=goal,reviewer='Theory359 independent runtime review',evidence='literal final profile with preserved typed guards; root alone adjudicates',checker_budget=1)
            assert result['status']=='constructed'and result['checker_calls']==1 and result['automatic_promotions']==0
            terminal=result['result']['analysis']['result']
            assert terminal['accepted']is True and terminal['output_sort']==profile['output_sort']
            assert type(terminal['automatic_promotions'])is int and terminal['automatic_promotions']==0
            raw=raw_gzip('profiles/'+profile['profile']+'.json.gz',dict(profile=profile,planning=env,discovery=discovery,zero_budget=stopped,result=result))
            records.append(dict(profile=profile['profile'],interface=profile['interface'],input_sort=profile['input_sort'],output_sort=profile['output_sort'],status=result['status'],checker_calls=result['checker_calls'],elapsed_seconds=round(time.monotonic()-started,4),literal_input_sha256=digest(given),retained_output_sha256=digest(terminal),raw=raw))
            # Incorrect independently supplied goals and changed envelopes reject
            # before another producer call. No positive replay is involved.
            wrong=deepcopy(goal);wrong['output_type']='GlobalAlgebraicCycleRealization'
            ctrl=rejection(lambda:live.run(env,goal=wrong,reviewer='review',evidence='hostile goal',checker_budget=1));assert ctrl['rejected']
            controls.append(dict(profile=profile['profile'],case='wrong-external-goal',**ctrl))
            changed=deepcopy(env);changed['automatic_promotions']=1
            ctrl=rejection(lambda:live.run(changed,goal=goal,reviewer='review',evidence='hostile envelope',checker_budget=1));assert ctrl['rejected']
            controls.append(dict(profile=profile['profile'],case='mutated-envelope',**ctrl))
            output_cast=rejection(lambda:live.native.registry.__class__([dict(id='cast',type=profile['output_sort'],value=terminal)],extra_raw_types=live.native.registry.raw_types));assert output_cast['rejected']
            controls.append(dict(profile=profile['profile'],case='constructed-output-as-raw-input',**output_cast))
        finally:live.close()
        print('PASS literal profile '+profile['profile'],flush=True)
    return write('profiles-receipt.json',dict(schema='Theory359RuntimeLiteralProfiles-v1',automatic_promotions=0,profiles=records,controls=controls,old_positive_ports_executed=0,expected_profiles=13))

def halo_lane(live):
    clients=read('campaign-code/theory359/blind/client-slice.json')
    native=live.native
    inventory=dict(rules=[dict(name=r.name,inputs=list(r.inputs),output=r.output,contract_id=r.contract_id)for r in native._rules.values()],
                   interfaces=[dict(name=i.name,input_types=list(i.input_types),output_type=i.output_type,templates=list(i.templates),question_patterns=list(i.question_patterns))for i in native._interfaces.values()],
                   raw_types=sorted(native.registry.raw_types),rules_digest=native._rules_digest,registry_digest=native.registry.digest)
    previous=read('campaign-code/theory359/blind/native-inventory.json')
    rule_by_name={r['name']:r for r in inventory['rules']};interface_by_name={r['name']:r for r in inventory['interfaces']}
    assert all(rule_by_name[r['name']]==r for r in previous['rules'])
    assert all(interface_by_name[r['name']]==r for r in previous['interfaces'])
    assert set(previous['raw_types'])<=set(inventory['raw_types'])
    from theory359_interfaces import SPECS
    newnames={p[0]for p in SPECS};assert len(newnames)==10
    assert set(rule_by_name)-{r['name']for r in previous['rules']}==newnames
    assert set(interface_by_name)-{r['name']for r in previous['interfaces']}==newnames
    inventory_ref=write('native-inventory.json',dict(schema='Theory359ConditionedNativeInventory-v1',automatic_promotions=0,**inventory))
    receipts=[]
    for client in clients:
        spec=(ROOT/client['spec_path']).read_bytes()
        assert sha256(spec).hexdigest()==client['spec_file_sha256']
        rows=[]
        targets=[(o['id'],o['expected_type'],o['discharge_test'])for o in client['hard_obligations']]
        targets.append((client['client_id']+':GLOBAL-TARGET',client['target_interface'],'full named global target'))
        for identity,sort,test in targets:
            found=live.interfaces(sort,64);matching=[r for r in inventory['rules']if r['output']==sort]
            assert found['checker_calls']==0
            rows.append(dict(obligation_id=identity,expected_type=sort,discharge_test=test,discovery=found,
                matching_rule_signatures=matching,actual_typed_inputs_supplied=0,native_payload_guards_checked=False,
                missing_actual_typed_inputs=[dict(op='missing-reviewed-receiver-and-actual-inputs',expected_type=sort,required='same-carrier native inputs and full target-local discharge certificate')]))
        matching_any=any(r['matching_rule_signatures']or r['discovery']['matched_interfaces']for r in rows)
        # A new sort match triggers root's deeper audit, never automatic closure.
        receipts.append(dict(client_id=client['client_id'],spec_version=client['spec_version'],spec_digest=client['digest'],spec_file_sha256=client['spec_file_sha256'],
            guards=client['type_guards'],forbidden_relaxations=client['forbidden_relaxations'],hostile_controls=client['hostile_controls'],
            normalized_residuals_before=client['normalized_residuals'],normalized_residuals_after=client['normalized_residuals'],
            normalized_residual_digest=digest(client['normalized_residuals']),receipts=rows,typed_inventory_trigger=matching_any,
            authority='bounded empty-input conditioned sentinel; no theorem or broad impossibility',hard_discharges=0))
    return write('conditioned-halo.json',dict(schema='Theory359IndependentConditionedHalo-v1',automatic_promotions=0,
        clients=receipts,native_inventory=inventory_ref,hard_gates=sum(len(c['hard_obligations'])for c in clients),global_targets=len(clients),
        unchanged_spec_and_guard_bytes=True,all_inherited_rule_interface_signatures_preserved=True,
        inherited_rule_count=len(previous['rules']),current_rule_count=len(inventory['rules']),
        inherited_interface_count=len(previous['interfaces']),current_interface_count=len(inventory['interfaces']),
        exact_new_port_names=sorted(newnames),actual_typed_client_inputs=0,checker_calls=0,
        reopening_conditions=['new exact typed output or reduced receiver-local residual','actual same-carrier producer inputs','changed guards or manifest'],
        inventory_absence_is_impossibility=False))

def native_hostile_lane(profiles):
    from theory359_interfaces import engine
    tested=[]
    unique={p['interface']:p for p in profiles};assert len(unique)==10
    for name,p in sorted(unique.items()):
        raw=dict(id='hostile-source-card',type=p['input_sort'],value=dict(schema='SourceCard',source_paper='2602.16599v1',automatic_promotions=0,source_card_cast=True))
        native=engine([raw]);request=dict(interface=name,inputs=[raw['id']])
        bound=native.translate(request);assert bound['status']=='bound'and bound['checker_calls']==0
        goal=dict(label=name,output_type=p['output_sort'],accepted_statuses=['constructed','obstructed'],
            alternatives=[dict(rule=name,inputs=[dict(object=raw['id'])])])
        plan=native.plan(goal,max_steps=1,max_nodes=4,max_candidates=1)
        result=native.execute(plan,goal=goal,reviewer='independent runtime review',evidence='source-only hostile operand; no constructive authority',checker_budget=1)
        assert result['certificate']is None and result['checker_calls']==1 and result['events'][0]['result']['status']=='rejected'
        wrongsort=dict(interface=name,inputs=['hostile-source-card'])
        # A named actual object of a DIFFERENT admitted raw type must reject
        # during translation. This control invokes no producer.
        other=next(q['input_sort']for q in profiles if q['input_sort']!=p['input_sort'])
        wrong_native=engine([dict(raw,type=other)])
        translation=wrong_native.translate(wrongsort)
        assert translation['status']=='type-mismatch'and translation['checker_calls']==0
        tested.append(dict(interface=name,source_card_guard=result,wrong_raw_sort_translation=translation))
        print('PASS native source/sort hostile '+name,flush=True)
    return write('native-hostile-receipt.json',dict(schema='Theory359IndependentNativeHostileReview-v1',automatic_promotions=0,
        interfaces_tested=10,source_cards_prevented_construction=10,wrong_sorts_rejected_before_execution=10,cases=tested,old_positive_ports_executed=0))

def question_and_baseline_lane(live,profiles,freeze):
    bindings=importlib.import_module(freeze['adjudication_module'])
    frozen=read('campaign-code/theory359/search/query-freeze.json');questions=frozen['literal_questions']
    rows,manifest=bindings.records();assert len(rows)==59 and len(questions)==63
    old_manifest=read('adjudication/theory358/manifest.json')
    old_raw=(ROOT/old_manifest['records']['path']).read_bytes()
    current_raw=(ROOT/manifest['records']['path']).read_bytes()
    old_rows=[json.loads(line)for line in old_raw.splitlines()]
    assert len(old_rows)==46 and rows[:46]==old_rows and current_raw.startswith(old_raw)
    def baseline(q,limit):
        # Exact inherited358 title/receiver/tags matcher, over the SAME59rows.
        terms=set(re.findall(r'[a-z0-9]+',q.lower()));ranked=[]
        for row in rows:
            text=' '.join((row['title'],row['receiver'],*row['tags']))
            n=len(terms&set(re.findall(r'[a-z0-9]+',text.lower())))
            if n:ranked.append((n,row))
        ranked.sort(key=lambda item:(-item[0],item[1]['id']))
        return [r['id']for n,r in ranked[:limit]]
    family={r['id']:(r['native_binding']['interface'],r['native_binding']['input_sort'],r['native_binding']['output_sort'])for r in rows}
    outputs=[];comparisons=[]
    for case in questions:
        q=case['question'];source=live.source.query(q,limit=4);direct=bindings.query(q,limit=4)
        assert source['current_manual_receiver_bindings']==direct
        assert source['literature_candidates']['question']==q and source['literature_candidates']['native_checker_calls']==0
        assert source['retained_question_context']['automatic_promotions']==0
        context=source['retained_question_context']['rows']
        assert context and all(r['question']==q for r in context)
        raw=raw_gzip('questions/'+case['case_id']+'.json.gz',dict(original=case,source=source,direct_adjudication=direct))
        outputs.append(dict(case_id=case['case_id'],original_question=q,question_sha256=digest(q),root_context_rows=len(context),
            binding=compact_binding(direct),source_native_checker_calls=source['literature_candidates']['native_checker_calls'],raw=raw))
        entries=[]
        for limit in (1,4,16):
            old=baseline(q,limit);new=bindings.query(q,limit=limit)
            assert new['native_checker_calls']==0 and new['registry_record_count']==59 and new['automatic_promotions']==0
            ids=[r['id']for r in new['matches']]
            entries.append(dict(limit=limit,lexical_baseline=old,current_typed_visibility=ids,
                baseline_interface_slots=len({family[k]for k in old}),current_interface_slots=len({family[k]for k in ids}),
                checker_calls_per_arm=0,rows_scanned_per_arm=59,retained_sibling_refs=sum(len(f['profiles'])for f in new['retained_family_profiles'])))
        comparisons.append(dict(case_id=case['case_id'],original_question_sha256=digest(q),comparisons=entries))
        print('PASS original question '+case['case_id'],flush=True)
    controls=[]
    tests=[('empty-query',lambda:bindings.query(''), 'empty-query-abstention'),
           ('unknown-output',lambda:bindings.query('elliptic',output_sort='GlobalAlgebraicCycleRealization'),'declared-intent-not-visible'),
           ('conflicting-output',lambda:bindings.query('output A output B'),'conflicting-declared-intent'),
           ('boolean-limit',lambda:bindings.query('elliptic',limit=True),'ValueError'),
           ('source-card-question',lambda:bindings.query({'source':'paper'}),'ValueError')]
    for name,fn,expected in tests:
        try:r=fn();observed=r['status'];assert not r['matches']and r['native_checker_calls']==0
        except ValueError:observed='ValueError'
        assert observed==expected;controls.append(dict(case=name,expected=expected,observed=observed,checker_calls=0))
    changed=questions[0]['question']+' changed unregistered context'
    changed_result=live.source.query(changed,limit=1)
    assert changed_result['retained_question_context']['rows']==[]
    profile_intents=[]
    for p in profiles:
        result=bindings.query('',input_sort=p['input_sort'],output_sort=p['output_sort'],interface=p['interface'],limit=16)
        retained=[r for f in result['retained_family_profiles']for r in f['profiles']]
        assert result['status']=='advisory-matches' and any(r['profile']==p['profile']for r in retained)
        profile_intents.append(dict(profile=p['profile'],binding=compact_binding(result)))
    source_ref=write('original-questions-receipt.json',dict(schema='Theory359IndependentPostChangeQuestionCoverage-v1',automatic_promotions=0,original_full_questions=63,
        source_and_adjudication_queries=outputs,retained_exact_question_context=True,
        old46_registry_prefix_preserved_exact_bytes=True,question_variants_replace_originals=False,all_parent_closures_claimed=False))
    baseline_ref=write('current59-policy-receipt.json',dict(schema='Theory359IndependentCurrent59SymbolicComparison-v1',automatic_promotions=0,
        profiles=profile_intents,comparisons=comparisons,hostile_controls=controls,registry_records_per_arm=59,limits=[1,4,16],checker_budget_per_arm=0,
        native_constructor_calls=0,source_budget_in_ranking_per_arm=0,manual_adjudication_budget_per_arm=0,
        raw_original_query_count=63,equal_limit_episodes=189,profile_diagnostics=len(profile_intents),
        companion_quotient='Repeated limits and13known native profile diagnoses are companions, not independent mathematical training families',
        ranking_features=['title','receiver','tags','declared input/output/interface/profile fields'],
        expected_ids_used_in_ranking=False,benchmark_verdict_used_in_ranking=False,source_cards_used_in_ranking=False,
        effective_mathematical_sample_size_claimed=False,learned_training=False,fitted_model=None,
        temporal_holdout=dict(evaluated=False,advantage_claimed=False,reason='deterministic current visibility regression; no prospective training labels'),
        whole_lineage_holdout=dict(evaluated=False,advantage_claimed=False,reason='execution interfaces are diversity proxies, not independent mathematical lineages'),
        return_conditioned_reinforcement_gate='closed',semantic_or_first_origin_gain_claimed=False,
        useful_partial_constructions='Retrieved already root-adjudicated literal profile references; no new construction in ranking lane'))
    return source_ref,baseline_ref

def mechanisms_lane(config):
    import importlib
    svc=importlib.import_module(config['reviewed_mechanism_service']['module']).ReviewedMechanismService()
    state=dict(id='T359.independent-runtime.prospective',question='Can a reviewed typed action expose the supplied actual elliptic request while retaining source-cast rejection?',
        objects={'receiver':dict(category='carrier',axes={'coefficient':'C'},data={'kind':'supplied literal elliptic tube request; no hydrated result'})},
        relations=[],guards={'source-card-cast':'refuted','native-realization':'unknown'},events=[],branches=[],budgets={'checker':0,'manual':0,'index_contracts':64},source_versions={})
    missing=rejection(lambda:svc.run(state,round_id='T359.runtime.missing-pin',limit=2,index_limit=64));assert missing['rejected']
    pinned=svc.pin_question(state);assert pinned['objects']==state['objects']and pinned['guards']==state['guards']and pinned['source_versions']
    round_result=svc.run(pinned,round_id='T359.runtime.pinned-question',limit=2,index_limit=64)
    stale=deepcopy(pinned);key=next(iter(stale['source_versions']));stale['source_versions'][key]='0'*64
    stale_result=rejection(lambda:svc.run(stale,round_id='T359.runtime.stale-pin',limit=2,index_limit=64));assert stale_result['rejected']
    probe_state=deepcopy(state);probe_state['events']=[dict(id='already-probed')]
    late=rejection(lambda:svc.pin_question(probe_state));assert late['rejected']
    raw=raw_gzip('mechanism-round.json.gz',dict(original=state,pinned=pinned,result=round_result))
    return write('mechanism-receipt.json',dict(schema='Theory359IndependentMechanismPinReview-v1',automatic_promotions=0,
        service=config['reviewed_mechanism_service']['module'],contracts=len(svc.contracts),no_objects_hydrated=True,
        missing_pin=missing,stale_pin=stale_result,pin_after_events=late,round=raw,learned_proposals=False,native_producers_executed=0))

def recipes_lane(freeze):
    text=(ROOT/freeze['manual']).read_text();blocks=re.findall(r'```bash\n(.*?)```',text,re.S)
    if not blocks:raise ValueError('documented bash recipe block required')
    rows=[]
    for number,line in enumerate(blocks[0].strip().splitlines(),1):
        if not line.strip()or line.lstrip().startswith('#'):continue
        args=shlex.split(line)
        # Recipes are exact argv, not shell fragments or arbitrary substitutions.
        if args[0]not in ('./campaign-code/theory358/run-python.sh','campaign-code/theory358/run-python.sh'):raise ValueError('manual recipe needs installed wrapper argv')
        proc=subprocess.run(args,cwd=ROOT,capture_output=True,text=True)
        if proc.returncode!=0:
            ref=write('manual-failure-'+str(number)+'.json',dict(argv=args,exit_code=proc.returncode,stdout=proc.stdout,stderr=proc.stderr))
            raise ValueError('documented recipe failed: '+str(ref))
        result=json.loads(proc.stdout);assert result['automatic_promotions']==0 and result['atlas_mutated']is False
        raw=raw_gzip('manual/recipe-'+str(number)+'.json.gz',result)
        rows.append(dict(argv=args,exit_code=0,result=raw))
        print('PASS documented recipe '+str(number),flush=True)
    return write('manual-recipes-receipt.json',dict(schema='Theory359IndependentActualManualRecipes-v1',automatic_promotions=0,
        manual=freeze['manual'],manual_sha256=sha256((ROOT/freeze['manual']).read_bytes()).hexdigest(),commands=rows))

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--ready-freeze',required=True)
    parser.add_argument('--lane',choices=['profiles','halo','questions','mechanisms','recipes','all'],default='all')
    args=parser.parse_args();freeze=json.loads(Path(args.ready_freeze).read_text());verify_freeze(freeze)
    # First backend import occurs only after explicit ready and byte validation.
    config=read(freeze['config']);profiles=read(freeze['profiles'])['profiles'];assert len(profiles)==13
    AtlasObjectBoundSearch=importlib.import_module(config['backend']).AtlasObjectBoundSearch
    refs=[]
    if args.lane=='all':refs.append(revision_boundary_lane(config,profiles,freeze))
    if args.lane in ('profiles','all'):
        refs.append(profiles_lane(config,profiles));refs.append(native_hostile_lane(profiles))
    if args.lane in ('halo','questions','all'):
        live=AtlasObjectBoundSearch(given=(),use_catalogue=False,config=config['data'])
        try:
            if args.lane in ('halo','all'):refs.append(halo_lane(live))
            if args.lane in ('questions','all'):refs.extend(question_and_baseline_lane(live,profiles,freeze))
        finally:live.close()
    if args.lane in ('mechanisms','all'):refs.append(mechanisms_lane(config))
    if args.lane in ('recipes','all'):refs.append(recipes_lane(freeze))
    verify_freeze(freeze)
    print(json.dumps(dict(lane=args.lane,receipts=refs,automatic_promotions=0),sort_keys=True))

if __name__=='__main__':main()
