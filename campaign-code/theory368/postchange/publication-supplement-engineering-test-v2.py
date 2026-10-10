#!/usr/bin/env python3
"""Synthetic in-memory serializer tests. NO mathematical/source evidence.

The allowlisted paper ids below exercise routing syntax only. Every fixture
source/probe/context is invented engineering data, never an actual paper claim.
No real atlas, source, Source owner or native constructor is read/materialized.
"""
import copy
import importlib.util
import json
from pathlib import Path

P = Path(__file__).with_name('publication-supplement-extension-v2.py')
S = importlib.util.spec_from_file_location('inactive_supplement', P)
M = importlib.util.module_from_spec(S)
S.loader.exec_module(M)


def fixture():
    store = {}
    def save(path, obj):
        store[path] = M.data(obj)
        return M.byte_pin(path, store[path])
    packet = save('SYNTHETIC/source-packet.json', {'synthetic': True})
    primary = save('SYNTHETIC/source.txt', {'synthetic': 'primary'})
    passage = save('SYNTHETIC/passage.txt', {'synthetic': 'passage'})
    probe = save('SYNTHETIC/probe.json', {'synthetic': 'bounded probe'})
    rows = [{'commitment_id': 'fixture-parent-' + str(i), 'question': 'synthetic parent ' + str(i),
             'completion_test': 'synthetic complete parent test',
             'original_parent': {'synthetic_ref': i}} for i in range(63)]
    context = {'rows': rows, 'automatic_promotions': 0, 'counts': {'parents': 63, 'inherited_operative_contexts': 804,
        'new_facet_parent_bindings': 183, 'new_facets': 42, 'total_contexts': 987}}
    q = {'id': 'synthetic-question', 'title': 'Synthetic engineering fixture', 'origin_kind': 'source-reopening',
        'question': 'Synthetic question only; not paper content.', 'receiver': 'synthetic receiver',
        'typed_inputs': ['SyntheticInput'], 'output_obligation': 'SyntheticOutput',
        'guards': {k: 'synthetic guard for ' + k for k in M.GUARD_KEYS},
        'completion_test': 'synthetic question completion', 'falsifier': 'synthetic hostile input',
        'remaining_operand': 'synthetic missing adapter', 'family_id': 'synthetic-primary-family',
        'source_card_ids': ['synthetic-card'], 'bounded_evidence': [{'pin': probe,
            'authority_class': 'computational', 'bounded_conclusion': 'Synthetic bounded pass',
            'receiver_scope': 'synthetic scope', 'guards': ['synthetic guard'],
            'native_input_inferred': False, 'source_theorem_imported': False}],
        'parent_bindings': [{'commitment_id': rows[0]['commitment_id'], 'original_parent': rows[0]['original_parent'],
            'original_question': rows[0]['question'], 'original_completion_test': rows[0]['completion_test'],
            'receiver_interpretation': 'synthetic interpretation', 'next_probe': 'synthetic next probe', 'parent_closed': False}],
        'authority_class': 'pending-research-question', 'semantic_executable': False, 'executor': None,
        'automatic_promotions': 0, 'source_theorem_imported': False, 'full_parent_closed': False, 'new_native_ports': 0}
    descriptor = {'schema': 'Theory368SourceReopeningDescriptor-v2', 'inactive_template': False,
        'source_packet': packet, 'questions': [q], 'source_cards': [{'id': 'synthetic-card',
            'paper_id': '2609.22898', 'source_ref': primary, 'selected_passages': [passage],
            'input_sort': 'SourceCard', 'name': 'synthetic card', 'title': 'synthetic fixture', 'text': 'synthetic fixture only',
            'guards': ['synthetic source hypotheses'], 'receiver_adapter_obligation': 'synthetic adapter',
            'authority': 'source-scoped-candidate', 'semantic_executable': False, 'executable': False, 'automatic_promotions': 0}]}
    owners = {'schema': 'Theory368RootClosedSourceOwners-v1', 'attested_by': 'root',
        'active_source_owner_count': 0, 'expected_source_owner_ids': ['synthetic-owner'],
        'closed_source_owner_ids': ['synthetic-owner'], 'all_expected_owners_closed': True}
    out = {'theory368-question-context-v1.json': M.data(context),
        'theory368-source-context-manifest-v1.json': M.data({'selected_sources': [], 'selected_source_documents': []}),
        'theory368-external-sourcecards-v1.json': M.data({'cards': [{'id': 'old-card-' + str(i),
            'source_ref': {'path': 'SYNTHETIC/old-' + str(i), 'sha256': str(i).zfill(64)}} for i in range(35)]}),
        'theory368-publication-spec.json': M.data({'components': [{'slug': 'science-' + str(i)} for i in range(44)] +
            [{'slug': 'question-' + r['commitment_id']} for r in rows]}),
        'theory368-publication.json': M.data({'written_contracts': 76, 'source_cards': 35, 'work_addresses': 24}),
        'theory368-mechanism-contracts-v1.json': M.data({'synthetic': 'unchanged76-contract bytes'}),
        'atlas-deltas/theory368/grammar-manifest.json': M.data({'synthetic': 'unchanged grammar'}),
        'theory368-coordinate-delta.json': M.data({'synthetic': 'unchanged coordinates'})}
    target = {c: [] for c in M.COLS}
    target.update(nodes=[{'id': 't368-question-' + r['commitment_id']} for r in rows],
        new_counts={'nodes': 128, 'edges': 240, 'higher_cells': 0, 'proof_routes': 107, 'residual_signatures': 107},
        global_frontiers=[], phase_grouped_work_records={'first': 41872, 'last': 41895,
            'count': 24, 'records': [{'work': i} for i in range(41872, 41896)]})
    out[M.FINAL] = M.data({'target_semantic_digest': M.digest(target),
        'collections': {c: {'target_length': len(target[c])} for c in M.COLS}})
    while len(out) < 64:
        out['SYNTHETIC/base-output-' + str(len(out))] = b'unchanged\n'
    report = {'authoritative_publication': False, 'global_writes': 0, 'science': 44,
              'questions': 63, 'written_contracts': 76}
    return store, descriptor, owners, out, report, {'atlas': M.FINAL}, target, context


def bind(store, descriptor, owners):
    dp = M.byte_pin('SYNTHETIC/descriptor.json', M.data(descriptor)); store[dp['path']] = M.data(descriptor)
    op = M.byte_pin('SYNTHETIC/owners.json', M.data(owners)); store[op['path']] = M.data(owners)
    review = {'schema': 'Theory368SupplementRootAdjudication-v2', 'adjudicated_by': 'root',
        'automatic_promotions': 0, 'admission_kind': 'pending-questions-and-bounded-receiver-local-results-only',
        'descriptor': dp, 'source_packet': descriptor['source_packet'], 'closed_owners_receipt': op,
        'accepted_question_ids': [q['id'] for q in descriptor['questions']],
        'accepted_question_digests': {q['id']: M.digest(q) for q in descriptor['questions']},
        'accepted_local_result_digests': {q['scoped_local_result']['id']: M.digest(q['scoped_local_result'])
            for q in descriptor['questions'] if q.get('scoped_local_result') is not None}}
    rp = M.byte_pin('SYNTHETIC/review.json', M.data(review)); store[rp['path']] = M.data(review)
    return dp, review, rp, op


checks = []
f = fixture(); store, d, owners, out, report, current, target, context = f
dp, review, rp, op = bind(store, d, owners)
before = copy.deepcopy((out, report, current, target, d))
combined, result, final_current, final_target = M.extend_unpublished_plan(
    out, report, current, target, d, dp, review, rp, owners, op, store.__getitem__, lambda p: False)
assert before == (out, report, current, target, d)
assert final_current['atlas'] == M.FINAL
assert combined[M.PRIMARY] == out[M.FINAL]
manifest = json.loads(combined[M.FINAL]); assert manifest['parent_manifest'] == M.PRIMARY
assert manifest['parent_manifest_sha256'] == M.byte_pin(M.PRIMARY, combined[M.PRIMARY])['sha256']
assert manifest['target_semantic_digest'] == M.digest(final_target)
assert len(combined) == 78 and result['planned_outputs'] == 78
for c in M.COLS:
    assert final_target[c][:len(target[c])] == target[c]
    seg = manifest['deltas'][c]
    assert M.byte_pin(seg['path'], combined[seg['path']])['sha256'] == seg['file_sha256']
    rows = [json.loads(line) for line in combined[seg['path']].splitlines()]
    assert [r['ordinal'] for r in rows] == list(range(len(target[c]), len(final_target[c])))
    assert manifest['collections'][c]['target_collection_digest'] == M.digest(final_target[c])
for p in ['theory368-publication-spec.json', 'theory368-mechanism-contracts-v1.json',
          'atlas-deltas/theory368/grammar-manifest.json', 'theory368-coordinate-delta.json']:
    assert combined[p] == out[p]
pub = json.loads(combined['theory368-publication.json'])
assert pub['source_cards'] == 36 and pub['work_addresses'] == 25 and pub['scientific_components'] == 44
assert pub['new_counts']['nodes'] == 129 and pub['new_counts']['edges'] == 241
assert json.loads(combined['theory368-question-context-v1.json'])['counts']['total_contexts'] == 988
assert len(json.loads(combined['theory368-source-context-manifest-v1.json'])['selected_sources']) == 2
ctx = json.loads(combined['theory368-question-context-v1.json'])
assert len(M.supplemental_question_context(ctx, d['questions'][0]['question'])['questions']) == 1
assert len(M.supplemental_question_context(ctx, context['rows'][0]['question'])['questions']) == 1
assert not M.supplemental_question_context(ctx, 'unmatched exact question')['questions']
checks.append('accepted synthetic root-bound extension: primary chain, canonical digests, ordinals, counts, frozen artifacts, input immutability')
checks.append('exact supplemental/parent metadata selector preserves63 base rows and abstains on unmatched question')
supp = json.loads(combined[M.SUPPLEMENT])
scope = {'questions': [{'commitment_id': r['commitment_id'], 'question': r['question'],
    'completion_test': r['completion_test'], 'existing': ['unchanged']} for r in context['rows']]}
extended = M.extend_successor_questions(scope, supp, M.byte_pin(M.SUPPLEMENT, combined[M.SUPPLEMENT]))
assert len(extended['questions']) == 63
assert extended['questions'][0]['existing'] == ['unchanged'] and scope['questions'][0].get('source_reopening_facets_from_theory368') is None
assert extended['questions'][0]['source_reopening_facets_from_theory368'][0]['status'] == 'pending'
try:
    M.extend_successor_questions(extended, supp, M.byte_pin(M.SUPPLEMENT, combined[M.SUPPLEMENT]))
except ValueError:
    checks.append('successor additive carry-forward preserves all63 parents and rejects repeated extension')
else: raise AssertionError('repeated extension passed')


def rejected(name, change, installed=False, stale_review=False):
    store, d, owners, out, report, current, target, context = fixture()
    dp, review, rp, op = bind(store, d, owners)
    change(d, owners, review, out, target)
    if not stale_review:
        dp, review, rp, op = bind(store, d, owners)
    try:
        M.extend_unpublished_plan(out, report, current, target, d, dp, review, rp,
            owners, op, store.__getitem__, lambda p: installed and p == M.FINAL)
    except ValueError:
        checks.append('reject: ' + name)
    else:
        raise AssertionError('Forbidden fixture passed: ' + name)


rejected('inactive template', lambda d,o,r,out,t: d.update(inactive_template=True))
rejected('missing root adjudication', lambda d,o,r,out,t: r.update(adjudicated_by=None), stale_review=True)
rejected('active Source owner', lambda d,o,r,out,t: o.update(active_source_owner_count=1))
rejected('unaccounted Source owner', lambda d,o,r,out,t: o.update(closed_source_owner_ids=[]))
rejected('more than four questions', lambda d,o,r,out,t: d.update(questions=[dict(d['questions'][0], id='synthetic-' + str(i)) for i in range(5)]))
rejected('four corpus directions', lambda d,o,r,out,t: d.update(questions=[dict(d['questions'][0], id='synthetic-' + str(i)) for i in range(4)]))
rejected('new native port', lambda d,o,r,out,t: d['questions'][0].update(new_native_ports=1))
rejected('promoted question', lambda d,o,r,out,t: d['questions'][0].update(authority_class='proved'))
rejected('source theorem cast', lambda d,o,r,out,t: d['source_cards'][0].update(authority='receiver-theorem'))
rejected('source card incompatible with current retrieval schema', lambda d,o,r,out,t: d['source_cards'][0].pop('input_sort'))
rejected('rewritten parent completion', lambda d,o,r,out,t: d['questions'][0]['parent_bindings'][0].update(original_completion_test='changed'))
rejected('missing variance guard', lambda d,o,r,out,t: d['questions'][0]['guards'].pop('variance'))
rejected('changed exact evidence pin', lambda d,o,r,out,t: d['questions'][0]['bounded_evidence'][0]['pin'].update(sha256='0' * 64))
rejected('question modified after root review', lambda d,o,r,out,t: d['questions'][0].update(question='changed after review'), stale_review=True)
rejected('already installed literal final manifest', lambda d,o,r,out,t: None, installed=True)
rejected('base target digest changed', lambda d,o,r,out,t: t['nodes'].append({'id':'unexpected'}))
def remove_parent(d, owners, review, out, target):
    target['nodes'].pop(0)
    manifest = json.loads(out[M.FINAL])
    manifest['target_semantic_digest'] = M.digest(target)
    manifest['collections']['nodes']['target_length'] = len(target['nodes'])
    out[M.FINAL] = M.data(manifest)
rejected('registered parent node missing with otherwise consistent target digest', remove_parent)
store, d, owners, out, report, current, target, context = fixture()
d['questions'] = [dict(copy.deepcopy(d['questions'][0]), id='synthetic-' + str(i)) for i in range(4)]
q = d['questions'][-1]
q.update(origin_kind='receiver-local-reopening', source_card_ids=['old-card-0'])
q['scoped_local_result'] = {'id': 'synthetic-local-result', 'title': 'Synthetic local construction',
    'statement': 'Synthetic statement; no mathematics asserted.', 'receiver_scope': 'synthetic exact scope',
    'typed_inputs': ['SyntheticCarrier'], 'output_sort': 'SyntheticConstruction',
    'guards': copy.deepcopy(q['guards']), 'nonclaims': ['No actual geometric or source theorem claimed.'],
    'debt': 'Synthetic missing broader construction', 'family_id': q['family_id'],
    'authority_class': 'proved-receiver-local', 'proof': q['bounded_evidence'][0]['pin'],
    'additional_evidence': [], 'automatic_promotions': 0, 'semantic_executable': False, 'executor': None,
    'new_native_ports': 0, 'source_theorem_imported': False, 'full_parent_closed': False}
dp, review, rp, op = bind(store, d, owners)
combined, result, _, final_target = M.extend_unpublished_plan(out, report, current, target,
    d, dp, review, rp, owners, op, store.__getitem__, lambda p: False)
assert result['source_reopening_counts']['questions'] == 4
assert result['source_reopening_counts']['source_cards'] == 1
assert result['source_reopening_counts']['scoped_local_results'] == 1
assert len(final_target['nodes']) == len(target['nodes']) + 5
local_node = next(n for n in final_target['nodes'] if n['id'] == 't368-supplement-local-synthetic-local-result')
assert local_node['authority_class'] == 'proved-receiver-local' and not local_node['full_parent_closed']
assert json.loads(combined['theory368-publication.json'])['total_scoped_scientific_records'] == 45
assert combined['theory368-publication-spec.json'] == out['theory368-publication-spec.json']
checks.append('four directions including inherited-foundation local result: separate authority, exact root digest, frozen44 unchanged')
review['accepted_local_result_digests'] = {}
store[rp['path']] = M.data(review); rp = M.byte_pin(rp['path'], store[rp['path']])
try:
    M.extend_unpublished_plan(out, report, current, target, d, dp, review, rp, owners, op,
        store.__getitem__, lambda p: False)
except ValueError:
    checks.append('reject: local proof without separate exact root adjudication')
else: raise AssertionError('Unadjudicated local proof passed')
print(json.dumps({'status': 'PASS-synthetic-engineering-only', 'checks': checks,
    'check_count': len(checks), 'actual_mathematical_claims_tested': 0, 'actual_source_packets_consumed': 0,
    'actual_atlas_materializations': 0, 'global_writes': 0, 'Source_owner_instances': 0,
    'native_constructor_calls': 0, 'automatic_promotions': 0}, indent=2))
