"""Freeze advisory conditioned halo and grouped trajectory-policy records.

Adapted from Theory276. No atlas/grammar writes, learning, promotion or
mathematical execution. The inherited installer rejects content collisions.
"""

import argparse
from copy import deepcopy
from hashlib import sha256
import json

from theory257_adjudication import ROOT, file_sha, install, json_data

BASE = 'c94227d06f53c51fafcf741b5cd1ff0f49ddc5b5'

FAMILIES = [
    {
        'name': 'actual-residual-product-correspondence',
        'source_type': 'ActualSignedAffineResidualCycle',
        'target_type': 'ProperAntiCharacterChowPushforwardPresentation',
        'actions': ['recover actual residual equations', 'construct finite normalization',
                    'check generic residual multiplicity', 'construct product torsor',
                    'close graph for proper signed pushforward'],
        'residual': ['evaluate actual signed ambient pushforward',
                     'entire support kernel', 'specified projective endpoint boundary'],
        'guards': ['C base with rational Chow coefficients', 'same residual and signs',
                   'degree4 on named open', 'full-X proper graph distinct from open map'],
        'proofs': ['theory277-hodge.md', 'theory277-hodge.json',
                   'theory277-hodge-review.json', 'theory277-corpus.json'],
        'origin': 'manual receiver-local mathematics',
    },
    {
        'name': 'native-arithmetic-jets',
        'source_type': 'IntegerPolynomialOnNativeLeftShift',
        'target_type': 'CoherentNativeInvisiblePolynomialModule',
        'actions': ['construct nilpotent Bezout inverse', 'compare integral resolutions',
                    'dualize with coherent Jordan action', 'test all-prime content obstruction',
                    'derive equivariant mapping fiber', 'split rational primary filtration'],
        'residual': ['nonsplit primitive irreducible nonvanishing',
                     'native composition algebra', 'geometric perfectoid descent adapter'],
        'guards': ['actual solid products before t-localization',
                   'coprime b>=2 for nonzero linear jets',
                   'nonzero integer polynomial for content criterion',
                   'C tensor_Z Q scalars only', 'coherent maps not naive centralizers'],
        'proofs': ['theory277-solid.md', 'theory277-solid.json',
                   'theory277-solid-review.json'],
        'origin': 'manual receiver-local mathematics',
    },
    {
        'name': 'weighted-root-collision-law',
        'source_type': 'PositiveIntegerWeightedA2RootBoundary',
        'target_type': 'MellinCollisionLawAndBoundedExactCoverCertificate',
        'actions': ['expand integral moments', 'construct positive beta coupling',
                    'retain Mellin strip and pole order', 'reconstruct local blowup threshold',
                    'separate equal-total finite invariants', 'check supplied finite constructor'],
        'residual': ['nonabelian or building realization',
                     'general geometric comparison', 'noninteger-weight extension'],
        'guards': ['positive integer weights', 'normalized positive Haar trace',
                   'probability law is not operator factorization',
                   'double-pole logarithm retained',
                   'bounded supplied constructor is separate from analytic proof'],
        'proofs': ['theory277-spectral.md', 'theory277-spectral.json',
                   'theory277-spectral-review.json', 'theory277-native.md',
                   'theory277-native.json'],
        'origin': 'manual mathematics with source-scoped terminating summation and separate supplied constructor',
    },
    {
        'name': 'canonical-unary-reading-and-finite-calibration',
        'source_type': 'FrozenReceiverQualifiedReadingQuestionsAndSuppliedFiniteComplexes',
        'target_type': 'BoundedPortfolioAndDetectorCalibrationReceipts',
        'actions': ['freeze receiver-qualified questions', 'canonicalize unary occurrences only',
                    'compare every baseline candidate section', 'retain lexical and producer debt',
                    'correct literal execution contract before calls', 'probe actual relations and detector'],
        'residual': ['semantic denial classifier absent', 'generic record-to-port producer absent',
                     'no finite-to-Chow or finite-to-solid comparison', 'no ingredient novelty'],
        'guards': ['parent source slice only', 'ordered multi-input roles retained',
                   'equal declared budgets not equal runtime', 'one known calibration family',
                   'later weighted-root constructor excluded from search origin'],
        'proofs': ['theory277-search.md', 'theory277-search-audit.json',
                   'theory277-search-full-sections.json', 'theory277-search-probes.json',
                   'theory277-search-probe-correction.md',
                   'theory277-search-probe-correction-freeze.json'],
        'origin': 'prospective symbolic policy comparison and known-recipe supplied-input calibration',
    },
]


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return {'path': path, 'sha256': file_sha(ROOT / path)}


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def cards(halo):
    return sorted([{'client_id': c['client_id'], **deepcopy(o)}
                   for c in halo['clients'] for o in c['obligations']], key=lambda r: r['id'])


def compact(rows):
    return sorted([{k: row[k] for k in ('id', 'expected_type', 'discharge_test', 'status')}
                   for row in rows], key=lambda r: r['id'])


def build():
    old = read('theory276-conditioned-halo.json')
    blind = read('theory277-blind-halo.json')
    parent_manifest = read('halo-deltas/theory276/manifest.json')
    assert cards(old) == parent_manifest['conditioned_obligation_cards']
    assert cards(old) == blind['inherited_obligation_cards']
    clients = deepcopy(old['clients'])
    by = {c['client_id']: c for c in blind['clients']}
    delta = {
        'classical-hodge': (
            'actual residual normalization, degree4 product torsor and full-affine proper signed correspondence',
            'evaluate actual anti-character pushforward; entire support kernel and projective endpoint remain',
            ['theory277-hodge.md', 'theory277-hodge-review.json']),
        'condensed-perfectoid': (
            'native coherent arithmetic jets, all-polynomial primitive-content criterion and derived equivariant maps',
            'specified geometric/perfectoid tower and effective descent remain; nonsplit primitive nonvanishing is not classified',
            ['theory277-solid.md', 'theory277-solid-review.json']),
        'discrete-lie': (
            'scoped weighted abelian A2 collision law and exact finite-cover separator',
            'building/lattice globalization, measurable boundary and rigidity remain',
            ['theory277-spectral.md', 'theory277-spectral-review.json', 'theory277-native.md']),
        'categorical-kahler': (
            'unchanged', 'same-carrier nonlinear moment and native geometric arrow remain', []),
    }
    for client in clients:
        cid = client['client_id']
        b = by[cid]
        spec = read(f'benchmark-clients/{cid}-v31.json')
        literal = [o for o in blind['inherited_obligation_cards'] if o['client_id'] == cid]
        assert compact(client['obligations']) == compact(literal) == compact(spec['hard_obligations'])
        assert client['unchanged_spec_digest'] == b['unchanged_spec_digest'] == spec['digest']
        description, residual, proofs = delta[cid]
        inherited_residual = deepcopy(client['residual_after'])
        client.update(
            delta=description, residual_after=residual,
            inherited_receiver_residual=inherited_residual,
            frontier_evidence=[pin(p) for p in proofs], blind_result=b['blind_result'],
            residual_before=deepcopy(spec['normalized_residuals']),
            standing_residual_ASTs=deepcopy(spec['normalized_residuals']),
            route_change_class='scoped receiver advance' if proofs else 'unchanged',
            conditioned_deep_attack=cid in ('classical-hodge', 'condensed-perfectoid'),
            authority='advisory conditioned packet; independent scoped review; main admission external',
            standing_obligation_ASTs_unchanged=True,
            typed_trigger_outcome='scoped native residual or receiver advance, not standing output' if proofs else 'no typed native output supplied',
        )
    halo = {
        'schema': 'Theory277ConditionedHalo-v1', 'baseline_commit': BASE, 'clients': clients,
        'source': pin('theory277-conditioned-halo.md'),
        'blind_packet': pin('theory277-blind-halo.json'),
        'parent_conditioned_receipt': pin('theory276-conditioned-halo.json'),
        'registry_pin': pin('benchmark-clients/manifest-v31.json'),
        'all_fifteen_hard_gates_remain_open': True, 'hard_obligations_discharged': 0,
        'inherited_scoped_exchange_discharge': True,
        'orthogonal_corpus': pin('theory277-corpus.json'),
        'no_change_clients': ['categorical-kahler'],
        'affected_dependency_closure': ['actual-affine-residual', 'native-arithmetic-polynomial-action', 'weighted-abelian-root-receiver'],
        'search_calibration_is_benchmark_adapter': False, 'automatic_promotions': 0,
    }
    assert cards(halo) == cards(old) and len(cards(halo)) == 15
    assert all(row['status'] == 'open' for row in cards(halo))
    versions = [pin(p) for p in [
        'atlas-deltas/theory276/atlas/manifest.json', 'atlas-deltas/theory276/grammar-manifest.json',
        'theory276-coordinate-delta.json', 'benchmark-clients/manifest-v31.json',
        'theory277-blind-halo.json', 'theory277-search-freeze-001.json',
    ]]
    rows = []
    for family in FAMILIES:
        features = {k: deepcopy(family[k]) for k in ('source_type', 'target_type', 'actions', 'guards')}
        features['residual_AST'] = {'op': 'persistent-receiver-debt', 'obligations': family['residual']}
        steps = []
        for index, action in enumerate(family['actions']):
            state = {'construction_AST': {'op': 'ordered-construction-prefix', 'actions': family['actions'][:index+1]},
                     'source_type': family['source_type'], 'target_type': family['target_type'],
                     'guards': family['guards'], 'residual_AST': features['residual_AST']}
            steps.append({'node': index, 'action': action,
                          'depends_on': [] if index == 0 else [index-1],
                          'curated_state': state, 'state_hash': digest(state)})
        rows.append({
            'schema': 'Theory277AdvisoryAtlasTrajectory-v1', 'campaign': 'Theory277',
            'baseline_commit': BASE, 'family': family['name'],
            'canonical_features': features, 'canonical_digest': digest(features),
            'construction_records': steps, 'versions': versions,
            'provenance': [pin(p) for p in family['proofs']],
            'origin': family['origin'], 'terminal_class': 'useful-partial',
            'authority_before': 'proposal', 'authority_after': 'scoped evidence and review reported; authoritative admission external',
            'manual_decision_required': True, 'automatic_promotions': 0,
            'state_hash_scope': 'curated prefix with persistent debt, not a historical execution trace',
            'future_training_status': 'not admitted to training; future temporal masks required',
        })
    probes = read('theory277-search-probes.json')
    audit = read('theory277-search-audit.json')
    assert (probes['native_attempts'], probes['checker_calls'], probes['detector_probes']) == (12, 9, 6)
    assert probes['mathematical_families'] == 1 and probes['new_native_interfaces'] == 0
    assert audit['event_hash_checks'] == 18 and audit['same_request_triples'] == 6
    for outcome in audit['outcomes']:
        assert outcome['arms']['canonical-unary']['canonical_new_vs_all_baseline_sections'] == []
    policy = {
        'schema': 'Theory277Policy-v1', 'baseline_commit': BASE,
        'source': pin('theory277-policy.md'), 'exporter': pin('apoly/theory277_auxiliary.py'),
        'protocol': pin('atlas-trajectory-synthesis-protocol.md'),
        'trajectories': rows, 'families': len(rows),
        'canonical_records': len(rows), 'action_steps': sum(len(r['construction_records']) for r in rows),
        'raw_provenance_references': sum(len(r['provenance']) for r in rows),
        'grouping_sizes': {r['family']: len(r['provenance']) for r in rows},
        'duplicate_quotient_size': None,
        'duplicate_metric_guard': 'provenance references are grouped, not claimed to be independent examples or literal duplicate records',
        'effective_independent_sample_size': None,
        'independence': 'four mathematical/export families; companion, source, review and repeated-arm receipts grouped; statistical independence not asserted',
        'canonicalization': 'local sequential addresses and sorted serialization; no unproved coherence quotient',
        'recurring_actions': ['advisory canonical export', 'deterministic symbolic baseline and guard evaluation'],
        'search_receipts': [pin(p) for p in ['theory277-search.md', 'theory277-search-audit.json',
                             'theory277-search-full-sections.json', 'theory277-search-probes.json']],
        'search_measurements': {
            'symbolic_runs': 18, 'equal_request_triples': 6,
            'retrieval_native_checker_calls': audit['search_native_checker_calls'],
            'native_attempts': 12, 'primitive_checker_calls': 9, 'exact_detector_probes': 6,
            'calibration_mathematical_families': 1, 'ingredient_novelty_over_all_parent_sections': 0,
            'source_origin': 'known recipe plus supplied finite inputs, not discovery',
            'declared_equal_budgets_are_equal_runtime': False,
            'semantic_denial_classifier_present': False,
        },
        'separate_native_constructor': {
            'record': pin('theory277-native.json'), 'description': pin('theory277-native.md'),
            'family': 'weighted-root-collision-law', 'search_origin': False,
            'search_frozen_rule_interface_counts': [79, 85],
            'later_rule_interface_counts': [80, 86], 'catalogue_sections': 54,
            'runtime_analytic_proof': False, 'generic_atlas_record_binding': False,
        },
        'learning_readiness': {
            'gate': 'closed', 'training_enabled': False, 'weights_written': False,
            'return_conditioning_enabled': False, 'reinforcement_learning_enabled': False,
            'temporal_holdout': False, 'whole_lineage_holdout': False,
            'learned_hostile_abstention': None, 'calibration': None, 'equal_checker_learned_gain': None,
            'leakage_audit': 'final curation sees outcomes; later reviews, terminal data and same-family companions require masking and whole-family splits',
        },
        'automatic_promotions': 0,
    }
    assert policy['families'] == 4 and policy['action_steps'] == 23
    install('theory277-policy.json', json_data(policy))
    install('theory277-conditioned-halo.json', json_data(halo))
    manifest = {
        'schema': 'Theory277HaloManifest-v1', 'baseline_commit': BASE,
        'parent_manifest': pin('halo-deltas/theory276/manifest.json'),
        'conditioned_receipt': pin('theory277-conditioned-halo.json'),
        'packets': [pin(p) for p in ['theory277-blind-halo.json', 'theory277-corpus.json', 'theory277-policy.json']],
        'parent_obligation_count': 15, 'target_obligation_count': 15, 'delta_obligation_count': 0,
        'conditioned_obligation_cards': cards(halo),
        'parent_obligation_digest': digest(cards(old)), 'target_obligation_digest': digest(cards(halo)),
        'obligation_roundtrip_validated': True, 'standing_residual_ASTs_unchanged': True,
        'all_cards_open': True, 'global_hard_obligations_discharged': 0, 'automatic_promotions': 0,
    }
    install('halo-deltas/theory277/manifest.json', json_data(manifest))
    return check()


def check():
    policy = read('theory277-policy.json')
    halo = read('theory277-conditioned-halo.json')
    manifest = read('halo-deltas/theory277/manifest.json')
    old = read('theory276-conditioned-halo.json')
    blind = read('theory277-blind-halo.json')
    assert cards(halo) == cards(old) == blind['inherited_obligation_cards'] == manifest['conditioned_obligation_cards']
    assert len(cards(halo)) == 15 and all(x['status'] == 'open' for x in cards(halo))
    assert manifest['target_obligation_digest'] == manifest['parent_obligation_digest'] == digest(cards(halo))
    for client in halo['clients']:
        spec = read(f"benchmark-clients/{client['client_id']}-v31.json")
        assert client['standing_residual_ASTs'] == client['residual_before'] == spec['normalized_residuals']
        assert compact(client['obligations']) == compact(spec['hard_obligations'])
    assert policy['families'] == policy['canonical_records'] == 4 and policy['action_steps'] == 23
    assert not policy['learning_readiness']['training_enabled']
    assert policy['effective_independent_sample_size'] is None
    for record in (policy, halo, manifest):
        assert record['automatic_promotions'] == 0
    pins = set()

    def visit(value):
        if isinstance(value, dict):
            if 'path' in value and 'sha256' in value:
                assert file_sha(ROOT / value['path']) == value['sha256'], value['path']
                pins.add(value['path'])
            for item in value.values():
                visit(item)
        elif isinstance(value, list):
            for item in value:
                visit(item)

    for record in (policy, halo, manifest):
        visit(record)
    for row in policy['trajectories']:
        assert row['canonical_digest'] == digest(row['canonical_features'])
        for index, step in enumerate(row['construction_records']):
            assert step['node'] == index
            assert step['depends_on'] == ([] if index == 0 else [index-1])
            assert step['state_hash'] == digest(step['curated_state'])
    return {'families': 4, 'actions': 23, 'hard_obligations': 15,
            'standing_residual_ASTs_identical': True, 'pins_checked': len(pins),
            'native_attempts': 12, 'primitive_checker_calls': 9, 'detector_probes': 6,
            'training_enabled': False, 'automatic_promotions': 0}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    print(json.dumps(check() if args.check else build(), sort_keys=True, indent=2))
