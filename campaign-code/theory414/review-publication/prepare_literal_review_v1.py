"""Serialize this reviewer's exact mathematical judgments without promotion.

The semantic judgments are in semantic-literal-review-v1.md. This program only
checks literal identities, pins, and partition conservation, then serializes
the twelve independently reviewed rows. It does not infer a proof from text.
"""
from pathlib import Path
from hashlib import sha256
import copy
import gzip
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory414/'
O = D + 'review-publication/'


def read(path):
    b = (R/path).read_bytes()
    return json.loads(gzip.decompress(b) if path.endswith('.gz') else b)


def pin(path):
    b = (R/path).read_bytes()
    return dict(path=path, bytes=len(b), sha256=sha256(b).hexdigest())


def check(ref):
    assert pin(ref['path']) == {k: ref[k] for k in ('path', 'bytes', 'sha256')}


def pointer(value, address):
    for key in address.strip('/').split('/'):
        key = key.replace('~1', '/').replace('~0', '~')
        value = value[int(key)] if isinstance(value, list) else value[key]
    return value


def freeze(name, value):
    b = (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False)+'\n').encode()
    p = R/O/name
    if p.exists():
        assert p.read_bytes() == b, str(p)+' is frozen'
    else:
        p.write_bytes(b)


inventory = read(D+'root/opening/inventory-v1.json')
binding_ref = inventory['complete_inputs']['complete_binding_handoff']
check(binding_ref)
bindings = read(binding_ref['path'])['rows']
opening_ref = inventory['complete_inputs']['operative_binding_view']
check(opening_ref)
opening = read(opening_ref['path'])
recommendation_path = D+'review-analytic-history/historical-admission-recommendations-v1.json'
recommendations = read(recommendation_path)['recommendations']
expected = {667,740,997,1040,1372,1472,671,743,999,1042,1377,1476}
assert {q['binding_index'] for q in recommendations} == expected
pending = set(map(tuple, opening['operative_pairs']))
completed = set(map(tuple, opening['completed_local_pairs']))
historical = set(map(tuple, opening['all_historical_pairs']))
assert len(completed) == 143 and len(pending) == 2287
assert not pending & completed and historical == pending | completed
old_lifecycle_path = 'campaign-code/theory413/root/local-debt-lifecycle-v1.json'
old_lifecycle = read(old_lifecycle_path)
assert {(r['commitment_id'],r['facet_id']) for r in old_lifecycle['completed_bindings']} == completed
assert len(old_lifecycle['completed_bindings']) == 143

dependencies = [pin(p) for p in [
    'campaign-code/theory364/rdic-density/original-clock-density-Mellin-Stein-proof-v1.md',
    'theory364-main-integration.md', 'theory365-main-integration.md',
    'theory365-publication-spec.json',
    'theory365-discovery-candidates-v2.json',
]]
rows = []
literal_ref = None
for q in sorted(recommendations, key=lambda x: x['binding_index']):
    index = q['binding_index']
    b = bindings[index]
    pair = (b['commitment_id'], b['facet_id'])
    assert pair == (q['commitment_id'],q['facet_id']) and pair in pending
    assert b['current_array_index'] == index
    assert b['original_question'] == q['literal_question']
    assert b['original_completion_test'] == q['literal_completion_test']
    assert b['all_context_indices'] == q['all_context_indices']
    ref = b['literal_question_and_guard_input']
    check(ref['manifest'])
    if literal_ref is None:
        literal_ref = ref['manifest']
    assert ref['manifest'] == literal_ref
    literal = pointer(read(ref['manifest']['path']), ref['json_pointer'])
    assert (literal['commitment_id'],literal['facet_id']) == pair
    assert literal['literal_facet_question'] == b['original_question']
    assert literal['literal_completion_test'] == b['original_completion_test']
    assert literal['original_parent_question'] == b['original_parent_question']
    assert literal['original_parent_completion_test'] == b['original_parent_completion_test']
    check(q['proof']); check(q['independent_proof_review'])
    fox = b['facet_id'] == 't365-finite-FoxH-pole-multiplicity-question'
    assert fox or b['facet_id'] == 't365-selected-compact-score-question'
    record = 't414-analytic-8' if fox else 't414-analytic-11'
    rows.append(dict(
        commitment_id=pair[0], facet_id=pair[1],
        opening_current_array_index=index,
        historical_binding_label=b['binding_index'],
        historical_literal_index=int(ref['json_pointer'].split('/')[-1]),
        opening_binding_reference=dict(**binding_ref, json_pointer='/rows/'+str(index)),
        literal_reference=dict(**literal_ref, json_pointer=ref['json_pointer']),
        literal_facet_question=literal['literal_facet_question'],
        literal_completion_test=copy.deepcopy(literal['literal_completion_test']),
        literal_guards=copy.deepcopy(literal['guards']),
        original_parent_question=literal['original_parent_question'],
        original_parent_completion_test=literal['original_parent_completion_test'],
        all_context_indices=copy.deepcopy(b['all_context_indices']),
        record_ids=[record],
        original_producer_identity='Theory365 finite Gamma-quotient Mellin exclusion' if fox else 'Theory365 selected compact-score arbitrary-probability characterization',
        current_selected_record_role='Current admission consumer and continuity pointer only; the proof originates in Theory365.',
        proof_evidence=[q['proof'],q['independent_proof_review'],pin(O+'semantic-literal-review-v1.md')],
        dependency_evidence=copy.deepcopy(dependencies),
        reopening_conditions=[
            'Changed actual clock law, principal analytic branch, inherited law/strip input, selection weight or positive normalization requires a new receiver-local proof.' if fox else 'Changed actual density, positivity/smoothness input, selection law, connected open support or admissible all-test class requires a new receiver-local proof.',
            'A concrete error in a pinned proof or changed proof dependency reopens this exact predicate; retain the original evidence and correction.',
            'A broader neighboring question remains pending and does not erase completion on these exact hypotheses.',
        ],
        full_literal_predicate_proved=True, full_parent_closed=False,
        completion_kind='historical-written-proof-recovery',
        new_mathematical_proof_credit=0, new_execution_credit=0,
    ))

new = {(r['commitment_id'],r['facet_id']) for r in rows}
assert len(new) == 12 and not new & completed
assert len(pending-new) == 2275
assert len({facet for _,facet in pending-new}) == 558
freeze('literal-completion-rows-v1.json', dict(
    schema='Theory414IndependentLiteralCompletionRows-v1',
    status='PASS-ADVISORY', automatic_promotions=0, independent_of_primary=True,
    root_adjudicated=False, root_authoritative_admission_required=True,
    opening_operative_view=opening_ref, literal_questions=literal_ref,
    opening_binding_handoff=binding_ref,
    historical_recommendations=pin(recommendation_path),
    independently_reviewed_semantics=pin(O+'semantic-literal-review-v1.md'),
    completed_prefix=pin(old_lifecycle_path),
    completed_bindings=rows, old_completed_inputs=143,
    prospective_completed_inputs=155, prospective_pending_bindings=2275,
    new_whole_binding_closures=12, broad_parent_closures=0,
    new_mathematical_proof_credit=0, new_execution_credit=0,
    final_selected_record_pin_required=True,
    preserved_prior_twelve_tv_channel_pairs=[
        [r['commitment_id'],r['facet_id']] for r in old_lifecycle['completed_bindings'][-12:]
    ],
    stronger_neighbors_retained=[384,400,409,432,451,466],
    identity_note='Current array index, historical binding label, canonical literal row and context indices are distinct and are recorded separately.',
))
print(json.dumps(dict(status='PASS-ADVISORY', exact_literal_bindings=len(rows),
                     current_pending=2287, prospective_pending=2275,
                     completed_prefix=143, prospective_completed=155)))
