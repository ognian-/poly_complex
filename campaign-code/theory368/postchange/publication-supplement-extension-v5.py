#!/usr/bin/env python3
"""Inactive data-only extension for an UNPUBLISHED Theory368 publication plan.

No filesystem writes, Source imports, native constructors, theorem promotion or
CLI apply are provided. Root supplies an already built base plan and explicitly
pinned source packet, descriptor, root adjudication and closed-owner receipt.
Synthetic engineering fixtures are not source or mathematical evidence.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re

COLS = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
FINAL = 'atlas-deltas/theory368/atlas/manifest.json'
PRIMARY = 'atlas-deltas/theory368/atlas/primary-manifest-v1.json'
SUPPLEMENT = 'theory368-source-reopening-supplement-v2.json'
SUCCESSOR = 'theory368-source-reopening-successor-extension-v2.json'
PAPERS = {'2609.22898', '2609.34822', '2609.29967'}
GUARD_KEYS = {'coefficient', 'domain', 'branch', 'orientation', 'grading',
              'variance', 'effectivity', 'functoriality', 'native_realization'}
AUTHORITIES = {'candidate', 'source-scoped', 'computational',
               'independently-reconstructed', 'proved-receiver-local'}


def canonical(v):
    return json.dumps(v, sort_keys=True, separators=(',', ':'), ensure_ascii=True)


def digest(v):
    return hashlib.sha256(canonical(v).encode()).hexdigest()


def data(v):
    return (json.dumps(v, indent=2, sort_keys=True, ensure_ascii=True) + '\n').encode()


def byte_pin(path, raw):
    return {'path': path, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}


def require(test, message):
    if not test:
        raise ValueError(message)


def checked_pin(p, read_bytes):
    require(isinstance(p, dict) and isinstance(p.get('path'), str), 'Missing exact artifact pin')
    require(re.fullmatch(r'[0-9a-f]{64}', p.get('sha256', '')) is not None, 'Invalid SHA256')
    raw = read_bytes(p['path'])
    require(isinstance(raw, bytes), 'Pin reader must return bytes')
    require(hashlib.sha256(raw).hexdigest() == p['sha256'], 'Changed artifact: ' + p['path'])
    if 'bytes' in p:
        require(len(raw) == p['bytes'], 'Changed artifact size: ' + p['path'])
    return raw


def checked_object(obj, p, read_bytes):
    require(json.loads(checked_pin(p, read_bytes)) == obj, 'Supplied object differs from its actual pin')


def nonempty(s):
    return isinstance(s, str) and bool(s.strip())


def pin_records(value):
    if isinstance(value, dict):
        if isinstance(value.get('path'), str) and re.fullmatch(r'[0-9a-f]{64}', value.get('sha256', '')):
            yield value
        for child in value.values():
            yield from pin_records(child)
    elif isinstance(value, list):
        for child in value:
            yield from pin_records(child)


def validate_descriptor(descriptor, descriptor_pin, root_review, root_review_pin,
                        closed_owners, closed_owners_pin, context, inherited_cards, read_bytes):
    """Read-only fail-stop validation. A template cannot pass this gate."""
    require(descriptor.get('schema') == 'Theory368SourceReopeningDescriptor-v2', 'Wrong descriptor schema')
    require(descriptor.get('inactive_template') is False, 'Inactive template cannot publish')
    require(root_review.get('schema') == 'Theory368SupplementRootAdjudication-v2', 'Missing explicit root supplement review')
    require(root_review.get('adjudicated_by') == 'root', 'Supplement is not root-adjudicated')
    require(root_review.get('automatic_promotions') == 0, 'Automatic promotion forbidden')
    require(root_review.get('admission_kind') == 'pending-questions-and-bounded-receiver-local-results-only', 'Unscoped scientific promotion is outside this supplement')
    require(root_review.get('descriptor') == descriptor_pin, 'Root review does not bind the exact descriptor')
    require(root_review.get('source_packet') == descriptor.get('source_packet'), 'Root review does not bind the source packet')
    require(root_review.get('closed_owners_receipt') == closed_owners_pin, 'Root review does not bind closed owners')
    require(closed_owners.get('schema') == 'Theory368RootClosedSourceOwners-v1', 'Missing closed-owner receipt')
    require(closed_owners.get('attested_by') == 'root' and closed_owners.get('active_source_owner_count') == 0,
            'Root must attest all Source owners are closed before extension')
    expected = closed_owners.get('expected_source_owner_ids')
    closed = closed_owners.get('closed_source_owner_ids')
    require(isinstance(expected, list) and isinstance(closed, list) and len(expected) == len(set(expected)), 'Missing complete owner inventory')
    require(len(closed) == len(set(closed)) and set(expected) == set(closed) and closed_owners.get('all_expected_owners_closed') is True,
            'A Source owner remains open or is unaccounted for')
    for obj, p in [(descriptor, descriptor_pin), (root_review, root_review_pin), (closed_owners, closed_owners_pin)]:
        checked_object(obj, p, read_bytes)
    checked_pin(descriptor['source_packet'], read_bytes)
    questions = descriptor.get('questions')
    require(isinstance(questions, list) and 1 <= len(questions) <= 4, 'Supplement requires one to four accepted questions')
    require(sum(q.get('origin_kind') == 'source-reopening' for q in questions) <= 3, 'At most three corpus-reopening directions allowed; a fourth is receiver-local')
    ids = [q.get('id') for q in questions]
    require(len(set(ids)) == len(ids) and all(isinstance(i, str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9-]*', i) for i in ids), 'Invalid or duplicate question ids')
    require(root_review.get('accepted_question_ids') == ids, 'Accepted question list/order differs')
    require(root_review.get('accepted_question_digests') == {q['id']: digest(q) for q in questions}, 'Root has not reviewed exact question payloads')
    parents = {r['commitment_id']: r for r in context['rows']}
    require(len(parents) == 63, 'Complete base63 parent context is required')
    source_cards = descriptor.get('source_cards')
    require(isinstance(source_cards, list) and 0 <= len(source_cards) <= 3, 'At most three new pinned source cards allowed')
    cards = {c.get('id'): c for c in source_cards}
    require(len(cards) == len(source_cards), 'Duplicate source card id')
    paper_ids = [re.sub(r'v[0-9]+$', '', c.get('paper_id', '')) for c in source_cards]
    require(len(set(paper_ids)) == len(paper_ids), 'Count each primary paper once; retain its multi-file pins inside the card')
    old_cards = {c['id']: c for c in inherited_cards}
    require(not (set(old_cards) & set(cards)), 'Inherited/new source card id collision')
    available_cards = {**old_cards, **cards}
    for card in source_cards:
        require(re.sub(r'v[0-9]+$', '', card.get('paper_id', '')) in PAPERS and nonempty(card.get('id')), 'Unexpected reopening source')
        require(card.get('input_sort') == 'SourceCard' and all(nonempty(card.get(k)) for k in ['name', 'title', 'text']), 'Source card must satisfy the current external-card/index schema')
        require(card.get('semantic_executable') is False and card.get('executable') is False and
                type(card.get('automatic_promotions')) is int and card['automatic_promotions'] == 0,
                'A source card cannot execute or promote; current retrieval requires integer zero')
        require(nonempty(card.get('receiver_adapter_obligation')) and card.get('guards'), 'Missing source hypotheses/adapter guards')
        require(card.get('authority') == 'source-scoped-candidate', 'Source theorem cannot be cast as a receiver theorem')
        checked_pin(card['source_ref'], read_bytes)
        require(isinstance(card.get('selected_passages'), list) and card['selected_passages'], 'Exact selected passage pins required')
        for passage in card['selected_passages']:
            checked_pin(passage, read_bytes)
        for pinned in pin_records(card):
            checked_pin(pinned, read_bytes)
    used_cards = set()
    binding_count = 0
    local_results = {}
    for q in questions:
        require(q.get('origin_kind') in {'source-reopening', 'receiver-local-reopening'}, 'Missing reopening origin kind')
        require(q.get('authority_class') == 'pending-research-question', 'Question must remain pending')
        require(q.get('automatic_promotions') == 0 and q.get('semantic_executable') is False and q.get('executor') is None, 'New executor/promotion forbidden')
        require(q.get('source_theorem_imported') is False and q.get('full_parent_closed') is False and q.get('new_native_ports') == 0, 'Source casting/native port/parent closure forbidden')
        for key in ['question', 'title', 'receiver', 'completion_test', 'falsifier', 'remaining_operand', 'family_id']:
            require(nonempty(q.get(key)), 'Missing question field: ' + key)
        require(isinstance(q.get('typed_inputs'), list) and q['typed_inputs'] and all(nonempty(x) for x in q['typed_inputs']) and nonempty(q.get('output_obligation')), 'Missing typed receiver schema')
        require(isinstance(q.get('guards'), dict) and GUARD_KEYS <= set(q['guards']) and all(nonempty(x) for x in q['guards'].values()), 'Missing explicit receiver guards; irrelevant guards need a reason')
        source_ids = q.get('source_card_ids', [])
        require(source_ids and all(s in available_cards for s in source_ids), 'Unknown source card/foundation')
        if q['origin_kind'] == 'source-reopening':
            require(any(s in cards for s in source_ids), 'A corpus reopening needs a new primary source card')
        used_cards.update(source_ids)
        require(isinstance(q.get('bounded_evidence'), list) and q['bounded_evidence'], 'Missing bounded evidence')
        for ev in q['bounded_evidence']:
            require(ev.get('authority_class') in AUTHORITIES and nonempty(ev.get('bounded_conclusion')) and nonempty(ev.get('receiver_scope')) and ev.get('guards'), 'Evidence authority/scope/guards missing')
            require(ev.get('native_input_inferred') is False and ev.get('source_theorem_imported') is False, 'Probe cannot imply a native realization/source theorem import')
            checked_pin(ev['pin'], read_bytes)
        local = q.get('scoped_local_result')
        if local is not None:
            require(isinstance(local, dict), 'Malformed scoped local result')
            require(local.get('authority_class') in {'computational', 'independently-reconstructed', 'proved-receiver-local'}, 'Unscoped/formal/source authority is not admitted here')
            for key in ['id', 'title', 'statement', 'receiver_scope', 'output_sort', 'debt', 'family_id']:
                require(nonempty(local.get(key)), 'Missing scoped local result field: ' + key)
            require(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9-]*', local['id']) is not None and local['id'] not in local_results, 'Invalid/duplicate local result id')
            require(local['family_id'] == q['family_id'], 'Companion result must retain its primary family')
            require(isinstance(local.get('typed_inputs'), list) and local['typed_inputs'] and all(nonempty(x) for x in local['typed_inputs']), 'Missing scoped result typed inputs')
            require(isinstance(local.get('guards'), dict) and GUARD_KEYS <= set(local['guards']) and all(nonempty(x) for x in local['guards'].values()), 'Missing scoped result guards')
            require(isinstance(local.get('nonclaims'), list) and local['nonclaims'] and all(nonempty(x) for x in local['nonclaims']), 'Missing scoped result nonclaims')
            require(local.get('automatic_promotions') == 0 and local.get('semantic_executable') is False and local.get('executor') is None and local.get('new_native_ports') == 0,
                    'Local result cannot create an executor/native port')
            require(local.get('source_theorem_imported') is False and local.get('full_parent_closed') is False, 'Local result cannot cast a source theorem or close a parent')
            checked_pin(local['proof'], read_bytes)
            require(isinstance(local.get('additional_evidence'), list), 'Local result additional evidence must be explicit')
            for evidence in local['additional_evidence']:
                checked_pin(evidence, read_bytes)
            local_results[local['id']] = digest(local)
        bindings = q.get('parent_bindings')
        require(isinstance(bindings, list) and bindings, 'Question needs actual persistent parent bindings')
        parent_ids = [b.get('commitment_id') for b in bindings]
        require(len(parent_ids) == len(set(parent_ids)), 'Duplicate parent binding')
        for b in bindings:
            require(b.get('commitment_id') in parents, 'Unregistered parent')
            p = parents[b['commitment_id']]
            require(b.get('original_parent') == p['original_parent'] and b.get('original_question') == p['question'] and b.get('original_completion_test') == p['completion_test'], 'Parent text/completion/actual evidence binding changed')
            require(nonempty(b.get('receiver_interpretation')) and nonempty(b.get('next_probe')) and b.get('parent_closed') is False, 'Missing persistent receiver pass/reopening obligation')
        binding_count += len(bindings)
    require(used_cards & set(cards) == set(cards), 'Unbound new source card is outside the accepted supplement')
    require(root_review.get('accepted_local_result_digests') == local_results, 'Root has not separately adjudicated the exact scoped local results')
    return {'questions': len(questions), 'source_cards': len(cards), 'parent_bindings': binding_count,
            'scoped_local_results': len(local_results), 'automatic_promotions': 0,
            'new_native_ports': 0, 'new_base_scientific_components': 0}


def extend_unpublished_plan(base_out, base_report, current, base_target, descriptor,
                            descriptor_pin, root_review, root_review_pin, closed_owners,
                            closed_owners_pin, read_bytes, path_exists):
    """Return combined bytes/target; root preflights and installs only after this.

    The base serializer must have run in full-data-only mode. Both callbacks are
    read-only. This function cannot publish to disk, and rejects an already
    installed literal final manifest instead of rewriting history.
    """
    require(current.get('atlas') == FINAL and FINAL in base_out, 'Wrong literal final atlas path')
    require(not path_exists(FINAL), 'Literal final manifest already installed; do not rewrite it')
    require(base_report.get('authoritative_publication') is False and base_report.get('global_writes') == 0, 'Base must be an unpublished data-only plan')
    require(base_report.get('science') == 44 and base_report.get('questions') == 63 and base_report.get('written_contracts') == 76, 'Wrong base science/question/contract inventory')
    require(len(base_out) == 65, 'Unexpected base artifact inventory; root must review a serializer migration')
    require(base_out.get('theory368-question-context-v1-primary.json') == base_out['theory368-question-context-v1.json'],
            'Missing or unequal prebuilt immutable primary question context')
    context = json.loads(base_out['theory368-question-context-v1.json'])
    inherited_cards = json.loads(base_out['theory368-external-sourcecards-v1.json'])['cards']
    counts = validate_descriptor(descriptor, descriptor_pin, root_review, root_review_pin,
                                 closed_owners, closed_owners_pin, context, inherited_cards, read_bytes)
    base_manifest = json.loads(base_out[FINAL])
    require(base_manifest['target_semantic_digest'] == digest(base_target), 'Wrong base target digest')
    require(all(base_manifest['collections'][c]['target_length'] == len(base_target[c]) for c in COLS), 'Wrong base collection lengths')
    base_spec = json.loads(base_out['theory368-publication-spec.json'])
    require(sum(not c['slug'].startswith('question-') for c in base_spec['components']) == 44, 'Frozen science count changed')
    out = dict(base_out)
    out[PRIMARY] = out.pop(FINAL)
    def pin_output(p): return byte_pin(p, out[p])
    def stage(p):
        stem, suffix = p.rsplit('.', 1)
        primary = stem + '-primary.' + suffix
        if primary in out:
            require(p == 'theory368-question-context-v1.json' and out[primary] == out[p],
                    'Duplicate or unequal staged primary path')
        else:
            out[primary] = out[p]
        return pin_output(primary)
    primary_question = stage('theory368-question-context-v1.json')
    primary_source = stage('theory368-source-context-manifest-v1.json')
    primary_cards = stage('theory368-external-sourcecards-v1.json')
    primary_publication = stage('theory368-publication.json')
    supplement = {'schema': 'Theory368RootSourceReopeningSupplement-v2', 'adjudicated_by': 'root',
        'automatic_promotions': 0, 'descriptor': descriptor_pin, 'source_packet': descriptor['source_packet'],
        'root_review': root_review_pin, 'closed_source_owners': closed_owners_pin,
        'questions': copy.deepcopy(descriptor['questions']), 'source_cards': copy.deepcopy(descriptor['source_cards']),
        'counts': counts, 'authority': 'Pending questions and separately bounded probe evidence only; frozen44 science unchanged.',
        'new_base_scientific_components': 0, 'supplemental_scoped_local_results': counts['scoped_local_results'],
        'new_written_contracts': 0, 'new_native_ports': 0, 'work': 41896}
    out[SUPPLEMENT] = data(supplement)
    supplement_pin = pin_output(SUPPLEMENT)
    successor = {'schema': 'Theory368RootSourceReopeningSuccessorExtension-v2', 'adjudicated_by': 'root',
        'automatic_promotions': 0, 'complete_primary_context': primary_question, 'supplement': supplement_pin,
        'root_review': root_review_pin, 'questions': copy.deepcopy(descriptor['questions']),
        'facet_count': counts['questions'], 'new_parent_bindings': counts['parent_bindings'],
        'all_broader_parents_pending': True, 'preserves_primary_804_plus_183_contexts': True,
        'integration_requirement': 'Apply extend_successor_questions to the complete unfrozen successor before root coverage/closure; this extension alone is not a closure receipt.'}
    out[SUCCESSOR] = data(successor)
    context.update(primary_context=primary_question, source_reopening_supplement=supplement_pin,
                   source_reopening_questions=copy.deepcopy(descriptor['questions']),
                   successor_extension=pin_output(SUCCESSOR))
    context['primary_counts'] = copy.deepcopy(context['counts'])
    context['counts'] = {**context['counts'], 'source_reopening_questions': counts['questions'],
        'source_reopening_parent_bindings': counts['parent_bindings'],
        'new_facets': context['counts']['new_facets'] + counts['questions'],
        'new_facet_parent_bindings': context['counts']['new_facet_parent_bindings'] + counts['parent_bindings'],
        'total_contexts': context['counts']['total_contexts'] + counts['parent_bindings']}
    out['theory368-question-context-v1.json'] = data(context)
    source = json.loads(base_out['theory368-source-context-manifest-v1.json'])
    source.update(primary_source_context=primary_source, source_reopening_supplement=supplement_pin,
        source_reopening_primaries=[{'id': c['id'], 'paper_id': c['paper_id'], 'primary': c['source_ref'],
            'passages': c['selected_passages'], 'guards': c['guards'], 'authority': c['authority'],
            'receiver_adapter_obligation': c['receiver_adapter_obligation']} for c in descriptor['source_cards']],
        source_reopening_primary_count=counts['source_cards'],
        total_theory368_primary_count=source.get('fresh_primary_count', 17) + counts['source_cards'])
    def append_unique_pins(prefix, additions):
        seen = {(p['path'], p['sha256']) for p in prefix}
        rows = copy.deepcopy(prefix)
        for p in additions:
            if (p['path'], p['sha256']) not in seen:
                rows.append(copy.deepcopy(p)); seen.add((p['path'], p['sha256']))
        return rows
    selected = [p for c in descriptor['source_cards'] for p in
        [c['source_ref']] + c.get('additional_primary_pins', []) + c['selected_passages']]
    source['selected_sources'] = append_unique_pins(source['selected_sources'], selected)
    source['selected_source_documents'] = append_unique_pins(source['selected_source_documents'], [descriptor['source_packet']])
    source['current_selected_source_entries'] = len(source['selected_sources'])
    out['theory368-source-context-manifest-v1.json'] = data(source)
    cards = json.loads(base_out['theory368-external-sourcecards-v1.json'])
    require(len(cards['cards']) == 35, 'Wrong primary card inventory')
    require(not ({c['id'] for c in cards['cards']} & {c['id'] for c in descriptor['source_cards']}), 'Source card id collision')
    require(not ({(c.get('source_ref', {}).get('path'), c.get('source_ref', {}).get('sha256')) for c in cards['cards']} &
                 {(c['source_ref']['path'], c['source_ref']['sha256']) for c in descriptor['source_cards']}), 'Existing physical source must not be counted as new')
    primary_card_counts = {k: cards[k] for k in ['card_count', 'fresh_primary_cards', 'new_cards'] if k in cards}
    cards.update(primary_card_inventory=primary_cards, primary_counts=primary_card_counts,
                 source_reopening_supplement=supplement_pin,
                 cards=cards['cards'] + copy.deepcopy(descriptor['source_cards']),
                 card_count=35 + counts['source_cards'], source_reopening_cards=counts['source_cards'],
                 new_cards=20 + counts['source_cards'], fresh_primary_cards=17 + counts['source_cards'])
    out['theory368-external-sourcecards-v1.json'] = data(cards)
    new = {c: [] for c in COLS}
    ids = {r['id'] for r in base_target['nodes']}
    for q in descriptor['questions']:
        slug = 'source-reopening-' + q['id']; rid = 't368-' + slug
        guards = [k + ': ' + v for k, v in sorted(q['guards'].items())]
        new['nodes'].append({'id': rid, 'name': q['title'], 'rank': 1, 'lineage': 'theory368',
            'carrier': SUPPLEMENT, 'evidence': supplement_pin, 'status': 'pending source-reopening question',
            'authority_class': 'pending-research-question', 'semantic_executable': False, 'executor': None,
            'automatic_promotions': 0, 'question': q['question'], 'receiver': q['receiver'],
            'typed_inputs': q['typed_inputs'], 'output_obligation': q['output_obligation'],
            'guards': guards, 'completion_test': q['completion_test'], 'falsifier': q['falsifier'],
            'source_card_ids': q['source_card_ids'], 'bounded_evidence': q['bounded_evidence'],
            'family_id': q['family_id'], 'root_review': root_review_pin, 'full_parent_closed': False})
        for b in q['parent_bindings']:
            pid = 't368-question-' + b['commitment_id']
            require(pid in ids, 'Missing actual current question node: ' + pid)
            new['edges'].append({'id': 't368-e-' + slug + '-parent-' + b['commitment_id'],
                'source': pid, 'target': rid, 'kind': 'guarded-source-reopening-question',
                'evidence': supplement_pin, 'guards': guards, 'parent_binding': b,
                'authority_class': 'pending-research-question', 'semantic_executable': False,
                'source_theorem_imported': False, 'automatic_promotions': 0})
        new['proof_routes'].append({'id': 'T368-ROUTE-' + slug, 'carrier': SUPPLEMENT,
            'evidence': supplement_pin, 'additional_evidence': q['bounded_evidence'],
            'status': 'question/probe provenance route; no new construction asserted',
            'authority_class': 'guarded-proposal', 'construction_defined': False,
            'root_review': root_review_pin, 'automatic_promotions': 0})
        new['residual_signatures'].append({'id': 'T368-RESIDUAL-' + slug, 'carrier': rid,
            'observer': q['receiver'], 'kernel': q['remaining_operand'], 'status': 'open',
            'guards': guards, 'falsifier': q['falsifier'], 'parent_bindings': q['parent_bindings'],
            'source_card_ids': q['source_card_ids'], 'automatic_promotions': 0})
        local = q.get('scoped_local_result')
        if local is not None:
            local_slug = 'supplement-local-' + local['id']; local_id = 't368-' + local_slug
            local_guards = [k + ': ' + v for k, v in sorted(local['guards'].items())]
            new['nodes'].append({'id': local_id, 'name': local['title'], 'rank': 1,
                'lineage': 'theory368', 'carrier': local['proof']['path'], 'evidence': local['proof'],
                'status': 'root-adjudicated scoped local result', 'authority_class': local['authority_class'],
                'statement': local['statement'], 'receiver_scope': local['receiver_scope'],
                'typed_inputs': local['typed_inputs'], 'output_sort': local['output_sort'],
                'guards': local_guards, 'nonclaims': local['nonclaims'], 'family_id': local['family_id'],
                'additional_evidence': local['additional_evidence'], 'root_review': root_review_pin,
                'source_theorem_imported': False, 'full_parent_closed': False,
                'semantic_executable': False, 'executor': None, 'automatic_promotions': 0})
            new['edges'].append({'id': 't368-e-' + local_slug + '-question', 'source': local_id,
                'target': rid, 'kind': 'bounded-local-result-for-open-question', 'evidence': local['proof'],
                'guards': local_guards, 'authority_class': local['authority_class'], 'automatic_promotions': 0})
            new['proof_routes'].append({'id': 'T368-ROUTE-' + local_slug, 'carrier': local['proof']['path'],
                'evidence': local['proof'], 'additional_evidence': local['additional_evidence'],
                'authority_class': local['authority_class'], 'receiver_scope': local['receiver_scope'],
                'guards': local_guards, 'nonclaims': local['nonclaims'], 'root_review': root_review_pin,
                'semantic_executable': False, 'automatic_promotions': 0})
            new['residual_signatures'].append({'id': 'T368-RESIDUAL-' + local_slug, 'carrier': local_id,
                'observer': local['receiver_scope'], 'kernel': local['debt'], 'status': 'open',
                'guards': local_guards, 'nonclaims': local['nonclaims'], 'parent_question': rid,
                'full_parent_closed': False, 'automatic_promotions': 0})
    for c in COLS:
        require(len({r['id'] for r in base_target[c] + new[c]}) == len(base_target[c]) + len(new[c]), 'Atlas id collision: ' + c)
    ep = 'evidence/Theory368-work-41896-v1.json'
    wp = 'work-41896.md'
    out[ep] = data({'schema': 'Theory368SourceReopeningRecoveryEvidence-v1', 'work': 41896,
        'supplement': supplement_pin, 'successor_extension': pin_output(SUCCESSOR),
        'question_ids': [q['id'] for q in descriptor['questions']], 'root_review': root_review_pin,
        'authority': 'One recovery group; bounded probes retain individual authority, not independent training families.',
        'family_ids': list(dict.fromkeys(q['family_id'] for q in descriptor['questions'])),
        'automatic_promotions': 0})
    out[wp] = ('# Work 41896 — Guarded source-reopening questions\n\n'
        'Root accepted these pending questions and their separately bounded probe evidence. '
        'The frozen 44 scientific components and broader parent questions retain their existing status.\n\n'
        '[Supplement](' + SUPPLEMENT + '). [Evidence](' + ep + '). '
        '[Complete successor extension](' + SUCCESSOR + ').\n\n' +
        '\n'.join('- ' + q['title'] + ': ' + q['question'] for q in descriptor['questions']) + '\n').encode()
    overlay = {k: copy.deepcopy(v) for k, v in base_target.items() if k not in COLS}
    phase = copy.deepcopy(overlay['phase_grouped_work_records'])
    require(phase['last'] == 41895 and phase['count'] == 24, 'Unexpected base recovery groups')
    phase['last'] = 41896; phase['count'] = 25
    phase['records'].append({'work': 41896, **pin_output(wp), 'evidence': pin_output(ep)})
    primary_new = copy.deepcopy(overlay['new_counts'])
    overlay.update(parent=PRIMARY, work=41896, phase_grouped_work_records=phase,
        question_context='theory368-question-context-v1.json',
        primary_new_counts=primary_new, source_reopening_supplement=supplement_pin,
        source_reopening_counts={c: len(new[c]) for c in COLS},
        new_counts={c: primary_new[c] + len(new[c]) for c in COLS},
        global_counts={c: len(base_target[c]) + len(new[c]) for c in COLS},
        global_frontiers=overlay['global_frontiers'] + [r['id'] for r in new['residual_signatures']])
    target = {**overlay, **{c: base_target[c] + new[c] for c in COLS}}
    ds = {}; collections = {}
    for c in COLS:
        raw = ''.join(canonical({'collection': c, 'ordinal': len(base_target[c]) + i, 'payload': r}) + '\n' for i, r in enumerate(new[c])).encode()
        p = 'atlas-deltas/theory368/atlas/source-reopening-' + c + '-v1.jsonl'
        out[p] = raw
        ds[c] = {'path': p, 'file_sha256': hashlib.sha256(raw).hexdigest(), 'record_count': len(new[c])}
        collections[c] = {'parent_length': len(base_target[c]), 'delta_length': len(new[c]),
            'target_length': len(target[c]), 'target_collection_digest': digest(target[c])}
    out[FINAL] = data({'format_version': 2, 'parent_manifest': PRIMARY,
        'parent_manifest_sha256': pin_output(PRIMARY)['sha256'], 'parent_semantic_digest': digest(base_target),
        'top_level_overlay': overlay, 'deltas': ds, 'collections': collections, 'target_semantic_digest': digest(target)})
    publication = json.loads(base_out['theory368-publication.json'])
    publication.update(primary_publication=primary_publication, supplemental_publication=supplement_pin,
        new_counts=overlay['new_counts'], global_counts=overlay['global_counts'],
        source_cards=len(cards['cards']), work_addresses=25,
        source_reopening_questions=counts['questions'], source_reopening_parent_bindings=counts['parent_bindings'],
        persistent_parent_questions=63, total_question_nodes=63 + counts['questions'],
        scientific_components=44, supplemental_scoped_local_results=counts['scoped_local_results'],
        total_scoped_scientific_records=44 + counts['scoped_local_results'], written_contracts=76, new_native_ports=0,
        final_atlas=pin_output(FINAL), target_semantic_digest=digest(target), automatic_promotions=0)
    out['theory368-publication.json'] = data(publication)
    unchanged = [p for p in base_out if p not in {FINAL, 'theory368-publication.json',
        'theory368-question-context-v1.json', 'theory368-source-context-manifest-v1.json', 'theory368-external-sourcecards-v1.json'}]
    require(all(out[p] == base_out[p] for p in unchanged), 'Frozen base artifact changed')
    require(context['rows'] == json.loads(base_out['theory368-question-context-v1.json'])['rows'], 'Base parent rows changed')
    require(cards['cards'][:35] == json.loads(base_out['theory368-external-sourcecards-v1.json'])['cards'], 'Base source prefix changed')
    for p, raw in out.items():
        require(len(raw) < 100_000_000, 'Artifact exceeds conservative 100MB bound: ' + p)
        if path_exists(p):
            require(read_bytes(p) == raw, 'Append-only artifact collision: ' + p)
    report = copy.deepcopy(base_report)
    report.update(status='PASS-root-reviewed-supplement-data-only-plan',
        source_reopening_counts=counts, planned_outputs=len(out), global_counts=overlay['global_counts'],
        planned_new_counts=overlay['new_counts'], target_semantic_digest=digest(target),
        source_cards=len(cards['cards']), work_records=25, last_work=41896,
        total_question_nodes=63 + counts['questions'], contexts=context['counts']['total_contexts'],
        planned_output_pins=[byte_pin(p, raw) for p, raw in out.items()],
        authoritative_publication=False, global_writes=0, Source_owner_instances=0,
        native_constructor_calls=0, explicit_apply_still_required=True,
        complete_successor_integration_still_required=True,
        largest_new_artifact_bytes=max(map(len, out.values())))
    return out, report, copy.deepcopy(current), target


def extend_successor_questions(whole_successor, supplement, supplement_pin):
    """Pure additive helper, called by root BEFORE freezing complete successor.

    The complete scope carries its old804 + primary183 receiver contexts.
    Each exact supplemental parent binding must also append an operative
    current_facet_receiver_interpretations row: the generic inventory reads
    that field, whereas documentary source-reopening facets alone are history.
    All old fields and old current rows remain exact prefixes. Publication,
    actual watch feedback and root coverage/closure remain separate obligations.
    """
    require(supplement.get('adjudicated_by') == 'root' and supplement.get('automatic_promotions') == 0,
            'Unroot-adjudicated successor extension')
    require(supplement.get('schema') == 'Theory368RootSourceReopeningSupplement-v2', 'Wrong successor supplement')
    out = copy.deepcopy(whole_successor)
    qs = out.get('questions', [])
    parents = {q['commitment_id']: q for q in qs}
    require(len(qs) == len(parents) == 63, 'Complete63-parent successor is required')
    require('source_reopening_facets_from_theory368' not in out, 'Do not reapply or rewrite an existing successor extension')
    expected_rows = {cid: [] for cid in parents}
    expected_documentary_rows = {cid: [] for cid in parents}
    bound_pairs = set()
    #Continuity references use UTF8 canonical JSON with ensure_ascii=False.
    #The module's atlas digest deliberately uses ensure_ascii=True and must not
    #be reused for foreign full_record/json_pointer references containing Unicode.
    def full_record(address, value):
        raw = json.dumps(value, sort_keys=True, separators=(',', ':'),
                         ensure_ascii=False, allow_nan=False).encode()
        return {'manifest': copy.deepcopy(supplement_pin), 'json_pointer': address,
                'canonical_sha256': hashlib.sha256(raw).hexdigest(), 'full_record_preserved': True}
    for qi, q in enumerate(supplement['questions']):
        require(q.get('authority_class') == 'pending-research-question' and
                q.get('full_parent_closed') is False and q.get('automatic_promotions') == 0,
                'Supplement question cannot promote or close its broader parent')
        require(isinstance(q.get('guards'), dict) and GUARD_KEYS <= set(q['guards']),
                'All nine current receiver guards are required')
        question_ref = full_record('/questions/' + str(qi), q)
        local = q.get('scoped_local_result')
        local_ref = full_record('/questions/' + str(qi) + '/scoped_local_result', local) if local is not None else None
        for bi, b in enumerate(q['parent_bindings']):
            cid, fid = b['commitment_id'], q['id']
            require(cid in parents, 'Missing carried parent')
            require((cid, fid) not in bound_pairs, 'Duplicate exact supplemental parent binding')
            bound_pairs.add((cid, fid))
            p = parents[cid]
            require(p['question'] == b['original_question'] and p['completion_test'] == b['original_completion_test'], 'Successor parent rewritten')
            require(b.get('parent_closed') is False and nonempty(b.get('receiver_interpretation')) and nonempty(b.get('next_probe')),
                    'Missing receiver-local remaining obligation')
            require('source_reopening_facets_from_theory368' not in p or isinstance(p['source_reopening_facets_from_theory368'], list), 'Wrong successor facet field')
            require('current_facet_receiver_interpretations' not in p or isinstance(p['current_facet_receiver_interpretations'], list),
                    'Wrong current receiver interpretation field')
            require(not any(row.get('facet_id') == fid for row in p.get('current_facet_receiver_interpretations', [])),
                    'Supplement facet already has an operative row; do not replace current history')
            documentary = {
                'facet_id': fid, 'question': q['question'], 'completion_test': q['completion_test'],
                'receiver': q['receiver'], 'typed_inputs': q['typed_inputs'], 'output_obligation': q['output_obligation'],
                'guards': q['guards'], 'falsifier': q['falsifier'], 'remaining_operand': q['remaining_operand'],
                'source_card_ids': q['source_card_ids'], 'bounded_evidence': q['bounded_evidence'],
                'scoped_local_result': local, 'parent_binding': b, 'supplement': supplement_pin,
                'status': 'pending', 'parent_closed': False, 'automatic_promotions': 0}
            p.setdefault('source_reopening_facets_from_theory368', []).append(copy.deepcopy(documentary))
            expected_documentary_rows[cid].append(copy.deepcopy(documentary))
            local_facts = []
            if local is not None:
                require(local.get('authority_class') in {'computational', 'independently-reconstructed', 'proved-receiver-local'} and
                        local.get('full_parent_closed') is False and local.get('automatic_promotions') == 0,
                        'Unqualified scoped local facts')
                local_facts.append({'full_local_result': copy.deepcopy(local), 'full_record': local_ref,
                    'root_admission_review': copy.deepcopy(supplement.get('root_review')),
                    'scope_and_remaining_debt_preserved': True,
                    'authority_class': local['authority_class'], 'parent_closed': False,
                    'native_executor_created': False, 'automatic_promotions': 0})
            local_debt = local.get('debt') if local is not None else None
            operand = b['next_probe'] + ' Remaining direction operand: ' + q['remaining_operand']
            if local_debt:
                operand += ' Scoped local debt: ' + local_debt
            current = {
                'facet_id': fid, 'status': 'pending', 'authority_class': 'pending-research-question',
                'receiver': q['receiver'], 'receiver_interpretation': b['receiver_interpretation'],
                'current_remaining_operand': operand, 'receiver_specific_next_probe': b['next_probe'],
                'current_direction_remaining_operand': q['remaining_operand'],
                'current_remaining_debt': {'direction': q['remaining_operand'], 'scoped_local': local_debt,
                    'broader_original_parent': p['completion_test']},
                'guards': copy.deepcopy(q['guards']),
                'scoped_local_guards': copy.deepcopy(local.get('guards')) if local is not None else None,
                'root_current_guard_supplements': copy.deepcopy(b.get('root_current_guard_supplements', [])),
                'all_base_guards_retained': b.get('all_base_guards_retained', True),
                'root_adjudicated_scoped_local_facts': local_facts,
                'root_proved_local_facts': [copy.deepcopy(f) for f in local_facts if f['authority_class'] == 'proved-receiver-local'],
                'full_supplement_question': question_ref,
                'full_supplement_parent_binding': full_record('/questions/' + str(qi) + '/parent_bindings/' + str(bi), b),
                'full_supplement_local_result': local_ref,
                'complete_supplement_question_payload': copy.deepcopy(q),
                'complete_parent_binding_payload': copy.deepcopy(b),
                'original_parent': copy.deepcopy(b['original_parent']),
                'original_parent_question': p['question'], 'original_parent_completion_test': p['completion_test'],
                'direction_completion_test': q['completion_test'], 'falsifier': q['falsifier'],
                'typed_inputs': copy.deepcopy(q['typed_inputs']), 'output_obligation': q['output_obligation'],
                'source_card_ids': copy.deepcopy(q['source_card_ids']),
                'bounded_evidence': copy.deepcopy(q['bounded_evidence']),
                'supplement': copy.deepcopy(supplement_pin), 'root_admission_review': copy.deepcopy(supplement.get('root_review')),
                'actual_current_watch_refs': None, 'postpublication_current_watch_status': 'pending_actual_receipts',
                'actual_current_watch_execution_claimed': False,
                'native_realization_pending': True, 'new_native_ports': 0,
                'semantic_executable': False, 'executor': None, 'source_theorem_imported': False,
                'full_parent_closed': False, 'parent_closed': False, 'automatic_promotions': 0}
            p.setdefault('current_facet_receiver_interpretations', []).append(copy.deepcopy(current))
            expected_rows[cid].append(copy.deepcopy(current))
    out['source_reopening_facets_from_theory368'] = {'supplement': supplement_pin,
        'facet_count': len(supplement['questions']),
        'parent_bindings': sum(len(q['parent_bindings']) for q in supplement['questions']),
        'adjudicated_by': 'root', 'automatic_promotions': 0,
        'coverage_checker_still_required': True}
    for old, new in zip(whole_successor['questions'], out['questions']):
        cid = old['commitment_id']
        for key, additions in (('current_facet_receiver_interpretations', expected_rows[cid]),
                               ('source_reopening_facets_from_theory368', expected_documentary_rows[cid])):
            before = old.get(key, [])
            require(new.get(key, []) == before + additions, 'Old receiver history is not an exact retained prefix: ' + key)
        permitted = {'source_reopening_facets_from_theory368', 'current_facet_receiver_interpretations'}
        require({k: v for k, v in new.items() if k not in permitted} ==
                {k: v for k, v in old.items() if k not in permitted}, 'Existing successor question fields changed')
    require({k: v for k, v in out.items() if k != 'source_reopening_facets_from_theory368'} ==
            {**whole_successor, 'questions': out['questions']}, 'Nonparent successor fields changed')
    require(sum(map(len, expected_rows.values())) == len(bound_pairs), 'Operative supplemental binding conservation failed')
    return out


def supplemental_question_context(inventory, exact_question):
    """Pure advisory selector for root's verified metadata wrapper, not a port.

    Keep continuation_search_extension.question_context's existing63-row result
    unchanged. Root may add this separate field after its ordinary seal verify.
    An exact supplemental question or exact bound parent question returns the
    full supplemental payload; no fuzzy match or mathematical inference occurs.
    """
    require(inventory.get('automatic_promotions') == 0, 'Zero-promotion context required')
    found = [q for q in inventory.get('source_reopening_questions', []) if
        q['question'] == exact_question or any(b['original_question'] == exact_question for b in q['parent_bindings'])]
    return {'authority': 'root-reviewed pending source/receiver reopening context; no inferred native input',
        'automatic_promotions': 0, 'semantic_executable': False, 'questions': copy.deepcopy(found),
        'supplement': copy.deepcopy(inventory.get('source_reopening_supplement')),
        'matching': 'exact supplemental or exact original bound parent question'}
