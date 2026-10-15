"""Root-only complete opening with unchanged literal questions and contexts."""
from pathlib import Path
from hashlib import sha256
import argparse
from fractions import Fraction
import gzip
import os
import copy
import json
import sys

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory418/root/'
A = 'campaign-code/theory418/root/opening/'
APPLY = False
PLANNED = {}
ARGS = None
sys.path.insert(0, str(R / 'campaign-code/theory417/publication-prep'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.append(str(R / 'campaign-code/theory417/publication-engineering'))
from compact_questions_v1 import resolve_questions, current_contexts, context_inventory
from opening_completeness_v1 import exact_complete_contexts, literal_role_views, discovery_role_views
from opening_count_partition_v1 import derive as derive_opening_partition
from prepare_baseline_advisory_v1 import validate_goal_transition
from discussion_guards_v1 import validate_supplement, validate_registration


def read(path):
    raw = PLANNED[path] if path in PLANNED else (R / path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)


def pin(path):
    raw = PLANNED[path] if path in PLANNED else (R / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(path, value):
    raw = (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
    assert len(raw) < 100_000_000
    assert path.startswith((D, A)), 'Opening outputs confined to418 root/inventory'
    p = R / path
    assert p.resolve() == p and not p.is_symlink(), 'Literal opening output required'
    if p.exists():
        assert p.read_bytes() == raw, path
    PLANNED[path] = raw
    return pin(path)


def checked(ref):
    assert type(ref) is dict and set(ref)=={'path','bytes','sha256'} and pin(ref['path'])==ref, 'Changed exact input pin'
    return read(ref['path'])


def derive_inventory(scope, original, qualifications, sources, probes, discoveries, routing_rows, variants):
    questions=resolve_questions(scope);contexts=context_inventory(scope)['contexts']
    view=checked(scope['operative_binding_view'])
    partition=derive_opening_partition(contexts,view)
    pending={tuple(p) for p in view['operative_pairs']};completed={tuple(p) for p in view['completed_local_pairs']}
    assert len(pending)==len(view['operative_pairs']) and len(completed)==len(view['completed_local_pairs']) and not pending&completed
    occurrences=[(r['commitment_id'],r['facet_id']) for r in contexts]
    assert set(occurrences)==pending|completed
    tests=original['tests'];assert tests and [t['ordinal'] for t in tests]==list(range(1,len(tests)+1))
    assert len({t['id'] for t in tests})==len(tests)
    assert all('source' not in t for t in tests), 'Do not overwrite an inherited source field'
    counts=dict(tests=len(tests),pending_pairs=len(pending),completed_input_pairs=len(completed),
        all_historical_pairs=len(pending|completed),pending_facets=len({p[1] for p in pending}),
        pending_parents=len(questions),contexts=len(contexts),pending_contexts=sum(p in pending for p in occurrences),
        completed_contexts=sum(p in completed for p in occurrences),literal_sources=len(sources['source_actions']),
        supplemental_sources=len(sources['additional_source_followups']),
        source_consumer_pairs=len(probes['rows']),discovery_groups=len(discoveries['questions']),
        discovery_consumer_pairs=sum(len(q['declared_primary_next_questions_by_consumer']) for q in discoveries['questions']),
        literal_variants=len(variants['rows']),literal_routed_bindings=len(routing_rows['rows']),qualifications=len(qualifications['qualifications']))
    assert counts['pending_pairs']==partition['pending_bindings'] and counts['completed_input_pairs']==partition['completed_bindings']
    assert counts['pending_contexts']==partition['active_contexts'] and counts['completed_contexts']==partition['completed_contexts']
    counts['active_sources']=counts['literal_sources']+counts['supplemental_sources']
    assert counts['source_consumer_pairs']==probes['current_consumer_pairs']
    assert counts['qualifications']==len({q['record_id'] for q in qualifications['qualifications']})
    aliases={'tests':'total_tests','pending_pairs':'bindings','completed_input_pairs':'completed_inputs',
             'pending_facets':'facets','pending_parents':'parents','contexts':'historical_contexts',
             'pending_contexts':'active_contexts','completed_contexts':'completed_contexts',
             'literal_sources':'literal_source_actions','supplemental_sources':'supplemental_sources'}
    assert all(counts[k]==original['counts'][v] for k,v in aliases.items()), 'Actual complete portfolio counts differ'
    return counts


def validate_routing(routing, tests):
    import re
    assert type(routing) is dict and routing
    values=[]
    for role, ordinals in routing.items():
        assert re.fullmatch('[a-z][a-z0-9-]*',role) and type(ordinals) is list and ordinals
        assert all(type(n) is int and 1<=n<=len(tests) for n in ordinals)
        values.extend(ordinals)
    assert sorted(values)==list(range(1,len(tests)+1)), 'Every test needs exactly one primary opening role'
    return routing


def validate_blind_clients(clients):
    assert type(clients) is list and len(clients)==4, 'Exactly four fresh client records required'
    assert all(type(row) is dict and type(row.get('client_id')) is str for row in clients), 'Structured blind client records required'
    identities=[row['client_id'] for row in clients]
    assert len(set(identities))==len(identities) and set(identities)=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}, 'Unique complete standing client identities required'
    return identities


def prepare_inventory(base):
    from verify_predecessor_v1 import verify
    verify()
    capture=read(ARGS.capture);roles=capture['roles'];scope=checked(roles['complete_successor'])
    assert scope['question_resolver']==pin('campaign-code/theory417/publication-prep/compact_questions_v1.py')
    assert base['repository_commit']==capture['repository_commit']
    assert base['predecessor_scope']==roles['complete_successor']
    assert base['current_search']==roles['configuration'] and base['current_manual']==roles['manual']
    assert (base['authorized_campaigns'],base['requested_campaign_count'],base['campaign_index'])==([418,419,420,421,422],5,1)
    ready=read(base['baseline_observation']['path'])
    assert ready['clean_at_campaign_baseline_inspection'] is True
    assert ready['repository_commit']==ready['upstream_head']==ready['live_remote_head']==base['repository_commit']
    predecessor=read(D+'predecessor-current-pointer-v1.json')
    snapshot='campaign-code/theory418/publication-engineering/predecessor-current-pointer-snapshot-v1.json'
    assert (R/(D+'predecessor-current-pointer-v1.json')).read_bytes()==(R/snapshot).read_bytes()
    assert predecessor['active_campaign']=='Theory417' and predecessor['active_campaign_status']=='four-campaign-goal-complete'
    assert predecessor['pending_discussion_supplements']==scope['pending_discussion_supplements']==[]
    assert base['goal']==pin(ARGS.goal)
    goal=read(ARGS.goal)['goal'];oldgoal=checked(predecessor['actual_goal_completion'])['goal']
    validate_goal_transition(goal,oldgoal)
    assert predecessor['goal_complete'] is True and predecessor['enclosing_goal_still_active'] is False
    assert predecessor['authorized_campaigns']==[414,415,416,417] and predecessor['campaign_index']==4
    blind=read(ARGS.blind);contract=read(ARGS.contract)
    for obj in (blind,contract):
        assert obj['root_adjudicated'] is True and obj['adjudicated_by']=='root'
        assert type(obj['automatic_promotions']) is int and obj['automatic_promotions']==0
    assert blind['schema']=='Theory418BlindRootAdjudication-v1'
    assert blind['source_phase_may_begin'] is True and blind['all_four_clients_received_fresh_sentinel'] is True
    for key in ('blind_packet','blind_seal'):
        assert blind[key]['path'].startswith(('campaign-code/theory418/blind/','campaign-code/theory418/halo/blind/','campaign-code/theory418/halo-blind/'))
        checked(blind[key])
    packet=checked(blind['blind_packet'])
    assert packet['baseline_commit']==base['repository_commit'] and packet['automatic_promotions']==0
    assert packet['schema']=='Theory418SealedBlindAdvisory-v1'
    assert type(packet['corpus_reads']) is int and packet['corpus_reads']==0
    validate_blind_clients(packet['standing_clients'])
    assert type(packet['blind_ledger']) is str and packet['blind_ledger']
    assert blind['blindness']['corpus_consulted'] is False and blind['blindness']['new_campaign_expected_conclusions_read'] is False
    assert blind['blindness']['successor_mathematical_recommendations_read'] is False
    assert type(blind['basis']) is str and blind['basis']
    assert contract['schema']=='Theory418ProspectiveResearchContract-v1' and contract['campaign']==418
    assert contract['baseline']==pin(ARGS.baseline) and contract['complete_scope']==roles['complete_successor']
    assert contract['inherited_test_portfolio']==roles['successor_portfolio']
    assert (contract['authorized_campaigns'],contract['requested_campaign_count'],contract['campaign_index'])==([418,419,420,421,422],5,1)
    effort=contract['planned_effort']
    assert type(effort['protected_implementation_units']) is int and type(effort['total_substantive_units']) is int
    assert 0<=effort['protected_implementation_units']<=effort['total_substantive_units'] and effort['total_substantive_units']>0
    assert Fraction(effort['protected_implementation_units'],effort['total_substantive_units'])>=Fraction(1,4)
    assert all(contract[k] for k in ('mathematical_scope','mathematical_priorities','success_criteria','hostile_controls','nonclaims','opening_reason'))
    assert all(type(contract['opening_changes'][k]) is list for k in ('lines','inputs'))
    original=checked(roles['successor_portfolio'])
    assert scope['complete_current_inputs']['portfolio']==roles['successor_portfolio']
    refs={k:original[k] for k in ('complete_binding_handoff','complete_receiver_routing','new_discovery_handoff',
          'source_followups','source_consumer_probes','current_root_qualified_records','inherited_discovery_complete_consumers')}
    continuity=checked(roles['continuity_advisory'])
    refs['complete_literal_variants']=continuity['literal_variant_adjudications']
    documents={k:checked(ref) for k,ref in refs.items()}
    quals=checked(roles['qualifications']);assert len(quals['qualifications'])==capture['qualification_count']
    supplement=checked(contract['discussion_supplement'])
    question_ids=validate_supplement(supplement,roles['complete_successor'],checked(scope['operative_binding_view']),original['tests'],lambda ref: pin(ref['path'])==ref)
    registration=checked(contract['discussion_registration'])
    validate_registration(registration,contract['discussion_supplement'],base['ledger_prefix'],(R/base['ledger_prefix']['path']).read_bytes(),checked)
    counts=derive_inventory(scope,original,quals,documents['source_followups'],documents['source_consumer_probes'],
        documents['new_discovery_handoff'],documents['complete_receiver_routing'],documents['complete_literal_variants'])
    refs.update(discussion_supplement=contract['discussion_supplement'],discussion_registration=contract['discussion_registration'])
    refs.update(successor_test_portfolio=roles['successor_portfolio'],complete_successor_scope=roles['complete_successor'],
        mandatory_current_receiver_qualifications=roles['qualifications'],operative_binding_view=scope['operative_binding_view'],
        complete_context_inventory=exact_complete_contexts(scope,capture,checked,context_inventory),
        predecessor_successor_preservation=roles['successor_preservation'],
        predecessor_historical_owner_reconciliation=roles['historical_owner_reconciliation'],
        predecessor_late_discovery_reconciliation=roles['late_discovery_reconciliation'],
        predecessor_discovery_identity_merges=roles['discovery_identity_merges'],
        predecessor_capture=pin(ARGS.capture),
        current_producer_precedence=roles['current_producer_precedence'],
        current_crosslane_donor_joins=roles['current_crosslane_donor_joins'],
        current_source_identity_merge_audit=roles['source_identity_merge_audit'],
        current_qualified_coverage=roles['operative_coverage'],
        current_count_semantics_qualification=roles['count_semantics_qualification'],
        current_public_execution_adoption=roles['public_execution_adoption'],
        operational_helper_inventory=pin('campaign-code/theory418/publication-engineering/operational-helper-inventory-v1.json'))
    refs.update({'predecessor_extra_'+name: ref for name,ref in capture['additional_context_roles'].items()})
    refs['predecessor_explicit_context_role_map']=capture['context_role_map']
    routing=contract.get('role_test_ordinals') or {role:row['ordinal_list'] for role,row in scope['assignments'].items()}
    validate_routing(routing,original['tests'])
    literal_views=literal_role_views(routing,original['tests'],
        documents['complete_binding_handoff']['rows'],documents['complete_receiver_routing']['rows'],
        refs['complete_binding_handoff'],refs['complete_receiver_routing'],roles['successor_portfolio'],
        contract.get('historical_owner_roles'))
    discovery_views=discovery_role_views(routing,original['tests'],
        documents['new_discovery_handoff'],refs['new_discovery_handoff'])
    literal_view_ref=freeze(A+'historical-owner-current-producer-routing-v1.json',dict(
        schema='Theory418OpeningHistoricalOwnerCurrentProducerRouting-v1',roles=literal_views,
        predecessor_reconciliation=roles['historical_owner_reconciliation'],
        mathematical_execution_credit=0,source_execution_credit=0,automatic_promotions=0))
    refs['historical_owner_current_producer_routing']=literal_view_ref
    role_refs={}
    for role,ordinals in routing.items():
        role_refs[role]=freeze(A+role+'-portfolio-v1.json',dict(schema='Theory418OpeningRoleView-v1',role=role,
            ordinal_list=ordinals,tests=[dict(manifest=roles['successor_portfolio'],json_pointer='/tests/'+str(n-1),full_record_preserved=True) for n in ordinals],
            complete_inputs=refs,literal_binding_obligations=literal_views[role],
            complete_current_discovery_consumers=discovery_views[role],
            mandatory_discussion_consumers=[dict(persistent_question_id=q['persistent_question_id'],consumer_test_ordinal=n,question=dict(manifest=contract['discussion_supplement'],json_pointer='/commitments/'+str(i),full_record_preserved=True)) for i,q in enumerate(supplement['commitments']) for n in q['consumer_test_ordinals'] if n in ordinals],
            all_literal_source_discovery_and_watched_consumers_mandatory=True,
            no_context_payload_replication=True,root_adjudicated=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0))
    inventory=freeze(A+'inventory-v1.json',dict(schema='Theory418CompleteOpeningInventory-v1',status='PASS',
        baseline_commit=base['repository_commit'],complete_inputs=refs,counts=counts,roles=role_refs,
        mandatory_discussion_question_ids=question_ids,discussion_consumer_pairs=sum(len(q['consumer_test_ordinals']) for q in supplement['commitments']),
        role_test_ordinals=routing,original_test_fields_preserved=True,all_current_qualifications_mandatory=True,
        no_context_payload_replication=True,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,
        mathematical_execution_credit=0,source_execution_credit=0))
    freeze(A+'seal-v1.json',dict(schema='Theory418OpeningInventorySeal-v1',inventory=inventory,
        roles=role_refs,source_capture=pin(ARGS.capture),automatic_promotions=0,root_adjudicated=True))


def apply_opening(ledger_path, old, new, suffix, pointer_raw):
    import fcntl
    # Single-root execution: lock/recheck the exact ledger before publishing the
    # already validated frozen plan. Interrupted exact suffixes are not repeated.
    with (R/ledger_path).open('r+b') as ledger:
        fcntl.flock(ledger.fileno(),fcntl.LOCK_EX)
        current=ledger.read();assert current in (old,new), 'Concurrent ledger change'
        for path,raw in PLANNED.items():
            target=R/path;target.parent.mkdir(parents=True,exist_ok=True)
            if target.exists():assert target.read_bytes()==raw, 'Immutable opening output differs'
            else:
                with target.open('xb') as stream:stream.write(raw)
        if current==old:
            ledger.seek(0,2);ledger.write(suffix);ledger.flush();os.fsync(ledger.fileno())
        temp=R/'.research-frontier-current.theory418.tmp'
        if temp.exists():assert temp.read_bytes()==pointer_raw, 'Different interrupted pointer publication'
        else:
            with temp.open('xb') as stream:stream.write(pointer_raw);stream.flush();os.fsync(stream.fileno())
        os.replace(temp,R/'research-frontier-current.json')
        fcntl.flock(ledger.fileno(),fcntl.LOCK_UN)


def main():
    base = read(ARGS.baseline)
    prepare_inventory(base)
    predecessor = read(D + 'predecessor-current-pointer-v1.json')
    inventory = read(A + 'inventory-v1.json')
    contract = read(ARGS.contract)
    blind = read(ARGS.blind)
    assert blind['source_phase_may_begin'] and blind['root_adjudicated']
    assert inventory['baseline_commit'] == base['repository_commit']
    assert predecessor['pending_discussion_supplements'] == []
    oldref = inventory['complete_inputs']['successor_test_portfolio']
    assert pin(oldref['path']) == oldref
    original = read(oldref['path'])
    tests = [dict(t, source=dict(manifest=oldref, json_pointer='/tests/' + str(i),
                                full_record_preserved=True))
             for i, t in enumerate(original['tests'])]
    assert [t['ordinal'] for t in tests] == list(range(1, len(tests)+1))
    assert len({t['id'] for t in tests}) == len(tests)
    assert all({k:v for k,v in t.items() if k != 'source'} == original['tests'][i] for i,t in enumerate(tests))
    portfolio = freeze(D + 'execution-test-portfolio-v1.json', dict(
        schema='Theory418OpeningExecutionTestPortfolio-v1', campaign=418,
        root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
        inherited_portfolio=oldref, tests=tests,
        complete_inherited_obligations=inventory['complete_inputs'],
        original_tests_preserved_with_exact_source_pointer=True,
        complete_consumers=pin(A + 'inventory-v1.json'),
        mandatory_discussion_supplement=contract['discussion_supplement'],
        mandatory_discussion_question_ids=inventory['mandatory_discussion_question_ids'],
        mathematical_execution_credit=0, source_execution_credit=0))
    routing = freeze(D + 'routing-adjudication-v1.json', dict(
        schema='Theory418OpeningRoutingAdjudication-v1', status='PASS',
        root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
        inventory=pin(A + 'inventory-v1.json'), inventory_seal=pin(A + 'seal-v1.json'),
        roles=inventory['roles'], role_test_ordinals=inventory['role_test_ordinals'],
        counts=inventory['counts'], all_literal_consumers_mandatory=True,
        operative_budget=pin(ARGS.contract),
        advisory_budget_is_not_an_additional_allocation=True))
    scope = copy.deepcopy(read(base['predecessor_scope']['path']))
    questions_before = resolve_questions(scope)
    contexts_before = context_inventory(scope)
    assert len(contexts_before['contexts']) == inventory['counts']['contexts']
    assert contexts_before['discussion_context_addendum'] is None
    view = read(scope['operative_binding_view']['path'])
    assert len(view['operative_pairs']) == inventory['counts']['pending_pairs']
    assert len(view['completed_local_pairs']) == inventory['counts']['completed_input_pairs']
    scope['historical_theory417_batch_completions']=copy.deepcopy(scope.get('completed_campaigns_in_batch',[]))
    scope.update(
        scope_id='theory418-complete-execution-v1', campaign='Theory418',
        authorized_campaigns=[418,419,420,421,422], requested_campaign_count=5, campaign_index=1,
        root_adjudicated=True, root_adopted=True, root_adoption_required=False,
        adjudicated_by='root', authority='root-frozen-complete-execution-scope',
        immediate_predecessor_scope=base['predecessor_scope'],
        current_execution_test_portfolio=portfolio, root_routing_adjudication=routing,
        campaign_goal=base['goal'], active_goal=base['goal'],
        actual_clean_baseline_commit=base['repository_commit'],
        current_search_configuration=base['current_search'], current_manual=base['current_manual'],
        execution_status='Open after complete root adoption and fresh frozen blind pass',
        question_resolver=pin('campaign-code/theory417/publication-prep/compact_questions_v1.py'),
        question_resolution='Use the unchanged pinned Theory417 resolver; all original question cores, addenda and context occurrence indices remain unchanged.',
        historical_consumed_discussion_supplements=scope.get('consumed_discussion_supplements', []),
        consumed_discussion_supplements=[contract['discussion_supplement']], pending_discussion_supplements=[],
        mandatory_discussion_questions=contract['discussion_supplement'],
        mandatory_discussion_question_ids=inventory['mandatory_discussion_question_ids'],
        discussion_registration=contract['discussion_registration'],
        discussion_successor_requirement='Carry every exact persistent question and consumer until root-reviewed literal completion; substantive per-campaign attempts required. Historical consumed metadata never discharges a question.',
        paper_to_execution_allocation=contract['planned_effort'],
        campaign_success_criteria=contract['success_criteria'],
        campaign_hostile_controls=contract['hostile_controls'],
        campaign_nonclaims=contract['nonclaims'], primary_frontier=contract['mathematical_priorities'],
        mathematical_scope=contract['mathematical_scope'],
        prospective_research_contract=pin(ARGS.contract),
        blind_halo=pin(ARGS.blind), campaign_goal_status='active',
        enclosing_goal_still_active=True, goal_complete=False, goal_scope_achieved=False,
        campaign_scope_achieved=False, completed_campaigns_in_batch=[], successor_campaign=419, successor_opened=False,
        complete_theory418_opening_inventory=pin(A + 'inventory-v1.json'),
        current_input_authority_qualification='Current execution portfolio and routing select every inherited test. Complete current inputs preserve all exact final417 source/discovery/literal consumers, completed clauses and qualification dependencies. Older snapshots remain historical. The five-question root discussion supplement is separately operative, with every question and consumer mandatory; historical parent cores and context indices remain unchanged.',
    )
    scope['historical_theory417_scope_header_counts'] = copy.deepcopy(scope.get('counts', {}))
    scope['predecessor_coverage_semantics'] = dict(original=scope['complete_current_inputs']['current_coverage'],qualified=base['operative_coverage'],qualification=inventory['complete_inputs']['current_count_semantics_qualification'],original_rows_preserved=True)
    scope['current_public_execution_completion'] = dict(installed_frontend=inventory['complete_inputs']['current_public_execution_adoption'],final_public_validation=read(ARGS.capture)['roles']['final_public_validation'],earlier_remaining_text_is_historical=True)
    scope['current_public_execution_input_qualification'] = dict(test_ordinal=87,completed_input=inventory['complete_inputs']['current_public_execution_adoption'],historical_installation_text_preserved=True,installation_replay_required=False,mathematical_execution_credit=0,source_execution_credit=0,qualification='Earlier installation instructions are historical; actual417 installed frontend and final public validation are completed inputs. Treat that outcome as input. Continue the actual receiver-specific missing geometric/period/cochain and Witt full-complex/solid producers; use the admitted non-scalar PrincipalProduct417 construction as input; no larger original predicate is closed.')
    scope['counts'] = copy.deepcopy(inventory['counts'])
    scope['additive_discussion_counts']=dict(questions=len(inventory['mandatory_discussion_question_ids']),consumer_pairs=inventory['discussion_consumer_pairs'],historical_parent_binding_and_context_counts_unchanged=True)
    scope['historical_theory417_context_projection'] = copy.deepcopy(scope['current_context_projection'])
    scope['current_context_projection'] = dict(scope['current_context_projection'],
        pending_contexts=inventory['counts']['pending_contexts'],
        completed_contexts=inventory['counts']['completed_contexts'])
    scope['opening_count_semantics'] = dict(
        authority=pin(A+'inventory-v1.json'),
        operative_partition=scope['operative_binding_view'],
        historical_header_and_projection_preserved=True,
        original_context_payloads_unchanged=True,
        qualification='Only the reconstructed Theory418 scheduling/count view is current. Frozen predecessor scope headers, historical routing rows and earlier projections remain historical inputs. Counts come from the actual complete successor portfolio and operative partition; original context payloads remain unchanged.')
    scope['historical_theory417_assignments'] = copy.deepcopy(scope['assignments'])
    scope['assignments'] = {role: dict(portfolio=portfolio, ordinal_list=ordinals,
                                     complete_role_view=inventory['roles'][role])
                            for role, ordinals in inventory['role_test_ordinals'].items()}
    assert resolve_questions(scope) == questions_before
    assert context_inventory(scope)['contexts'] == contexts_before['contexts']
    assert sum(len(current_contexts(q)) for q in questions_before) == inventory['counts']['contexts']
    ledger_path = 'discovery-frontier/commitments-v1.jsonl'
    registration=checked(contract['discussion_registration'])
    ledger=validate_registration(registration,contract['discussion_supplement'],base['ledger_prefix'],(R/ledger_path).read_bytes(),checked)
    count=len(ledger.splitlines());assert count==registration['ledger_after']['events']
    event = dict(schema='ResearchCommitmentEvent-v1', sequence=count + 1, event='change',
                 scope_id=scope['scope_id'],
                 reason=contract['opening_reason'],
                 evidence=[portfolio, routing, pin(ARGS.contract)],
                 changes=dict(lines=contract['opening_changes']['lines'],
                              inputs=contract['opening_changes']['inputs'],
                              commitment_ids=scope['carried_commitment_ids']),
                 automatic_promotions=0)
    suffix = (json.dumps(event, sort_keys=True, separators=(',', ':')) + '\n').encode()
    new = ledger + suffix
    assert len(new) < 100_000_000
    scope['opening_event_count'] = count + 1
    scope['opening_prefix'] = dict(bytes=len(new), sha256=sha256(new).hexdigest())
    scope['opening_evidence'] = [pin(ARGS.baseline), routing, portfolio, pin(ARGS.blind)]
    scope_ref = freeze(D + 'execution-scope-v1.json', scope)
    qualification = freeze(D + 'opening-qualification-v1.json', dict(
        schema='Theory418OpeningQualification-v1', status='PASS', root_adjudicated=True,
        adjudicated_by='root', execution_scope=scope_ref, inventory=pin(A + 'inventory-v1.json'),
        counts=inventory['counts'], discussion_status_clarification=contract['accepted_discussion_clarification'],
        mandatory_discussion_question_ids=inventory['mandatory_discussion_question_ids'],
        discussion_supplement=contract['discussion_supplement'],discussion_registration=contract['discussion_registration'],
        current_test_authority=portfolio, no_new_discussion_contexts=True,
        all_original_question_cores_and_occurrence_indices_preserved=True, automatic_promotions=0))
    validation = freeze(D + 'opening-validation-v1.json', dict(
        schema='Theory418OpeningValidation-v1', status='PASS', root_adjudicated=True,
        adjudicated_by='root', baseline=pin(ARGS.baseline), execution_scope=scope_ref,
        qualification=qualification, counts=inventory['counts'],
        opening_implementation=pin(str(Path(__file__).resolve().relative_to(R))),
        all_inherited_test_fields_preserved=True, all_historical_contexts_preserved=True,
        new_bindings=0, opening_ledger_events=count + 1, automatic_promotions=0))
    live_ledger = (R / ledger_path).read_bytes()
    assert live_ledger in (ledger, new), 'Ledger is neither exact predecessor nor exact planned opening'
    pointer = copy.deepcopy(predecessor)
    # Start a new batch while retaining the completed prior batch by exact snapshot.
    completed=[];clean_receipts=[]
    pointer['historical_batch414_417_completion']={k:predecessor[k] for k in ('batch_research_scopes_achieved','batch_actual_clean_receipts','batch_aggregate_completion','batch_synthesis','batch_independent_final_audit','actual_goal_completion')}
    pointer.update(active_campaign='Theory418', active_campaign_status='open',
                   active_baseline=pin(ARGS.baseline), active_execution_scope=scope_ref,
                   current_opening_portfolio=portfolio, active_goal=base['goal'], campaign_goal=base['goal'],
                   current_goal=base['goal'], enclosing_five_campaign_goal=base['goal'], goal_status_snapshot='active', goal_tool_is_authoritative=True,
                   campaign_index=1, batch_research_scopes_achieved=completed, batch_actual_clean_receipts=clean_receipts, aggregate_audit_ready=False,
                   authorized_campaigns=[418,419,420,421,422], requested_campaign_count=5, campaign_scope_achieved=False,
                   goal_scope_achieved=False, goal_complete=False, enclosing_goal_still_active=True,
                   next_campaign_opened=True, last_published_campaign=417,
                   status='Theory418 open with every inherited test and consumer; published atlas remains Theory417 until reviewed Theory418 publication.',
                   theory418_current_execution_scope=scope_ref, theory418_opening_qualification=qualification,
                   pending_discussion_opening_rule='Root-adopted supplement questions and every exact consumer require substantive per-campaign passes and successor preservation.',
                   incorporated_discussion_supplements=predecessor.get('incorporated_discussion_supplements',[])+[contract['discussion_supplement']],
                   mandatory_discussion_question_ids=inventory['mandatory_discussion_question_ids'],current_discussion_questions=contract['discussion_supplement'])
    for historical_key in ('batch_aggregate_completion','batch_synthesis','actual_goal_completion','batch_independent_final_audit','actual_batch_completion_readiness','enclosing_four_campaign_goal'):
        pointer.pop(historical_key, None)
    pointer_raw = (json.dumps(pointer, sort_keys=True, indent=2) + '\n').encode()
    old_pointer_raw = (R / (D+'predecessor-current-pointer-v1.json')).read_bytes()
    assert (R/'research-frontier-current.json').read_bytes() in (old_pointer_raw,pointer_raw), 'Current pointer changed independently'
    if APPLY:
        apply_opening(ledger_path, ledger, new, suffix, pointer_raw)
    print(json.dumps(dict(status='OPENED' if APPLY else 'PREVIEW-ONLY', scope=scope_ref, validation=validation,
        tests=len(tests), pending_bindings=inventory['counts']['pending_pairs'],
        contexts=inventory['counts']['contexts'], qualification_count=inventory['counts']['qualifications'],
        source_consumer_pairs=inventory['counts']['source_consumer_pairs'],
        discovery_consumer_pairs=inventory['counts']['discovery_consumer_pairs'],
        files_planned=len(PLANNED), ledger_suffix_bytes=len(suffix), automatic_promotions=0)))


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline',default='theory418-baseline.json')
    parser.add_argument('--capture',default='campaign-code/theory418/publication-engineering/predecessor-input-pins-v1.json')
    parser.add_argument('--contract',default=D+'prospective-research-contract-v1.json')
    parser.add_argument('--blind',default=D+'blind-adjudication-v1.json')
    parser.add_argument('--goal',required=True)
    parser.add_argument('--apply',action='store_true')
    ARGS=parser.parse_args();APPLY=ARGS.apply
    if not __debug__:raise ValueError('Use ordinary Python without -O')
    if APPLY:assert Path(__file__).resolve()==R/'campaign-code/theory418/publication-engineering/prepare_opening_scope_v2.py', 'Root must install and review this helper before apply'
    main()
