#!/usr/bin/env python3
"""Lossless structural opening proposal. No research or promotion credit."""
from pathlib import Path
import copy, gzip, hashlib, json, subprocess
from collections import Counter, defaultdict

OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
CACHE={}; PINS={}; CHECKS=[]
def check(condition,message):
    assert condition,message
    CHECKS.append(message)
def pin(p):
    p=str(p)
    if p not in PINS:
        b=(ROOT/p).read_bytes(); PINS[p]=dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    return PINS[p]
def read(p):
    if isinstance(p,dict):
        check(pin(p['path'])==p,'digest '+p['path']);p=p['path']
    if p not in CACHE:
        b=(ROOT/p).read_bytes();CACHE[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
    return CACHE[p]
def ref(p,pointer):
    return dict(manifest=pin(p)if isinstance(p,str)else p,json_pointer=pointer,full_record_preserved=True)
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def write(name,obj):
    p=str((OUT/name).relative_to(ROOT));b=(json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
    if name.endswith('.gz'):b=gzip.compress(b,mtime=0)
    check(len(b)<100_000_000,'file limit '+name);(ROOT/p).write_bytes(b);PINS.pop(p,None)
    return pin(p)
COMMON=dict(campaign=404,authority='advisory-structural-opening-only',root_adoption_required=True,
    root_adjudicated=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
S_PATH='planning/after-theory403/scope-v1.json'
D_PATH='planning/after-theory403/discussion-supplement-v1.json'
S,D=read(S_PATH),read(D_PATH)
P_REF=S['complete_current_inputs']['portfolio'];P=read(P_REF)
O=read(S['operative_view']);L=read(P['complete_receiver_routing'])
C=read(S['complete_current_inputs']['current_coverage'])
CI=read(C['context_inventory']);H=read(P['new_discovery_handoff'])
F=read(P['source_followups']);SC=read(P['source_consumer_probes'])
active=set(map(tuple,O['operative_pairs']));completed=set(map(tuple,O['completed_local_pairs']))
check(len(active)==2293 and len(completed)==128 and not active&completed,'2293 pending +128 completed disjoint')
check(len({f for _,f in active})==561,'561 inherited pending facets')
check(len(P['tests'])==87 and len(CI['contexts'])==5344,'87 tests and5344 context prefix')
parents={q['commitment_id']:i for i,q in enumerate(S['questions'])}
check(len(parents)==63,'63 pending parents; total historical78 is separately counted')

# Existing exact family routing remains an operand. This is scheduling only.
OWNER={}
for owner,assignment in S['assignments'].items():
    for n in assignment['inherited_test_ordinals']+assignment['discussion_test_ordinals']:OWNER[n]=owner
check(set(OWNER)==set(range(1,88)),'all87 old tests assigned')
ROOT_INTEGRAL={56,60,61,63,66,72,73,75}
ROOT_ANALYTIC={71,74,85}
for n in ROOT_INTEGRAL:OWNER[n]='integral-history'
for n in ROOT_ANALYTIC:OWNER[n]='analytic'
OWNER[87]='root-runtime';OWNER[88]=OWNER[89]='geometry'
ID={t['id']:i+1 for i,t in enumerate(P['tests'])}
by_pair={(r['commitment_id'],r['facet_id']):(i,r)for i,r in enumerate(L['rows'])}
coverage_by_pair={(r['commitment_id'],r['facet_id']):(i,r)for i,r in enumerate(C['rows'])}
context_by_pair=defaultdict(list)
for i,c in enumerate(CI['contexts']):context_by_pair[(c['commitment_id'],c['facet_id'])].append(i)
rows=[]
for pair in sorted(active):
    i,r=by_pair[pair];ci,cr=coverage_by_pair[pair]
    check(cr['all_context_indices']==context_by_pair[pair],'global context indices '+str(pair))
    previous_owner=r['execution_owner'];owner=previous_owner
    if owner=='root-cantor':
        candidates=[OWNER[n]for n in r['current_changed_producer_test_ordinals']if n in ROOT_INTEGRAL|ROOT_ANALYTIC|{87}]
        owner=Counter(candidates).most_common(1)[0][0]if candidates else 'root-runtime'
    rows.append(dict(commitment_id=pair[0],facet_id=pair[1],owner=owner,previous_owner=previous_owner,
        exact_semantic_route=ref(P['complete_receiver_routing'],'/rows/'+str(i)),
        exact_current_coverage=ref(S['complete_current_inputs']['current_coverage'],'/rows/'+str(ci)),
        all_context_indices=context_by_pair[pair],current_changed_producer_test_ordinals=r['current_changed_producer_test_ordinals'],
        original_completion_test=cr['original_completion_test'],literal_question_and_guard_input=cr['literal_question_and_guard_input'],
        original_question_ref=cr['original_question_ref'],
        distinct_context_completion_variants_are_not_merged=True,
        schedule_is_not_proof_of_applicability=True))
binding_ref=write('exact-binding-routing-v1.json.gz',dict(COMMON,schema='Theory404ExactBindingRoutingProposal-v1',rows=rows,
    original_current_coverage=S['complete_current_inputs']['current_coverage'],context_inventory=C['context_inventory'],
    complete_residual_operands=S['complete_current_inputs']['residual_handoff'],completed_operands=S['operative_view']))

new_tests=[]
hostiles=[[
    'Wrong Poincare sign or a dense-chart equality may not erase resolution-boundary contributions.',
    'Signed nonzero anti-invariant degree-zero classes are not effective curves by themselves.',
    'Reject wrong coefficient embedding, ambient factor, unsupported branch, multiplicity or projective saturation.',
    'Sixteen missing product equations do not identify the distinct rank16 Pham lattice; original marking is separate.'
],[
    'Finite numerical agreement and apparent zero are not exact Betti or class identities.',
    'Rank16 Pham coinvariants contain twelve algebraic and four transcendental directions; do not call all16 transcendental.',
    'Rational Betti coordinate change is distinct from the generally transcendental Betti-deRham matrix.',
    'Verify orientation, chosen branch, degree, differential and closed-cycle factors; retain integral and family guards.'
]]
missing=[
    'Saturated projective ideals for eight selected conics, exact normalized Poincare class and boundary corrections, then sixteen signed products on the declared rational receiver.',
    'An actual original Pham closed-cycle comparison, exact4x16 correspondence with rank4 and divisor-detected rank12 kernel, remaining compact blocks and independent analytic period certification.'
]
for i,q in enumerate(D['next_tests']):
    facet='t404-discussion-'+q['id'].removeprefix('after403-')
    old=[ID[t]for t in q['existing_successor_test_ids']]
    new_tests.append(dict(ordinal=88+i,id=facet,discussion_question_id=q['id'],owner='geometry',
        co_consumers=['integral-history']if i==0 else ['integral-history','analytic'],
        source_question=ref(D_PATH,'/next_tests/'+str(i)),parent_ids=q['parent_ids'],
        parent_records=[ref(S_PATH,'/questions/'+str(parents[p]))for p in q['parent_ids']],
        proposed_new_binding_pairs=[[p,facet]for p in q['parent_ids']],
        existing_input_test_ordinals=old,existing_exact_binding_operand_rows=[j for j,r in enumerate(rows)
            if r['commitment_id']in q['parent_ids']and set(r['current_changed_producer_test_ordinals'])&set(old)],
        exact_binding_operand_manifest=binding_ref,question=q['question'],next_exact_test=q['next_exact_test'],
        bounded_completion_predicate=q['bounded_completion_predicate'],hostile_controls=hostiles[i],
        missing_registered_producer=missing[i],reopening_inputs=['Actual conic normalization, marking comparison or changed source/receiver data.'],
        exact_original_discussion_question=copy.deepcopy(q),status='pending',whole_parent_closed=False,
        existing_inputs_do_not_cover_new_question=True))
new_pairs={tuple(p)for t in new_tests for p in t['proposed_new_binding_pairs']}
check(len(new_pairs)==9 and not new_pairs&(active|completed),'9 distinct new pending bindings and2 facets')
discussion_ref=write('discussion-integration-proposal-v1.json',dict(COMMON,schema='Theory404DiscussionIntegrationProposal-v1',
    source=pin(D_PATH),tests=new_tests,inherited_pending_exact_bindings=2293,proposed_added_bindings=9,
    inherited_facets=561,proposed_added_facets=2,candidate_post_adoption_pending_binding_count=2302,
    candidate_post_adoption_facet_count=563,registration_requires_root=True,discussion_questions_are_not_already_executed=True))

addrows=[]
for parent in parents:
    contexts=[]
    for i,t in enumerate(new_tests):
        if parent not in t['parent_ids']:continue
        contexts.append(dict(facet_id=t['id'],explicit_prospective_request=t['question'],
            current_remaining_operand=t['missing_registered_producer'],bounded_completion_predicate=t['bounded_completion_predicate'],
            next_exact_test=t['next_exact_test'],hostile_controls=t['hostile_controls'],reopening_inputs=t['reopening_inputs'],
            request_origin=t['source_question'],actual_current_receipt=ref(discussion_ref,'/tests/'+str(i)),
            full_raw_facet_preserved=True,automatic_promotions=0,
            interpretation_notes=['Accepted discussion binding proposed at404; no execution, mathematical promotion or broad closure is inferred.']))
    addrows.append(dict(commitment_id=parent,additions=dict(root_theory404_discussion_contexts=contexts)))
addref=write('discussion-context-addenda-proposal-v1.json',dict(COMMON,schema='AppendOnlyQuestionAddenda-v1',
    original_complete_scope=S['inherited_complete_scope'],prior_addenda=S['question_addenda'],rows=addrows))
contexts=copy.deepcopy(CI['contexts'])
for qi,row in enumerate(addrows):
    for j,c in enumerate(row['additions']['root_theory404_discussion_contexts']):
        contexts.append(dict(commitment_id=row['commitment_id'],facet_id=c['facet_id'],occurrence_index=len(contexts),
            document='theory404-discussion-context-addendum',manifest=addref,
            json_pointer=f'/rows/{qi}/additions/root_theory404_discussion_contexts/{j}',full_record_preserved=True,
            canonical_bytes=len(canon(c)),canonical_sha256=hashlib.sha256(canon(c)).hexdigest()))
check(contexts[:5344]==CI['contexts']and len(contexts)==5353,'all5344 global context indices preserved and9 appended')
context_ref=write('complete-context-inventory-proposal-v1.json',dict(COMMON,schema='Theory404ExactContextOccurrenceView-v1',
    inherited_inventory=C['context_inventory'],discussion_context_addendum=addref,contexts=contexts))
op=copy.deepcopy(O);op.update(COMMON);op.update(schema='OperativeBindingView-v1',parent=S['operative_view'],
    all_historical_pairs=sorted(O['all_historical_pairs']+[list(p)for p in new_pairs]),
    operative_pairs=sorted(O['operative_pairs']+[list(p)for p in new_pairs]),
    pending_record_ids=sorted(set(O['pending_record_ids'])|{f for _,f in new_pairs}),accepted_discussion=discussion_ref)
opref=write('operative-view-proposal-v1.json',op)

discovery_rows=[]
for qi,q in enumerate(H['questions']):
    check(set(map(int,q['declared_primary_next_questions_by_consumer']))==set(q['tests']),'discovery consumers '+q['id'])
    for n in q['tests']:
        discovery_rows.append(dict(question_index=qi,discovery_id=q['id'],consumer_test_ordinal=n,owner=OWNER[n],
            exact_question=ref(P['new_discovery_handoff'],f'/questions/{qi}/declared_primary_next_questions_by_consumer/{n}')))
check(len(H['questions'])==346 and len(discovery_rows)==1911,'346 inherited discoveries and1911 consumers preserved')
discovery_ref=write('discovery-consumer-routing-v1.json.gz',dict(COMMON,schema='Theory404DiscoveryConsumerRoutingProposal-v1',
    rows=discovery_rows,complete_questions=P['new_discovery_handoff'],
    accepted_discussion_refinements=discussion_ref,discussion_co_consumers=[dict(discussion_question_id=t['discussion_question_id'],
        primary_test_ordinal=t['ordinal'],additional_existing_test_ordinals=t['existing_input_test_ordinals'])for t in new_tests],
    no_independent_new_experiment_credit=True))

source_rows=[]
for i,s in enumerate(SC['rows']):
    source_rows.append(dict(source_kind=s['source_kind'],source_id=s['source_id'],consumer_test_ordinal=s['consumer_test_ordinal'],
        owner=OWNER[s['consumer_test_ordinal']],exact_existing_source_consumer=ref(P['source_consumer_probes'],'/rows/'+str(i))))
check(len(source_rows)==290 and len(F['source_actions'])==46 and len(F['additional_source_followups'])==50,'46 literal50 supplemental290 source consumers')
literal_owners={str(i):OWNER[q['candidate_successor_test_ordinals'][0]]for i,q in enumerate(F['source_actions'])}
supplemental_owners={q['id']:OWNER[q['candidate_successor_test_ordinals'][0]]for q in F['additional_source_followups']}
anchors=[dict(id='pichon-pharabod-2401.05131v2',source=ref(D_PATH,'/next_tests/1/source_followup'),
    owner='geometry',co_consumer='analytic',consumer_test_ordinals=[89,23,29,84,85],
    exact_source_bytes_must_be_pinned_after_blind_freeze=True,eligibility_guard=D['next_tests'][1]['source_followup']['guard'],
    implementation_obligation='Construct an eligible elliptic-surface model and exact model comparison or identify the exact missing producer; pursue actual homology/period implementation if eligible. Reading alone receives zero protected effort.')]
source_ref=write('source-obligations-v1.json',dict(COMMON,schema='Theory404SourceObligationsProposal-v1',
    source_portfolio=P['source_followups'],literal_source_owners=literal_owners,supplemental_source_owners=supplemental_owners,
    inherited_source_consumer_mapping=P['source_consumer_probes'],inherited_mapping_count=290,rows=source_rows,
    discussion_source_anchors=anchors,discussion_anchor_count=1,
    proposed_new_existing_source_consumers=[dict(source_id='schuett-shioda-2010-elliptic-surfaces',consumer_test_ordinals=[88,89]),
        dict(source_id='pham-explicit-cycles-2609.27301',consumer_test_ordinals=[89]),
        dict(source_id='MS1908.03221v2',consumer_test_ordinals=[88,89])],
    source_bodies_read_in_this_inventory=False,no_mirror_mutation=True,
    paper_allocation_requirement='At least25percent of separately counted substantive effort implements actual source mechanisms on changed live receivers. Planning, reading and inventory receive zero credit.'))

tests=copy.deepcopy(P['tests'])
for i,t in enumerate(tests):t['source']=ref(P_REF,'/tests/'+str(i))
tests+=new_tests
check(all(all(t[k]==v for k,v in old.items())for t,old in zip(tests,P['tests'])),'all87 inherited test keys and full values preserved')
portfolio_ref=write('execution-test-portfolio-v1.json',dict(COMMON,schema='Theory404OpeningExecutionTestPortfolio-v1',tests=tests,
    inherited_portfolio=P_REF,inherited_complete_clause_consumption=ref(P_REF,'/complete_consumption_mapping'),
    completed_literal_inputs=ref(P_REF,'/completed_literal_inputs'),discussion_integration=discussion_ref,
    exact_binding_routing=binding_ref,discovery_consumers=discovery_ref,source_obligations=source_ref,
    all_original_completion_predicates_preserved=True))

lanes={}
for owner in ['geometry','integral-history','analytic','root-runtime']:
    ns=[n for n in range(1,90)if OWNER[n]==owner]
    lanes[owner]=dict(test_ordinals=ns,test_ids=[tests[n-1]['id']for n in ns],
        exact_pending_binding_count=sum(r['owner']==owner for r in rows)+(9 if owner=='geometry'else 0),
        inherited_discovery_consumer_count=sum(r['owner']==owner for r in discovery_rows),
        inherited_source_consumer_count=sum(r['owner']==owner for r in source_rows),
        literal_source_action_ordinals=[int(n)for n,v in literal_owners.items()if v==owner],
        supplemental_source_ids=[n for n,v in supplemental_owners.items()if v==owner],
        exact_binding_routing=binding_ref,discovery_consumer_routing=discovery_ref,source_obligations=source_ref,
        scope='Actual changed receiver constructions and exact source/guard probes for every assigned literal question; a scheduling row, unchanged receipt or generic next-test template is not a substantive pass.')
lane_ref=write('lane-routing-v1.json',dict(COMMON,schema='Theory404OpeningLaneRoutingProposal-v1',lanes=lanes,
    co_consumers={str(t['ordinal']):t['co_consumers']for t in new_tests},
    root_runtime_obligations=ref(P_REF,'/recurrent_search_and_trajectory_literal_obligations')))

counts=dict(inherited_tests=87,discussion_tests=2,total_proposed_tests=89,pending_parents=63,
    historical_parents=78,closed_historical_parents=15,inherited_pending_bindings=2293,proposed_added_bindings=9,
    pending_bindings=2302,inherited_facets=561,proposed_added_facets=2,facets=563,
    completed_inputs=128,inherited_contexts=5344,contexts=5353,pending_contexts=5171,completed_contexts=182,
    inherited_discovery_groups=346,inherited_discovery_consumer_pairs=1911,
    literal_sources=46,inherited_supplemental_sources=50,inherited_source_consumer_pairs=290,new_candidate_source_anchors=1)
scope=copy.deepcopy(S)
scope.update(COMMON)
scope.update(schema='ResearchCommitmentScope-v1',scope_id='theory404-complete-execution-proposal-v1',campaign='Theory404',
    authorized_campaigns=[404],successor_campaign=405,successor_opened=False,requested_campaign_count=1,
    campaign_scope_achieved=False,goal_scope_achieved=False,goal_complete=False,execution_status='Advisory complete opening; root adoption and blind freeze required before primary execution.',
    current_execution_test_portfolio=portfolio_ref,operative_view=opref,operative_binding_view=opref,
    question_addenda=S['question_addenda']+[addref],
    historical_predecessor_counts=S['counts'],counts=counts,
    historical_predecessor_assignments=S['assignments'],assignments={owner:dict(test_ordinals=v['test_ordinals'],portfolio=portfolio_ref,
        exact_binding_routing=binding_ref)for owner,v in lanes.items()},
    current_context_projection=dict(schema='HistoricalContextsWithAppendOnlyDiscussion-v1',historical_field='current_facet_receiver_interpretations',
        append_only_fields=['root_theory403_discussion_contexts','root_theory404_discussion_contexts'],
        historical_contexts=5307,additional_contexts=46,total_contexts=5353,pending_contexts=5171,completed_contexts=182,
        never_overwrite_historical_field=True),
    pending_discussion_supplements=[],consumed_discussion_supplements=S['consumed_discussion_supplements']+[pin(D_PATH)],
    current_input_authority_qualification='complete_current_inputs, operative bindings and current_execution_test_portfolio are operative; older complete_inputs/assignments/count snapshots retain historical provenance only. Original historical_contexts remains5307 and both additive extensions are mandatory.',
    complete_theory404_opening_inventory=dict(exact_bindings=binding_ref,discussion=discussion_ref,contexts=context_ref,
        sources=source_ref,discoveries=discovery_ref,lanes=lane_ref),
    mathematical_scope='Advance all87 inherited tests and both accepted conic/original-marking refinements on actual receivers. Preserve2293 inherited bindings plus9 new pending bindings, all completed inputs, source/discovery obligations and all four benchmark clients.',
    campaign_success_criteria=['Substantive receiver-local passes on all89 tests, all exact binding variants and all source/discovery consumers; no template replacement earns credit.',
        'Attempt the eight-section signed conic portfolio and exact original rational marking bridge with source, normalization, boundary and multiplicity guards.',
        'Preserve and advance original Work2/poly/object/group/Fold, analytic/RDIC/Cantor/Haar, remaining geometry and all benchmark questions.',
        'At least25percent substantive effort for actual paper-to-execution, independent review, typed append-only publication, public validation and complete successor conservation.'])
scope_ref=write('merged-scope-proposal-v1.json',scope)
summary=write('advisory-opening-inventory-v1.json',dict(COMMON,schema='Theory404CompleteOpeningInventoryProposal-v1',
    baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
    ledger_prefix_event_count=3209,frozen_scope=pin(S_PATH),pending_discussion=pin(D_PATH),current_input_authority=S['complete_current_inputs'],
    counts=counts,lanes=lanes,merged_scope=scope_ref,execution_test_portfolio=portfolio_ref,exact_binding_routing=binding_ref,
    discussion_integration=discussion_ref,discussion_context_addendum=addref,context_inventory=context_ref,
    operative_binding_view=opref,discovery_consumers=discovery_ref,source_obligations=source_ref,
    root_action_required='Adopt substantive scope/routing and nine new exact bindings under existing parents; write authoritative opening/addendum/operative files, append ledger registration, and freeze blind roles before research. Proposal authority is never inherited automatically.'))
write('validation-v1.json',dict(COMMON,schema='Theory404OpeningInventoryValidation-v1',status='PASS',subject=summary,
    checks=CHECKS,no_authority_destination_mutated=True,checks_are_structural_only=True))
print(json.dumps(dict(status='PASS',inventory=summary,counts=counts,lanes={o:r['test_ordinals']for o,r in lanes.items()}),indent=2))
