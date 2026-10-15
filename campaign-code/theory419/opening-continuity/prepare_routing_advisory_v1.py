"""Independent administrative419 routing; no producer/helper imports or science."""
import gzip, hashlib, json
from collections import Counter
from pathlib import Path

R=Path(__file__).resolve().parents[3]
O=Path(__file__).resolve().parent
C='campaign-code/theory419/publication-engineering/predecessor-input-pins-v1.json'
BASELINE='5f4fffb22c02abff9ec1a779f8edad3a183b914f'
cache={};pins={}
def load(p):
    if p not in cache:
        q=R/p;b=q.read_bytes();cache[p]=json.loads(gzip.decompress(b) if q.suffix=='.gz' else b)
    return cache[p]
def pin(p):
    if p not in pins:
        b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    return pins[p]
def exact(ref):
    assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref['path']
    return load(ref['path'])
def pointer(ref,path):return dict(manifest=ref,json_pointer=path,full_record_preserved=True)
def write(name,d):
    p=O/name;b=(json.dumps(d,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
    assert len(b)<100_000_000
    if p.exists():assert p.read_bytes()==b,'Immutable advisory differs: '+str(p)
    else:p.write_bytes(b)
    return pin(str(p.relative_to(R)))

capture=load(C);assert capture['repository_commit']==BASELINE
roles=capture['roles'];scope=exact(roles['complete_successor']);portfolio=exact(roles['successor_portfolio'])
selected=exact(roles['selected_records']);precedence=exact(roles['current_producer_precedence'])
assert roles['current_role_map']==pin('campaign-code/theory418/root/input-versions-v1.json')
assert exact(roles['current_role_map'])['inputs']['selected_records']==roles['selected_records']
assert exact(roles['current_role_map'])['inputs']['successor_portfolio']==roles['successor_portfolio']
assert scope['complete_current_inputs']['portfolio']==roles['successor_portfolio']
assert scope['root_theory418_successor_test_portfolio']==roles['successor_portfolio']
assert scope['successor_campaign']==419 and scope['successor_opened'] is False
assert scope['requested_campaign_count']==5 and scope['authorized_campaigns']==[418,419,420,421,422]

# Reuse only the scheduling partition; every payload below comes from final418.
old_inventory=load('campaign-code/theory418/root/opening/inventory-v1.json')
partition=old_inventory['role_test_ordinals']
assert set(partition)=={'analytic','integral-history','geometry','root-octic','root-marking','root-runtime'}
ordinal_roles={n:role for role,ns in partition.items() for n in ns}
assert sum(map(len,partition.values()))==len(ordinal_roles)==89 and set(ordinal_roles)==set(range(1,90))
tests=portfolio['tests'];records=selected['records']
assert [t['ordinal'] for t in tests]==[r['ordinal'] for r in records]==list(range(1,90))
assert all(t['broader_parents_remain_open'] for t in tests)
refs={k:portfolio[k] for k in ['complete_binding_handoff','complete_receiver_routing','complete_literal_variants','new_discovery_handoff','source_followups','source_consumer_probes','mandatory_discussion_consumer_results','mandatory_discussion_supplement']}
refs.update(complete_successor_scope=roles['complete_successor'],successor_test_portfolio=roles['successor_portfolio'],
    predecessor_capture=pin(C),current_selected_records=roles['selected_records'],current_producer_precedence=roles['current_producer_precedence'],
    current_role_map=roles['current_role_map'],current_receiver_qualifications=roles['qualifications'],
    complete_context_inventory=roles['complete_context_inventory'],current_crosslane_donor_joins=roles['current_crosslane_donor_joins'],
    operative_binding_view=scope['operative_binding_view'],local_debt_lifecycle=roles['local_debt_lifecycle'],
    operative_runtime_role_map=roles['runtime_role_map'],current_public_execution_adoption=roles['public_execution_adoption'])
documents={k:exact(v) for k,v in refs.items()}
bindings=documents['complete_binding_handoff']['rows'];routing=documents['complete_receiver_routing']['rows']
view=documents['operative_binding_view'];contexts=documents['complete_context_inventory']['contexts']
pending={tuple(x) for x in view['operative_pairs']};completed={tuple(x) for x in view['completed_local_pairs']}
assert len(bindings)==len(routing)==len(pending)==2272 and len(completed)==158 and not pending&completed
assert pending|completed=={tuple(x)for x in view['all_historical_pairs']}
assert len({p[0]for p in pending})==63 and len({p[1]for p in pending})==557
assert {(x['commitment_id'],x['facet_id'])for x in portfolio['completed_literal_inputs']}==completed
assert len(portfolio['completed_literal_inputs'])==158
assert {(b['commitment_id'],b['facet_id'])for b in bindings}==pending
pending_contexts={i for i,x in enumerate(contexts)if(x['commitment_id'],x['facet_id'])in pending}
completed_contexts={i for i,x in enumerate(contexts)if(x['commitment_id'],x['facet_id'])in completed}
assert len(contexts)==5353 and len(pending_contexts)==5067 and len(completed_contexts)==286
assert pending_contexts.isdisjoint(completed_contexts)and pending_contexts|completed_contexts==set(range(5353))
assert set().union(*(set(b['all_context_indices'])for b in bindings))==pending_contexts

owned={r:[]for r in partition};watched={r:[]for r in partition};peer={r:[]for r in partition};literal_rows=[]
for i,(b,r)in enumerate(zip(bindings,routing)):
    assert (b['commitment_id'],b['facet_id'],b['current_array_index'])==(r['commitment_id'],r['facet_id'],i)
    assert not b['facet_closed'] and not b['full_parent_closed'] and b['successor_pending']
    owner=r['execution_owner'];assert owner in partition
    ordinals=r['current_changed_producer_test_ordinals'];assert ordinals and len(ordinals)==len(set(ordinals))
    producers=sorted({ordinal_roles[n]for n in ordinals});owned[owner].append(i)
    for role in producers:
        if role!=owner:watched[role].append(i)
    if owner not in producers:peer[owner].append(i)
    literal_rows.append(dict(current_array_index=i,commitment_id=b['commitment_id'],facet_id=b['facet_id'],
        original_question_and_completion_ref=pointer(refs['complete_binding_handoff'],'/rows/'+str(i)),
        historical_owner=owner,opening_owner=owner,current_producer_roles=producers,current_producer_test_ordinals=ordinals,
        exact_receiver_routing_ref=pointer(refs['complete_receiver_routing'],'/rows/'+str(i)),
        current_missing_operand_ref=pointer(refs['complete_binding_handoff'],'/rows/'+str(i)+'/exact_current_missing_interfaces'),
        current_completed_inputs_ref=pointer(refs['complete_binding_handoff'],'/rows/'+str(i)+'/current_completed_scoped_inputs'),
        peer_only_owned=owner not in producers,full_parent_closed=False,execution_credit=0))

questions=documents['new_discovery_handoff']['questions'];discovery_rows=[]
for i,q in enumerate(questions):
    declared=q['declared_primary_next_questions_by_consumer']
    assert set(map(int,declared))==set(q['tests'])
    for key in declared:
        n=int(key);discovery_rows.append(dict(discovery_id=q['id'],consumer_test_ordinal=n,opening_owner=ordinal_roles[n],
            exact_question_ref=pointer(refs['new_discovery_handoff'],'/questions/'+str(i)),
            exact_receiver_consumer_ref=pointer(refs['new_discovery_handoff'],'/questions/'+str(i)+'/declared_primary_next_questions_by_consumer/'+key)))
disc_pairs={(q['discovery_id'],q['consumer_test_ordinal'])for q in discovery_rows}
expected_disc={(q['discovery_id'],t['ordinal'])for t in tests for q in t['inherited_discovery_consumer_followups']}
expected_disc|={(q['id'],t['ordinal'])for t in tests for q in t['additional_discovery_questions']}
assert len(questions)==len({q['id']for q in questions})==958 and len(discovery_rows)==len(disc_pairs)==5149 and disc_pairs==expected_disc

source_rows=[]
for i,s in enumerate(documents['source_consumer_probes']['rows']):
    n=s['consumer_test_ordinal'];source_rows.append(dict(source_id=s['source_id'],source_kind=s['source_kind'],
        consumer_test_ordinal=n,opening_owner=ordinal_roles[n],exact_source_consumer_ref=pointer(refs['source_consumer_probes'],'/rows/'+str(i))))
source_pairs={(str(q['source_id']),q['consumer_test_ordinal'])for q in source_rows}
expected_source={(str(q['source_id']),t['ordinal'])for t in tests for q in t['source_specific_consumer_followups']}
assert len(source_rows)==len(source_pairs)==1028 and source_pairs==expected_source
sources=documents['source_followups'];assert len(sources['source_actions'])==46 and len(sources['additional_source_followups'])==121
assert len({str(q['source_id'])for q in source_rows})==167

discussion_rows=[]
for i,q in enumerate(documents['mandatory_discussion_consumer_results']['rows']):
    n=q['consumer_test_ordinal'];assert not q['persistent_question_closed']
    discussion_rows.append(dict(persistent_question_id=q['persistent_question_id'],consumer_test_ordinal=n,
        opening_owner=ordinal_roles[n],exact_discussion_consumer_ref=pointer(refs['mandatory_discussion_consumer_results'],'/rows/'+str(i))))
discussion_pairs={(q['persistent_question_id'],q['consumer_test_ordinal'])for q in discussion_rows}
expected_discussion={(q['persistent_question_id'],n)for q in documents['mandatory_discussion_supplement']['commitments']for n in q['consumer_test_ordinals']}
assert len(discussion_rows)==len(discussion_pairs)==54 and discussion_pairs==expected_discussion

missing=[]
for i,(t,r)in enumerate(zip(tests,records)):
    assert t['current_scoped_input_ref']==pointer(roles['selected_records'],'/records/'+str(i))
    pindices=[j for j,q in enumerate(precedence['qualifications'])if t['ordinal']in q['consumer_test_ordinals']]
    assert pindices and not r['full_parent_closed'] and r['original_completion_tests_pending']
    missing.append(dict(ordinal=i+1,role=ordinal_roles[i+1],test_id=t['id'],current_input_record_id=r['id'],
        full_original_test_ref=pointer(roles['successor_portfolio'],'/tests/'+str(i)),
        current_completed_producer_ref=pointer(roles['selected_records'],'/records/'+str(i)),
        actual_receiver_ref=pointer(roles['selected_records'],'/records/'+str(i)+'/actual_receiver'),
        guarded_missing_operand_ref=pointer(roles['selected_records'],'/records/'+str(i)+'/remaining_operand'),
        successor_next_exact_test_ref=pointer(roles['successor_portfolio'],'/tests/'+str(i)+'/next_exact_test'),
        current_precedence_qualification_indices=pindices,full_parent_closed=False,execution_credit=0))

base=dict(root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
literal_ref=write('complete-literal-routing-advisory-v1.json',dict(schema='Theory419AdministrativeLiteralRouting-v1',**base,
    exact_binding_manifest=refs['complete_binding_handoff'],exact_receiver_routing_manifest=refs['complete_receiver_routing'],rows=literal_rows))
consumer_ref=write('complete-consumer-routing-advisory-v1.json',dict(schema='Theory419AdministrativeConsumerRouting-v1',**base,
    exact_discovery_manifest=refs['new_discovery_handoff'],exact_source_manifest=refs['source_consumer_probes'],
    exact_discussion_manifest=refs['mandatory_discussion_consumer_results'],discovery_rows=discovery_rows,source_rows=source_rows,discussion_rows=discussion_rows))
missing_ref=write('current-producer-missing-operand-map-v1.json',dict(schema='Theory419AdministrativeCurrentProducerMap-v1',**base,
    complete_current_precedence=roles['current_producer_precedence'],exact_current_receiver_qualifications=roles['qualifications'],rows=missing,
    precedence_rule='Completed same-receiver operands override stale missing prose only within their exact guards. Different receivers and original full predicates stay pending. No inherited result is relabelled as419 execution.'))
role_refs={};summary={}
for role,ns in partition.items():
    di=[i for i,r in enumerate(discovery_rows)if r['opening_owner']==role]
    si=[i for i,r in enumerate(source_rows)if r['opening_owner']==role]
    qi=[i for i,r in enumerate(discussion_rows)if r['opening_owner']==role]
    summary[role]=dict(tests=len(ns),owned_bindings=len(owned[role]),watched_bindings=len(watched[role]),
        mandatory_bindings=len(set(owned[role])|set(watched[role])),peer_only_owned=len(peer[role]),discovery_consumers=len(di),source_consumers=len(si),discussion_consumers=len(qi))
    role_refs[role]=write(role+'-portfolio-advisory-v1.json',dict(schema='Theory419AdministrativeOpeningRole-v1',**base,
        role=role,ordinal_list=ns,tests=[pointer(roles['successor_portfolio'],'/tests/'+str(n-1))for n in ns],
        current_producer_missing_operand_map=missing_ref,current_producer_map_indices=[n-1 for n in ns],
        complete_literal_routing=literal_ref,owned_literal_binding_indices=owned[role],watched_literal_binding_indices=watched[role],
        mandatory_literal_binding_indices=sorted(set(owned[role])|set(watched[role])),peer_only_owned_binding_indices=peer[role],
        complete_consumer_routing=consumer_ref,discovery_consumer_row_indices=di,source_consumer_row_indices=si,discussion_consumer_row_indices=qi,
        all_original_predicates_and_guards_retained=True,no_own_line_execution_inferred_from_peer_evidence=True,full_broader_parents_pending=True))
counts=dict(tests=89,pending_bindings=2272,completed_inputs=158,contexts=5353,active_contexts=5067,completed_contexts=286,
    pending_facets=557,pending_parents=63,discovery_identities=958,discovery_consumer_pairs=5149,source_identities=167,
    literal_sources=46,supplemental_sources=121,source_consumer_pairs=1028,discussion_questions=5,discussion_consumer_pairs=54,
    current_receiver_qualifications=len(documents['current_receiver_qualifications']['qualifications']),current_precedence_qualifications=len(precedence['qualifications']))
inventory_ref=write('inventory-advisory-v1.json',dict(schema='Theory419AdministrativeOpeningInventory-v1',status='PASS-ADVISORY',**base,
    baseline_commit=BASELINE,complete_inputs=refs,counts=counts,role_test_ordinals=partition,roles=role_refs,role_summary=summary,
    literal_routing=literal_ref,consumer_routing=consumer_ref,current_producer_missing_operand_map=missing_ref,
    original_questions_preserved_by_exact_reference=True,source_body_reads=0,blind_packet_not_read=True,
    completed_input_reference=pointer(roles['successor_portfolio'],'/completed_literal_inputs')))
proposal=write('root-installation-proposal-v1.json',dict(schema='Theory419OpeningContinuityInstallationProposal-v1',**base,
    advisory_inventory=inventory_ref,root_action='After root adopts the fresh blind pass and prospective research contract, use the actual419 prepare_opening_scope_v2.py with this exact role_test_ordinals partition. Compare generated opening role sets to this independent inventory before starting science. Do not copy these advisory statuses into root authority.',
    preferred_helper=pin('campaign-code/theory419/publication-engineering/prepare_opening_scope_v2.py'),
    role_test_ordinals=partition,historical_owner_roles={},current_authority_roles=roles,
    qualifications=['Inherited scope mathematical_scope and counts may retain418 opening numbers; exact final418 portfolio, current roles and reconstructed sets are operative for419.','All54 discussion pairs persist without new registration or new discovery credit.','The 191 current receiver qualifications and98 producer-precedence qualifications are distinct tables.','The full958-discovery backlog and all167 source identities remain mandatory, including late NS/Haar discoveries.','The actual service prefix is283 and native counts436/443; stale270-prefix wording is historical.'],
    no_global_or_root_mutation_by_this_agent=True))
advisory=write('advisory-packet-v1.json',dict(schema='Theory419OpeningContinuityAdvisory-v1',status='PASS-ADVISORY',**base,
    baseline_commit=BASELINE,inventory=inventory_ref,root_installation_proposal=proposal,counts=counts,role_summary=summary,
    all_parent_questions_pending=True,new_whole_binding_closures=0,source_conditioning_started=False,
    evidence_boundary='Administrative identity/pointer/routing reconstruction only. No mathematical attempt, source reading, implementation credit, or atlas promotion.'))
print(json.dumps(dict(advisory=advisory,counts=counts,role_summary=summary),indent=2))
