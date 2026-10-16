"""Reference-preserving425 opening candidate. No apply command or global writes."""
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import argparse
import gzip
import importlib.util
import json
import re
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
AUTHORIZED=[424,425,426,427]
CURRENT=425
INDEX=2
EXPECTED_CURRENT424=dict(historical_bindings=2430,pending_bindings=2272,completed_bindings=158,
    pending_facets=557,historical_contexts=5353,active_contexts=5067,completed_contexts=286,
    tests=89,parents=63,literal_variants=601,source_identities=195,literal_sources=46,
    supplemental_sources=149,source_consumer_pairs=1466,discovery_groups=1219,
    discovery_consumer_pairs=7041,discussion_questions=5,discussion_consumers=54,qualifications=725)

def need(ok,why):
    if not ok:raise ValueError(why)

def canonical(value,max_bytes=100_000_000):
    """New candidate bytes only; preserve parsed JSON values and the strict cap."""
    need(type(max_bytes)is int and 0<max_bytes<=100_000_000,'Invalid physical cap')
    def json_types(node):
        if type(node)is dict:
            need(all(type(k)is str for k in node),'JSON object keys must be strings')
            for child in node.values():json_types(child)
        elif type(node)is list:
            for child in node:json_types(child)
        else:need(type(node)in (str,int,float,bool,type(None)),'Non-JSON value')
    json_types(value)
    raw=(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
    need(len(raw)<max_bytes,'Candidate physical file reaches strict cap')
    need(json.loads(raw)==value,'Compact serialization changed parsed values')
    return raw

def load_pinned_module(name,path):
    deps=json.loads((HERE/'dependency-pins-v1.json').read_bytes())['implementations']
    ref=next(r for r in deps if r['path']==path);raw=(ROOT/path).read_bytes()
    need(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'Changed reviewed helper: '+path)
    spec=importlib.util.spec_from_loader(name,loader=None);module=importlib.util.module_from_spec(spec);module.__file__=str(ROOT/path)
    sys.modules[name]=module;exec(compile(raw,str(ROOT/path),'exec'),module.__dict__);return module

ledger_adapter=load_pinned_module('candidate425_ledger_adapter','campaign-code/theory424/ledger-successor-engineering/campaign_ledger_adapter_v1.py')
completeness=load_pinned_module('candidate425_opening_completeness','campaign-code/theory424/opening-engineering/opening_completeness_v1.py')
partition_helper=load_pinned_module('candidate425_partition','campaign-code/theory424/opening-engineering/opening_count_partition_v1.py')

class Inputs:
    def __init__(self,root=ROOT):self.root=Path(root).resolve();self.cache={}
    def checked(self,ref):
        need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact physical pin required')
        target=ledger_adapter.transport.contained(self.root,ref['path']);raw=target.read_bytes()
        need(len(raw)<100_000_000 and len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'Changed or oversized physical input: '+ref['path'])
        key=(ref['path'],ref['sha256'])
        if key not in self.cache:self.cache[key]=json.loads(gzip.decompress(raw)if ref['path'].endswith('.gz')else raw)
        return self.cache[key]
    def semantic(self,ref):
        node=self.checked(ref['manifest'])
        for key in ref['json_pointer'].split('/')[1:]:node=node[int(key)]if isinstance(node,list)else node[key.replace('~1','/').replace('~0','~')]
        return node

def goal_value(value):
    return value.get('observed_active_goal',value)['goal']

def validate_same_goal(prior,continuation):
    old=goal_value(prior);new=goal_value(continuation)
    need(new['status']=='active','Enclosing goal must remain active')
    need(all(new[k]==old[k]for k in ('threadId','createdAt','objective')),'425 must continue the same424–427 goal')
    need(continuation.get('new_goal',False)is False,'425 is not a new goal transition')
    return dict(authorized_campaigns=AUTHORIZED[:],requested_campaign_count=4,campaign_index=INDEX,
                same_active_enclosing_goal_required=True,new_active_goal_required=False,new_goal=False,
                eligible_for_tool_goal_completion=False,automatic_promotions=0)

def validate_baseline_observation(observation,closure,pointer,commit):
    need(type(commit)is str and re.fullmatch('[0-9a-f]{40}',commit),'Actual committed baseline required')
    need(observation['clean_tree']is True and observation['head']==observation['upstream_head']==observation['remote_head']==commit,'Actual clean/pushed baseline observation required')
    need(observation['predecessor_campaign']==424 and observation['new_campaign_files_created']is False,'Observation must precede425 files')
    need(closure['campaign']==424 and closure['clean_tree']is True,'Actual immutable424 closure required')
    need(pointer['active_campaign']=='Theory424' and pointer['active_campaign_status']=='actual-clean-closed','Predecessor must be actually closed')
    need(pointer['authorized_campaigns']==AUTHORIZED and pointer['campaign_index']==1 and pointer['enclosing_goal_still_active']is True,'Enclosing batch changed')
    # The older documentary closure HEAD is preserved; only the fresh observation
    # asserts current HEAD/upstream/live-remote equality.
    return True

def validate_blind(blind,store,commit):
    need(blind.get('root_adjudicated')is True and blind.get('adjudicated_by')=='root' and type(blind.get('automatic_promotions'))is int and blind['automatic_promotions']==0,'Fresh blind root adjudication required')
    need(blind['schema']=='Theory425BlindRootAdjudication-v1' and blind['source_phase_may_begin']is True and blind['all_four_clients_received_fresh_sentinel']is True,'Fresh425 blind pass required')
    for key in ('blind_packet','blind_seal'):
        path=blind[key]['path'];need(path.startswith(('campaign-code/theory425/blind/','campaign-code/theory425/halo/blind/','campaign-code/theory425/halo-blind/','campaign-code/theory425/blind-halo/')),'Blind packet must have fresh425 namespace')
    packet=store.checked(blind['blind_packet']);seal=store.checked(blind['blind_seal'])
    need(packet['repository_commit']==commit and packet['all_four_ran']is True and packet['hard_gates']==15 and packet['hard_gates_discharged']==0,'Blind baseline/client gate differs')
    def clients(rows):
        need(len(rows)==4 and {r['client_id']for r in rows}=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'},'All four unique standing clients required')
    need(packet['schema']=='Theory425BlindAdvisoryPacket-v1'and type(packet['automatic_promotions'])is int and packet['automatic_promotions']==0,'Wrong fresh blind packet')
    clients(packet['sentinels'])
    for key in ('new425_results_read','new425_scope_read','new_corpus_read','parent_expected_conclusions_read'):need(packet['blindness'][key]is False,'Blind exposure guard failed: '+key)
    need(packet['blindness']['prior_published_exposure']and packet['blindness']['qualification'],'Published exposure must be disclosed')
    freeze=store.checked(packet['input_freeze']);clients(freeze['queries']);need(freeze['created_utc']<=packet['created_utc'],'Blind input freeze is late')
    required_artifacts=[blind['blind_packet'],packet['input_freeze']]
    for row in packet['sentinels']:
        need(store.checked(row['baseline_spec']),'Empty client baseline')
        probe=store.checked(row['exact_probe']['receipt']);query=store.checked(row['query']['receipt'])
        for part in row['exact_probe']['json_pointer'].split('/')[1:]:probe=probe[int(part)]if isinstance(probe,list)else probe[part.replace('~1','/').replace('~0','~')]
        need(type(probe)is dict and probe and probe.get('guard'),'Exact blind probe body or guard missing')
        need(query.get('client_id')==row['client_id']and query.get('query')==row['query']['query']and query['query']and type(query.get('matches'))is list,'Blind query receipt identity/content differs')
        required_artifacts.extend([row['exact_probe']['receipt'],row['query']['receipt']])
        need(row['hard_gates_discharged']==0 and row['reopening_condition']and row['residual'],'Incomplete sentinel guard')
    need(seal['schema']=='Theory425BlindSeal-v1'and seal['packet']==blind['blind_packet'] and seal['automatic_promotions']==0,'Blind seal differs')
    need('before any new corpus or425 frontier exposure'in seal['policy'],'Blind seal exposure policy differs')
    need(seal['artifacts']and all(ref in seal['artifacts']for ref in required_artifacts),'Blind packet/freeze/probe/query not sealed')
    for ref in seal['artifacts']:
        need(ref['path'].startswith(('campaign-code/theory425/blind/','campaign-code/theory425/halo/blind/','campaign-code/theory425/halo-blind/','campaign-code/theory425/blind-halo/')),'Blind artifact has wrong owner')
        check_raw(store,ref)
    for key in ('corpus_consulted','new_campaign_expected_conclusions_read','successor_mathematical_recommendations_read'):need(blind['blindness'][key]is False,'Root blind exposure guard failed')
    need(type(blind['basis'])is str and blind['basis'],'Root blind basis missing')
    return True

def check_raw(store,ref):
    need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact raw physical pin required')
    p=ledger_adapter.transport.contained(store.root,ref['path']);b=p.read_bytes();need(len(b)<100_000_000 and len(b)==ref['bytes']and sha256(b).hexdigest()==ref['sha256'],'Changed or oversized exact raw input');return b

def derive_inventory(store,refs,routing):
    roles=store.checked(refs['root_input_versions'])
    need(roles['root_adjudicated']is True and type(roles['automatic_promotions'])is int and roles['automatic_promotions']==0,'Actual424 root role map required')
    portfolio_ref=roles['inputs']['successor_portfolio'];portfolio=store.checked(portfolio_ref);tests=portfolio['tests']
    need([t['ordinal']for t in tests]==list(range(1,90)) and len({t['id']for t in tests})==89,'Complete exact89 portfolio required')
    need(portfolio['successor_campaign']==425 and portfolio['successor_opened']is False,'Use unopened425 complete portfolio')
    need(portfolio['current_root_qualified_records']==roles['inputs']['selected_records'],'Actual root selected role differs')
    contexts=store.checked(refs['complete_context_inventory'])['contexts']
    bindings=store.checked(portfolio['complete_binding_handoff'])['rows'];routes=store.checked(portfolio['complete_receiver_routing'])['rows']
    life=store.checked(roles['inputs']['local_debt_lifecycle']);completed=life['completed_bindings']
    key=lambda r:(r['commitment_id'],r['facet_id'])
    pending=[list(key(r))for r in bindings];done=[list(key(r))for r in completed]
    view=dict(all_historical_pairs=sorted({tuple(p)for p in pending+done}),operative_pairs=pending,completed_local_pairs=done)
    view['all_historical_pairs']=[list(p)for p in view['all_historical_pairs']]
    counts=partition_helper.derive(contexts,view)
    need(len({key(r)for r in routes})==len(routes)==len(bindings),'Exact routing identity count differs')
    literal=completeness.literal_role_views(routing,tests,bindings,routes,portfolio['complete_binding_handoff'],portfolio['complete_receiver_routing'],portfolio_ref)
    discoveries=store.checked(portfolio['new_discovery_handoff']);discovery=completeness.discovery_role_views(routing,tests,discoveries,portfolio['new_discovery_handoff'])
    sources=store.checked(portfolio['source_followups']);source_rows=store.checked(portfolio['source_consumer_probes'])['rows']
    sourcekeys={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in source_rows}
    need(len(sourcekeys)==len(source_rows),'Duplicate exact source consumer')
    scheduled={(r['source_kind'],r['source_id'],t['ordinal'])for t in tests for r in t['source_specific_consumer_followups']}
    need(scheduled==sourcekeys,'Source consumer applications omitted from portfolio')
    literal_ids=[r['source_action_ordinal']for r in sources['source_actions']];supplement_ids=[r['id']for r in sources['additional_source_followups']]
    need(len(set(literal_ids))==len(literal_ids)and len(set(supplement_ids))==len(supplement_ids),'Source identity duplicated')
    need(set(literal_ids)==set(range(46)),'Original46 literal source identities differ')
    source_universe={('literal',n)for n in literal_ids}|{('supplemental',n)for n in supplement_ids}
    need({(kind,identity)for kind,identity,_ in sourcekeys}==source_universe,'Source identity universe differs from actual consumers')
    discussions=store.checked(portfolio['mandatory_discussion_supplement'])['commitments']
    expected={(q['persistent_question_id'],n)for q in discussions for n in q['consumer_test_ordinals']}
    got=set()
    for t in tests:
        for ref in t['mandatory_discussion_consumer_followups']:
            r=store.semantic(ref);need(r['consumer_test_ordinal']==t['ordinal'],'Discussion routed to wrong test');got.add((r['persistent_question_id'],t['ordinal']))
    need(got==expected,'Discussion consumer omitted')
    qualifications=store.checked(refs['qualifications'])['qualifications']
    need(len({q['record_id']for q in qualifications})==len(qualifications),'Qualification identity duplicated')
    variants=store.checked(portfolio['complete_literal_variants'])['rows']
    counts.update(tests=len(tests),parents=len({r['commitment_id']for r in bindings}),literal_variants=len(variants),
                  source_identities=len(sources['source_actions'])+len(sources['additional_source_followups']),literal_sources=len(sources['source_actions']),supplemental_sources=len(sources['additional_source_followups']),source_consumer_pairs=len(sourcekeys),
                  discovery_groups=len(discoveries['questions']),discovery_consumer_pairs=sum(map(len,discovery.values())),discussion_questions=len(discussions),discussion_consumers=len(expected),qualifications=len(qualifications))
    for left,right in [('tests','total_tests'),('parents','parents'),('pending_bindings','bindings'),('pending_facets','facets'),('historical_contexts','historical_contexts'),('completed_bindings','completed_inputs'),('active_contexts','active_contexts'),('completed_contexts','completed_contexts'),('supplemental_sources','supplemental_sources')]:need(counts[left]==portfolio['counts'][right],'Exact derived count differs: '+left)
    need(counts==EXPECTED_CURRENT424,'Actual424 complete inventory profile changed; review an explicit new adapter version')
    return dict(counts=counts,operative_partition=view,role_test_ordinals=deepcopy(routing),literal_role_views=literal,discovery_role_views=discovery,complete_inputs=dict(refs,**{k:portfolio[k]for k in ['complete_binding_handoff','complete_receiver_routing','complete_literal_variants','new_discovery_handoff','source_followups','source_consumer_probes','mandatory_discussion_supplement','mandatory_discussion_consumer_results']}),successor_portfolio=portfolio_ref,all_original_payloads_retained_by_reference=True,automatic_promotions=0)

def execution_view(portfolio_ref,portfolio):
    return dict(schema='Theory425ReferencedOpeningExecutionPortfolio-v1',campaign=425,inherited_portfolio=portfolio_ref,
        test_occurrences=[dict(ordinal=t['ordinal'],id=t['id'],exact_inherited_test=dict(manifest=portfolio_ref,json_pointer='/tests/'+str(i),full_record_preserved=True))for i,t in enumerate(portfolio['tests'])],
        materialization='Use materialize_tests; every inherited field is exact and source adds only its provenance.',mathematical_execution_credit=0,source_execution_credit=0,automatic_promotions=0)

def materialize_tests(view,store):
    original=store.checked(view['inherited_portfolio'])['tests'];need(len(view['test_occurrences'])==len(original),'Test view count differs');out=[]
    for i,(occ,t)in enumerate(zip(view['test_occurrences'],original)):
        ref=dict(manifest=view['inherited_portfolio'],json_pointer='/tests/'+str(i),full_record_preserved=True)
        need(occ==dict(ordinal=t['ordinal'],id=t['id'],exact_inherited_test=ref),'Test occurrence identity/order differs')
        need('source'not in t,'Do not overwrite an original source field');out.append(dict(t,source=ref))
    return out

def predecessor_capture(refs,scope,ledger):
    """Small exact handle capture; root supplies all observations and pins."""
    ledger.verify_prefix(scope['opening_prefix'],scope['opening_event_count'])
    need(scope['opening_event_count']==ledger.event_count,'Predecessor ledger is stale')
    return dict(schema='Theory425PredecessorCaptureCandidate-v1',predecessor_campaign=424,
        roles=deepcopy(refs),logical_ledger_prefix=ledger.ledger_prefix(),ledger_events=ledger.event_count,
        original_scope_prefix=deepcopy(scope['opening_prefix']),actual_opening=False,root_adoption_required=True,
        original_closure_snapshot_retained=True,automatic_promotions=0)

def validate_pointer_roles(pointer,refs,store):
    expected={'root_input_versions':'root_input_versions','current_qualified_record_manifest':'qualifications',
        'operational_search':'current_search','current_manual':'current_manual','actual_clean_closure':'actual_clean_closure'}
    for field,role in expected.items():need(pointer[field]==refs[role],'Actual predecessor pointer role differs: '+field)
    validation=store.checked(pointer['current_validation'])
    need(validation['status']=='PASS-WITH-EXPLICIT-GUARDS','Actual424 final validation missing')
    return {key:pointer[key]for key in ['current_validation','current_count_semantics_qualification','checked_source_services','active_publication']}

def build_candidate(store,inputs,ledger):
    need(not ledger.legacy_preview,'Root must install final424 rollover before425 opening planning')
    refs=inputs['refs'];pointer=store.checked(refs['predecessor_pointer']);prior=store.checked(refs['prior_goal']);goal=store.checked(refs['goal_continuation']);scope=store.checked(refs['complete_successor_scope']);observation=store.checked(refs['baseline_observation']);closure=store.checked(refs['actual_clean_closure'])
    auth=validate_same_goal(prior,goal);commit=inputs['repository_commit'];validate_baseline_observation(observation,closure,pointer,commit)
    final_roles=validate_pointer_roles(pointer,refs,store)
    for ref in final_roles.values():store.checked(ref)
    need(pointer['active_goal']==refs['prior_goal']and scope['active_goal']==refs['prior_goal'],'Original goal identity pin must stay unchanged')
    need(pointer['commitment_scope']==refs['complete_successor_scope'],'Pointer does not select exact final424 successor')
    need(not pointer.get('pending_discussion_supplements')and not scope.get('pending_discussion_supplements'),'Discussion supplement must be merged explicitly before opening')
    ledger.verify_prefix(scope['opening_prefix'],scope['opening_event_count'])
    need(scope['opening_event_count']==ledger.event_count,'Predecessor omits latest logical ledger events')
    validate_blind(store.checked(refs['blind_adjudication']),store,commit)
    contract=store.checked(refs['prospective_contract']);need(contract['root_adjudicated']is True and contract['adjudicated_by']=='root'and contract['automatic_promotions']==0,'Root prospective scope required')
    need(contract['campaign']==425 and contract['campaign_index']==2 and contract['authorized_campaigns']==AUTHORIZED,'Contract batch differs')
    need(contract['complete_scope']==refs['complete_successor_scope'],'Contract narrows predecessor scope')
    effort=contract['planned_effort'];need(type(effort['protected_implementation_units'])is int and type(effort['total_substantive_units'])is int and 0<effort['total_substantive_units']and Fraction(1,4)<=Fraction(effort['protected_implementation_units'],effort['total_substantive_units'])<=1,'Protected paper-to-execution allocation missing')
    for k in ['mathematical_scope','mathematical_priorities','success_criteria','hostile_controls','nonclaims','opening_reason']:need(contract[k],'Missing prospective research field: '+k)
    inv=derive_inventory(store,refs,inputs['role_test_ordinals']);port=store.checked(inv['successor_portfolio'])
    need(contract['inherited_test_portfolio']==inv['successor_portfolio'],'Root contract selects a different portfolio')
    need(all(type(contract['opening_changes'][k])is list for k in ['lines','inputs']),'Opening change lists required')
    need(scope['complete_current_inputs']['portfolio']==inv['successor_portfolio'],'Scope portfolio differs from actual424 root role')
    inherited_view=store.checked(scope['operative_binding_view'])
    for field in ['all_historical_pairs','operative_pairs','completed_local_pairs']:
        need(partition_helper.pairs(inherited_view[field],field)==partition_helper.pairs(inv['operative_partition'][field],field),'Final424 partition differs: '+field)
    need(scope['completed_campaigns_in_batch']==[424],'425 must retain completed424 within the same batch')
    check_raw(store,refs['current_search']);check_raw(store,refs['current_manual'])
    capture=predecessor_capture(refs,scope,ledger)
    capture['unchanged_predecessor_authority_roles']=final_roles
    baseline=dict(schema='Theory425CampaignBaselineCandidate-v1',repository_commit=commit,predecessor_scope=refs['complete_successor_scope'],goal=refs['prior_goal'],goal_continuation=refs['goal_continuation'],baseline_observation=refs['baseline_observation'],actual_predecessor_closure=refs['actual_clean_closure'],ledger_prefix=ledger.ledger_prefix(),current_search=refs['current_search'],current_manual=refs['current_manual'],counts=inv['counts'],**auth)
    view=execution_view(inv['successor_portfolio'],port)
    changes=contract['opening_changes'];event=dict(schema='ResearchCommitmentEvent-v1',sequence=ledger.event_count+1,event='change',scope_id='theory425-complete-execution-v1',reason=contract['opening_reason'],evidence=[refs['prospective_contract'],refs['blind_adjudication'],refs['root_input_versions']],changes=dict(lines=changes['lines'],inputs=changes['inputs'],commitment_ids=scope['carried_commitment_ids']),automatic_promotions=0)
    opened=ledger.stage_opening([event]);candidate=deepcopy(scope)
    protected=['questions','question_addenda','inherited_complete_scope','carried_commitment_ids','must_attempt_commitment_ids','operative_binding_view','local_debt_lifecycle']
    candidate.update(scope_id='theory425-complete-execution-v1',campaign='Theory425',campaign_index=2,authorized_campaigns=AUTHORIZED[:],requested_campaign_count=4,
        active_goal=refs['prior_goal'],campaign_goal=refs['prior_goal'],goal_continuation=refs['goal_continuation'],current_goal_authorization=dict(auth,active_goal=refs['prior_goal'],goal_continuation=refs['goal_continuation']),
        immediate_predecessor_scope=refs['complete_successor_scope'],historical_theory424_opening_headers={k:deepcopy(scope.get(k))for k in ['counts','assignments','paper_to_execution_allocation','current_execution_test_portfolio','current_goal_authorization']},
        counts=inv['counts'],current_execution_test_portfolio_candidate=view,assignments={role:dict(ordinal_list=ns,full_inherited_portfolio=inv['successor_portfolio'])for role,ns in inputs['role_test_ordinals'].items()},
        current_search_configuration=refs['current_search'],current_manual=refs['current_manual'],prospective_research_contract=refs['prospective_contract'],blind_halo=refs['blind_adjudication'],
        paper_to_execution_allocation=effort,mathematical_scope=contract['mathematical_scope'],primary_frontier=contract['mathematical_priorities'],campaign_success_criteria=contract['success_criteria'],campaign_hostile_controls=contract['hostile_controls'],campaign_nonclaims=contract['nonclaims'],
        campaign_scope_achieved=False,goal_scope_achieved=False,goal_complete=False,enclosing_goal_still_active=True,campaign_goal_status='active',successor_campaign=426,successor_opened=False,
        root_adjudicated=False,root_adopted=False,root_adoption_required=True,authority='candidate-opening-not-installed',execution_status='Candidate only; root installation and qualification required',**{k:opened[k]for k in ['opening_prefix','opening_event_count']})
    for key in protected:need(candidate.get(key)==scope.get(key),'Original predicate/partition changed: '+key)
    # The root integration owner installs references to the small execution view
    # and role inventories, then supplies its explicit authoritative qualification.
    return dict(schema='Theory425OpeningCandidatePlan-v1',predecessor_capture=capture,baseline=baseline,scope_candidate=candidate,execution_view=view,inventory=inv,ledger_manifest=ledger.plan.manifest_ref,ledger_suffix_event=event,
        remaining_root_integration=['Fresh independent candidate/helper review and root admission','Verify committed snapshot and final publication/native/service/coverage authority using existing424 guards','Install reference view and role inventories; qualify new current fields without rewriting original headers','Run logical-ledger canonical opening validation on the fully staged authoritative scope','Install immutable opening artifacts before alias, under one shared root lock; preserve exact retry behavior'],
        root_adjudicated=False,root_adoption_required=True,actual_opening=False,automatic_promotions=0)

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--inputs',required=True);parser.add_argument('--output',required=True);args=parser.parse_args()
    out=Path(args.output).resolve();need(out.parent==HERE and not out.exists(),'New advisory output must remain in engineering packet')
    inputs=json.loads(Path(args.inputs).read_bytes());need(inputs.get('template_only')is False and type(inputs.get('manifest_pin'))is dict,'Explicit final manifest and completed root input pack required')
    store=Inputs();ledger=ledger_adapter.CampaignLedger(ROOT,inputs['manifest_pin']);plan=build_candidate(store,inputs,ledger);ledger.finish()
    out.write_bytes(canonical(plan));print(json.dumps(dict(status='CANDIDATE-NOT-OPENED',output=str(out.relative_to(ROOT)),counts=plan['inventory']['counts'],automatic_promotions=0)))

if __name__=='__main__':main()
