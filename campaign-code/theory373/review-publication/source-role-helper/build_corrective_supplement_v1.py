#!/usr/bin/env python3
"""Append-only advisory compilation. It neither edits authorities nor promotes claims."""
import gzip
import hashlib
import json
from pathlib import Path

BASE = Path('campaign-code/theory373/review-publication/source-role-helper')
INV = Path('campaign-code/theory373/integral-history/operative-inventory-v1.json.gz')
PAS = Path('campaign-code/theory373/integral-history/all642-operative-binding-source-receiver-passes-v2.json.gz')
COR = Path('campaign-code/theory373/review-integral/corrective-affected-binding-classes-v1.json')
ROLE = Path('campaign-code/theory373/review-publication/manual-receiver-roles-150-221-v1.json')
PROP = Path('campaign-code/theory373/integral-history/all701-post-feedback-complete-proposal-reconstruction-v2.json.gz')
SRC = Path('campaign-code/theory373/integral-history/all-physical-source-occurrences-v1.json.gz')

def read(p):
    with (gzip.open(p, 'rt') if str(p).endswith('.gz') else open(p)) as f:
        return json.load(f)

def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()

def sha(b):
    return hashlib.sha256(b).hexdigest()

def pin(p):
    b = Path(p).read_bytes()
    return {'path': str(p), 'bytes': len(b), 'sha256': sha(b)}

def ref(p, pointer, x):
    b = canonical(x)
    return {'manifest': pins[str(p)], 'json_pointer': pointer,
            'canonical_bytes': len(b), 'canonical_sha256': sha(b),
            'canonical_encoding': 'UTF8 JSON ensure_ascii=False sort_keys=True separators=(comma,colon)',
            'full_record_preserved': True}

def write(name, x, compressed=False):
    p = BASE / name
    assert not p.exists(), 'Append-only output already exists: ' + str(p)
    b = (json.dumps(x, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()
    p.write_bytes(gzip.compress(b, mtime=0) if compressed else b)
    return p

inputs = [INV, PAS, COR, ROLE, PROP, SRC,
          BASE/'operative-question-views-v4.json',
          BASE/'manual-facet-assessments-000-149-v1.tsv',
          BASE/'manual-facet-assessments-corrections-v2.json',
          BASE/'manual-parent-guard-tests-v1.json',
          BASE/'manual-primary-observations-v1.json',
          BASE/'later-selected-primary-span-delivery-v1.json.gz',
          BASE/'remaining2919-request-source-pairs-v1.json']
pins = {str(p): pin(p) for p in inputs}
inv, passes, correction, roles, proposals = map(read, [INV, PAS, COR, ROLE, PROP])
views = read(BASE/'operative-question-views-v4.json')
obs = read(BASE/'manual-primary-observations-v1.json')
delivery = read(BASE/'later-selected-primary-span-delivery-v1.json.gz')
pairs = read(BASE/'remaining2919-request-source-pairs-v1.json')
parent_tests = read(BASE/'manual-parent-guard-tests-v1.json')['tests']
manual = {}
for line in (BASE/'manual-facet-assessments-000-149-v1.tsv').read_text().splitlines():
    n, statement = line.split('\t', 1)
    manual[int(n)] = {'receiver_assessment': statement,
                      'basis': 'hand-authored written necessary-condition or explicit missing-input test',
                      'text_ref': {'manifest': pins[str(BASE/'manual-facet-assessments-000-149-v1.tsv')],
                                   'one_based_line': int(n)+1, 'line_sha256': sha(line.encode())}}
for n, r in enumerate(roles['rows']):
    manual.setdefault(r['facet_index'], {'receiver_assessment': r['receiver_assessment'],
        'precise_missing_producer': r['precise_missing_producer'],
        'falsifier_or_next_exact_test': r['falsifier_or_next_exact_test'],
        'basis': 'hand-authored exact v4 literal-question/full-guard peer assessment',
        'text_ref': ref(ROLE, '/rows/'+str(n), r)})
for n, r in enumerate(read(BASE/'manual-facet-assessments-corrections-v2.json')['rows']):
    manual[r['facet_index']] = {'receiver_assessment': r['assessment'],
        'basis': 'append-only qualification consuming newly supplied native/C5/Sym2/MHS inputs',
        'text_ref': ref(BASE/'manual-facet-assessments-corrections-v2.json', '/rows/'+str(n), r)}
assert set(manual) == set(range(222))

view_by_binding = {}
for vi, v in enumerate(views):
    for bi, b in enumerate(v['bindings']):
        view_by_binding[b['ordinal']] = (vi, bi, v, b)
assert set(view_by_binding) == set(range(642))
existing = {}
for ci, cl in enumerate(correction['classes']):
    for bi, b in enumerate(cl['bindings']):
        existing[b['binding_ordinal']] = ref(COR, f'/classes/{ci}/bindings/{bi}', b)
assert len(existing) == 14
parent_by_id = {q['commitment_id']: (n, q) for n, q in enumerate(inv['questions'])}
assert set(parent_by_id) == set(parent_tests)
proposal_by_id = {r['request_id']: (n, r) for n, r in enumerate(proposals['proposals'])}

def akey(a):
    return (a.get('path'), a.get('archive_member'), a.get('start_line'), a.get('end_line'), a.get('sha256'))
delivered = {akey(a['original_anchor']): (n, a) for n, a in enumerate(delivery['anchors'])}
observation_by_index = {a['anchor_index']: (n, a) for n, a in enumerate(obs['observations'])}
assert len(delivered) == len(observation_by_index) == 28
primary_reads = []
for n, a in enumerate(delivery['anchors']):
    oi, observation = observation_by_index[a['anchor_index']]
    actual = Path(a['original_anchor']['path']).read_bytes()
    assert sha(actual) == a['original_anchor']['sha256'] == a['physical_pin']['sha256']
    lines = actual.decode().splitlines()
    lo, hi = a['original_anchor']['start_line'], a['original_anchor']['end_line']
    assert 1 <= lo <= hi <= len(lines)
    assert '\n'.join(lines[lo-1:hi]).rstrip('\n') == a['text'].rstrip('\n')
    primary_reads.append({'anchor_index': a['anchor_index'],
        'exact_primary_span_ref': ref(BASE/'later-selected-primary-span-delivery-v1.json.gz', f'/anchors/{n}', a),
        'primary_file': a['physical_pin'], 'literal_anchor': a['original_anchor'],
        'operative_premise_observation_ref': ref(BASE/'manual-primary-observations-v1.json', f'/observations/{oi}', observation),
        'reading_status': 'genuine_primary_operative_premises_read',
        'full_source_theorem_independently_certified': False,
        'receiver_applicability_inferred': False})
read_path = write('later-selected-primary-reading-index-v1.json', {
    'schema': 'theory373.later-selected-primary-reading.v1',
    'reading_scope': obs['reading_scope'], 'automatic_promotions': 0,
    'spans': primary_reads, 'unavailable': [], 'mirror_mutations': 0})
pins[str(read_path)] = pin(read_path)

pair_qualifications = []
pairs_by_request = {}
for n, p in enumerate(pairs):
    anchor_reads = []
    for a in p['missing_anchors']:
        ai, delivered_a = delivered[akey(a)]
        anchor_reads.append({'literal_proposed_anchor': a,
            'reading_index_ref': ref(read_path, f'/spans/{ai}', primary_reads[ai]),
            'status': 'primary_operative_premises_read; proposed_receiver_applicability_not_established'})
    pi, proposal = proposal_by_id[p['request_id']]
    row = {'pair_ordinal': n, 'request_id': p['request_id'],
        'physical_ordinal': p['physical_ordinal'], 'mechanism_id': p['mechanism_id'],
        'exact_missing_pair_ref': ref(BASE/'remaining2919-request-source-pairs-v1.json', f'/{n}', p),
        'source_record_ref': {'manifest': pins[str(SRC)], 'json_pointer': p['source_record_ref']['json_pointer']},
        'actual_post_feedback_request_proposals_ref': ref(PROP, f'/proposals/{pi}', proposal),
        'anchor_reads': anchor_reads,
        'qualification': 'The proposal is exposed and its named primary operative span is read; this does not assert applicability or promotion to this request. Imported proofs and unseen primary context remain unverified.',
        'native_producer_inferred': False, 'automatic_promotions': 0}
    pair_qualifications.append(row)
    pairs_by_request.setdefault(p['request_id'], []).append(n)
assert len(pair_qualifications) == 2919
pair_path = write('all2919-postfeedback-request-source-qualifications-v1.json.gz', {
    'schema': 'theory373.exact-later-selected-request-source-qualifications.v1',
    'rows': pair_qualifications, 'automatic_promotions': 0,
    'not_independent_math_families': True,
    'claim_boundary': '2919 distinct request-source exposures refer to28 primary spans. Reading is span-scoped and no candidate applicability is automatic.'}, True)
pins[str(pair_path)] = pin(pair_path)

supplement = []
complete_index = []
for n, incidence in enumerate(inv['incidences']):
    vi, bi, view, b = view_by_binding[n]
    original = incidence['original_operative_row']
    parent = original['commitment_id']
    assert parent == b['parent'] and original['facet_id'] == view['facet_id'] == b['facet']
    assert passes[n]['binding_ordinal'] == n
    qi, question = parent_by_id[parent]
    index = {'binding_ordinal': n, 'commitment_id': parent, 'facet_id': view['facet_id'],
        'full_original_binding_ref': ref(INV, f'/incidences/{n}', incidence),
        'full_current_context_and_guards_ref': ref(INV, f'/incidences/{n}/current_context', incidence['current_context']),
        'full_original_guard_ref': ref(INV, f'/incidences/{n}/original_operative_row/guards', original['guards']),
        'all_full_historical_occurrences_ref': ref(INV, f'/incidences/{n}/complete_context_occurrences', incidence['complete_context_occurrences']),
        'literal_parent_question_record_ref': ref(INV, f'/questions/{qi}', question),
        'exact_recovered_literal_question_view_ref': ref(BASE/'operative-question-views-v4.json', f'/{vi}', view),
        'full_binding_question_operand_and_guards_ref': ref(BASE/'operative-question-views-v4.json', f'/{vi}/bindings/{bi}', b),
        'original_registered_mathematical_role_refs': view['original_registered_mathematical_roles'],
        'automatic_promotions': 0, 'original_completion_inferred': False}
    if n in existing:
        index.update({'substantive_assessment_origin': 'sealed_review_integral14', 'substantive_assessment_ref': existing[n]})
        complete_index.append(index)
        continue
    assessment = manual[view['facet_index']]
    operative_exact = {'literal_math_question': view['literal_math_question'],
        'binding_current_guards': b['guards'], 'binding_current_operand': b['operand'],
        'original_full_guards': original['guards'], 'original_full_operand': original['remaining_operand']}
    # These contracts are pinned exactly. No source proximity classifier supplies applicability.
    cards = []
    for si, source in enumerate(passes[n]['new_source_pass']):
        cards.append({'physical_ordinal': source['physical_ordinal'], 'mechanism_id': source['mechanism_id'],
            'exact_literal_contract_operation_guards_anchors_ref': ref(PAS, f'/{n}/new_source_pass/{si}', source),
            'literal_source_operation': source['actual_source_operation'],
            'all_literal_source_guards': source['all_literal_source_guards'],
            'literal_primary_anchors': source['exact_source_anchors'],
            'qualification': 'Source-card contract preserved for this exact binding. It is an exposed proposal, not a proof of applicability; the written necessary-condition assessment below uses no unverified imported source theorem.',
            'source_theorem_imported': False, 'source_card_only_applicability_inferred': False})
    request = 'binding.'+str(n)
    exact_pair_refs = [{'manifest': pins[str(pair_path)], 'json_pointer': '/rows/'+str(pi),
        'canonical_sha256': sha(canonical(pair_qualifications[pi]))} for pi in pairs_by_request.get(request, [])]
    row = {**index, 'facet_index': view['facet_index'],
        'literal_mathematical_question': view['literal_math_question'],
        'complete_question_current_operand_current_and_original_guards': operative_exact,
        'complete_question_guard_payload_sha256': sha(canonical(operative_exact)),
        'receiver_local_mathematical_assessment': assessment,
        'contextual_distinct_parent_guard_test': parent_tests[parent],
        'contextual_parent_guard_test_ref': ref(BASE/'manual-parent-guard-tests-v1.json', '/tests/'+parent, parent_tests[parent]),
        'same_guard_family_inferred_from_parent_or_keyword': False,
        'literal_source_contracts_and_exposure_qualification': cards,
        'later_selected_exact_request_source_qualifications': exact_pair_refs,
        'guard_disposition': 'Only the expressly stated necessary-condition test or named missing input is assessed. Every complete bound, coefficient, domain, branch, orientation, grading, variance, effectivity and realization guard remains operative; an unspecified value is not passed or used as wildcard.',
        'mathematical_authority': 'advisory written bounded compatibility/obstruction or named missing-producer argument; independent source premise readings remain explicitly scoped',
        'disposition': 'substantive bounded corrective pass; original endpoint and broader completion remain pending',
        'source_contracts_promoted': 0, 'native_ports': 0, 'broad_parent_closed': False,
        'root_adjudication_required': True,
        'mathematical_family_note': 'One facet lemma is reused with this exact parent/context; these rows are not628 independent mathematical families or training samples.'}
    si = len(supplement)
    supplement.append(row)
    index.update({'substantive_assessment_origin': 'new_append_only_corrective_supplement',
                  'substantive_assessment_row': si})
    complete_index.append(index)
assert len(supplement) == 628 and len(complete_index) == 642
sup_path = write('all628-exact-binding-corrective-assessments-v1.json.gz', {
    'schema': 'theory373.remaining628.exact-question-full-guard-mathematical-supplement.v1',
    'input_pins': list(pins.values()), 'rows': supplement,
    'grouping_rule': 'No binding is dropped or grouped. A hand-authored facet lemma and an explicit parent guard test are reused under the pinned exact full question/context; distinct guards/operands remain separate.',
    'automatic_promotions': 0, 'original_completions': 0, 'native_ports': 0,
    'authority': 'Append-only advisory mathematics; root alone adjudicates.'}, True)
pins[str(sup_path)] = pin(sup_path)
for index in complete_index:
    if 'substantive_assessment_row' in index:
        si = index.pop('substantive_assessment_row')
        index['substantive_assessment_ref'] = ref(sup_path, f'/rows/{si}', supplement[si])
index_path = write('all642-substantive-correction-crosswalk-v1.json', {
    'schema': 'theory373.all642.explicit-substantive-correction-crosswalk.v1',
    'rows': complete_index, 'prior_substantive14': sorted(existing),
    'new_supplement628': sorted(set(range(642))-set(existing)),
    'automatic_promotions': 0, 'original_completions': 0,
    'claim_boundary': 'Coverage routes to explicit bounded mathematical assessments; it is not native endpoint completion or642 independent results.'})
print(json.dumps({'outputs': [pin(read_path), pin(pair_path), pin(sup_path), pin(index_path)],
    'remaining_bindings': len(supplement), 'exact_later_pairs': len(pair_qualifications),
    'primary_spans': len(primary_reads), 'distinct_literal_facets': len(manual),
    'original_completions': 0, 'automatic_promotions': 0}, indent=2))
