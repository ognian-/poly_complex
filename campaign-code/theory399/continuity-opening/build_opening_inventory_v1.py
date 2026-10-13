#!/usr/bin/env python3
"""Advisory Theory399 ownership; no source-body reading or mathematical execution."""
from pathlib import Path
from copy import deepcopy
from collections import Counter
import argparse, gzip, hashlib, importlib.util, json, sys
sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
CACHE, PINS, CHECKS = {}, {}, []
def need(ok, label):
    if not ok: raise AssertionError(label)
    CHECKS.append(label)
def load(path):
    if path not in CACHE:
        data = (ROOT/path).read_bytes()
        CACHE[path] = json.loads(gzip.decompress(data) if path.endswith('.gz') else data)
    return CACHE[path]
def pin(path):
    path = str(path)
    if path not in PINS:
        data = (ROOT/path).read_bytes()
        PINS[path] = dict(path=path, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    return PINS[path]
def read(value):
    need(pin(value['path']) == value, 'exact pin: '+value['path'])
    return load(value['path'])
def ref(path, pointer): return dict(manifest=pin(path), json_pointer=pointer, full_record_preserved=True)
def resolve(value):
    obj = read(value['manifest'])
    for part in value['json_pointer'].lstrip('/').split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        obj = obj[int(part)] if isinstance(obj, list) else obj[part]
    return obj

def local(name): return str((OUT/name).relative_to(ROOT))
def write(name, value):
    data = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode()
    need(len(data) < 100_000_000, 'individual output below100MB: '+name)
    (OUT/name).write_bytes(data)
def spans(values):
    result = []
    for val in sorted(set(values)):
        if result and result[-1][1]+1 == val: result[-1][1] = val
        else: result.append([val, val])
    return result

parser = argparse.ArgumentParser()
parser.add_argument('--capture-manifest', required=True)
parser.add_argument('--renderer', required=True)
args = parser.parse_args()
COMMON = dict(root_adjudicated=False, root_adoption_required=True, automatic_promotions=0,
              authority='Advisory structural inventory; no mathematical, source implementation or substantive research credit.')
M = load(args.capture_manifest)
need(M['campaign'] == 399, 'actual Theory399 captured predecessor')
capref = M['outputs']['campaign-code/theory399/prep/predecessor-capture-v1.json']['preview']
C = read(capref)
I = C['inputs']
D = {k:read(I[k]) for k in ['portfolio', 'literal_and_supplemental_sources', 'current_coverage', 'current_root_roles', 'full_scope', 'operative_binding_view', 'local_debt_lifecycle', 'historical_contexts']}
P,F,V,H,Q,O,L,CTX = [D[k] for k in ['portfolio', 'literal_and_supplemental_sources', 'current_coverage', 'current_root_roles', 'full_scope', 'operative_binding_view', 'local_debt_lifecycle', 'historical_contexts']]
BASE = read(pin('campaign-code/theory399/root/baseline-observation-v1.json'))
need(C['repository_commit'] == M['repository_commit'] == BASE['baseline_commit'], 'actual clean Theory398 baseline preserved')
routing_path = 'campaign-code/theory398/root/reviewed-routing-input-v1.json'
OLD = load(routing_path)
selected_ref = C['predecessor_root_inputs']['selected_records']
SELECTED = read(selected_ref)
N = read(P['new_discovery_handoff'])
INH = read(P['inherited_discovery_complete_consumers'])
source_addenda = F['current_source_addenda']
read(source_addenda)
need(P['current_root_qualified_records'] == selected_ref, 'current selected root qualifications exact')
need(P['source_followups'] == I['literal_and_supplemental_sources'], 'current73source portfolio')
need(len(P['tests']) == len(SELECTED['records']) == 75, 'all75tests and accepted scoped inputs')
pairs = [(row['commitment_id'], row['facet_id']) for row in V['rows']]
active = set(pairs)
completed = set(map(tuple, O['completed_local_pairs']))
need(len(pairs) == len(active) == 2288 and active == set(map(tuple, O['operative_pairs'])), '2288 exact pending identities')
need(len(completed) == 96 and not (completed & active), '96 completed inputs remain disjoint')
need(len({r['facet_id'] for r in V['rows']}) == 555, '555 pending facets')
need(len(Q['questions']) == 63 and len(CTX['contexts']) == 5307, '63parents and5307 full historical contexts')
active_contexts = {i for row in V['rows'] for i in row['all_context_indices']}
need(len(active_contexts) == 5211, '5211 active contexts')
need(all(not row['facet_closed'] and not row['broader_parent_closed'] for row in V['rows']), 'all pending predicates retained')
lanes = deepcopy(OLD['lanes'])
old_pairs = set()
for lane, row in lanes.items():
    old_pairs.update(map(tuple, row['binding_pairs']))
    row['binding_pairs'] = [pair for pair in row['binding_pairs'] if tuple(pair) in active]
    lane_pairs = set(map(tuple, row['binding_pairs']))
    positions = [i for i,p in enumerate(pairs) if p in lane_pairs]
    row['binding_count'] = len(positions)
    row['binding_row_intervals_inclusive'] = spans(positions)
    row['historical_ownership_ref'] = ref(routing_path, '/lanes/'+lane)
    row['binding_index_semantics'] = 'Exact commitment/facet pair is identity. Intervals are current-array locations only; historical binding_index values remain in the pinned input rows and are never rewritten.'
    row['primary_role'] = {'integral-history':'integral_history', 'root-cantor':'root'}.get(lane, lane)
need(old_pairs == active, 'no pending identity removed or added at399opening')
lanes['root-cantor']['test_ordinals'].append(75)
new_sources = {'2609.21271v1-block-inversion':'root-cantor', '1212.4375-first-order-lumpability':'root-cantor'}
for source_id, lane in new_sources.items(): lanes[lane]['supplemental_source_ids'].append(source_id)
owners = {}
for field, universe in [('test_ordinals', set(range(1,76))), ('literal_source_action_ordinals', set(range(46))), ('supplemental_source_ids', {s['id'] for s in F['additional_source_followups']}), ('binding_pairs', active)]:
    items = [(tuple(value) if isinstance(value,list) else value, lane) for lane,row in lanes.items() for value in row[field]]
    owners[field] = dict(items)
    need(len(items) == len(owners[field]) and set(owners[field]) == universe, 'complete disjoint ownership: '+field)
    for lane,row in OLD['lanes'].items():
        need(all(owners[field][tuple(v) if isinstance(v,list) else v] == lane for v in row[field]), 'retained ownership: '+lane+':'+field)
need(len(F['source_actions']) == 46 and len(F['additional_source_followups']) == 27, '46literal plus27supplemental sources')
OLD_F = read(OLD['literal_and_supplemental_sources'])
need(F['source_actions'] == OLD_F['source_actions'], '46literal source bodies exactly preserved')
need(F['additional_source_followups'][:25] == OLD_F['additional_source_followups'], '25supplemental prefix preserved')
testowner = owners['test_ordinals']
testrows = []
for i,(test,record) in enumerate(zip(P['tests'], SELECTED['records'])):
    n = i+1
    need(test['ordinal'] == record['ordinal'] == n and record['id'] in test['consumes_record_ids'], 'current test identity '+str(n))
    need(test['actual_receiver'] == record['actual_receiver'], 'current exact receiver '+str(n))
    testrows.append(dict(ordinal=n, id=test['id'], primary_owner=testowner[n], actual_receiver=test['actual_receiver'], next_exact_test=test['next_exact_test'], current_guards=test['current_qualified_guards'], current_exact_residuals=test['current_exact_residuals'], source_action_ordinals=test['source_action_ordinals'], supplemental_source_ids=test.get('new_source_co_consumers',[]), full_test_ref=ref(I['portfolio']['path'],'/tests/'+str(i)), current_selected_record=ref(selected_ref['path'],'/records/'+str(i)), current_qualification_refs=test['required_current_qualification_refs'], original_clause_ref=test.get('full_inherited_question_and_guards_ref'), status='pending-not-executed-by-inventory'))
source_rows = []
for kind,items,field in [('literal', F['source_actions'], 'literal_source_action_ordinals'), ('supplemental', F['additional_source_followups'], 'supplemental_source_ids')]:
    for i,source in enumerate(items):
        ident = source['source_action_ordinal'] if kind=='literal' else source['id']
        primary = owners[field][ident]
        consumers = set(source['candidate_successor_test_ordinals']) | {t['ordinal'] for t in P['tests'] if ident in t['source_action_ordinals' if kind=='literal' else 'new_source_co_consumers']}
        consumer_lanes = sorted({testowner[n] for n in consumers})
        row = dict(kind=kind,id=ident,primary_owner=primary,current_test_ordinals=sorted(consumers),consumer_lanes=consumer_lanes,co_consumer_lanes=sorted(set(consumer_lanes)-{primary}),full_source_obligation_ref=ref(I['literal_and_supplemental_sources']['path'],('/source_actions/' if kind=='literal' else '/additional_source_followups/')+str(i)),current_qualified_consumer_refs=[dict(test_ordinal=n,owner=testowner[n],current_test=ref(I['portfolio']['path'],'/tests/'+str(n-1)),current_guards=ref(selected_ref['path'],'/records/'+str(n-1)+'/guards')) for n in sorted(consumers)],status='pending-not-executed-by-inventory')
        if kind=='literal': row['current_source_addendum_ref'] = ref(source_addenda['path'],'/rows/'+str(i))
        if ident=='insertion-tower-2609.36089v1': row['additional_guard_consumer_lanes'] = ['integral-history']
        source_rows.append(row)
write('source-obligations-v1.json',dict(COMMON,schema='Theory399SourceRoutingInventory-v1',literal_source_actions=source_rows[:46],additional_sources=source_rows[46:],counts=dict(literal=46,supplemental=27,total=73),source_bodies_read=0,source_reading_or_implementation_credit=0))
discrows, pairrows, pairset = [], [], set()
inherited = {(r['discovery_id'],r['consumer_test_ordinal']) for r in INH['rows']}
for qi,q in enumerate(N['questions']):
    operands = [resolve(value) for value in q['current_qualified_consumer_operands']]
    consumers = {operand['ordinal'] for operand in operands}
    need(consumers == set(q['tests']) and q['mandatory_successor_consumers'] is True, 'discovery exact consumers '+q['id'])
    need(consumers == {t['ordinal'] for t in P['tests'] if any(a['id']==q['id'] for a in t['additional_discovery_questions'])}, 'portfolio complete discovery consumers '+q['id'])
    discrows.append(dict(id=q['id'],consumer_test_ordinals=sorted(consumers),consumer_lanes=sorted({testowner[n] for n in consumers}),full_current_question_ref=ref(P['new_discovery_handoff']['path'],'/questions/'+str(qi)),full_current_qualification_refs=q['current_qualified_consumer_operands'],status='pending-not-executed-by-inventory'))
    for j,operand in enumerate(operands):
        key = q['id'],operand['ordinal']
        need(key not in pairset, 'unique discovery consumer '+str(key))
        pairset.add(key)
        need(operand['current_selected_record']['manifest'] == selected_ref and operand['record_id'] == SELECTED['records'][operand['ordinal']-1]['id'], 'current qualified operand '+str(key))
        pairrows.append(dict(discovery_id=q['id'],consumer_test_ordinal=operand['ordinal'],primary_owner=testowner[operand['ordinal']],inherited_pair=key in inherited,current_qualified_operand_ref=q['current_qualified_consumer_operands'][j],current_guard_ref=operand['current_guard_ref'],status='pending-not-executed-by-inventory'))
need(len(discrows)==102 and len(pairset)==548, '102discovery groups548unique consumers')
need(len(inherited)==287 and inherited<=pairset, '287inherited consumers are a subset')
need(inherited == {(q['discovery_id'],t['ordinal']) for t in P['tests'] for q in t['inherited_discovery_consumer_followups']}, 'all287 inherited portfolio consumers preserved')
write('discovery-consumers-v1.json',dict(COMMON,schema='Theory399DiscoveryConsumerOwnership-v1',discoveries=discrows,consumer_pairs=pairrows,inherited_consumer_pairs_are_subset=True,inherited_pair_count=287,union_pair_count=548,association_is_not_execution=True,inputs=dict(full_handoff=P['new_discovery_handoff'],inherited_subset=P['inherited_discovery_complete_consumers'])))
registered = {cid for t in P['tests'] for cid in t['missing_registered_producer']['registered_commitment_ids']}
parentrows = []
for i,q in enumerate(Q['questions']):
    positions = [j for j,r in enumerate(V['rows']) if r['commitment_id']==q['commitment_id']]
    primary = {owners['binding_pairs'][pairs[j]] for j in positions}
    need(len(primary)==1, 'one exact parent binding owner '+q['commitment_id'])
    parentrows.append(dict(commitment_id=q['commitment_id'],primary_owner=next(iter(primary)),pending_binding_count=len(positions),binding_row_intervals_inclusive=spans(positions),full_original_question_ref=q['full_question_ref'],original_completion_test=q['completion_test'],current_parent_ref=ref(I['full_scope']['path'],'/questions/'+str(i)),directly_registered_by_tests=q['commitment_id'] in registered,status='pending',current_substantive_pass_required=True,inventory_is_substantive_attempt=False))
# These are questions already promised in the postclosure discussion, not new claims.
DISCUSSIONS = [
 dict(id='prescribed-target-algebraic-cycle-pipeline', question='Compose an original in-house structure into geometric maps and a complex-projective algebraic cycle whose cohomology equals the prescribed target, preserving original integral markings and products.', tests=[17,18,19,23,24,29,32,33,60], lead='geometry', guards=['The compatible17-row K3 target and unchanged18-row/Picard19 target remain distinct.', 'A nonzero holomorphic action or local Hodge-map span alone does not establish the prescribed full target.', 'Open linking classes, finite-field torsion and their rational/characteristic-zero targets remain separate.']),
 dict(id='categorical-normal-gluing-and-floer-transport', question='Transport the Fourier normal frame and all same-energy terms through actual Hamiltonian/Floer response, conductor compactification and global filtered cup comparisons.', tests=[20,21,22,24,32,33], lead='geometry', guards=['The Hamiltonian action on the added P1 factor is not yet an action on the original Floer receiver.', 'Both normal bundles, stabilizers, support and localization data must be retained.', 'Pure genus2 H1 does not replace the original mixed-weight boundary.']),
 dict(id='coherent-arithmetic-correspondence-to-complex-geometry', question='Compose based Fox/coherent integral arithmetic actions into actual correspondences while testing original rank10 state, cup, building and characteristic-zero comparisons.', tests=[4,25,43,51,66,73], lead='integral-history', guards=['Finite-field order5 Chow classes die overQ and cannot directly supply a nonzero rational Hodge class.', 'SingleJ11 and changedJ11^3, additiveCH1 and intersection, Galois and arithmetic actions remain distinct.', 'A characteristic-zero or CM15 bridge requires an actual field-qualified geometric producer.']),
 dict(id='completed-kernel-cokernel-witt-solid-geometric-comparison', question='Construct geometric compact-section, corrected F/V/restriction transitions and solid comparisons through the tail cone retaining both kernel and cokernel.', tests=[26,27,48,66], lead='analytic', guards=['Uniform-tail topology and common denominators are required; coordinate-product topology is distinct.', 'Retain H^-1 and the exhibited failed transition square.', 'Solid/perfectoid geometric realization is an obligation, not implied by the algebraic retract.']),
 dict(id='retained-information-through-reductions', question='Compare retained extension data, composition homotopies, cokernels and Haar details through explicit common receiver maps into the cycle pipeline.', tests=[20,21,22,26,27,60,66,71,73,75], lead='root-cantor', guards=['An organizing cross-line analogy is not a composed construction.', 'Integral lattice, original diagonal, coefficient field, state and clock guards must survive each map.'])
]
discussionrows=[]
for lead in DISCUSSIONS:
    ordinals=lead.pop('tests'); primary=lead.pop('lead')
    parents=sorted({cid for n in ordinals for cid in P['tests'][n-1]['missing_registered_producer']['registered_commitment_ids']})
    binding_rows=[dict(binding_pair=list(pair),primary_owner=owners['binding_pairs'][pair],full_current_binding_ref=ref(I['current_coverage']['path'],'/rows/'+str(i)),historical_binding_index=V['rows'][i]['binding_index']) for i,pair in enumerate(pairs) if pair[0] in parents]
    need(bool(binding_rows), 'discussion maps to registered exact obligations '+lead['id'])
    discussionrows.append(dict(lead,primary_owner=primary,test_ordinals=ordinals,test_owners={str(n):testowner[n] for n in ordinals},current_test_refs=[ref(I['portfolio']['path'],'/tests/'+str(n-1)) for n in ordinals],registered_parent_ids=parents,registered_pending_binding_view=binding_rows,coverage_semantics='All exact pending facets of the named existing parents remain owned. This discussion refines the named tests and never claims every parent facet is answered by those tests.',disposition='existing-commitments-refined-no-duplicate-parent',new_parent_required=False,mathematical_claim_promoted=False,success_criteria='Supply an actual receiver map/composition and verify the original named target or record a bounded obstruction with exact missing producer; retain broader parents until their original completion predicates are met.'))
write('postclosure-discussion-map-v1.json',dict(COMMON,schema='Theory399PostclosureDiscussionCommitmentMap-v1',origin='User discussion after Theory395-398 closure and before authorization of Theory399-402; question paraphrases are scope refinements, not new mathematical evidence.',rows=discussionrows,new_parents_created=0,all_discussed_followups_carried=True,source_and_research_credit=0))
counts=dict(parents=63,facets=555,active_bindings=2288,completed_inputs=96,historical_contexts=5307,active_contexts=5211,tests=75,current_clauses=75,literal_sources=46,supplemental_sources=27,discovery_groups=102,discovery_consumer_pairs=548,inherited_discovery_consumer_pairs_subset=287,parents_without_direct_tests=sum(not row['directly_registered_by_tests'] for row in parentrows))
write('routing-inventory-v1.json',dict(COMMON,schema='Theory399CompleteOpeningInventory-v1',current_counts=counts,tests=testrows,parents=parentrows,parents_not_directly_registered_by_tests=[row for row in parentrows if not row['directly_registered_by_tests']],complete75_clause_consumption=ref(I['portfolio']['path'],'/complete_consumption_mapping'),historical_contexts=I['historical_contexts'],current_coverage=I['current_coverage'],full_predecessor_investigation_coverage=C.get('opening_investigation_coverage'),completed_inputs=I['local_debt_lifecycle'],all73_source_obligations=pin(local('source-obligations-v1.json')),all548_discovery_consumers=pin(local('discovery-consumers-v1.json')),postclosure_discussion=pin(local('postclosure-discussion-map-v1.json')),stale_header_corrections=dict(old_scope_tests=Q['counts']['mandatory_tests'],current_referenced_tests=75,old_scope_supplements=Q['counts']['additional_source_followups'],current_referenced_supplements=27,historical_scope_edited=False),mirror_content_read=False,mathematical_or_source_execution_credit=0))
for lane,row in lanes.items():
    row['additional_accepted_scope']=dict(complete_inventory=pin(local('routing-inventory-v1.json')),discovery_consumer_ownership=pin(local('discovery-consumers-v1.json')),source_co_consumers=pin(local('source-obligations-v1.json')),postclosure_discussion=pin(local('postclosure-discussion-map-v1.json')),mandatory_current_discovery_pairs=[dict(discovery_id=r['discovery_id'],consumer_test_ordinal=r['consumer_test_ordinal']) for r in pairrows if r['primary_owner']==lane],no_completion_or_execution_inferred=True)
routing=dict(COMMON,schema='Theory399CompleteOpeningRoutingCandidate-v1',campaign=399,baseline_commit=C['repository_commit'],reason='Preserve exact Theory398 ownership on all2288 pending pairs and all original predicates; consume96 completed inputs, all75 qualified tests, all73 sources, all102 discovery groups and548 distinct consumer pairs. The287 inherited pairs are a subset, never added again. Test75 and its two new sources belong to root-cantor. Postclosure cycle-pipeline and benchmark followups refine existing commitments without duplicate parents.',lanes=lanes,expected_counts=dict(tests=75,literal_sources=46,supplemental_sources=27,bindings=2288),complete_counts=counts,complete_inventory=pin(local('routing-inventory-v1.json')),discovery_consumers=pin(local('discovery-consumers-v1.json')),source_obligations=pin(local('source-obligations-v1.json')),postclosure_discussion=pin(local('postclosure-discussion-map-v1.json')),historical_ownership=pin(routing_path),complete_scope=I['full_scope'],portfolio=I['portfolio'],literal_and_supplemental_sources=I['literal_and_supplemental_sources'],current_coverage=I['current_coverage'],current_root_roles=I['current_root_roles'],selected_records=selected_ref,local_debt_lifecycle=I['local_debt_lifecycle'],continuity_authority=P['root_continuity_decision'],current_guard_authority=pin('campaign-code/theory398/root/mathematical-adjudication-v2.md'),newly_assigned_supplements=[dict(id=source_id,primary_owner=lane) for source_id,lane in new_sources.items()],ownership_reassignments=[],completed_pairs_omitted=[],inventory_is_substantive_research=False)
write('routing-candidate-v1.json',routing)
spec=importlib.util.spec_from_file_location('t399_opening_renderer',ROOT/args.renderer)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
renderer=module.renderer if hasattr(module,'renderer') else module
rendered, rendercounts=renderer.assignments(C,routing,P,F,V)
need(rendercounts==routing['expected_counts'], 'actual opening renderer accepts full advisory candidate')
need(Counter(t['ordinal'] for lane in rendered.values() for t in lane['tests'])==Counter(range(1,76)), 'renderer retains all75 full tests exactly once')
for lane,assignment in rendered.items():
    need(assignment['tests']==[t for t in P['tests'] if testowner[t['ordinal']]==lane], 'full test dictionaries unchanged '+lane)
    need(assignment['binding_pairs']==[list(pair) for pair in pairs if owners['binding_pairs'][pair]==lane], 'exact binding identity projection '+lane)
owner_files=[]
for lane,row in lanes.items():
    name='owner-'+lane+'-v1.json'
    owner_files.append(name)
    write(name,dict(COMMON,schema='Theory399CompactOwnerManifest-v1',lane=lane,primary_role=row['primary_role'],mathematical_scope=pin('campaign-code/theory399/root/mathematical-scope-v1.md'),test_ordinals=row['test_ordinals'],tests=[dict(ordinal=n,id=P['tests'][n-1]['id'],full_test_ref=ref(I['portfolio']['path'],'/tests/'+str(n-1)),next_exact_test=P['tests'][n-1]['next_exact_test']) for n in row['test_ordinals']],literal_source_action_ordinals=row['literal_source_action_ordinals'],supplemental_source_ids=row['supplemental_source_ids'],all_full_source_obligations=pin(local('source-obligations-v1.json')),binding_pairs=row['binding_pairs'],binding_identity_policy=row['binding_index_semantics'],complete_pinned_coverage=I['current_coverage'],full_original_scope=I['full_scope'],historical_contexts=I['historical_contexts'],completed_inputs=I['local_debt_lifecycle'],mandatory_parents_without_direct_test_registration=[p for p in parentrows if p['primary_owner']==lane and not p['directly_registered_by_tests']],mandatory_discovery_consumers=[p for p in pairrows if p['primary_owner']==lane],postclosure_discussion=pin(local('postclosure-discussion-map-v1.json')),prospective_effort_units=dict(estimated_substantive_primary=52,protected_paper_implementation=28),protected_effort_credit_from_this_inventory=0,execution_rule='Every assigned original binding, source-specific question, test and discovery consumer requires a substantive changed pass. A shared construction may support several consumers only with their exact receiver and guards checked; no duplicated effort credit.'))
write('validation-v1.json',dict(COMMON,schema='Theory399OpeningInventoryValidation-v1',status='PASS-ADVISORY',checks=CHECKS,counts=counts,renderer=pin(args.renderer),rendered_lane_counts={k:dict(tests=len(v['tests']),bindings=len(v['binding_pairs']),literal_sources=len(v['literal_source_action_ordinals']),supplemental_sources=len(v['supplemental_source_ids'])) for k,v in rendered.items()},captured_manifest=pin(args.capture_manifest),captured_predecessor=capref,no_source_bodies_read=True,only_owned_directory_written=True))
files=['build_opening_inventory_v1.py','source-obligations-v1.json','discovery-consumers-v1.json','postclosure-discussion-map-v1.json','routing-inventory-v1.json','routing-candidate-v1.json','validation-v1.json']+owner_files
write('advisory-packet-v1.json',dict(COMMON,schema='Theory399OpeningOwnershipAdvisory-v1',status='PASS-ADVISORY',candidate=pin(local('routing-candidate-v1.json')),counts=counts,findings=['Every2288exact pending pair retains its original owner and completion predicate;96completed inputs and5307contexts remain.', 'All75tests,46literal+27supplemental sources and102groups548consumerpairs have exact owners.', 'Current referenced inputs supersede the historicalscope74/25 header; historicalscope is unchanged.', 'New projection-memory test75 and two pinned source obligations belong to root-cantor.', 'All postclosure cycle-pipeline and benchmark discussion followups refine existing pending commitments without duplicate parents.', 'No source body was read, no original predicate was closed, and no mathematical or implementation credit is claimed.'],artifacts=[pin(local(name)) for name in files],ownership_reassignments=0,source_execution_credit=0,mathematical_execution_credit=0))
write('seal-v1.json',dict(COMMON,schema='Theory399OpeningOwnershipSeal-v1',files=[pin(local(name)) for name in files+['advisory-packet-v1.json']],only_owned_directory_written=True,git_operations=False))
print(json.dumps(dict(status='PASS-ADVISORY-SEALED',counts=counts,lanes={k:dict(tests=len(v['test_ordinals']),bindings=len(v['binding_pairs']),literal_sources=len(v['literal_source_action_ordinals']),supplements=len(v['supplemental_source_ids'])) for k,v in lanes.items()},checks=len(CHECKS))))
