#!/usr/bin/env python3
"""Bounded structural proposal: exact current identities, no research credit."""
import gzip
import hashlib
import json
from pathlib import Path
import subprocess

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
CACHE = {}
PINS = {}
CHECKS = []


def check(value, label):
    assert value, label
    CHECKS.append(label)


def pin(path):
    if path not in PINS:
        raw = (ROOT / path).read_bytes()
        PINS[path] = dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
    return PINS[path]


def read(source):
    path = source if isinstance(source, str) else source['path']
    if not isinstance(source, str):
        check(pin(path) == source, 'input digest: ' + path)
    if path not in CACHE:
        raw = (ROOT / path).read_bytes()
        CACHE[path] = json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
    return CACHE[path]


def ref(source, pointer):
    return dict(manifest=pin(source) if isinstance(source, str) else source,
                json_pointer=pointer, full_record_preserved=True)


def write(name, obj):
    path = str((OUT / name).relative_to(ROOT))
    raw = (json.dumps(obj, indent=2, ensure_ascii=False) + '\n').encode()
    if name.endswith('.gz'):
        raw = gzip.compress(raw, mtime=0)
    check(len(raw) < 100_000_000, 'below GitHub file limit: ' + name)
    (ROOT / path).write_bytes(raw)
    PINS.pop(path, None)
    return pin(path)


COMMON = dict(campaign=403, authority='advisory-structural-opening-only',
              root_adoption_required=True, root_adjudicated=False,
              automatic_promotions=0, mathematical_execution_credit=0,
              source_execution_credit=0, opens_campaign=False)
scope_path = 'planning/after-theory402/scope-v1.json'
discussion_path = 'planning/after-theory402/discussion-supplement-v1.json'
old_route_path = 'campaign-code/theory402/root/reviewed-routing-input-v1.json'
S, D, OLD = map(read, (scope_path, discussion_path, old_route_path))
portfolio_ref = S['complete_current_inputs']['portfolio']
P = read(portfolio_ref)
O = read(S['operative_binding_view'])
L = read(P['complete_receiver_routing'])
F = read(P['source_followups'])
H = read(P['new_discovery_handoff'])
SRC = read(P['source_consumer_probes'])
active = set(map(tuple, O['operative_pairs']))
completed = set(map(tuple, O['completed_local_pairs']))
parent_index = {q['commitment_id']: i for i, q in enumerate(S['questions'])}
check(len(active) == 2256 and len(completed) == 128 and not active & completed, '2256 pending and128 completed exact pairs disjoint')
check(len({f for _, f in active}) == 549 and len(parent_index) == 63, '549 operative facets and63 broad parents')
check(len(P['tests']) == 75 and P['counts']['active_contexts'] == 5125 and P['counts']['historical_contexts'] == 5307,
      '75 tests;5125 pending and182 completed context occurrences')
test_owner = {n: owner for owner, lane in OLD['lanes'].items() for n in lane['test_ordinals']}
check(set(test_owner) == set(range(1, 76)), 'all75 inherited tests assigned')
test_id_to_ordinal = {t['id']: i + 1 for i, t in enumerate(P['tests'])}
literal_by_pair = {(r['commitment_id'], r['facet_id']): (i, r) for i, r in enumerate(L['rows'])}
check(active <= set(literal_by_pair), 'every pending pair has exact current semantic routing')

# The old immutable current test bodies and qualifications remain operands.
# Scheduling identity never stands in for receiver-local applicability.
rows = []
for pair in sorted(active):
    index, row = literal_by_pair[pair]
    rows.append(dict(commitment_id=pair[0], facet_id=pair[1], owner=row['execution_owner'],
                     semantic_row_index=index,
                     current_changed_producer_test_ordinals=row['current_changed_producer_test_ordinals']))
check(sum(r['owner'] == 'root-runtime' for r in rows) == 20, '20 runtime literal obligations retained')
bindings_ref = write('exact-binding-routing-v1.json.gz', dict(COMMON,
    schema='Theory403ExactBindingRoutingProposal-v1', rows=rows,
    row_index_manifest=P['complete_receiver_routing'],
    full_remaining_operands=S['complete_current_inputs']['residual_handoff'],
    completed_operands=S['operative_binding_view'],
    completed_are_inputs_not_pending=True, receiver_family_routing_is_not_ordinal_similarity=True))

discussion_owners = ['geometry', 'geometry', 'geometry', 'integral-history',
                     'geometry', 'geometry', 'geometry', 'integral-history',
                     'analytic', 'root-cantor', 'geometry', 'root-runtime']
coowners = [['integral-history'], ['integral-history'], ['integral-history'], ['geometry'],
           ['integral-history'], [], ['integral-history'], ['geometry'],
           ['geometry'], ['analytic', 'geometry'], ['integral-history'],
           ['geometry', 'analytic', 'integral-history']]
new_tests = []
for i, (q, owner, co) in enumerate(zip(D['next_tests'], discussion_owners, coowners)):
    facet = 't403-discussion-' + q['id'].removeprefix('after402-hodge-')
    old_ordinals = [test_id_to_ordinal[x] for x in q['existing_successor_test_ids']]
    proposal = dict(ordinal=76+i, id=facet, discussion_question_id=q['id'], owner=owner,
        co_consumers=co, source_question=ref(discussion_path, '/next_tests/' + str(i)),
        parent_ids=q['parent_ids'], parent_records=[ref(scope_path, '/questions/'+str(parent_index[p])) for p in q['parent_ids']],
        proposed_new_binding_pairs=[[p, facet] for p in q['parent_ids']],
        existing_input_test_ordinals=old_ordinals,
        existing_exact_binding_operand_rows=[j for j, r in enumerate(rows)
            if r['commitment_id'] in q['parent_ids'] and set(r['current_changed_producer_test_ordinals']) & set(old_ordinals)],
        exact_binding_operand_manifest=bindings_ref,
        existing_inputs_do_not_cover_new_question=True,
        question=q['question'], next_exact_test=q['next_exact_test'],
        bounded_completion_predicate=q['bounded_completion_predicate'],
        hostile_controls=q['hostile_controls'], missing_registered_producer=q['missing_registered_producer'],
        reopening_inputs=q['reopening_inputs'], status='pending', whole_parent_closed=False)
    if not old_ordinals:
        proposal['new_receiver_facet_reason'] = 'Historical octic receiver is a new explicit current test; no K3 test may count as its execution.'
    new_tests.append(proposal)
check([q['discussion_question_id'] for q in new_tests] == D['mandatory_question_ids'], 'exact12 discussion questions retained in order')
new_pairs = {tuple(p) for q in new_tests for p in q['proposed_new_binding_pairs']}
check(len(new_pairs) == 37 and not new_pairs & (active | completed), '37 proposed new exact bindings across12 facets and no broad parent')
discussion_ref = write('discussion-integration-proposal-v1.json', dict(COMMON,
    schema='Theory403DiscussionIntegrationProposal-v1', source=pin(discussion_path), tests=new_tests,
    proposal_only=True, registration_requires_root=True,
    inherited_pending_exact_bindings=2256, proposed_added_bindings=37,
    inherited_facets=549, proposed_added_facets=12,
    candidate_post_adoption_pending_binding_count=2293,
    candidate_post_adoption_facet_count=561,
    discussion_questions_are_not_already_executed=True,
    full_parent_closure_from_any_scoped_result=False))

discovery_pairs = []
for i, q in enumerate(H['questions']):
    check(set(map(int, q['declared_primary_next_questions_by_consumer'])) == set(q['tests']), 'complete discovery question consumer set: '+q['id'])
    for n in q['tests']:
        discovery_pairs.append([i, q['id'], n, 'root-runtime' if q['origin'] == 'new-runtime' else test_owner[n]])
check(len(H['questions']) == 305 and len(discovery_pairs) == 1663, '305 discovery groups and1663 exact consumers')
discovery_ref = write('discovery-consumer-routing-v1.json.gz', dict(COMMON,
    schema='Theory403DiscoveryConsumerRoutingProposal-v1',
    columns=['question_index', 'discovery_id', 'consumer_test_ordinal', 'owner'],
    rows=discovery_pairs, complete_questions=P['new_discovery_handoff'],
    exact_question_pointer_template='/questions/{question_index}/declared_primary_next_questions_by_consumer/{consumer_test_ordinal}',
    prior_results=P['inherited_discovery_complete_consumers'],
    completed_components_are_inputs_not_missing=True))

source_owners = {s: owner for owner, lane in OLD['lanes'].items() for s in lane['supplemental_source_ids']}
source_owners.update({'2609.14957v1-conditional-fibre-law': 'root-cantor',
                      'dembele-honda-tate-2023-dieudonne-kernel': 'integral-history'})
literal_owners = {n: owner for owner, lane in OLD['lanes'].items() for n in lane['literal_source_action_ordinals']}
check(set(literal_owners) == set(range(46)) and set(source_owners) == {s['id'] for s in F['additional_source_followups']},
      'all46 literal and40 supplemental source obligations owned')
new_source_consumers = [[76,77,78,79,87], [76,77,86,87], [80,81,86], [80,82,86], [80,81,86], [76,80,87]]
new_source_rows = [dict(id=s['id'], source=ref(discussion_path, '/source_followups/'+str(i)),
    owner='geometry', runtime_co_consumer='root-runtime', consumer_test_ordinals=new_source_consumers[i],
    exact_source_bytes_must_be_pinned_after_blind_freeze=True,
    reading_or_inventory_is_not_implementation=True) for i, s in enumerate(D['source_followups'])]
check(len(SRC['rows']) == 255, 'all255 existing source-consumer mappings preserved')
sources_ref = write('source-obligations-v1.json', dict(COMMON,
    schema='Theory403SourceObligationsProposal-v1', source_portfolio=P['source_followups'],
    literal_source_owners=literal_owners, supplemental_source_owners=source_owners,
    inherited_source_consumer_mapping=P['source_consumer_probes'], inherited_mapping_count=255,
    discussion_source_anchors=new_source_rows, discussion_anchor_count=6,
    source_bodies_read_in_this_inventory=False,
    paper_allocation_requirement='At least25percent of separately counted substantive effort must implement source mechanisms on changed receivers; proposal and reading count zero.',
    inherited_source_actions_must_each_receive_receiver_specific_pass=True,
    no_mirror_mutation=True))

lanes = {}
for owner in OLD['lanes']:
    lanes[owner] = dict(inherited_test_ordinals=[n for n in range(1,76) if test_owner[n] == owner],
        inherited_test_ids=[P['tests'][n-1]['id'] for n in range(1,76) if test_owner[n] == owner],
        discussion_test_ordinals=[t['ordinal'] for t in new_tests if t['owner'] == owner or (owner == 'root-cantor' and t['owner'] == 'root-runtime')],
        exact_pending_binding_count=sum(r['owner'] == owner for r in rows),
        inherited_discovery_consumer_count=sum(r[3] == owner for r in discovery_pairs),
        scope='One changed receiver/source investigation per exact question component; shared proof families may serve several consumers only with explicit applicability. No unchanged-answer copy or broad completion credit.')
lanes['root-cantor']['runtime_literal_obligations'] = 20
lanes['root-cantor']['runtime_discovery_obligations'] = sum(r[3] == 'root-runtime' for r in discovery_pairs)
roles = {'geometry':'Exact-source and geometric reconstruction researcher; same-object skeptical obstruction comparison.',
         'integral-history':'Marked integral/cochain and historical reopening researcher; Work2/poly/object/Fold and finite filtered receivers.',
         'analytic':'Analytic receiver and cross-paper researcher; certified periods, Gamma/Fox-H, metric, RDIC stochastic/functional guards.',
         'root-cantor':'Root exact Cantor/source adapter researcher plus runtime/trajectory and authoritative integration; sequence independent review after primary packets.'}
for owner, lane in lanes.items():
    lane['role'] = roles[owner]
summary = dict(COMMON, schema='Theory403CompleteOpeningInventoryProposal-v1',
    baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
    frozen_scope=pin(scope_path), current_portfolio=portfolio_ref,
    current_input_authority=S['complete_current_inputs'],
    old_scope_fields_are_historical_not_current_counts=['counts','assignments','complete_inputs'],
    current_count_authority=P['counts'],
    counts=dict(inherited_tests=75, discussion_tests=12, total_proposed_tests=87,
        inherited_parents=63, inherited_pending_bindings=2256, inherited_facets=549,
        inherited_completed_inputs=128, inherited_contexts=5307, pending_contexts=5125, completed_contexts=182,
        discovery_groups=305, discovery_consumer_pairs=1663, literal_sources=46,
        supplemental_sources=40, source_consumer_pairs=255, discussion_source_anchors=6,
        proposed_discussion_binding_additions=37, proposed_discussion_facet_additions=12),
    lanes=lanes, exact_binding_routing=bindings_ref, discussion_integration=discussion_ref,
    discovery_consumers=discovery_ref, source_obligations=sources_ref,
    opening_minimum=['Root adopts all75 inherited tests by exact pinned reference and all12 discussion tests with37 proposed pair bindings under existing parents.',
        'Register discussion facets in append-only commitment events and a current scope; preserve frozen predecessor scope.',
        'Freeze fresh blind halo before corpus source bodies; then execute three researcher lanes plus root lane.',
        'Pin actual current search/manual, source bytes and a prospective effort allocation; use source and discovery consumers as exact questions, not credit.',
        'After changes, revisit watched consumer questions and append genuine residuals; no automatic promotion or claimed broad closure.'],
    subordinate_qualification='This packet performs structural routing only. Root must review receiver applicability and the12 proposed facet bindings before authoritative adoption.',
    validates_parent_inventory=True)
summary_ref=write('advisory-opening-inventory-v1.json',summary)
write('validation-v1.json',dict(COMMON,schema='Theory403OpeningInventoryValidation-v1',status='PASS',
    subject=summary_ref,checks=CHECKS,checks_are_structural_only=True,
    no_authority_destination_mutated=True))
print(json.dumps(dict(status='PASS',inventory=summary_ref,counts=summary['counts']),indent=2))
