"""Seal only this lane's advisory packet; never mutate campaign authorities."""
import gzip
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path('/home/ogi-agent/github/poly_complex')
LANE = ROOT / 'campaign-code/theory370/geometry'


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def pin(path):
    path = Path(path)
    absolute = path if path.is_absolute() else ROOT / path
    payload = absolute.read_bytes()
    try:
        display = str(absolute.relative_to(ROOT))
    except ValueError:
        display = str(path)
    return {'path': display, 'bytes': len(payload), 'sha256': hashlib.sha256(payload).hexdigest()}


def read(name):
    return json.loads((LANE / name).read_text())


def write(name, value):
    path = LANE / name
    assert not path.exists(), f'append-only seal already exists: {path}'
    path.write_text(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n')
    return pin(path)


feedback = read('individual-feedback-v1.json')
actions = read('source-action-feedback-v1.json')['actions']
pending = read('pending-leads-v1.json')['new_discussion_leads']
receipt = read('afterwatch-receipt-v1.json')
assert receipt['status'] == 'PASS'
assert receipt['initial_complete_index_digest'] == receipt['final_complete_index_digest']
assert len(receipt['queries']) == 118

lead_review = {
    pending[0]['id']: 'The selected higher-Chow/boundary and marked-scroll exposures require their own actual boundary or surface inputs. They do not supply a CH² class whose action equals the explicit primitive CM15 trace in the 14-cycle marking. The 396 nonzero trace coefficients remain the positive target, with product-carrier divisors excluded by the new separator.',
    pending[1]['id']: 'The returned Theory347 rational CM surface-switch schema is relevant to the primary criterion, but a schema does not instantiate the four rational Hodge maps on the newly specified E15/F15 quotient. The nonproduct metadata labels likewise do not provide the common level, finite theta inputs, nonzero period, or induced-factor maps. The explicit Hermitian form and eight switch rows provide partial construction inputs only.',
    pending[2]['id']: 'Returned root-labelled, Schur and implicit-chart mechanisms retain their own pivot and receiver hypotheses. The singular kernels in the literal nine-variable cubic chart do not become invertible from such labels. The surviving complete truncated pure-Eisenstein families, other Eisenstein units, residue extensions and infinite compatibility therefore remain explicit obligations.',
    pending[3]['id']: 'Returned Smith-index and equal-lattice-index examples confirm the need for an actual ambient inclusion. Their integral receivers do not determine the primitive Néron–Severi lattice containing the actual CM11 graph classes. The new determinant 11^9, inverse and Smith entries remain exact source-lattice data, with ambient saturation pending.',
    pending[4]['id']: 'Returned all-power, KS-variation and Fermat-census entries do not supply the prescribed special target map. The new CM11 torus proof excludes the full-Hg SO21 receiver and the original CM3 Fermat odd receiver only. An actual special toric receiver and fully marked correspondence action can still reopen the source-to-target question.'
}

reviews = []
for ordinal, entry in enumerate(receipt['queries'], 1):
    query_path = ROOT / entry['actual_query']['path']
    assert pin(query_path) == entry['actual_query']
    query = json.loads(gzip.decompress(query_path.read_bytes()))
    assert query['eligible_pool_count'] == len(query['complete_ordered_pool']) == entry['eligible']
    assert query['question']['id'] == entry['request_id']
    cards = query['family_cap4']
    assert [card['source_record']['id'] for card in cards] == entry['selected_ids']
    for card in cards:
        assert card['guard_certificate_supplied_by_metadata'] is False
        assert card['native_binding_inferred'] is False
        assert card['automatic_promotions'] == 0
    if ordinal <= 101:
        row = feedback['facets'][ordinal - 1]
        assert entry['request_id'] == 'facet:' + row['facet_id']
        anchor = {'manifest': pin(LANE / 'individual-feedback-v1.json'), 'json_pointer': f'/facets/{ordinal - 1}'}
        mathematical_update = row['new_source_or_changed_input_investigation']
        remaining = row['concrete_remaining_original_operand']
        next_probe = row['prospective_exact_original_receiver_probe']
        watch_result = 'The selected metadata cards expose candidate mechanisms on their published receivers. None of the metadata card fields is a certificate of the literal original guards or a new supplied operand. The preceding exact changed-input investigation remains attached; the original receiver probe below remains prospective.'
    elif ordinal <= 113:
        offset = ordinal - 102
        row = actions[offset]
        anchor = {'manifest': pin(LANE / 'source-action-feedback-v1.json'), 'json_pointer': f'/actions/{offset}'}
        mathematical_update = row['new_source_or_changed_input_mathematical_pass']
        next_probe = row['prospective_original_receiver_probe']
        remaining = 'The original source-action inputs and receiver completion predicate remain unchanged in the full exact original action.'
        watch_result = 'These post-feedback metadata exposures are proposals. Their source addresses and schema names do not instantiate the original action, certify its guards, or execute the changed receiver. The pinned primary-source pass and exact probe result remain the mathematical evidence.'
    else:
        offset = ordinal - 114
        row = pending[offset]
        anchor = {'manifest': pin(LANE / 'pending-leads-v1.json'), 'json_pointer': f'/new_discussion_leads/{offset}'}
        mathematical_update = lead_review[row['id']]
        remaining = row['remaining']
        next_probe = row['completion_test']
        watch_result = lead_review[row['id']]
    reviews.append({
        'request_id': entry['request_id'], 'actual_lossless_query': entry['actual_query'],
        'feedback_anchor': anchor, 'complete_pool_count': entry['eligible'],
        'complete_pool_losslessly_preserved': True, 'cap4_selected_cards': cards,
        'substantive_changed_input_result_before_watch': mathematical_update,
        'watch_receiver_local_disposition': watch_result,
        'remaining_operand': remaining, 'prospective_receiver_probe': next_probe,
        'prospective_probe_executed_by_this_watch': False,
        'watch_class': 'actual complete metadata search; candidate exposure; bounded cap4 metadata review',
        'watch_primary_source_read_claimed': False, 'native_guard_certificate_inferred': False,
        'source_theorem_imported': False, 'broader_parent_closed': False,
        'automatic_promotions': 0
    })

watch_pin = write('afterwatch-adjudication-v1.json', {
    'schema': 'Theory370GeometryPostFeedbackMetadataReview-v1', 'status': 'COMPLETE_ADVISORY',
    'actual_receipt': pin(LANE / 'afterwatch-receipt-v1.json'), 'reviews': reviews,
    'all118_actual_pools_preserved': True, 'all118_cap4_cards_inspected': True,
    'not_an_exhaustive_primary_read_of_every_ranked_source': True,
    'search_did_not_supply_native_original_maps': True,
    'search_absence_is_not_a_universal_no_path_theorem': True,
    'first_origin_claimed': False, 'automatic_promotions': 0
})

trajectory_pin = write('trajectory-advisory-v1.json', {
    'schema': 'Theory370GeometryCanonicalTrajectoryContribution-v1',
    'authority': 'advisory canonical typed construction episodes for root trajectory lane',
    'episodes': [
        {'family': 'actual-CM11-Hodge-and-physical-marking', 'steps': ['pinned CM reflex premise', 'full rank5 Hodge torus', 'saturated paired-character kernel', 'balanced invariant wedges', 'actual rational divisor generators', 'physical adjacent-cycle period marking', 'separate external-target obstruction'], 'proof': pin(LANE / 'CM11-Hodge-marking-target-proof-v1.md'), 'hostile': 'Even-degree algebraic correspondence data cannot substitute for original compact Fermat H3; external full-Hg SO21 target map is excluded for this torus source.'},
        {'family': 'actual-CM15-rational-exceptional-target', 'steps': ['correct type cardinality', 'trace eight distinct Galois wedge supports', 'primitive integral marking coefficients', 'product-surface divisor separator', 'pin same-surface rational-map criterion', 'construct exact anisotropic Hermitian field/lattice/sign inputs', 'abstain without maps and period'], 'proof': pin(LANE / 'CM15-rational-descent-and-surface-separator-v1.md'), 'partial': pin(LANE / 'CM15-ball-adapter-scoped-v1.md'), 'hostile': 'One eigen-wedge is not individually rational; an imported surface criterion is not an executed exceptional cycle.'},
        {'family': 'literal-cubic329-full-kernel-Hensel', 'steps': ['preserve all9 chart variables and all8 seeds', 'enumerate complete affine Jacobian-kernel families', 'exactly verify all compatible unramified lifts to death', 'use invertible subsystem to exclude rank9 ramified rescue', 'enumerate complete singular pure-Eisenstein truncated families', 'retain surviving general-ramified questions'], 'proof': pin(LANE / 'receiver-controls-proof-v1.md'), 'partial': pin(LANE / 'ramified-summary-v1.json'), 'hostile': 'A chosen first lift never represents the full kernel family; finite surviving series do not supply a characteristic-zero plane.'},
        {'family': 'changed-integral-and-retained-receivers', 'steps': ['literal C11 graph Gram', 'full theta metric/connection transport', 'finite affine spin involution', 'ordinary nonlinear third jets', 'actual integral cyclotomic cover obstruction', 'new Euler11 and22 MHS receiver', 'explicit local derived ghost'], 'proof': pin(LANE / 'receiver-controls-proof-v1.md'), 'hostile': 'Changed examples are useful guard controls; they do not execute original native integral, MHS, fixed-law, derived or Floer inputs.'}
    ],
    'effective_independent_mathematical_families': 4,
    'generated_companion_receipts_count_as_independent_training_examples': False,
    'new_learned_training': False, 'return_conditioned_or_RL_enabled': False,
    'ranking_model_confidence_used_as_proof': False,
    'holdout_and_equal_checker_budget_evaluations': 'root recurring lane; this contribution makes no new evaluation claim',
    'automatic_promotions': 0
})

# Every reference whose exact file digest is available is checked recursively.
# This verifies provenance bindings; it never executes a mathematical receiver.
dependency_pins = {}
checked_nodes = set()


def verify_references(value):
    if isinstance(value, list):
        for child in value:
            verify_references(child)
    elif isinstance(value, dict):
        if isinstance(value.get('path'), str) and isinstance(value.get('sha256'), str):
            path = Path(value['path'])
            absolute = path if path.is_absolute() else ROOT / path
            payload = absolute.read_bytes()
            digest = hashlib.sha256(payload).hexdigest()
            assert digest == value['sha256'], f'drifted dependency: {path}'
            if 'bytes' in value:
                assert len(payload) == value['bytes'], f'drifted bytes: {path}'
            dependency_pins[(str(path), digest)] = value
        for child in value.values():
            verify_references(child)


for name in ['source-proposals-frozen-v1.json', 'individual-feedback-v1.json',
             'source-action-feedback-v1.json', 'pending-leads-v1.json',
             'conditioned-Hodge-Kahler-halo-v1.json', 'coverage-integrity-v1.json',
             'afterwatch-frozen-questions-v1.json', 'afterwatch-receipt-v1.json',
             'afterwatch-adjudication-v1.json', 'trajectory-advisory-v1.json',
             'cm-character-kernel-exact-v1.json', 'cm11-physical-marking-exact-v1.json',
             'hensel-all-kernel-trees-v1.json', 'ramified-summary-v1.json',
             'composite15-rational-Hodge-target-v1.json',
             'CM15-ball-source-before-adapter-v1.json', 'cm15-ball-carrier-guards-v1.json',
             'receiver-exact-controls-v1.json']:
    verify_references(read(name))

assert feedback['facet_count'] == 101 and feedback['exact_binding_count'] == 323
assert sum(len(facet['bindings']) for facet in feedback['facets']) == 323
assert len({facet['facet_id'] for facet in feedback['facets']}) == 101
assert all(facet['original_facet_completed'] is False for facet in feedback['facets'])
assert len(actions) == 12 and len(pending) == 5
compressed = (LANE / 'ramified-pure-Eisenstein-trees-v1.json.gz').read_bytes()
assert gzip.decompress(compressed) == (LANE / 'ramified-pure-Eisenstein-trees-v1.json').read_bytes()

integrity_pin = write('stable-dependency-integrity-v1.json', {
    'schema': 'Theory370GeometryStableDependencyIntegrity-v1', 'status': 'PASS',
    'checked_distinct_path_digest_pairs': len(dependency_pins),
    'dependencies': sorted(dependency_pins.values(), key=lambda x: (x['path'], x['sha256'])),
    'all323_binding_records_preserved': True,
    'all101_individual_math_receipts_preserved': True,
    'all12_source_actions_preserved': True,
    'all118_after_feedback_query_pins_reverified': True,
    'raw_and_lossless_compressed_ramified_receipts_equal': True,
    'no_mathematical_receiver_execution_claimed_by_digest_checker': True,
    'automatic_promotions': 0
})

artifacts = [pin(path) for path in sorted(LANE.rglob('*'))
             if path.is_file() and path.name != 'advisory-manifest-v1.json']
manifest = {
    'schema': 'Theory370GeometryStableAdvisoryManifest-v1',
    'status': 'COMPLETE_ADVISORY_FOR_INDEPENDENT_ROOT_RECONSTRUCTION',
    'sealed_utc': datetime.now(timezone.utc).isoformat(),
    'baseline': '5b2af526b365d28151e7edc3e0c809cad55ec84a',
    'assignment': feedback['assignment'],
    'blind': read('source-proposals-frozen-v1.json')['blind'],
    'owner_scope': 'campaign-code/theory370/geometry/ only',
    'source_first_freeze': pin(LANE / 'source-proposals-frozen-v1.json'),
    'complete_individual_feedback': pin(LANE / 'individual-feedback-v1.json'),
    'source_actions': pin(LANE / 'source-action-feedback-v1.json'),
    'conditioned_halo': pin(LANE / 'conditioned-Hodge-Kahler-halo-v1.json'),
    'persistent_pending_catalog': pin(LANE / 'pending-leads-v1.json'),
    'coverage_integrity': pin(LANE / 'coverage-integrity-v1.json'),
    'actual_postfeedback_metadata_queries': pin(LANE / 'afterwatch-receipt-v1.json'),
    'postfeedback_candidate_review': watch_pin,
    'stable_dependency_integrity': integrity_pin,
    'trajectory_contribution': trajectory_pin,
    'coverage': {'parents': 16, 'individual_facets': 101, 'exact_bindings': 323,
                 'source_actions': 12, 'original_halo_ASTs_preserved': 7,
                 'existing_leads': 10, 'existing_append_qualifications': 3,
                 'new_pending_leads': 5, 'actual_afterfeedback_searches': 118,
                 'all7_outside_seeds_and_separate_F2_directrix': True,
                 'existing_good_prime_facet': True},
    'proposed_mathematical_results': [
        {'claim': 'Actual CM11 Hodge torus, saturated character kernel and divisor-generated rational Hodge algebra on every power, with physical integral adjacent-cycle marking and period/cup constants.', 'authority': 'full advisory mathematical proof plus exact computations; root independent reconstruction required', 'proof': pin(LANE / 'CM11-Hodge-marking-target-proof-v1.md'), 'guards': 'rational cohomological generation, not Chow ring equality/effectivity/native target map; source arithmetic Gamma is separate from spectral clock'},
        {'claim': 'Actual CM15 nonzero primitive integral rational exceptional Hodge target: eight Galois-conjugate supports, 396 nonzero coefficients and trace gcd15; every product-of-curves four-map Poincaré surface contribution is divisor-generated and cannot produce this target.', 'authority': 'full advisory rational-descent and product-surface argument plus exact coordinates; root reconstruction has separately been reported but is not an authority receipt here', 'proof': pin(LANE / 'CM15-rational-descent-and-surface-separator-v1.md'), 'guards': 'no actual exceptional CH² cycle supplied; source type cardinality correction retained'},
        {'claim': 'All compatible unramified branches of all literal nine-variable seeds die; rank9 invertible-subsystem seeds cannot be rescued by ramified extensions. Singular pure-Eisenstein e2/e3/e4 trees are completely enumerated to their exact stated bounds.', 'authority': 'exact computational receipts and scoped Hensel argument', 'proof': pin(LANE / 'receiver-controls-proof-v1.md'), 'guards': 'surviving truncated branches, other units/residue extensions/infinite compatibility remain open; no characteristic-zero plane or marked class inferred'},
        {'claim': 'Explicit anisotropic E15/F15 Hermitian form, lattice, distinguished signatures and switch sign functions partially instantiate the pinned same-surface CM criterion.', 'authority': 'exact changed-input construction; conditional candidate surface recipe', 'proof': pin(LANE / 'CM15-ball-adapter-scoped-v1.md'), 'guards': 'actual common projective level, finite theta inputs, same-surface rational maps, nonzero period and induced CM factor comparisons unsupplied'},
        {'claim': 'Nine concrete receiver controls advance graph-lattice, retained connection/spin/full jets, integral cyclic cover, Euler-class/MHS, common-open, ordered semistable and derived-map guard investigations.', 'authority': 'full advisory scoped arguments with selected finite exact checks', 'proof': pin(LANE / 'receiver-controls-proof-v1.md'), 'guards': 'all original compact/native integral/MHS/choice/heat/Floer/derived completion tests remain pending'}
    ],
    'important_selective_Lean_decision': {
        'new_kernel_checked_Lean_proofs': 0,
        'decision': 'No new Lean kernel was selected in this bounded lane: the new frontier claims depend on actual geometry/Hodge/source comparison, while the finite arithmetic controls already have full exact witnesses. This packet makes no formal authority claim. Root may select a reusable discrete kernel after independent mathematical adjudication.',
        'computational_receipt_is_formal_geometry_proof': False},
    'recurring_lanes': {'blind': 'root frozen blind four-client packet consumed after release',
                        'conditioned_halo': 'geometry preserves full seven original Hodge/Kähler ASTs and supplies typed triggers only',
                        'corpus': 'source-first exact reader and skeptical changed-receiver adapter; mirrors read only',
                        'trajectory': 'four canonical mathematical-family contributions; training/evaluation aggregate owned by root'},
    'non_claims': ['No original broad parent completed', 'No original standing benchmark promoted',
                   'No native original receiver map executed', 'No source theorem automatically imported',
                   'No universal no-path inferred from search or bounded lifting',
                   'No arithmetic Gamma/spectral-clock identification',
                   'No even correspondence/original compact H3 identification'],
    'automatic_promotions': 0, 'new_native_ports': 0, 'authoritative_mutations': 0,
    'mirror_mutations': 0, 'Git_commits': 0, 'first_origin_claimed': False,
    'all_broader_parents_pending': True,
    'artifact_inventory': artifacts
}
result = write('advisory-manifest-v1.json', manifest)
print(json.dumps({'status': 'PASS', 'manifest': result, 'artifacts': len(artifacts),
                  'checked_dependency_pairs': len(dependency_pins)}, sort_keys=True))
