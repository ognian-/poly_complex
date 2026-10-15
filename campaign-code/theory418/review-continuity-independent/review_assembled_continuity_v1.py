"""Independent count/set conservation of actual418 assembly; no producer imports."""
import gzip, hashlib, json
from pathlib import Path

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory418/'
A = D + 'review-continuity/'
O = Path(__file__).resolve().parent
cache = {}

def read(path):
    if path not in cache:
        p = R/path
        b = p.read_bytes()
        cache[path] = json.loads(gzip.decompress(b) if p.suffix == '.gz' else b)
    return cache[path]

def pin(path):
    b = (R/path).read_bytes()
    return dict(path=path, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def resolve(ref):
    p = ref.get('manifest', ref)
    assert pin(p['path']) == {k:p[k] for k in ('path','bytes','sha256')}, p['path']
    d = read(p['path'])
    pointer = ref.get('json_pointer')
    if pointer:
        for part in pointer.lstrip('/').split('/'):
            part = part.replace('~1','/').replace('~0','~')
            d = d[int(part)] if isinstance(d,list) else d[part]
    return d

inventory = read(D+'root/opening/inventory-v1.json')['complete_inputs']
old_view = resolve(inventory['operative_binding_view'])
old_pairs = {tuple(x) for x in old_view['operative_pairs']}
old_complete = {tuple(x) for x in old_view['completed_local_pairs']}
old_binding = resolve(inventory['complete_binding_handoff'])['rows']
current_binding = read(A+'successor-pending-binding-handoff-v1.json.gz')['rows']
assert len(old_pairs) == len(current_binding) == 2272
assert {(x['commitment_id'],x['facet_id']) for x in current_binding} == old_pairs
assert {x['current_array_index'] for x in current_binding} == set(range(2272))
for row in current_binding:
    assert row['successor_pending'] and not row['facet_closed'] and not row['full_parent_closed']
    historical = resolve(row['historical_binding'])
    assert historical == old_binding[row['inherited_array_index']]
    for k in ('original_question','original_completion_test','original_parent_question','original_parent_completion_test'):
        assert row[k] == historical[k], (row['current_array_index'],k)

contexts = resolve(inventory['complete_context_inventory'])['contexts']
pending_contexts = {i for i,x in enumerate(contexts) if (x['commitment_id'],x['facet_id']) in old_pairs}
completed_contexts = {i for i,x in enumerate(contexts) if (x['commitment_id'],x['facet_id']) in old_complete}
assert pending_contexts.isdisjoint(completed_contexts)
assert pending_contexts | completed_contexts == set(range(5353))
assert set().union(*(set(x['all_context_indices']) for x in current_binding)) == pending_contexts
assert (len(pending_contexts),len(completed_contexts),len(old_complete)) == (5067,286,158)

opening = read(D+'root/execution-test-portfolio-v1.json')
successor = read(A+'successor-test-portfolio-v1.json')
assert len(successor['tests']) == 89
assert {x['ordinal'] for x in successor['tests']} == set(range(1,90))
assert successor['completed_literal_inputs'] == resolve(inventory['successor_test_portfolio'])['completed_literal_inputs']
expected_disc = {(x['discovery_id'],t['ordinal']) for t in opening['tests'] for x in t['inherited_discovery_consumer_followups']}
expected_disc |= {(x['id'],t['ordinal']) for t in opening['tests'] for x in t['additional_discovery_questions']}
new_disc = read(A+'complete-discovery-handoff-v1.json')['questions']
new_disc_pairs = {(q['id'],n) for q in new_disc for n in q['tests']}
assert len(new_disc) == len({q['id'] for q in new_disc}) == 958
assert len(expected_disc) == 4824 and expected_disc <= new_disc_pairs
assert len(new_disc_pairs) == 5149
for q in new_disc:
    assert q['mandatory_successor_consumers'] and not q['whole_parent_closed']
    if 'historical_discovery' in q:
        prior = resolve(q['historical_discovery'])
        assert prior['id'] == q['id'] and set(prior['tests']) <= set(q['tests'])
new_by_id = {q['id']:q for q in new_disc}
assert new_by_id['t418-geometric-cover-retained-mean-detail']['tests'] == [34,35,53,83,84,89]
assert new_by_id['t418-geometric-cover-retained-mean-detail']['full_new_question_and_guards'] == read(D+'review-continuity-independent/new-discovery-questions-v2.json')['questions'][0]

expected_sources = {(str(x['source_id']),t['ordinal']) for t in opening['tests'] for x in t['source_specific_consumer_followups']}
sources = read(A+'source-consumer-probes-v1.json')['rows']
source_pairs = {(str(x['source_id']),x['consumer_test_ordinal']) for x in sources}
assert len(sources) == len(source_pairs) == 1028
assert len(expected_sources) == 992 and expected_sources <= source_pairs
assert all(not x['original_source_predicate_closed'] and x['source_specific_original_question_preserved'] for x in sources)
old_sources = resolve(inventory['source_followups'])
new_sources = read(A+'source-followups-v1.json')
assert new_sources['source_actions'] == old_sources['source_actions']
assert new_sources['additional_source_followups'][:119] == old_sources['additional_source_followups']
assert len(new_sources['additional_source_followups']) == 121

discussion = read(D+'root/discussion-supplement-v1.json')['commitments']
expected_discussion = {(x['persistent_question_id'],n) for x in discussion for n in x['consumer_test_ordinals']}
current_discussion = read(A+'discussion-consumer-results-v1.json')['rows']
assert {(x['persistent_question_id'],x['consumer_test_ordinal']) for x in current_discussion} == expected_discussion
assert len(current_discussion) == len(expected_discussion) == 54
assert all(not x['persistent_question_closed'] for x in current_discussion)
assert set(successor['mandatory_discussion_question_ids']) == {q['persistent_question_id'] for q in discussion}
for q in discussion:
    assert q['persistent_question_id'] in new_by_id

packet = read(A+'advisory-packet-v1.json')
for value in packet.values():
    if isinstance(value,dict) and set(value)=={'path','bytes','sha256'}:
        assert value == pin(value['path'])
output = dict(schema='Theory418IndependentAssemblyConservationReview-v1',status='PASS-ADVISORY',automatic_promotions=0,
    current_tests=89,pending_bindings=2272,completed_inputs=158,all_contexts=5353,active_contexts=5067,completed_contexts=286,
    inherited_discoveries=905,inherited_discovery_consumers=4824,current_discoveries=958,current_discovery_consumers=5149,
    inherited_source_identities=165,current_source_identities=167,inherited_source_consumers=992,current_source_consumers=1028,
    mandatory_discussion_questions=5,mandatory_discussion_consumers=54,new_whole_binding_closures=0,
    exact_original_literal_fields_preserved=True,all_original_source_records_and_supplemental_prefix_preserved=True,
    independent_mean_detail_followup_preserved=True,
    executed_checks='Direct set, prefix, literal field and JSON-pointer reconstruction against frozen opening, without importing assembler code.',
    limitations='Assembly identity conservation only; actual serialized successor and public/official receipts require the separate closure-schema review.',
    evidence=[pin(A+x) for x in ['advisory-packet-v1.json','successor-pending-binding-handoff-v1.json.gz','successor-test-portfolio-v1.json','complete-discovery-handoff-v1.json','source-consumer-probes-v1.json','source-followups-v1.json','discussion-consumer-results-v1.json']])
(O/'assembled-continuity-review-v1.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({k:v for k,v in output.items() if k!='evidence'},indent=2))
