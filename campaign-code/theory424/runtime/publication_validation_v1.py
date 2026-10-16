"""Read-only validation of actual424 runtime and trajectory evidence."""
from hashlib import sha256
from collections import Counter
import json
D='campaign-code/theory424/'

def need(ok,message):
    if not ok:raise ValueError(message)

def digest(x):
    return sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def zero(x,label):
    need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')

def pin_tree(x,pin):
    if type(x)is dict:
        if {'path','bytes','sha256'}<=x.keys():
            need(pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']},'Changed evidence '+x['path'])
        for v in x.values():pin_tree(v,pin)
    elif type(x)is list:
        for v in x:pin_tree(v,pin)

def validate(t,read,pin):
    zero(t,'trajectory');need(t['schema']=='Theory424TrajectoryEvaluation-v1','Actual424 evaluation required')
    manifest=read(D+'trajectory/manifest-v1.json');pin_tree(manifest,pin)
    need(read(manifest['evaluation']['path'])==t,'Exact evaluation manifest')
    ed=read(manifest['episodes']['path']);cd=read(manifest['canonical']['path']);model=read(manifest['model_card']['path'])
    search=read(D+'runtime/search-experiment-v1.json');registry=read(D+'runtime/producer-contracts-v1.json')
    for value in [ed,cd,model,search,registry]:zero(value,'current evidence')
    pin_tree(registry,pin)
    protocol=read(manifest['protocol']['path']);zero(protocol,'protocol')
    need(protocol['trained_model'] is protocol['reinforcement'] is protocol['return_conditioning'] is False,'Protocol no-training flags')
    need(model['training'] is model['RL'] is model['return_conditioning'] is False,'Model no-training flags')
    need(len(ed['episodes'])==80 and len(cd['cases'])==14 and cd['independent_families']==6,'Actual80/14/6 dimensions')
    need(t['equal_cap']==dict(checker_calls=3,constructors=0)and model['model']=='none'and model['training_ESS']==0,'Symbolic-only cap and training boundary')
    cases={c['question']['id']:c for c in cd['cases']};grouped={k:[]for k in cases};hostiles=0;partials=Counter()
    for i,episode in enumerate(ed['episodes']):
        zero(episode,'episode');q=cases[episode['question_id']]['question'];grouped[q['id']].append(i)
        need(episode['id']=='episode'+str(i)and episode['campaign']==424 and episode['root_adjudicated']is False,'Episode identity')
        need(episode['source_interface']==q['receiver']and episode['target_interface']==q['target'],'Exact interfaces')
        need(episode['authority_after']=='candidate'and episode['atlas_mutated']is False and episode['native_constructor_calls']==0,'No route promotion')
        need(len(episode['steps'])==len(episode['construction_ast'])==len(episode['checker_results'])<=3,'Bounded step dimensions')
        state=episode['initial_state'];need(state['checker_budget']==3 and episode['initial_state_sha256']==digest(state),'Initial state hash')
        need(episode['visible_registry']==pin(episode['visible_registry']['path']),'Exact visible registry pin')
        available=read(episode['visible_registry']['path'])['records'];bycontract={c['id']:c for c in available}
        for j,(step,action,guard) in enumerate(zip(episode['steps'],episode['construction_ast'],episode['checker_results'])):
            need(set(action)=={'id','op','depends','candidate'}and action['id']=='check'+str(j)and action['op']=='check-reviewed-contract'and action['depends']==([]if j==0 else['check'+str(j-1)]),'Finite checking AST')
            need(step['action']==action and step['guard']==guard and step['before']==digest(state),'Step provenance/hash')
            need(step['request']==dict(receiver=q['receiver'],target=q['target'],allowed_partial=q.get('partial',[]),candidate=action['candidate']),'Exact checker request')
            need(type(guard['accepted'])is bool,'Exact guard Boolean')
            if guard['accepted']:
                card=bycontract[guard['contract']]
                need(card['receiver']==q['receiver']and guard['guards']==card['guards'],'Receiver/guards retained')
                if guard['terminal']=='validated-contract':need(q['target']in card['outputs'],'Exact target output')
                else:need(guard['terminal']=='useful-partial'and set(q.get('partial',[]))&set(card['outputs'])and guard['residual']==q['residual'],'Partial output retains residual')
            nextstate=dict(state);nextstate['checker_budget']-=1;nextstate['last_guard']=guard['terminal'];nextstate['retained_guards']=guard.get('guards',[])
            need(step['state_after']==nextstate and step['after']==digest(nextstate),'Exact deterministic transition');state=nextstate
        need(episode['final_state_sha256']==digest(state),'Final state hash')
        accepted=next((g for g in episode['checker_results']if g['accepted']),None)
        need(episode['terminal']==(accepted['terminal']if accepted else'bounded-no-path'),'Terminal derives from checks')
        if q['id'].endswith('-hostile'):
            need(accepted is None,'Hostile receiver cannot be cast')
            if episode['policy']=='typed-current-diverse':hostiles+=1
        if q['id'].endswith('-partial')and accepted is not None:partials[episode['policy']]+=1
    need(all(cases[k]['episode_indices']==v for k,v in grouped.items()),'Exact question quotient')
    need(hostiles==t['hostile_receiver_cases']==t['hostile_receiver_abstentions']==6,'Six hostile abstentions')
    need(t['useful_partials']==partials['typed-current-diverse']==2 and t['full_original_target_completions']==0,'Partial and parent authority')
    need(t['search_metrics']==search['metrics'],'Search metrics exact')
    for phase,key in [('unannotated','unannotated'),('annotated-diagnostic','annotated_diagnostic')]:
        for policy,metric in search['metrics'][key].items():
            rows=[r for r in search['results']if r['phase']==phase and r['policy']==policy]
            need(metric['questions']==len(rows)==6 and metric['checker_calls']==sum(len(r['checks'])for r in rows),'Exact checker counts')
            need(metric['useful_questions']==sum(any(c['accepted']for c in r['checks'])for r in rows),'Exact useful counts')
    need(t['annotation_cost']==registry['annotation_cost']and t['leakage_audit']['annotations_use_question_words']is True,'Charged informed annotations')
    need(all(x['trained_on_lineage'] is False for x in t['whole_lineage_holdouts']) and t['temporal_holdout']['training_rows']==0,'Holdout no-training flags')
    need(len(t['whole_lineage_holdouts'])==2 and t['temporal_holdout']['questions']==4 and t['default_changed']is False and t['RL_gate'].startswith('CLOSED'),'Holdouts/default/RL boundary')
    return dict(status='PASS',executed_mathematical_families=3,canonical_mathematical_families=6,canonical_records=14,raw_episodes=80,independent_lineages=6,training_effective_sample_size=0,useful_partials_by_policy=dict(partials),shared_existing_execution_receipts=3,new_constructor_calls_by_trajectory=0,search_metrics=search['metrics'],automatic_promotions=0)

def runtime_publication_view(read,pin,adoption,capture=None):
    roles=adoption['roles'];raw=read(roles['runtime']['path']);zero(raw,'runtime');pin_tree(raw,pin)
    need(raw['schema']=='Theory424RuntimeAdvisory-v1'and raw['status']=='READY-FOR-INDEPENDENT-ROOT-REVIEW'and raw['root_adjudicated']is False,'Actual424 runtime advisory')
    proposal=read(roles['reviewed_contracts']['path']);zero(proposal,'candidate contracts');pin_tree(proposal,pin)
    need(len(proposal['services'])==3 and proposal['root_adjudicated']is False and proposal['native_ports']==0,'Three candidate services')
    registry=read(raw['registry']['path']);zero(registry,'registry');old=read(registry['previous_registry']['path'])
    # Exact predecessor bytes preserve historical external-source provenance.
    # Only the new suffix is revalidated; unchanged old services are not replayed.
    pin_tree(registry['services'][308:],pin)
    need(registry['previous_registry']==pin('atlas-deltas/theory423/checked-source-services-v1.json'),'Actual423 prefix')
    need(len(old['services'])==308 and registry['services']==old['services']+proposal['services'],'Exact308 inherited plus3 candidate suffix')
    tests=read(raw['tests']['path']);public=read(raw['dispatcher_tests']['path']);zero(tests,'tests');zero(public,'public');pin_tree(tests,pin);pin_tree(public,pin)
    need(tests['count']==len(tests['rows'])==30 and tests['checked']==3 and tests['all_expected']is True,'Actual30 direct cases')
    outcomes=Counter()
    for row in tests['rows']:
        value=read(row['response']['path']);zero(value,'direct response');need(value.get('native_composable') is not True,'Rejected output cannot claim native composition')
        need(value['status']==row['status']and(row['status']=='CHECKED-INSTANCE')==row['expected_checked'],'Expected direct status')
        if row['expected_checked']:need(value['native_composable']is False,'No native checked output')
        outcomes[row['status']]+=1
    need(public['count']==len(public['rows'])==6 and public['all_expected']is True and public['public_root_admission_not_performed']is True,'Actual core-only public tests')
    pairs=set();public_outcomes=Counter()
    for row in public['rows']:
        value=read(row['response']['path']);zero(value,'public response');good=row['case']=='valid'
        need(value['status']==row['status']==('checked'if good else'guard-rejected')and(row['exit_code']==0)==good,'Dispatcher positive/hostile boundary')
        need(value['atlas_mutated']is False and value['native_source_port']is False,'Dispatcher authority boundary')
        if good:need(value['output']['status']=='CHECKED-INSTANCE'and value['output']['native_composable']is False,'Nested checked output')
        pairs.add((row['service'],row['case']));public_outcomes[value['status']]+=1
    need(pairs=={(r['family'],c)for r in proposal['services']for c in ['valid','wrong-service']},'All three core temporary-input paths')
    review=read(roles['contract_review']['path']);need(review['contracts']==roles['reviewed_contracts']and review['public_dispatch']==raw['dispatcher_tests']and review['guards_preserved']is True,'Contract evidence binding')
    out=dict(schema='Theory424RuntimePublicationView-v1',status='PASS',automatic_promotions=0,original_advisory=roles['runtime'],view_is_execution_receipt=False,reviewed_contracts=roles['reviewed_contracts'],proposed_service_registry=raw['registry'],inherited_service_count=308,new_services=3,total_services=311,initial_service_test_invocations=30,current_dispatcher_invocations=6,initial_service_outcomes=dict(outcomes),dispatcher_outcomes=dict(public_outcomes),public_admission_performed=False,registry_mutated=False,admitted_native_ports=0)
    if capture is not None:out.update(frozen_configuration=capture['current_search'],frozen_manual=capture['current_manual'])
    return out
