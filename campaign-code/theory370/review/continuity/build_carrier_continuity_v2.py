"""Append the concrete CM15 carrier correction to the frozen public v1 scope.

Only private v2 artifacts in this directory are written. Old serialized wording
is retained as historical evidence, with current semantic authority in overlays.
This is a changed-carrier audit, not a replay or a new cycle construction.
"""
from pathlib import Path
from hashlib import sha256
import copy
import json

R = Path(__file__).resolve().parents[4]
H = Path(__file__).resolve().parent
B = 'campaign-code/theory370/'
S = 'planning/after-theory370/scope-v1.json'
SELECTED = B + 'root/selected-records-input-v2.json'
OLDSELECTED = B + 'root/selected-records-input-v1.json'
OLDID = 't370-CM15-primitive-integral-rational-exceptional-Hodge-target'
NEWID = 't370-CM15-full-Jacobian-mixed-factor-carrier-qualification'
QUAL = B + 'root/CM15-carrier-qualification-v1.md'
EXACT = B + 'root/CM15-carrier-exact-receipt-v1.json'
REVIEW = B + 'review/geometry/carrier-qualification-manifest-v1.json'
RELEVANCE = B + 'review/continuity/carrier-relevance-advisory-v2.json'
PINS = {}


def canon(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def pin(p):
    p = str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p)
    if p not in PINS:
        b = (R / p).read_bytes()
        PINS[p] = dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())
    return dict(PINS[p])


def read(p):
    return json.loads((R / p).read_bytes())


def ref(p, pointer, x):
    return dict(manifest=pin(p), json_pointer=pointer,
                canonical_sha256=sha256(canon(x)).hexdigest(), full_record_preserved=True)


def write(name, x):
    p = H / name; b = canon(x) + b'\n'
    assert len(b) < 100_000_000, (name, len(b))
    if p.exists():
        if p.read_bytes() != b:
            assert not (R / 'planning/after-theory370/scope-v2.json').exists(), 'Publicv2 exists; private origins must not change.'
            p.write_bytes(b)
    else:
        p.write_bytes(b)
    return pin(p)


scope = read(S)
previous = read(OLDSELECTED)['records']
selected_document = read(SELECTED)
selected = selected_document['records']
oldrecords = {r['id']: r for r in previous}
current = {r['id']: r for r in selected}
assert len(previous) == 62 and len(selected) == len(current) == 63
assert set(current) - set(oldrecords) == {NEWID}
assert all(current[k] == r for k, r in oldrecords.items() if k != OLDID)
assert current[OLDID] != oldrecords[OLDID]
assert all(r['full_parent_closed'] is False and r['automatic_promotions'] == 0 for r in selected)
assert sum(r['record_kind'] == 'pending-question' for r in selected) == 21
affected = sorted(set(current[NEWID]['parents']))
assert len(affected) == 4 and set(current[OLDID]['parents']) == set(affected)
qual_pins = [pin(QUAL), pin(EXACT), pin(REVIEW)]
exact = read(EXACT)
assert exact['full_H1_rank'] == 14 and exact['full_H4_coordinates'] == 1001
assert exact['primitive_H1_rank'] == 8 and exact['primitive_H4_coordinates'] == 70
assert exact['primitive_integral_vector_not_primitive_factor'] is True
assert {tuple(r['factor_multidegree']) for r in exact['trace_support_multidegrees']} == {(2, 1, 1)}
assert exact['other_orbit_multidegree'] == [2, 0, 2]
assert exact['projection_to_primitive_fourth_wedge'] == 'zero'
qualification = dict(corrected_old_record_id=OLDID, new_qualifier_record_id=NEWID,
    carrier='Full A15=Jac(y^2=x^15-1), genus7, H1 rank14, full fourth-wedge1001 coordinates.',
    primitive_meaning='Primitive INTEGRAL gcd-one vector, not the dimension-four X15 factor.',
    rational_factor_order=['X15', 'J3', 'J5'], rational_factor_H1_ranks=[8, 2, 4],
    tau15_factor_multidegree=[2, 1, 1], other_exceptional_orbit_multidegree=[2, 0, 2],
    projection_to_primitive_factor_fourth_wedge='zero for both mixed targets',
    rational_isogeny_is_not_integral_product_marking=True,
    ordered_polarization_diagonal_guard='Use actual lambda:A15->A15^vee and ordered j_lambda=(lambda,lambda,lambda,lambda), or declared rational isogeny/factor maps with degree, normalization, dual variance and physical marking.',
    missing_operand='Actual full-Jacobian mixed-factor CH2 cycle and exact1001-coordinate action, lower-factor CM maps, and prescribed cubic329/KS/native target comparisons remain pending.',
    primitive_factor_successor='Separately test all-power primitiveX15 divisor generation versus joint-factor Hodge correlations; mixed tau15 supplies no primitive-factor exceptional target.',
    unchanged_evidence='Old1001-coordinate vector, genus7 fourteen-cycle marking, receiver proof, and all other mathematical producers/bounds unchanged.',
    evidence=qual_pins, original_question_or_target_completed=False,
    native_constructor_executed=False, full_parent_closed=False, automatic_promotions=0)
relevance = read(RELEVANCE)
reference_rows = relevance['qualified_reference_rows']
reference_index = {r['expected_inventory_index']: (i, r) for i, r in enumerate(reference_rows)}
assert len(reference_rows) == len(reference_index) == 39
assert set(reference_index) == set(relevance['qualified_reference_inventory_indices'])
assert sum(r['direct_inherited_composite15_subobligation'] for r in reference_rows) == 5
reference_parents = {r['parent_id'] for r in reference_rows}
qualified_ref = ref(SELECTED, '/records/' + str(next(i for i, r in enumerate(selected) if r['id'] == OLDID)), current[OLDID])
new_ref = ref(SELECTED, '/records/' + str(next(i for i, r in enumerate(selected) if r['id'] == NEWID)), current[NEWID])

coverage_path = B + 'root/complete-receiver-coverage-v1.json'
coverage = read(coverage_path)
inventory_path = B + 'root/operative-inventory-v1.json'
inventory = read(inventory_path)
parents = {q['commitment_id']: q for q in scope['questions']}
assert len(parents) == 63 and len(coverage['rows']) == len(inventory['incidences']) == 1229
rows = []
for i, oldrow in enumerate(coverage['rows']):
    original = inventory['incidences'][i]
    assert oldrow['expected_inventory_index'] == i
    assert (oldrow['commitment_id'], oldrow['facet_id']) == (original['commitment_id'], original['facet_id'])
    cid, fid = oldrow['commitment_id'], oldrow['facet_id']
    parent_watches = cid in affected
    # The original scope had no tau15 record; the new target is a watched source
    # for these four parents, never an automatic adapter to their older facets.
    direct_mention = i in reference_index
    relevance_record_ref = (ref(RELEVANCE, '/qualified_reference_rows/' + str(reference_index[i][0]),
                                reference_index[i][1]) if direct_mention else None)
    result = dict(original_receiver_feedback=oldrow['receiver_local_result'],
        postqualification_disposition=('qualified-full-Jacobian-source-carrier; original receiver map still pending'
                                      if parent_watches or direct_mention else
                                      'unchanged original proof and receiver; qualified CM15 source creates no supplied native adapter'),
        source_carrier_qualification=qualification if parent_watches or direct_mention else dict(
            qualification_evidence=qual_pins, original_receiver_unchanged=True,
            reason='This concrete display/carrier correction supplies no changed input to this literal receiver.'),
        original_source_target_relevance_not_inferred=True)
    rows.append(dict(index=i, expected_inventory_index=i, commitment_id=cid, facet_id=fid,
        previous_root_receiver_pass=ref(coverage_path, '/rows/' + str(i), oldrow),
        exact_original_binding=ref(inventory_path, '/incidences/' + str(i), original),
        original_question=oldrow['original_question'], original_completion_test=oldrow['original_completion_test'],
        original_guards=copy.deepcopy(original['guards']), original_remaining_operand=copy.deepcopy(original['remaining_operand']),
        original_prior_receiver=copy.deepcopy(original['prior_receiver']),
        receiver_local_result=result, next_probe=copy.deepcopy(oldrow['next_probe']),
        missing_operand=copy.deepcopy(oldrow['missing_operand']),
        parent_watches_qualified_CM15_source=parent_watches,
        directly_named_CM15_old_facet=direct_mention,
        exact_qualified_reference_audit=relevance_record_ref,
        original_receiver_unchanged_by_source_carrier_correction=True,
        additional_qualified_source_probe=(qualification['missing_operand'] if parent_watches or direct_mention else None),
        actual_new_pass_kind='Concrete serialized-carrier failure and changed authority guard audit; no substantive old-proof replay.',
        prospective_original_constructor_executed=False, old_mathematical_producer_reexecuted=False,
        full_parent_closed=False, original_question_or_target_completed=False,
        automatic_promotions=0))
assert len({(r['commitment_id'], r['facet_id']) for r in rows}) == 1229
assert len({r['facet_id'] for r in rows}) == 290
parent_rows = []
for qi, q in enumerate(scope['questions']):
    passes = [r for r in rows if r['commitment_id'] == q['commitment_id']]
    assert passes
    parent_rows.append(dict(commitment_id=q['commitment_id'],
        full_original_parent=ref(S, '/questions/' + str(qi), q),
        original_question=q['question'], original_completion_test=q['completion_test'],
        current_original_remaining_operand=copy.deepcopy(q['current_parent_remaining_operand']),
        postqualification_pass_indices=[r['index'] for r in passes],
        parent_watches_qualified_CM15_source=q['commitment_id'] in affected,
        parent_has_qualified_inherited_CM15_reference=q['commitment_id'] in reference_parents,
        receiver_local_result='Actual full-Jacobian source guard applied without asserting an original target map.' if q['commitment_id'] in affected else 'Concrete qualification reviewed; original proofs, receivers and missing inputs unchanged.',
        unfinished_original_tests_and_all_facets_preserved=True,
        full_parent_closed=False, automatic_promotions=0))
postpin = write('postqualification-all1229-coverage-draft-v2.json', dict(
    schema='Theory370PostqualificationCompleteReceiverAuditDraft-v2', status='ADVISORY-ROOT-ADJUDICATION-PENDING',
    previous_root_coverage=pin(coverage_path), exact_original_inventory=pin(inventory_path),
    public_v1_scope=pin(S), qualification=qualification, fresh_reference_relevance_audit=pin(RELEVANCE),
    rows=rows, parent_rows=parent_rows,
    source_action_rows=copy.deepcopy(coverage['source_action_rows']),
    counts=dict(parents=63, facets=290, exact_bindings=1229, source_actions=46,
                qualified_source_watched_parents=len(affected), qualified_CM15_reference_rows=39,
                directly_related_composite15_bindings=5, original_receivers_without_CM15_reference=1190),
    substantive_old_mathematics_replayed=False, source_target_relevance_certified_by_counts=False,
    authoritative_mutations=0, automatic_promotions=0))

draft = copy.deepcopy(scope)
dparents = {q['commitment_id']: q for q in draft['questions']}
newcontexts = []
for cid, q in dparents.items():
    assert 'postqualification_theory370_current_receiver_semantic_overlay_v2' not in q
    q['postqualification_theory370_current_receiver_semantic_overlay_v2'] = dict(
        previous_parent_record=ref(S, '/questions/' + str(list(parents).index(cid)), parents[cid]),
        parent_watches_qualified_CM15_source=cid in affected,
        parent_has_qualified_inherited_CM15_reference=cid in reference_parents,
        qualification=copy.deepcopy(qualification) if cid in affected or cid in reference_parents else dict(
            qualification_evidence=qual_pins, original_receiver_unchanged=True),
        qualified_inherited_reference_audit_refs=[ref(RELEVANCE, '/qualified_reference_rows/' + str(i), r)
            for i, r in enumerate(reference_rows) if r['parent_id'] == cid],
        all_original_questions_completion_tests_and_remaining_operands_preserved=True,
        full_parent_closed=False, automatic_promotions=0)
    q['postqualification_theory370_all_original_receiver_audit_refs_v2'] = [
        ref(postpin['path'], '/rows/' + str(r['index']), r) for r in rows if r['commitment_id'] == cid]
for r, rr in [(current[OLDID], qualified_ref), (current[NEWID], new_ref)]:
    for cid in sorted(set(r['parents'])):
        q = dparents[cid]; qi = list(dparents).index(cid)
        j = len(q['current_facet_receiver_interpretations'])
        context = dict(facet_id=r['id'], explicit_prospective_request=r['remaining_operand'],
            current_remaining_operand=copy.deepcopy(r['remaining_operand']),
            literal_registered_guards=copy.deepcopy(r['guards']),
            literal_registered_completion_test=r['remaining_operand'],
            scope_of_completed_local_result=r['statement'], pending_question_statement=None,
            full_literal_root_selected_record=copy.deepcopy(r), full_root_selected_record_ref=rr,
            original_parent_question=q['question'], original_parent_completion_test=q['completion_test'],
            semantic_qualification_appends_to_existing_facet=r['id'] == OLDID,
            new_distinct_operative_facet=r['id'] == NEWID,
            previous_version_record=ref(OLDSELECTED, '/records/' + str(next(i for i, x in enumerate(previous) if x['id'] == OLDID)), oldrecords[OLDID]) if r['id'] == OLDID else None,
            source_or_written_authority_is_not_native_execution=True,
            original_facet_or_broader_parent_closed=False, prospective_original_constructor_executed=False,
            semantic_executable=False, native_receiver_inferred=False,
            root_finalization_pending=True, automatic_promotions=0)
        q['current_facet_receiver_interpretations'].append(context)
        q['complete_theory370_new_discovery_questions'].append(dict(
            facet_id=r['id'], question=r['remaining_operand'], completion_test=r['remaining_operand'],
            guards=copy.deepcopy(r['guards']), full_literal_root_selected_record=copy.deepcopy(r),
            full_root_selected_record_ref=rr, semantic_qualification_context=r['id'] == OLDID,
            status='pending', broader_parent_status='pending', original_parent_question=q['question'],
            original_parent_completion_test=q['completion_test'], local_example_closes_broader_parent=False,
            automatic_promotions=0))
        q['accepted_actual_math_facets_from_theory370'].append(dict(
            facet_id=r['id'], authority_class=r['authority_class'], record_kind=r['record_kind'],
            full_literal_root_selected_record=copy.deepcopy(r), full_root_selected_record_ref=rr,
            semantic_qualification_context=r['id'] == OLDID,
            full_parent_closed=False, root_finalization_pending=True, automatic_promotions=0))
        newcontexts.append(dict(commitment_id=cid, facet_id=r['id'],
            draft_receiver_json_pointer=f'/questions/{qi}/current_facet_receiver_interpretations/{j}',
            guards=copy.deepcopy(r['guards']), remaining_operand=copy.deepcopy(r['remaining_operand']),
            full_root_selected_record_ref=rr, new_operative_binding=r['id'] == NEWID))
assert len(newcontexts) == 8

configpins = {}
for field, path in [('prospective_current_search_configuration', 'theory370-search-current-v2.json'),
                    ('prospective_current_manual', 'theory370-search-manual-v2.md'),
                    ('prospective_current_records_library', 'atlas-deltas/theory370/reviewed-records-v2.json')]:
    if (R / path).exists():
        configpins[field] = pin(path)
newtop = dict(
    current_theory370_qualified_record_catalog_v2=dict(root_selected_input=pin(SELECTED),
        all_full_current_root_selected_records=copy.deepcopy(selected), historical_v1_record_catalog_retained=True,
        selected_records=63, scoped_results=42, pending_questions=21,
        semantic_qualification=qualification, corrected_old_record_ref=qualified_ref,
        new_qualifier_record_ref=new_ref, automatic_promotions=0),
    current_theory370_CM15_reference_semantic_resolution_v2=dict(
        fresh_receiver_relevance_audit=pin(RELEVANCE), exact_qualified_reference_inventory_indices=sorted(reference_index),
        full_existing_CM15_record_guard_overlay_ref=ref(RELEVANCE, '/existing_CM15_record_guard_overlays', relevance['existing_CM15_record_guard_overlays']),
        full_misleading_historical_sentence_resolution_ref=ref(RELEVANCE, '/misleading_scope_sentence_occurrences', relevance['misleading_scope_sentence_occurrences']),
        original_receivers_and_all_literal_guard_payloads_preserved=True,
        correction_applies_only_to_CM15_reference_component=True, automatic_promotions=0),
    actual_theory370_postqualification_all1229_advisory_audit_v2=postpin,
    theory370_carrier_qualification_successor_draft_recipe_v2=dict(public_v1_scope=pin(S),
        all_original_fields_equal_or_array_prefix_equal=True,
        historical_v1_current_configuration_and_ledger_fields_preserved=True,
        original_source_action_count=46, source_action_arrays_unchanged=True,
        appended_full_qualified_contexts=8, corrected_existing_facet_contexts=4,
        new_distinct_facets=1, new_distinct_parent_facet_bindings=4,
        actual_new_ledger_count=None, actual_new_ledger_prefix=None,
        root_finalization_pending=True, automatic_promotions=0),
    draft_successor_metadata_from_theory370_carrier_qualification_v2=dict(
        status='PRIVATE-V2-DRAFT-ROOT-FINALIZATION-PENDING', intended_public_successor_path='planning/after-theory370/scope-v2.json',
        original_parent_count=63, inherited_unique_facets=352, inherited_exact_bindings=1417,
        expected_unique_facets=353, expected_exact_bindings=1421,
        all_pending_questions_retained=21, new_full_record_catalog_count=63,
        root_must_bind_actual_new_ledger_configuration_and_publication=True,
        **configpins, automatic_promotions=0))
assert not set(newtop) & set(draft)
draft.update(newtop)
for qi, old in enumerate(scope['questions']):
    q = draft['questions'][qi]
    for key, value in old.items():
        assert q[key][:len(value)] == value if isinstance(value, list) else q[key] == value, (q['commitment_id'], key)
for key, value in scope.items():
    if key != 'questions':
        assert draft[key] == value, key
draftpin = write('successor-draft-v2.json', draft)

old_index_path = B + 'review/continuity/expected-inventory-index-v1.json'
old_index = read(old_index_path)
original_index = copy.deepcopy(old_index['exact_original_incidence_prefix']) + copy.deepcopy(old_index['appended_expected_incidences'])
assert len(original_index) == 1417
assert original_index[:1229] == inventory['incidences']
new_bindings = []
for c in newcontexts:
    if c['new_operative_binding']:
        new_bindings.append(dict(expected_inventory_index=1417 + len(new_bindings), **copy.deepcopy(c)))
assert len(new_bindings) == 4
write('expected-inventory-index-v2.json', dict(schema='Theory370QualifiedSuccessorExpectedInventoryIndex-v2',
    original_index=pin(old_index_path), complete1417_incidence_prefix=original_index,
    appended_new_qualifier_incidences=new_bindings, existing_four_facet_semantic_overlays=[c for c in newcontexts if not c['new_operative_binding']],
    successor_draft=draftpin, old1229_prefix_unchanged=True, previous1417_prefix_unchanged=True,
    expected_parent_count=63, expected_distinct_facets=353, expected_exact_bindings=1421,
    all_old_facets_retained=True, automatic_promotions=0))
write('carrier-successor-conservation-receipt-v2.json', dict(
    schema='Theory370CarrierQualifiedSuccessorConservation-v2', status='PASS',
    public_v1_scope=pin(S), successor_draft=draftpin, root_selected_v2_input=pin(SELECTED),
    all_v1_top_level_fields_preserved=True, all_v1_parent_fields_and_array_prefixes_preserved=True,
    original_completion_tests_guards_remaining_operands_preserved=True,
    all46_source_actions_preserved=True, corrected_old_record_contexts=4, new_qualifier_contexts=4,
    new_distinct_facets=1, new_distinct_bindings=4, expected_facets=353, expected_bindings=1421,
    postqualification_original_parent_audits=63, postqualification_original_binding_audits=1229,
    qualified_inherited_reference_rows=39, directly_related_composite15_bindings=5,
    unchanged_original_receivers_without_reference_overlay=1190,
    fresh_reference_relevance_audit=pin(RELEVANCE),
    current_v2_configuration_pins=configpins, final_ledger_binding_pending=True,
    old_mathematical_producers_reexecuted=False, native_target_execution_claimed=False,
    automatic_promotions=0))
write('root-handoff-v2.json', dict(schema='Theory370CarrierContinuityRootHandoff-v2',
    status='COMPLETE-ADVISORY-ROOT-FINALIZATION-PENDING', successor_draft=draftpin,
    root_selected_v2_input=pin(SELECTED), postqualification_all1229_audit=postpin,
    qualification=qualification, counts=dict(parents=63, old_bindings=1229,
        prior_successor_facets=352, prior_successor_bindings=1417, appended_contexts=8,
        new_distinct_facets=1, new_distinct_bindings=4, expected_facets=353,
        expected_bindings=1421, selected_records=63, scoped_results=42, pending_questions=21,
        qualified_reference_rows=39, direct_composite15_bindings=5, unchanged_receivers_without_reference_overlay=1190),
    fresh_reference_relevance_audit=pin(RELEVANCE),
    root_actions=['Adjudicate full original63parent/1229binding postqualification audit; no oldproof replay occurred.',
        'Append actual onechange+63postqualificationattempts and pin new1091eventledger; draft still preserves historical1027prefix.',
        'Bind final current v2 configuration/manual/library, newqualifiedcoverage and adjudication into public scope-v2 afterledger append.',
        'Preserve v1 publication/scope/context/index prefix; corrected oldfacet has semanticoverlay and newqualifier adds onlyonefacet/fourbindings.',
        'Run final commitment coverage/closure checker and carry all21pendingquestions/all originaltargets/sourceactions.'],
    current_v2_configuration_pins=configpins, automatic_promotions=0))
print(json.dumps(dict(status='PASS', appended_contexts=8, expected_facets=353,
    expected_bindings=1421, old_parent_audits=63, old_binding_audits=1229,
    draft_bytes=draftpin['bytes'], draft_sha256=draftpin['sha256'])))
