#!/usr/bin/env python3
"""Independent final416 -> opening417 inventory. Read-only inputs, advisory indices.

No paper body, mathematical execution, global authority or ledger mutation.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import gzip,json,subprocess
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
BASELINE='ad4372638101a30f75f06b492691cc88486cdb94'
@lru_cache(None)
def pin(path):
 b=(ROOT/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
@lru_cache(None)
def read(path):
 b=(ROOT/path).read_bytes();return json.loads(gzip.decompress(b) if path.endswith('.gz') else b)
def verify(p):
 assert pin(p['path'])=={k:p[k] for k in ('path','bytes','sha256')},p
 return p['path']
def digest(x):return sha256((json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode()).hexdigest()
def pair(x):return x['commitment_id'],x['facet_id']
def ref(path,pointer):return dict(manifest=pin(path),json_pointer=pointer,full_record_preserved=True)
def save(name,value):
 p=OUT/name;b=(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode()
 assert not p.exists() or p.read_bytes()==b,('immutable',name)
 p.write_bytes(b);return pin(str(p.relative_to(ROOT)))
S='planning/after-theory416/scope-v1.json';P='campaign-code/theory416/root/successor-test-portfolio-v1.json'
V='campaign-code/theory416/root/operative-successor-view-v1.json';QF='campaign-code/theory416/root/count-semantics-qualification-v1.json'
A='campaign-code/theory416/review-continuity/advisory-packet-v2.json';SEAL='campaign-code/theory416/review-continuity/seal-v1.json'
DEC='campaign-code/theory416/root/publication-decisions-v2.json';HALO='campaign-code/theory416/root/conditioned-halo-v1.json'
scope,portfolio,view,qual,advisory,dec=map(read,[S,P,V,QF,A,DEC])
for p in scope['complete_current_inputs'].values():verify(p)
for p in read(SEAL)['files']:verify(p)
assert verify(read(SEAL)['advisory'])==A
assert read('campaign-code/theory416/root/input-versions-v1.json')['inputs']['successor_portfolio']==pin(P)
B=verify(qual['qualified_coverage']);B0=verify(qual['coverage']);coverage=read(B)
assert scope['complete_current_inputs']['current_coverage']==pin(B0)
assert read(B0)['rows']==coverage['rows']
assert qual['original_investigation_header']=={'active_contexts':None,'completed_input_contexts':None}
assert qual['qualified_investigation_header']=={'active_contexts':5070,'completed_input_contexts':283}
assert read(B0).get('active_contexts') is None and read(B0).get('completed_input_contexts') is None
Q=verify(portfolio['current_root_qualified_records']);selected=read(Q)['records']
CP=verify(advisory['current_producer_precedence']);qualifications=read(CP)['qualifications']
C=verify(coverage['all_historical_context_inventory']);contexts=read(C)['contexts']
D=verify(portfolio['new_discovery_handoff']);discovery=read(D)['questions']
F=verify(portfolio['source_followups']);sources=read(F)
SP=verify(portfolio['source_consumer_probes']);source_probes=read(SP)['rows']
RT=verify(portfolio['complete_receiver_routing']);routing=read(RT)['rows']
HRT=verify(read(RT)['full_inherited_routing']);historical_routing=read(HRT)['rows']
RAW=verify(coverage['inherited_complete_binding_history']);raw=read(RAW)['rows']
LD=verify(scope['complete_current_inputs']['local_debt_lifecycle']);lifecycle=read(LD)
JOIN=verify(advisory['current_crosslane_donor_joins']);joins=read(JOIN)['rows']
ALIAS=verify(advisory['source_identity_merge_audit']);aliases=read(ALIAS)
for p in read('campaign-code/theory416/root/input-versions-v1.json')['inputs'].values():verify(p)
assert subprocess.check_output(['git','cat-file','-t',BASELINE],cwd=ROOT,text=True).strip()=='commit'
assert subprocess.run(['git','merge-base','--is-ancestor',BASELINE,'HEAD'],cwd=ROOT).returncode==0
pending,complete,historical=(set(map(tuple,view[k])) for k in ['operative_pairs','completed_local_pairs','all_historical_pairs'])
assert pending.isdisjoint(complete) and pending|complete==historical
assert len(coverage['rows'])==len(pending)==2275 and {pair(r)for r in coverage['rows']}==pending
assert len(complete)==155 and len(historical)==2430
assert len({p[0]for p in pending})==63 and len({p[1]for p in pending})==558
assert len(routing)==2275 and {pair(r)for r in routing}==pending
assert len(raw)==len(historical_routing)==2299 and {pair(r)for r in raw}=={pair(r)for r in historical_routing}
assert {pair(r)for r in raw}-pending<=complete and len({pair(r)for r in raw}-pending)==24
assert {pair(r)for r in portfolio['completed_literal_inputs']}=={pair(r)for r in lifecycle['completed_bindings']}==complete
assert all(not r.get('broader_parent_closed',False)for r in portfolio['completed_literal_inputs'])
assert lifecycle['all_broad_original_parents_pending'] and lifecycle['new_whole_binding_closures']==0
assert all(pair(c)in historical for c in contexts)
context_counts=(len(contexts),sum(pair(c)in pending for c in contexts),sum(pair(c)in complete for c in contexts))
assert context_counts==(5353,5070,283)
tests=portfolio['tests'];assert len(tests)==len(selected)==89
assert [t['ordinal']for t in tests]==list(range(1,90))
roles=defaultdict(list);raw_roles=defaultdict(list)
for r in selected:
 raw_roles[r['integration_lane']].append(r['ordinal'])
 roles[{'integral':'integral-history'}.get(r['integration_lane'],r['integration_lane'])].append(r['ordinal'])
roles=dict(roles);raw_roles=dict(raw_roles)
assert roles==read('campaign-code/theory416/root/opening/inventory-v1.json')['role_test_ordinals']
owners={n:k for k,ns in roles.items()for n in ns}
assert sorted(owners)==list(range(1,90))
assert {r['record_id']for r in portfolio['complete_consumption_mapping']}=={r['id']for r in selected}
for t,q in zip(tests,selected):
 assert t['consumes_record_ids']==[q['id']] and t['next_exact_test']==q['next_exact_test']
 assert t['completed_results_are_inputs'] and t['historical_missing_operands_are_inputs_not_reasserted'] and t['broader_parents_remain_open']
 assert not t['replay_completed_proofs_as_new_work']
 assert t['current_operative_qualification']['operative_producer_precedence']==pin(CP)
discovery_pairs={(q['id'],n)for q in discovery for n in q['tests']}
assert len(discovery)==len({q['id']for q in discovery})==859 and len(discovery_pairs)==4604
assert {(q['id'],t['ordinal'])for t in tests for q in t['additional_discovery_questions']}==discovery_pairs
oldD='campaign-code/theory415/review-continuity/complete-discovery-handoff-v1.json';old_discovery=read(oldD)['questions']
old_pairs={(q['id'],n)for q in old_discovery for n in q['tests']}
assert len(old_discovery)==813 and len(old_pairs)==4330 and old_pairs<=discovery_pairs
assert [q['id']for q in discovery[:len(old_discovery)]]==[q['id']for q in old_discovery]
source_pairs={(r['source_kind'],str(r['source_id']),r['consumer_test_ordinal'])for r in source_probes}
assert len(source_pairs)==len(source_probes)==950
assert {(r['source_kind'],str(r['source_id']),t['ordinal'])for t in tests for r in t['source_specific_consumer_followups']}==source_pairs
source_ids={('literal',str(r['source_action_ordinal']))for r in sources['source_actions']}|{('supplemental',str(r['id']))for r in sources['additional_source_followups']}
assert len(sources['source_actions'])==46 and len(sources['additional_source_followups'])==112 and len(source_ids)==158
assert {(k,i)for k,i,n in source_pairs}==source_ids
oldSP='campaign-code/theory415/review-continuity/source-consumer-probes-v1.json';old_source_pairs={(r['source_kind'],str(r['source_id']),r['consumer_test_ordinal'])for r in read(oldSP)['rows']}
assert len(old_source_pairs)==847 and old_source_pairs<=source_pairs
oldF=verify(aliases['inherited_sources']);old_sources=read(oldF)
assert sources['source_actions']==old_sources['source_actions']
assert sources['additional_source_followups'][:len(old_sources['additional_source_followups'])]==old_sources['additional_source_followups']
assert len(old_sources['additional_source_followups'])==105
assert aliases['new_body_discovery_credit']==0 and aliases['new_identity_count']==7
assert all((r['source_kind'],str(r['source_id']))in source_ids for r in aliases['rows'])
context_by_pair=defaultdict(list)
for i,c in enumerate(contexts):context_by_pair[pair(c)].append(i)
route_index={pair(r):i for i,r in enumerate(routing)};raw_index={pair(r):i for i,r in enumerate(raw)}
literal_rows=[];watch_rows=[];literal_owners=Counter();view_roles=Counter()
for i,r in enumerate(coverage['rows']):
 p=pair(r);assert set(r['all_context_indices'])==set(context_by_pair[p]);rr=routing[route_index[p]]
 assert r['original_question'] and r['original_completion_test'] and r['original_parent_completion_test']
 assert not r['broader_parent_closed'] and not r['facet_closed'] and not r['full_parent_closed']
 consumers=sorted(rr['current_changed_producer_test_ordinals']);assert consumers and set(consumers)<=set(owners)
 assert consumers==sorted(r['current_changed_producer_test_ordinals'])
 for k in ['original_question','original_completion_test','original_parent_completion_test']:assert r[k]==raw[raw_index[p]][k]
 literal_owners[r['execution_owner']]+=1
 views=r['all_current_receiver_views'];view_roles.update(v['role']for v in views)
 literal_rows.append(dict(commitment_id=p[0],facet_id=p[1],operative_row=i,raw_row=raw_index[p],routing_row=route_index[p],all_context_indices=context_by_pair[p],historical_owner=r['execution_owner'],current_producer_test_ordinals=consumers,current_producer_roles=sorted({owners[n]for n in consumers}),current_receiver_roles=[v['role']for v in views],original_question_sha256=digest(r['original_question']),original_completion_predicate_sha256=digest(r['original_completion_test']),original_parent_completion_predicate_sha256=digest(r['original_parent_completion_test'])))
 if any(v['role']!=r['execution_owner'] for v in views):watch_rows.append(dict(commitment_id=p[0],facet_id=p[1],operative_row=i,historical_owner=r['execution_owner'],current_receiver_views=views))
assert len(joins)==91 and all(pair(r)in historical for r in joins)
assert sum(pair(r)in pending for r in joins)==88 and sum(pair(r)in complete for r in joins)==3
assert all(r['inherited_completed']==(pair(r)in complete) for r in joins)
assert all(r['current_donor_ordinals'] and set(r['current_donor_ordinals'])<=set(owners)for r in joins)
assert all(r['independent_execution_credit']==0 for r in joins)
assert view_roles['root-marking']==13
assert len(scope['questions'])==63 and {q['commitment_id']for q in scope['questions']}=={p[0]for p in pending}
parent_rows=[]
for i,q in enumerate(scope['questions']):
 assert q['status']!='completed' and q['completion_test']
 parent_rows.append(dict(commitment_id=q['commitment_id'],scope_question_index=i,original_full_question_ref=q['full_question_ref'],original_full_question_canonical_sha256=q['full_question_canonical_sha256'],original_completion_predicate_sha256=digest(q['completion_test']),watch_inputs=q['watch_inputs'],watch_lines=q['watch_lines'],dependencies=q['dependencies'],status=q['status']))
assert len(read(HALO)['clients'])==4 and read(HALO)['hard_gates']==15 and read(HALO)['hard_gates_closed']==0
assert dec['record_count']==89 and dec['new_whole_binding_closures']==0 and dec['automatic_promotions']==0
counts=dict(tests=len(tests),pending_parents=len(parent_rows),pending_pairs=len(pending),completed_input_pairs=len(complete),all_historical_pairs=len(historical),pending_facets=len({p[1]for p in pending}),contexts=context_counts[0],pending_contexts=context_counts[1],completed_contexts=context_counts[2],literal_sources=len(sources['source_actions']),supplemental_sources=len(sources['additional_source_followups']),source_identities=len(source_ids),source_consumer_pairs=len(source_pairs),discovery_identities=len(discovery),discovery_consumer_pairs=len(discovery_pairs),inherited_discovery_consumer_pairs=len(old_pairs),added_discovery_consumer_pairs=len(discovery_pairs-old_pairs),inherited_source_consumer_pairs=len(old_source_pairs),added_source_consumer_pairs=len(source_pairs-old_source_pairs),historical_raw_routed_bindings=len(raw),current_routed_bindings=len(routing),raw_rows_already_completed=len(set(raw_index)-pending),source_aliases=len(aliases['aliases']),current_producer_qualification_families=len(qualifications),watched_pending_bindings=len(watch_rows),current_receiver_view_occurrences=sum(view_roles.values()),historical_owner_current_peer_rows=len(joins),pending_peer_join_rows=88,completed_input_peer_join_rows=3,root_marking_receiver_views=view_roles['root-marking'],broad_benchmark_gates=15,broad_gates_closed=0)
common=dict(automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,substantive_research_effort=0,paper_execution_credit=0,new_mathematical_credit=0)
inputs=dict(complete_successor_scope=S,complete_successor_portfolio=P,operative_partition=V,qualified_coverage=B,original_coverage=B0,count_semantics_qualification=QF,current_root_selected=Q,current_producer_precedence=CP,complete_context_inventory=C,historical_literal_binding_history=RAW,current_literal_routing=RT,historical_literal_routing=HRT,complete_discoveries=D,complete_sources=F,complete_source_consumers=SP,local_debt_lifecycle=LD,current_peer_joins=JOIN,source_alias_applications=ALIAS,sealed_continuity_advisory=A,continuity_seal=SEAL,publication_decisions=DEC,broad_benchmark_gates=HALO,root_input_versions='campaign-code/theory416/root/input-versions-v1.json',root_continuity_authority='campaign-code/theory416/root/continuity-authority-v1.md',current_native_admission='campaign-code/theory416/root/native-composition-admission-v1.json',current_public_execution_adoption='campaign-code/theory416/root/public-execution-adoption-v1.json',runtime_role_map='campaign-code/theory416/runtime/publication-role-map-v3.json')
literal_pin=save('operative-opening-pairs-v1.json',dict(schema='Theory417OpeningLiteralInventory-v1',**common,exact_records=pin(B),raw_records=pin(RAW),routing_records=pin(RT),context_inventory=pin(C),rows=literal_rows,completed_inputs=ref(P,'/completed_literal_inputs'),all_completed_pairs=sorted(complete),original_fields_preserved_by_exact_reference=True))
watch_pin=save('watched-consumer-inventory-v1.json',dict(schema='Theory417OpeningWatchedConsumers-v1',**common,exact_records=pin(B),original_parent_records=pin(S),parents=parent_rows,rows=watch_rows,current_receiver_view_occurrences_by_role=dict(view_roles),historical_literal_owner_counts=dict(literal_owners),historical_owner_current_peer=pin(JOIN),all_91_current_peer_joins=ref(JOIN,'/rows'),historical_owner_is_not_exclusive_current_producer=True))
test_rows=[]
for i,t in enumerate(tests):
 test_rows.append(dict(ordinal=t['ordinal'],id=t['id'],execution_role=owners[t['ordinal']],historical_integration_lane=selected[i]['integration_lane'],complete_original_test_ref=ref(P,'/tests/'+str(i)),current_completed_input_ref=ref(Q,'/records/'+str(i)),next_exact_test=t['next_exact_test'],missing_registered_producer=t['missing_registered_producer'],current_producer_qualification_indices=[j for j,q in enumerate(qualifications)if t['ordinal']in q['consumer_test_ordinals']],literal_obligation_count=len(t['complete_literal_binding_obligations']),discovery_consumer_count=sum(n==t['ordinal']for _,n in discovery_pairs),source_consumer_count=sum(n==t['ordinal']for _,_,n in source_pairs)))
test_pin=save('test-role-inventory-v1.json',dict(schema='Theory417OpeningTestRoleInventory-v1',**common,role_test_ordinals=roles,historical_integration_role_test_ordinals=raw_roles,role_aliases={'integral':'integral-history'},role_alias_qualification='Scheduling label only; all records retain literal integration_lane and provenance, without changing mathematical identity.',full_portfolio=pin(P),current_producer_precedence=pin(CP),tests=test_rows))
source_rows=[]
for kind,key,idfield in [('literal','source_actions','source_action_ordinal'),('supplemental','additional_source_followups','id')]:
 for i,r in enumerate(sources[key]):source_rows.append(dict(kind=kind,id=r[idfield],full_source_pointer='/'+key+'/'+str(i),consumers=sorted(n for k,x,n in source_pairs if k==kind and x==str(r[idfield]))))
identity_pin=save('consumer-identity-inventory-v1.json',dict(schema='Theory417OpeningConsumerIdentityInventory-v1',**common,full_sources=pin(F),full_source_consumers=pin(SP),full_discoveries=pin(D),source_identities=source_rows,source_consumer_pairs=sorted(source_pairs),discovery_identities=[dict(id=q['id'],full_question_pointer='/questions/'+str(i),consumers=q['tests'])for i,q in enumerate(discovery)],explicit_aliases=aliases['aliases'],exact_alias_evidence=pin(ALIAS),alias_dedup_never_discards_application_questions=True,new_followup_count_is_not_new_paper_count=True))
special=[]
for i,r in enumerate(coverage['rows']):
 if r['facet_id']in ['t403-discussion-certified-inverse-domain','t403-discussion-source-execution-and-retrieval','t404-discussion-k3-eight-section-conic-realization','t404-discussion-k3-original-marking-finite-matrix']:
  special.append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],complete_literal=ref(B,'/rows/'+str(i)),original_question=r['original_question'],original_completion_test=r['original_completion_test'],current_producer_test_ordinals=r['current_changed_producer_test_ordinals']))
specific_pin=save('literal-demand-and-producer-routing-v1.json',dict(schema='Theory417LiteralDemandAndProducerRouting-v1',**common,current_producer_precedence=pin(CP),qualification_consumers=[dict(id=q['id'],qualification_index=i,consumers=q['consumer_test_ordinals'])for i,q in enumerate(qualifications)],all_current_peer_joins=ref(JOIN,'/rows'),special_literal_demands=special,required_distinctions=[
 'The three t403 source-execution/retrieval bindings require actual Theory294/296/current K3 and Ext acceptance retrieval, an executed changed-receiver reconstruction mechanism, specific comparison with Movasati-Sertoz and Cifani-Pirola-Schlesinger fake-linear/degree guards, or a substantive pursuit of the exact missing producer. Public service publication alone does not close them.',
 't403 inverse-domain asks for a marked rational Hodge class to polynomial ideals and rational cycle coefficients with a proved scoped success criterion. Principal relation to rational function on a fixed132 catalogue is a completed input, not this inverse procedure.',
 't404 conic and original-marking bindings retain the original anti-divisor16 and finite marking comparisons. Current principal114, full132 relation kernel and NS18 image144 transport do not replace relative18/special84/integral134, transcendental rank4 or original312 obligations.',
 'Current native composition consists of the reviewed isolated recorder/principal114 component; six standalone services are separately callable. Historical fixture flags in the416registry require explicit namespace qualification, not a retroactive evidence rewrite.',
 'The91 current peer-only joins and13 root-marking views supply producer evidence, with zero independent experiment credit. Every actual missing receiver map stays pending.'],all15_broad_gates_remain_open=pin(HALO)))
phase_pin=save('opening-phase-qualification-v1.json',dict(schema='Theory417OpeningPhaseQualification-v1',**common,actual_clean_baseline_commit=BASELINE,actual_opening_counts=counts,frozen416_scope_counts=scope['counts'],historical_files_unchanged=True,qualifications=[
 'The frozen scope describes Theory416 and supplies unopened417. Theory417 is campaign4 of the active Theory414-417 goal.',
 'Frozen scope counts are opening416 values. Current final416 handoffs reconstruct859/4604 discovery identities/consumers and158/950 source identities/consumers.',
 'Scope still pins original coverage-v1, whose two display headers are absent. Root count qualification pins v2 with5070active283completed; all2275 rows are exactly identical. Missing headers are never read as zero.',
 'Actual root inputs select records-v2, producer-precedence-v2, publication-decisions-v2 and continuity-advisory-v2 under seal-v1. There is no416 current-context-role-map-v2; roles are derived from selected records and actual current joins.',
 '155 completed literal inputs and89 current scoped results are consumed without replay credit.24 raw completed rows remain in historical reference, while current routing holds2275 pending rows.',
 'Historical blind freezes are not a417 blind pass. Fresh417 blind work must freeze before new source-body reading or conditioned mathematical work.',
 'All original questions, guards, completion predicates, context occurrences, watches, source aliases and exact receiver arguments remain accessible by immutable references; an index does not substitute for substantive work.',
 'All15 broad gates remain open. No source body was read, no mathematical computation run, and no publication authority claimed by this inventory.']))
a=save('advisory-packet-v1.json',dict(schema='Theory417OpeningContinuityAdvisory-v1',**common,status='PASS-ADVISORY',actual_clean_baseline_commit=BASELINE,campaign_index=4,authorized_campaigns=[414,415,416,417],counts=counts,complete_inputs={k:pin(p)for k,p in inputs.items()},role_test_ordinals=roles,operative_opening=literal_pin,watched_consumer_inventory=watch_pin,complete_test_inventory=test_pin,consumer_identity_inventory=identity_pin,current_producer_routing=specific_pin,phase_qualification=phase_pin,no_global_files_modified=True,no_ledger_mutation=True,no_new_mathematical_or_literature_investigation=True,completed_inputs_consumed_without_reasserting_missing_operands=True,original_completion_predicates_preserved=True,no_silent_residual_loss=True,fresh_blind_work_is_separate=True,all15_broad_gates_remain_open=True,requirements=['Root independently adopts current opening and explicit role alias.','Every retained commitment and consumer requires current substantive work with exact guards.','At least25percent substantive effort must implement paper mechanisms; this inventory earns zero credit.']))
seal=save('seal-v1.json',dict(schema='Theory417OpeningContinuitySeal-v1',**common,advisory=a,files=[pin(str(p.relative_to(ROOT)))for p in sorted(OUT.iterdir())if p.is_file()and p.name!='seal-v1.json'],mutation_rule='Sealed bytes immutable; corrections require new version.'))
print(json.dumps(dict(status='PASS-ADVISORY',counts=counts,advisory=a,seal=seal),indent=2))
