"""Reference-only append delta. No Source/backend imports or mathematical execution."""
from pathlib import Path
import collections
import datetime
import gzip
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'campaign-code/theory368/postchange'
PRE = ROOT / 'campaign-code/theory368/recurrent/final-preparation'
PREFIX = 'trajectory-supplement-'
VERIFIED = {}


def raw(path):
    return (ROOT / path).read_bytes()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()


def pin(path):
    path = str(path)
    data = raw(path)
    result = {'path': path, 'bytes': len(data), 'sha256': digest(data)}
    VERIFIED[path] = result
    return result


def verify(p):
    if not isinstance(p, dict) or not isinstance(p.get('path'), str) or not p.get('sha256'):
        return
    actual = pin(p['path'])
    assert actual['sha256'] == p['sha256'], ('digest mismatch', p['path'])
    if 'bytes' in p:
        assert actual['bytes'] == p['bytes'], ('size mismatch', p['path'])


def references(obj):
    if isinstance(obj, dict):
        if isinstance(obj.get('path'), str) and obj.get('sha256'):
            yield obj
        for value in obj.values():
            yield from references(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from references(value)


def load(path):
    return json.loads(raw(path))


def write(name, obj):
    path = OUT / (PREFIX + name)
    assert not path.exists(), ('append-only output already exists', path)
    path.write_bytes(json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=False).encode() + b'\n')
    return pin(path.relative_to(ROOT))


BASE_PATH = 'campaign-code/theory368/postchange/root-science-adjudication-v2.json'
DESC_PATH = 'campaign-code/theory368/postchange/root-supplement-descriptor-v5.json'
REVIEW_PATH = 'campaign-code/theory368/postchange/root-supplement-mathematical-review-v1.json'
LEAN_PATH = 'campaign-code/theory368/postchange/positive-power-carry-Lean-receipt-v1.json'
OLD_DATA_PATH = 'campaign-code/theory368/recurrent/final-preparation/canonical-current-preparation-v1.json.gz'
OLD_RECEIPT_PATH = 'campaign-code/theory368/recurrent/final-preparation/canonical-export-receipt-v1.json'
OLD_CARD_PATH = 'campaign-code/theory368/recurrent/final-preparation/model-card-v2.json'
OLD_CORPUS_PATH = 'campaign-code/theory368/recurrent/final-preparation/corpus-role-coverage-v1.json'
GOAL_PATH = 'campaign-code/theory368/postchange/trajectory-supplement-expected-v1.json'

goal = load(GOAL_PATH)
old = json.loads(gzip.decompress(raw(OLD_DATA_PATH)))
old_receipt, old_card, old_corpus = map(load, [OLD_RECEIPT_PATH, OLD_CARD_PATH, OLD_CORPUS_PATH])
base, desc, review, lean = map(load, [BASE_PATH, DESC_PATH, REVIEW_PATH, LEAN_PATH])
assert len(old['records']) == 355 and old_receipt['primary_proof_cohorts'] == 20
assert len(base['components']) == 44
assert len(desc['questions']) == len(review['accepted_scoped_local_results']) == 4
assert review['adjudicated_by'] == 'root' and review['actual_atlas_publication'] is False
assert review['actual_current_search_activation'] is False and review['new_native_ports'] == 0
assert desc['counts']['new_primary_source_cards'] == 3
assert lean['actual_exit_code'] == 0 and lean['sorry_count'] == 0 and lean['new_axioms_declared'] == 0
for obj in [base, desc, review, lean, old_receipt, old_card, old_corpus]:
    for p in references(obj):
        verify(p)
for p in [BASE_PATH, DESC_PATH, REVIEW_PATH, LEAN_PATH, OLD_DATA_PATH, OLD_RECEIPT_PATH,
          OLD_CARD_PATH, OLD_CORPUS_PATH, GOAL_PATH, __file__]:
    pin(Path(p).relative_to(ROOT) if Path(p).is_absolute() else p)

version_pins = old['version_pins']
for p in references(version_pins):
    verify(p)
old_written = [r for r in old['records'] if r['record_kind'] == 'written-scientific-reference']
old_families = old_receipt['primary_proof_cohort_members']
records = []
proof_family_map = collections.defaultdict(set)
for r in old_written:
    for p in references(r.get('provenance', {})):
        if p['path'].endswith('.md'):
            proof_family_map[p['path']].add(r['mathematical_family'])


def ref(path, pointer, obj):
    return {'artifact': pin(path), 'json_pointer': pointer,
            'canonical_record_sha256': digest(canonical(obj)), 'full_record_preserved': True}


def record(kind, origin, reference, family, state, guards, before, after, terminal,
           checker_results=None, extra=None):
    ast = {'tag': 'frozen-evidence-reference', 'reference': reference,
           'not_executable_mathematical_AST': True}
    r = {'schema': 'AtlasTrajectorySupplementReference-v1',
         'trajectory_id': 't368-supp-ref-' + digest(canonical([kind, reference]))[:24],
         'campaign': 368, 'record_kind': kind, 'origin_class': origin,
         'frozen_commit': old['records'][0]['frozen_commit'],
         'version_pins': version_pins, 'initial_state': state,
         'initial_state_sha256': digest(canonical(state)),
         'construction_AST': ast, 'actions': [ast],
         'dependency_partial_order': {'nodes': ['initial', 'frozen-reference'],
                                      'edges': [['initial', 'frozen-reference']]},
         'retained_guards': guards, 'residual_AST': {'tag': 'publication-watch-closure-pending',
             'broader_parent_tests_unchanged': True},
         'terminal_class': terminal, 'authority_before': before, 'authority_after': after,
         'provenance': {'reference': reference, 'root_science_review': pin(BASE_PATH),
                        'root_supplement_review': pin(REVIEW_PATH)},
         'checker_requests': [], 'checker_results': checker_results or [],
         'mathematical_family': family, 'automatic_promotions': 0,
         'training_example_eligible': False, 'training_features_emitted': False,
         'blindness': 'post-blind conditioned later evidence; not blind benchmark',
         'model': None, 'model_calls': 0, 'native_constructor_calls': 0,
         'Source_instances': 0,
         'manual_decision': 'Reference to actual root local review; exporter does not adjudicate.',
         'actual_current_publication': False, 'actual_current_watch': False}
    if extra:
        r.update(extra)
    records.append(r)
    return r


root_families = {}
contact = 'normalized-contact-nilmanifold-fulltensor-heat'
for i, c in enumerate(base['components']):
    matches = [r for r in old_written if r.get('original_authority_metadata', {}).get('statement') == c['result']]
    if c['slug'].startswith(('contact-', 'actual-contact-', 'actual-contact-nilmanifold', 'same-nilmanifold-')):
        family = contact
    elif matches:
        family = matches[0]['mathematical_family']
    elif len(proof_family_map[c['proof']]) == 1:
        family = next(iter(proof_family_map[c['proof']]))
    else:
        family = c['group'] + ':' + pin(c['proof'])['sha256']
    root_families[c['slug']] = family
    authority_before = c['metadata'].get('advisory_original_authority', 'written-provenance-with-separate-computation')
    record('later-root-adjudication-reference', 'later-root-receiver-local-adjudication',
           ref(BASE_PATH, '/components/' + str(i), c), family,
           {'source_target_interfaces': c['written_contract'], 'remaining_operands': c['debt'],
            'visible_slice': version_pins, 'component_sha256': digest(canonical(c))},
           c['guards'], authority_before, 'proved-scoped-written', 'useful-partial',
           c['evidence'], {'companion_not_independent_example': True,
                           'semantic_executable': False, 'new_native_ports': 0})

for i, q in enumerate(desc['questions']):
    local = q['scoped_local_result']
    family = q['family_id']
    local_review = next(x for x in review['accepted_scoped_local_results'] if x['id'] == local['id'])
    assert local_review['guards'] == local['guards']
    local_ref = ref(DESC_PATH, '/questions/' + str(i) + '/scoped_local_result', local)
    record('supplement-scoped-written-result-reference', 'fresh-later-root-adjudicated-local-proof',
           local_ref, family,
           {'source_target_interfaces': local['typed_inputs'], 'receiver_scope': local['receiver_scope'],
            'remaining_operands': local['debt'], 'visible_slice': version_pins},
           local['guards'], local['evidence_authority_before_root_review'],
           'proved-receiver-local', 'useful-partial', local['additional_evidence'],
           {'source_theorem_imported': False, 'semantic_executable': False, 'new_native_ports': 0})
    record('pending-direction-reference', 'fresh-accepted-persistent-question',
           ref(DESC_PATH, '/questions/' + str(i), q), family,
           {'source_target_interfaces': q['typed_inputs'], 'receiver': q['receiver'],
            'remaining_operand': q['remaining_operand'], 'completion_test': q['completion_test'],
            'parent_bindings': q['parent_bindings'], 'visible_slice': version_pins},
           q['guards'], 'advisory-pending-question', 'root-accepted-pending-question', 'not-explored',
           extra={'all_broader_parents_pending': True, 'not_negative_label': True})
    hostile = {'falsifier': q['falsifier'], 'nonclaims': local['nonclaims'],
               'retained_guards': local['guards'], 'authority': 'written-receiver-local-boundary-only'}
    record('written-hostile-boundary-reference', 'root-adjudicated-written-hostile-or-noncast',
           {'artifact': pin(DESC_PATH), 'json_pointer': '/questions/' + str(i),
            'hostile_projection_sha256': digest(canonical(hostile)),
            'full_record_preserved': True}, family,
           {'hostile_projection': hostile, 'visible_slice': version_pins,
            'automatic_gate_execution': False}, local['guards'],
           'bounded-written-receiver-witness', 'root-reviewed-written-boundary', 'separator',
           extra={'automatic_hostile_gate_runs_by_exporter': 0,
                  'not_independent_from_local_proof': True})

for i, card in enumerate(desc['source_cards']):
    record('selected-primary-source-reference', 'pinned-mirror-selected-statement',
           ref(DESC_PATH, '/source_cards/' + str(i), card),
           desc['questions'][i]['family_id'],
           {'source_target_interfaces': 'SourceCard, selected statement and guards only',
            'source_card_id': card['id'], 'visible_slice': version_pins},
           card['guards'], 'mirrored-primary-selected-reading', 'source-scoped-candidate', 'conditional',
           extra={'source_theorem_imported': False, 'whole_paper_verified': False})

record('formal-carry-kernel-reference', 'actual-selective-Lean-compilation',
       ref(LEAN_PATH, '', lean), 'character-indexed-original-poly-power',
       {'source_target_interfaces': 'Natural-number carry and Fin(n*m) index equivalence',
        'formal_scope': lean['formal_scope'], 'visible_slice': version_pins,
        'broader_chain_composition_formalized': False}, lean['nonclaims'],
       'written-natural-number-arithmetic-goal', 'formally-verified-narrow-arithmetic-kernel',
       'validated', [lean], {'root_formal_claim_not_inferred': True,
                             'standard_axioms_retained': lean['standard_axiom_dependencies']})

assert len(records) == 60
assert len({r['trajectory_id'] for r in records}) == 60
assert not ({r['trajectory_id'] for r in records} & {r['trajectory_id'] for r in old['records']})
required = load('campaign-code/theory368/recurrent/final-preparation/trajectory-schema-v1.json')['required_fields']
for r in records:
    assert all(k in r for k in required)
    assert r['initial_state_sha256'] == digest(canonical(r['initial_state']))
    assert r['training_example_eligible'] is False and r['automatic_promotions'] == 0

dependency_block_families = sorted({contact, 'character-indexed-original-poly-power',
                                  'enriched-Q-graph-Koszul-pinch'})
coefficient_dependencies = sorted({root_families[c['slug']] for c in base['components']
    if 'power' in c['slug'] or 'signed' in c['slug'] or c['slug'] in
       ['enriched-q-universal-higher-module', 'q-pinch-four-extension-obstruction',
        'free-enriched-heis-centralizer-hostile']})
schema = write('schema-v1.json', {
    'schema': 'AtlasTrajectorySupplementReferenceSchema-v1', 'required_fields': required,
    'training_example_eligible': {'const': False}, 'automatic_promotions': {'const': 0},
    'reference_boundary': 'Reference operation ASTs only, not executable mathematical construction ASTs.',
    'unknown_not_negative': True, 'canonicalization': ['canonical JSON', 'content-pinned JSON pointers',
       'same-claim proof/query/checker/adjudication companions share dependency families'],
    'alpha_and_coherence_quotient': 'Not claimed for unexported executable mathematical ASTs.'})

dataset = {'schema': 'Theory368SupplementReferenceTrajectoryDelta-v1', 'schema_reference': schema,
           'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'predecessor': pin(OLD_DATA_PATH), 'predecessor_records': 355,
           'old_records_rewritten': 0, 'old_primary_proof_cohorts': old_families,
           'version_pins': version_pins, 'records': records,
           'automatic_promotions': 0, 'current_publication_and_watch_pending': True,
           'goal': pin(GOAL_PATH), 'exporter': pin(Path(__file__).relative_to(ROOT))}
data = canonical(dataset)
data_path = OUT / (PREFIX + 'canonical-v1.json.gz')
assert not data_path.exists()
data_path.write_bytes(gzip.compress(data, mtime=0))
data_pin = pin(data_path.relative_to(ROOT))

mirror_sources = []
for q in desc['questions'][:3]:
    s = q['complete_source_lead']['source']
    for p in [s['primary_pin']] + s.get('additional_primary_pins', []):
        verify(p)
    mirror_sources.append(s)
assert len(mirror_sources) == 3
old_papers = {str(s.get('paper_id', s.get('source_id', s.get('id')))) for s in old_corpus['sources']}
new_papers = {s['paper_id'] for s in mirror_sources}
foundation = load(desc['root_version_pinned_foundation_review']['path'])
assert foundation['source_version']['publication_year'] == 2021
assert foundation['full_PDF_sha256'] is None and not foundation['full_PDF_bytes_captured']
corpus = write('corpus-delta-v1.json', {
    'schema': 'Theory368SupplementCorpusDelta-v1', 'predecessor': pin(OLD_CORPUS_PATH),
    'old17_source_records_preserved': True, 'new_primary_papers': mirror_sources,
    'new_primary_paper_count': 3, 'combined_primary_paper_count_as_root_expected': 20,
    'count_boundary': '17 inherited primary-source records plus3 fresh paper records; additional TeX files are companions, not additional papers.',
    'selected_statement_reading_only': True, 'whole_papers_verified': False,
    'source_theorems_imported': 0, 'root_math_review': pin(REVIEW_PATH),
    'source_inventory': {'inherited_cards': 35, 'new_cards': 3, 'draft_union': 38,
                         'actual_current_publication': False},
    'geometry_foundation': foundation, 'geometry_foundation_review': desc['root_version_pinned_foundation_review'],
    'full_geometry_PDF_sha256': None, 'mirror_writes': 0, 'downloads': 0,
    'Source_instances': 0, 'native_constructor_calls': 0, 'automatic_promotions': 0,
    'pipeline_stage': 'root-scoped-mathematics-adjudicated, current atlas publication pending',
    'roles': ['fresh cross-paper/surprise reader', 'fresh geometric receiver skeptic',
              'root receiver-local adjudicator', 'fresh trajectory/corpus reference exporter']})

kind_counts = dict(sorted(collections.Counter(r['record_kind'] for r in records).items()))
families = dict(sorted(collections.Counter(r['mathematical_family'] for r in records).items()))
card = write('model-card-v1.json', {
    'schema': 'Theory368SupplementReferenceModelCard-v1', 'predecessor': pin(OLD_CARD_PATH),
    'raw_reference_episodes': 60, 'canonical_reference_episodes': 60,
    'predecessor_reference_episodes': 355, 'logical_append_union_reference_episodes': 415,
    'root_base_adjudication_companions': 44, 'supplement_scoped_claim_families': 4,
    'pending_directions': 4, 'written_hostile_boundary_companions': 4,
    'formal_carry_companions': 1, 'primary_source_companions': 3,
    'reference_action_steps': 60, 'native_action_steps': 0,
    'record_kinds': kind_counts, 'reference_family_counts': families,
    'old20_proof_cohorts_unchanged': old_families,
    'evaluation_dependency_blocks': [
        {'block': 'actual-contact-Ricci-Gamma-compact-carrier', 'families': [contact],
         'all_result_proof_query_guard_review_companions_together': True},
        {'block': 'original-poly-and-enriched-Q-character-coefficients',
         'families': coefficient_dependencies + ['character-indexed-original-poly-power', 'enriched-Q-graph-Koszul-pinch'],
         'all_result_proof_query_guard_review_companions_together': True}],
    'independent_statistical_families_claimed': 0, 'effective_training_sample_size': 0,
    'training_eligible_examples': 0, 'trained': False, 'model': None, 'weights': None,
    'model_calls': 0, 'learned_inference': False, 'Source_instances': 0,
    'native_constructor_calls': 0, 'automatic_promotions': 0,
    'holdouts': {
        'temporal': {'scored': False, 'policy': 'All368–371 origins evaluation-only; no later visibility relabeled first origin.',
                     'reason': 'No model or eligible native state/action training trajectories.'},
        'whole_lineage': {'scored': False, 'policy': 'Hold out complete conservative dependency blocks, including all companions.',
                         'reason': 'Source/proof cohorts are not statistical independence certificates.'},
        'masked_route': {'scored': False, 'reason': 'No executable learned route-recovery suite.'}},
    'hostile_abstention': {'new_automatic_policy_trials': 0, 'new_written_boundary_references': 4,
                          'inherited_literal_guard_trials': 12, 'inherited_bad_casts_rejected': 6,
                          'inherited_scoped_inputs_retained': 6,
                          'boundary': 'Inherited counts cite prior exact declared-interface receipt; new written references are not policy/native gate evaluations.'},
    'equal_checker_budget': {'new_comparisons': 0, 'inherited_uniform_symbolic': 12,
                            'inherited_typed_overlap_symbolic': 12,
                            'learned_comparison': None, 'learned_gain_claimed': False},
    'useful_partial_constructions': {'root_base_written_receivers': 44, 'supplement_scoped_capsules': 4,
                                    'new_executable_native_routes': 0, 'broad_parent_closures': 0},
    'leakage_audit': {'features_emitted': False, 'training_labels_emitted': False,
                     'excluded_features': old_card['leakage_audit']['excluded_model_features'],
                     'old_records_immutable': True, 'companion_not_independent': True,
                     'later_root_review_not_original_discovery': True, 'unknown_not_negative': True,
                     'status': 'PASS reference-only provenance discipline; not learned-data leakage certification'},
    'readiness': {'supervised_training': False, 'return_conditioning': False,
                  'reinforcement_training': False, 'eligible_native_state_action_replay': False,
                  'equal_budget_learned_holdout_gain': False, 'ESS_supports_model_capacity': False},
    'formal_scope': lean['formal_scope'], 'formal_narrow_receipt': pin(LEAN_PATH),
    'storage': 'Compact repository reference delta only; external poly-ml storage untouched.',
    'remaining': ['Full original293 Source run completion and owner closure.',
                  'Actual current publication/config/manual/native-version pins and current watches.',
                  'Continuity ledger/coverage/closure pins and final append-only export.']})

validation = write('validation-v1.json', {
    'schema': 'Theory368SupplementReferenceValidation-v1', 'status': 'PASS',
    'records': 60, 'required_fields_and_state_hashes': 60, 'unique_ids': 60,
    'ids_disjoint_from_predecessor': True, 'predecessor_records': 355,
    'old_record_content_untouched': True, 'old20_cohort_mapping_preserved': True,
    'root_base_components': 44, 'root_supplement_questions': 4, 'root_supplement_local_results': 4,
    'local_guards_match_root_review': True, 'physical_pins_verified': len(VERIFIED),
    'new_primary_mirror_papers': 3, 'geometry_full_PDF_digest_null': True,
    'actual_Lean_receipt_exit_code': 0, 'formal_claim_boundary_preserved': True,
    'Source_instances': 0, 'native_constructor_calls': 0, 'automatic_promotions': 0,
    'mathematical_checkers_rerun': 0, 'training_examples': 0,
    'unknown_unexamined_routes_negative_labeled': 0,
    'actual_current_publication_and_watch_pending': True})
manifest = write('manifest-v1.json', {
    'schema': 'Theory368SupplementTrajectoryManifest-v1', 'status': 'bounded-advisory-export-complete',
    'expected_goals': pin(GOAL_PATH), 'exporter': pin(Path(__file__).relative_to(ROOT)),
    'schema_reference': schema, 'dataset': data_pin, 'model_card': card,
    'corpus_delta': corpus, 'validation': validation,
    'predecessor': pin(OLD_DATA_PATH), 'root_base_adjudication': pin(BASE_PATH),
    'root_supplement_descriptor': pin(DESC_PATH), 'root_supplement_math_review': pin(REVIEW_PATH),
    'full_current_publication_export_pending': True,
    'reference_records': 60, 'logical_append_union_records': 415,
    'effective_training_sample_size': 0, 'automatic_promotions': 0,
    'verified_inputs': [VERIFIED[k] for k in sorted(VERIFIED)],
    'root_sole_publication_boundary': True, 'writes_limited_to_existing_postchange_child': True})
print(json.dumps({'status': 'PASS', 'manifest': manifest, 'dataset': data_pin,
                  'reference_records': len(records), 'physical_pins_verified': len(VERIFIED)}))
