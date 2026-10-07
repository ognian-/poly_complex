#!/usr/bin/env python3
"""Freeze Theory351 bounded exact proposals, feedback and benchmark receipts.

Importing performs no writes or checks. A run refuses every existing output.
Only local reviewed mathematical receivers are called; no atlas mutation,
promotion, training, corpus download or archival replay occurs.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
import theory351_geometry as geometry
import theory351_period as period

CAMPAIGN = 'Theory351'
BASELINE = '7e8b24b60cf16e7ae44a801cecb7752e6b986376'
BLIND_SHA = '484eae86bf4d241f9342d59cd3265d46e8d9f753b981c04548a7bebac9e6c6cd'
OUTPUT_PATHS = (
    'theory351-policy-lane.json', 'theory351-policy-lane.md',
    'theory351-conditioned-halo.json', 'theory351-conditioned-halo.md',
    'halo-deltas/theory351/manifest.json',
)
FAMILIES = {
    'period': 'retained-four-flux-affine-Latin-period-distance',
    'geometry': 'actual-integral-Segre-higher-composition-and-choice',
}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def pin(path):
    payload = (ROOT / path).read_bytes()
    return {'path': path, 'sha256': sha256(payload).hexdigest(), 'bytes': len(payload)}


def load(path):
    return json.loads((ROOT / path).read_text())


def action(family, label, packet, *, expected='accepted', claim=None, output_sort=None):
    module = period if family == 'period' else geometry
    return {
        'family': family, 'label': label, 'expected': expected,
        'ast': {'op': 'receiver-local-proposal', 'source_sort': module.INPUT_SORT,
                'target_sort': output_sort or module.OUTPUT_SORT,
                'packet': deepcopy(packet), 'retained_claim_check': deepcopy(claim)},
    }


def period_packet(fluxes, polarity=1):
    packet = period.fixture()
    packet['cochain'] = period.prior.cochain_rows(period.family_input(fluxes, polarity))
    return packet


def suite():
    """Literal action set, frozen before checker execution; labels never rank."""
    rows = []
    p = period.fixture()
    bad = deepcopy(p); bad['receiver'] = 'completed Work2 torus with C4=81'
    rows.append(action('period', 'completed-receiver-cast', bad, expected='rejected'))
    rows.append(action('period', 'simultaneous-wrapped-four-flux-lift', p))
    bad = deepcopy(p); bad['root'] = False
    rows.append(action('period', 'boolean-retained-root', bad, expected='rejected'))
    reflected = period_packet((Fraction(2, 5), Fraction(-2, 5), Fraction(1, 3), Fraction(-1, 7)), -1)
    rows.append(action('period', 'reflected-two-thirds-attachment-family', reflected))
    bad = deepcopy(p); bad['cochain'][0][1] = 0.125
    rows.append(action('period', 'floating-coefficient', bad, expected='rejected'))
    bad = deepcopy(p); bad['cochain'][1][0] = bad['cochain'][0][0]
    rows.append(action('period', 'duplicate-native-cell-address', bad, expected='rejected'))
    bad = deepcopy(p); bad['cochain'] = period.prior.cochain_rows({})
    rows.append(action('period', 'attachment-phases-outside-proved-family', bad, expected='rejected'))
    rows.append(action('period', 'four-half-phase-ties-and-two-unit-wrap',
                       period_packet((Fraction(1, 2),) * 4)))
    rows.append(action('period', 'optimal-affine-sign-reflection',
                       period_packet((Fraction(2, 5),) * 4)))
    bad = deepcopy(p); bad['retained_four_cells'] = 1
    rows.append(action('period', 'geometric-four-chain-to-Work2-C4-cast', bad, expected='rejected'))
    rows.append(action('period', 'family-distance-to-global-rank84-radius-promotion',
                       p, expected='rejected', claim={'op': 'value-equality',
                       'path': ['full_rank84_optimum_claimed'], 'value': True}))
    rows.append(action('period', 'literature-card-to-building-chain-map-cast',
                       {'schema': 'LiteratureMechanismCard', 'claim': 'tree packing'},
                       expected='rejected', output_sort='EquivariantChainMap'))

    g = geometry.fixture()
    bad = deepcopy(g); bad['cover_degrees'] = [0, 3]
    rows.append(action('geometry', 'zero-cover-degree', bad, expected='rejected'))
    rows.append(action('geometry', 'literal-integral-four-filler', g))
    bad = deepcopy(g); bad['cover_degrees'] = [True, 3]
    rows.append(action('geometry', 'boolean-cover-degree', bad, expected='rejected'))
    bad = deepcopy(g); bad['cover_degrees'] = [9, 3]
    rows.append(action('geometry', 'ingress-power-outside-eight', bad, expected='rejected'))
    bad = deepcopy(g); bad['chain_convention'] = 'normalized singular chains; discard constant caps'
    rows.append(action('geometry', 'erase-unnormalized-pole-caps', bad, expected='rejected'))
    triple = geometry.fixture('triple-coherence-residual', cover_degrees=[2, 2], third_cover_degree=2)
    rows.append(action('geometry', 'closed-nonzero-triple-choice-residual', triple))
    rows.append(action('geometry', 'closed-four-residual-to-literal-strict-coherence',
                       triple, expected='rejected', claim={'op': 'value-equality',
                       'path': ['literal_strict_coherence'], 'value': True}))
    choice = geometry.fixture('ambient-filler-ambiguity', ambiguity_multiple=-2)
    rows.append(action('geometry', 'ambient-quadric-Omega-choice-retained', choice))
    rows.append(action('geometry', 'sphere-H4-vanishing-to-ambient-quadric-H4-zero',
                       choice, expected='rejected', claim={'op': 'value-equality',
                       'path': ['H4_quadric'], 'value': '0'}))
    rows.append(action('geometry', 'equal-ruling-restriction-to-equal-ambient-extension',
                       choice, expected='rejected', claim={'op': 'ambient-cover-degrees-equal'}))
    rows.append(action('geometry', 'actual-postcomposition-preserves-filler-boundary',
                       geometry.fixture('literal-filler-postcomposition', realization='conic-normalization')))
    rows.append(action('geometry', 'null-homology-to-emitted-five-chain',
                       triple, expected='rejected', claim={'op': 'value-equality',
                       'path': ['five_chain_status'], 'value': 'explicit integral five-chain emitted'}))
    rows.append(action('geometry', 'higher-chain-output-to-filtered-period-square',
                       g, expected='rejected', output_sort='FilteredPeriodComparison'))
    bad = deepcopy(g); bad['coefficient'] = 'F4 algebraic maps and complex singular chains'
    rows.append(action('geometry', 'finite-field-to-complex-singular-coefficient-cast', bad, expected='rejected'))
    bad = deepcopy(g); bad['orientation'] = 'unmarked orientation; equal target vertices suffice'
    rows.append(action('geometry', 'erase-actual-map-orientation-data', bad, expected='rejected'))
    rows.append(action('geometry', 'source-existential-filler-to-native-map-data',
                       {'schema': 'LiteratureMechanismCard', 'claim': 'abstract chain homotopy exists'},
                       expected='rejected'))
    return rows


def rank_features(row):
    """Only literal ingress shape and a structural cost hint, never outcomes."""
    ast = row['ast']; p = ast['packet']
    module = period if row['family'] == 'period' else geometry
    compatible = (ast['source_sort'] == module.INPUT_SORT and ast['target_sort'] == module.OUTPUT_SORT
                  and type(p) is dict and p.get('schema') == module.SCHEMA and p.get('mode') in module.MODES)
    if row['family'] == 'period':
        compatible = compatible and p.get('receiver') == period.RETAINED
        compatible = compatible and type(p.get('root')) is int and p['root'] in range(81)
        compatible = compatible and set(p) == {'schema', 'mode', 'receiver', 'root', 'cochain'}
        cost = len(p.get('cochain', [])) if type(p.get('cochain')) is list else 100000
    else:
        compatible = compatible and p.get('receiver') == 'fixed smooth Segre quadric'
        compatible = compatible and p.get('coefficient') == 'Z singular chains and Q algebraic maps embedded in C'
        compatible = compatible and p.get('orientation') == 'inherited 349 capped cycles'
        compatible = compatible and p.get('chain_convention') == 'unnormalized singular chains with actual map interpolation'
        compatible = compatible and p.get('automatic_promotions') == 0
        degrees = p.get('cover_degrees')
        compatible = compatible and type(degrees) is list and len(degrees) == 2
        if compatible:
            compatible = all(type(v) is int and 1 <= v <= geometry.MAX_INPUT_POWER for v in degrees)
        cost = {'integral-four-filler': 8, 'literal-filler-postcomposition': 12,
                'ambient-filler-ambiguity': 16, 'triple-coherence-residual': 24}.get(p.get('mode'), 100000)
    return {'static_ingress_compatible': bool(compatible), 'structural_cost_hint': cost}


def execute(row):
    """One exact proposal checker; inner receiver call accounting is separate."""
    ast = row['ast']; module = period if row['family'] == 'period' else geometry
    calls = 0; output = None
    try:
        if ast['source_sort'] != module.INPUT_SORT or ast['target_sort'] != module.OUTPUT_SORT:
            raise ValueError('literal source/target sort mismatch: native benchmark or literature cast absent')
        calls += 1
        output = module.receive_packet(deepcopy(ast['packet']))
        if output.get('accepted') is not True or output['analysis']['result']['output_sort'] != module.OUTPUT_SORT:
            raise ArithmeticError('receiver acceptance/output-sort contract')
        if output.get('automatic_promotions') != 0:
            raise ArithmeticError('automatic promotion invariant')
        construction = output['analysis']['result']['construction']
        claim = ast['retained_claim_check']
        if claim:
            if claim['op'] == 'value-equality':
                value = construction
                for part in claim['path']: value = value[part]
                if value != claim['value']:
                    raise ValueError('actual retained receiver output falsifies the requested stronger claim')
            elif claim['op'] == 'ambient-cover-degrees-equal':
                degrees = construction['same_first_ruling_cover_extensions']['integral_H4_pushforward_degrees']
                if degrees[0] != degrees[1]:
                    raise ValueError('same ruling restriction has distinct actual ambient H4 pushforward degrees')
            else:
                raise ValueError('unreviewed claim-check operation')
        terminal = ('useful-partial' if row['family'] == 'geometry' and
                    ast['packet']['mode'] == 'triple-coherence-residual' else 'validated')
        return {'status': 'accepted', 'terminal_class': terminal, 'output': output,
                'output_sha256': digest(output), 'receiver_calls': calls, 'proposal_checker_calls': 1}
    except (ValueError, TypeError, KeyError, ArithmeticError, ZeroDivisionError) as error:
        rejection = {'status': 'rejected', 'terminal_class': 'invalid',
                     'error_class': type(error).__name__, 'error': str(error),
                     'receiver_calls': calls, 'proposal_checker_calls': 1}
        if output is not None:
            rejection['partial_receiver_output_before_claim_rejection'] = output
            rejection['partial_receiver_output_sha256'] = digest(output)
        return rejection


def baseline(name, rows, order):
    results = []; first = None
    for position, index in enumerate(order, 1):
        result = execute(rows[index]); results.append((index, result))
        if first is None and result['status'] == 'accepted': first = position
    return {'name': name, 'proposal_order': order, 'checker_budget': len(rows),
            'proposal_checker_calls': len(results),
            'receiver_calls': sum(result['receiver_calls'] for _, result in results),
            'accepted': sum(result['status'] == 'accepted' for _, result in results),
            'hostile_rejections': sum(result['status'] == 'rejected' for _, result in results),
            'checker_calls_to_first_useful_result': first,
            'complete_route_recovery': 'unavailable: local single-action constructions only',
            'result_digests_in_original_order': {str(i): digest(result) for i, result in results},
            'output_digests': {str(i): result.get('output_sha256') for i, result in results}}


def trajectory(index, row, result, pins):
    module = period if row['family'] == 'period' else geometry
    ast = deepcopy(row['ast'])
    if row['family'] == 'period' and type(ast['packet'].get('cochain')) is list:
        ast['packet']['cochain'].sort(key=lambda value: value[0])
    before = {'source_sort': ast['source_sort'], 'target_sort': ast['target_sort'],
              'packet_sha256': digest(ast['packet']), 'remaining_checker_budget': 1,
              'native_realization_debt': 'no standing-client native output implied'}
    residual = ({'op': 'exact-guard-rejection', 'error': result['error']} if result['status'] == 'rejected'
                else {'op': 'remaining-native-producer', 'receiver': 'standing v31 clients',
                      'missing': 'named filtered Chow-period square and other standing-native producers'})
    after = {'local_status': result['status'], 'residual_ast': residual,
             'remaining_checker_budget': 0, 'output_sha256': result.get('output_sha256')}
    record = {
        'schema': 'AtlasTrajectory-v1', 'trajectory_id': f't351-{index:02d}',
        'campaign': CAMPAIGN, 'frozen_commit': BASELINE,
        'origin_class': 'receiver-local mathematical construction and adversarial mutation',
        'companion_group': FAMILIES[row['family']], 'canonical_construction_ast': ast,
        'dependency_partial_order': [['typed-proposal', 'exact-receiver-and-claim-check']],
        'source_interface': module.INPUT_SORT, 'target_interface': ast['target_sort'],
        'version_pins': {key: pins[key] for key in ('atlas', 'grammar', 'coordinates', 'benchmark_manifest')},
        'environment_digest': pins['environment_sha256'],
        'visible_slice': 'two local Theory351 receivers; frozen Theory350 metadata; no global route search',
        'state_hashes': [digest(before), digest(after)],
        'steps': [{'action': 'typed-proposal', 'state': before, 'ast': ast,
                   'substitutions': {}, 'guards': rank_features(row)},
                  {'action': 'exact-receiver-and-claim-check', 'state': after,
                   'checker_request': ast, 'checker_result': result}],
        'terminal_class': result['terminal_class'], 'authority_before': 'proposal',
        'authority_after': 'advisory receiver execution; root manual adjudication required',
        'automatic_promotions': 0, 'benchmark_discharge': False,
        'provenance': {'label': row['label'], 'expected_result': row['expected'],
                       'blind': False, 'literature_exposed': True, 'retrieval_used': False,
                       'learned_model': None, 'decoding_budget': 1,
                       'manual_decision': 'root publication boundary pending'},
    }
    record['canonical_digest'] = digest(record)
    return record


def benchmark_clients(blind):
    clients = []
    for old in blind['clients']:
        path = old['spec_path']; spec = load(path); specpin = pin(path)
        if specpin['sha256'] != old['baseline_spec_file_sha256']:
            raise SystemExit('Standing specification changed: '+path)
        gates = spec['hard_obligations']
        if gates != old['hard_obligations'] or any(gate['status'] != 'open' for gate in gates):
            raise SystemExit('Standing gates/types/tests changed: '+path)
        if old['residual_before'] != old['residual_after']:
            raise SystemExit('Blind residual equality failed: '+path)
        reason = ('actual same-quadric integral four-fillers and ambient choice witnesses strengthen a bounded geometric relation component; the named filtered Chow-period square remains absent'
                  if spec['client_id'] == 'classical-hodge' else
                  'new outputs lack the standing receiver and its required native producer/certificate')
        nochange = {
            'schema': 'ConditionedNoChangeReceipt-v1', 'client_id': spec['client_id'],
            'spec_version': 31, 'status': 'unchanged-open', 'hard_gate_count': len(gates),
            'hard_discharges': 0, 'spec_digest_before': old['baseline_spec_digest'],
            'spec_digest_after': spec['digest'],
            'spec_file_sha256_before': old['baseline_spec_file_sha256'],
            'spec_file_sha256_after': specpin['sha256'],
            'residual_digest_before': old['baseline_residual_digest'],
            'residual_digest_after': old['after_residual_digest'],
            'changed_standing_inputs': [], 'reason': reason,
            'reopening_condition': spec['reopening_policy'], 'automatic_promotions': 0,
        }
        nochange['digest'] = digest(nochange)
        clients.append({'client_id': spec['client_id'], 'specification': specpin,
                        'no_change_receipt': nochange,
                        'hard_gates': [{'id': gate['id'], 'expected_type': gate['expected_type'],
                            'exact_discharge_test': gate['discharge_test'],
                            'status': 'unchanged-open', 'hard_discharge': False,
                            'normalized_residual': residual['ast'],
                            'residual_sha256': digest(residual['ast'])}
                            for gate, residual in zip(gates, old['residual_after'])]})
    if len(clients) != 4 or sum(len(client['hard_gates']) for client in clients) != 15:
        raise SystemExit('Four-client/fifteen-gate registry mismatch.')
    return clients


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root', type=Path, default=ROOT)
    args = parser.parse_args(); out = args.output_root.resolve()
    if any((out / path).exists() for path in OUTPUT_PATHS):
        raise SystemExit('Refusing to overwrite a frozen Theory351 receipt.')
    if pin('theory351-blind-halo.json')['sha256'] != BLIND_SHA:
        raise SystemExit('Frozen blind packet mismatch.')
    blind = load('theory351-blind-halo.json'); base = load('theory351-baseline.json')
    if base['commit'] != BASELINE or blind['repository_commit'] != BASELINE:
        raise SystemExit('Theory351 baseline mismatch.')
    source = load('theory351-source-packet.json')
    pinpaths = [
        'apoly/theory351_period.py', 'apoly/theory351_geometry.py',
        'theory351-period.md', 'theory351-period-evidence.json',
        'theory351-geometry.md', 'theory351-geometry-evidence.json',
        'theory351-source-packet.json', 'theory351-source-reading.md',
        'theory351-blind-halo.json', 'theory351-baseline.json',
        'theory351-geometry-envelope-audit.json',
        'apoly/theory350_period.py', 'apoly/theory350_geometry.py',
        'apoly/theory349_integral.py', 'apoly/theory349_geometry.py',
        'apoly/theory348_integral.py', 'atlas-trajectory-synthesis-protocol.md',
        'benchmark-halo-protocol.md',
    ]
    initial = [pin(path) for path in pinpaths]
    producer = pin(str(Path(__file__).resolve().relative_to(ROOT)))
    pins = {'repository_commit': BASELINE,
        'atlas': pin(base['data']['atlas']), 'grammar': pin(base['data']['grammar']),
        'coordinates': pin(base['data']['coordinates']),
        'benchmark_manifest': pin('benchmark-clients/manifest-v31.json'),
        'baseline_snapshot': pin('theory351-baseline.json'),
        'source_packet': pin('theory351-source-packet.json'),
        'frontier_code_proof_pins': initial,
        'blind_packet': pin('theory351-blind-halo.json'), 'producer': producer,
        'local_backend': 'stdlib local receive_packet plus exact claim guards; distinct from root native service activation',
        'python': platform.python_version()}
    pins['environment_sha256'] = digest(pins)
    rows = suite(); proposal_sha = digest([row['ast'] for row in rows])
    ordered = baseline('supplied-order-symbolic', rows, list(range(len(rows))))
    ranking = sorted(range(len(rows)), key=lambda i: (
        not rank_features(rows[i])['static_ingress_compatible'],
        rank_features(rows[i])['structural_cost_hint'], i))
    typed = baseline('typed-ingress-then-structural-cost', rows, ranking)
    results = [execute(row) for row in rows]
    expected_passes = all(result['status'] == row['expected'] for row, result in zip(rows, results))
    if not expected_passes:
        raise SystemExit('Hostile/valid expectation mismatch: '+str([
            (row['label'], result['status'], row['expected']) for row, result in zip(rows, results)
            if result['status'] != row['expected']]))
    reference = {str(i): digest(result) for i, result in enumerate(results)}
    if reference != ordered['result_digests_in_original_order'] or reference != typed['result_digests_in_original_order']:
        raise SystemExit('Deterministic receiver/claim replay mismatch.')
    if initial != [pin(path) for path in pinpaths] or producer != pin(producer['path']):
        raise SystemExit('Dependencies or producer changed during evaluation; no receipt frozen.')
    trajectories = [trajectory(i, row, result, pins) for i, (row, result) in enumerate(zip(rows, results))]
    terminals = {kind: sum(result['terminal_class'] == kind for result in results)
                 for kind in sorted({result['terminal_class'] for result in results})}
    policy = {
        'schema': 'Theory351TrajectoryLane-v1', 'campaign': CAMPAIGN,
        'role': 'fresh bounded conditioned verifier-constrained trajectory evaluator',
        'authority': 'advisory exact local executions; root manual adjudication is sole promotion boundary',
        'automatic_promotions': 0, 'version_pins': pins,
        'investigation_feedback': {
            'question': 'Which arbitrary four-flux lifts and actual higher-chain proposals execute with retained guards, and which strict-coherence, ambient-extension or missing-producer substitutions fail?',
            'proposal_set_sha256': proposal_sha,
            'proposal_freeze_order': 'literal AST set hashed before any evaluation call',
            'probe': 'two complete equal-budget symbolic orderings and deterministic replay',
            'feedback': {'accepted': sum(result['status'] == 'accepted' for result in results),
                         'rejected': sum(result['status'] == 'rejected' for result in results),
                         'all_named_expected_outcomes_pass': expected_passes},
            'unexamined_routes_are_negative_training_labels': False},
        'canonical_trajectories': trajectories,
        'canonicalization': {
            'raw_records': len(rows), 'canonical_records': len(trajectories), 'action_steps': 2*len(rows),
            'companion_quotient_families': 2,
            'family_packet_counts': {family: sum(FAMILIES[row['family']] == family for row in rows)
                                     for family in FAMILIES.values()},
            'terminal_class_counts': terminals,
            'serialization': 'sorted JSON, exact rational strings, sorted native addresses, retained face ordering and signs',
            'alpha_renaming': 'no free AST variables in this suite',
            'commuting_orders': 'no unproved action-order quotient',
            'companion_receipts_are_independent_samples': False,
            'distinct_hostile_witnesses_retained': True},
        'effective_sample_size': {'upper_bound_distinct_mathematical_families': 2,
            'conservative_independent_campaigns': 1,
            'training_effective_sample_claim': 'insufficient: bounded correlated constructions'},
        'baselines': [ordered, typed],
        'symbolic_baseline_definitions': {
            'supplied-order-symbolic': 'fixed interleaved proposal order; one exact proposal checker per row',
            'typed-ingress-then-structural-cost': 'static literal ingress compatibility then structural mode/term-count cost; no labels, outcomes, provenance or conclusions',
            'equal_budget': 'same complete action set, one exact checker per action; inner receiver calls separately reported'},
        'execution': {'scope': 'one frozen producer invocation; development checks excluded from canonical metrics',
            'suite_rows': len(rows), 'proposal_checker_calls': 3*len(rows),
            'receiver_calls': sum(result['receiver_calls'] for result in results)+ordered['receiver_calls']+typed['receiver_calls'],
            'accepted_literal_constructions': sum(result['status'] == 'accepted' for result in results),
            'hostile_rejections': sum(result['status'] == 'rejected' for result in results),
            'expected_guard_outcomes_pass': expected_passes,
            'hostile_abstention': 'all named bounded hostiles rejected; no global reliability claim',
            'equal_checker_budget_pass': ordered['proposal_checker_calls'] == typed['proposal_checker_calls'] == len(rows),
            'useful_partial': 'closed nonzero triple four-residual factors through P1; explicit five-chain missing',
            'complete_route_recovery': None,
            'maximal_ingress_audit': pin('theory351-geometry-envelope-audit.json'),
            'maximal_ingress_note': 'Root separate shared-invoke/wrap/SearchEngine audit admits all input-eight cases and derived products; no re-ingress or output cap inferred.'},
        'deterministic_replay': {'executions_per_proposal': 3, 'all_exact_result_hashes_equal': True,
                                 'changed_input_dependencies': False},
        'holdouts': {'temporal': 'unavailable: no learned model update',
                     'whole_lineage': 'unavailable: two correlated local mathematical families',
                     'learned_performance': 'unavailable: no training or learned predictions'},
        'leakage_audit': {'ranking_features': ['static_ingress_compatible', 'structural_cost_hint'],
            'excluded': ['labels', 'expected outcomes', 'work IDs', 'claim numbers', 'filenames', 'successor prose', 'benchmark verdicts'],
            'schema_versions_are_execution_metadata': True,
            'features_depend_on_literal_ingress_only': True,
            'training_dataset_use': 'pending versioned root manual adjudication; no training performed'},
        'readiness_gate': {'supervised_training_run': False, 'learned_model': None,
            'return_conditioned_training': 'closed', 'reinforcement_training': 'closed',
            'learned_holdout_gain': 'unavailable', 'sufficient_independent_samples': False,
            'root_manual_training_adjudication_completed': False},
        'final_publication_binding': 'Separate root receipt binds native activation and manual adjudication without rewriting this frozen local evaluation'}
    policy['digest'] = digest(policy)
    clients = benchmark_clients(blind)
    component = {
        'client': 'classical-hodge', 'authority': 'bounded same-quadric relation component; advisory',
        'input': 'actual finite power maps, capped ruling cycles and complete-map retained correction choices',
        'output': 'literal integral four-fillers, actual postcomposition, closed triple residual and nonzero ambient fundamental four-cycle choice',
        'hard_gates_discharged': 0,
        'missing_producer': 'named Chow-to-filtered-period square, filtration, coefficient compatibility and native standing target coverage',
        'new_precise_residual': 'explicit five-filler for sphere-factor triple residual; ambient filler choices form a Z-torsor and extension degrees remain distinct'}
    conditioned = {
        'schema': 'Theory351ConditionedBenchmarkHaloAdvisory-v1', 'campaign': CAMPAIGN,
        'role': 'fresh bounded conditioned sentinel', 'authority': 'advisory; root sole promotion',
        'automatic_promotions': 0, 'version_pins': pins,
        'policy_artifact': {'path': OUTPUT_PATHS[0], 'digest': policy['digest']}, 'clients': clients,
        'summary': {'standing_clients': 4, 'standing_hard_gates': 15, 'unchanged_open': 15,
                    'hard_discharges': 0, 'no_change_specification_receipts': 4,
                    'conditioned_native_families': 2, 'same_object_partial_components': 1},
        'trigger_review': {'bounded_component_trigger': component,
            'exact_same_receiver_hard_output_triggers': 0, 'deep_attacks_run': 0,
            'false_trigger_controls': ['integral singular four-fillers do not emit a filtered Chow-period square',
                'geometric singular C4 does not change retained Work2 C4=0',
                'ruling restriction does not determine ambient extension or top-degree transport',
                'finite retained flux lifts do not emit building, Floer or solid completed-tensor descent'],
            'actual_hostile_source_casts_rejected': True},
        'literature': {'packet': pins['source_packet'],
            'consumed_after_blind_freeze': True,
            'adapter_boundary': 'new pinned source mechanisms supply guarded questions or exact bounded controls; no source card became a receiver input or benchmark output',
            'contract_operations_read': [contract['operation_id'] for contract in source['contracts']],
            'exact_controls': source['exact_controls'],
            'Gamma_reopening': {'authority': 'advisory independently reconstructed candidate; not an executed analytic receiver',
                'formula': source['candidate_math_notes']['formula'],
                'branch_hostile': source['candidate_math_notes']['branch_hostile'],
                'required_receiver': 'actual Theory348 diffuse noncommuting family with normalized trace and a>0',
                'missing': 'root-adjudicated analytic proof/native receiver; wider heat Fox-H and RDIC chain-to-law adapters'}},
        'atlas_realization_boundary': 'actual geometric singular four-chains do not automatically become rank2 atlas cells or native polygraphic generators; their carrier, source/target and realization functor remain separate obligations',
        'strongest_successor': {
            'geometry': 'Construct an actual five-chain for the nonzero P1-factor triple four-cycle, then retain ambient-extension and higher-choice coherence.',
            'Work2': 'Move beyond the uniform one-third/two-thirds attachment family: arbitrary admissible attachment phases with all four fluxes and exact84period comparison; global interval remains[10/81,55/162].',
            'orthogonal_source_guard': 'Assess Gamma/source normalization against the actual diffuse noncommuting receiver before proposing a transform adapter; a printed scalar identity or abstract decay is insufficient.'}}
    conditioned['digest'] = digest(conditioned)
    policytext = (f'# Theory351 bounded trajectory lane\n\n'
        f'This frozen suite retains {len(rows)} literal proposals, '
        f'{terminals.get("validated", 0)} validated local constructions, '
        f'{terminals.get("useful-partial", 0)} useful partial and '
        f'{terminals.get("invalid", 0)} hostile rejections. Exact inputs, outputs, claim guards and '
        'feedback are preserved in the JSON. The two mathematical families remain correlated; '
        'their independent-family upper bound is two and conservative campaign sample size one.\n\n'
        f'Both symbolic orderings spend exactly {len(rows)} proposal checkers. Supplied order '
        f'finds its first useful result after {ordered["checker_calls_to_first_useful_result"]} calls; '
        f'static ingress and cost ranking after {typed["checker_calls_to_first_useful_result"]}. '
        'All three executions preserve exact result hashes. No learned model or training ran; '
        'temporal and whole-lineage performance are unavailable and training gates remain closed.\n\n'
        'Wrapped four-flux branches, two-thirds reflection, half-phase ties and affine signs execute '
        'in the original rank84 C4=0 receiver. Actual four-fillers, postcomposition and the ambient '
        'Omega choice execute on the fixed quadric. The nonzero closed triple four-residual is a '
        'useful partial: its P1 factorization proves null homology but emits no five-chain. Stronger '
        'strict-coherence, ambient-H4-zero, extension-equality, global-radius and native benchmark '
        'casts are rejected. A separate root maximal-ingress audit covers the input-eight envelope; '
        'raw-input bounds do not cap derived outputs or supply a re-ingress contract.\n\n'
        'Full guarded producer: `campaign-code/theory351/conditioned-policy-producer.py`; it '
        'refuses to overwrite frozen receipts. These are prospective local receiver calls, distinct '
        'from the root native-service activation. Root manual adjudication alone promotes evidence; '
        '`automatic_promotions=0`.\n')
    halotext = ('# Theory351 conditioned benchmark halo\n\n'
        'All four v31 clients and all fifteen hard gates remain unchanged and open. Exact IDs, '
        'required types, tests and normalized residuals remain beside blind digests in the JSON. '
        'No standing specification changed and no deep native attack was triggered.\n\n'
        'Actual integral four-fillers and finite-map postcomposition advance a bounded same-quadric '
        'Hodge relation component. The retained triple residual is closed and nonzero; its explicit '
        'five-filler remains missing. The actual product fundamental four-cycle detects ambient '
        'filler ambiguity, and equal ruling restrictions have distinct ambient H4 degrees. The named '
        'filtered Chow-period square remains absent. Other clients receive compact no-change '
        'receipts because no matching native producer emerged.\n\n'
        'The next geometric test is an actual five-chain with retained ambient extension choices. '
        'Work2 should leave the uniform attachment family while preserving all four fluxes and '
        'the exact retained84period comparison; its global bounds remain[10/81,55/162]. New '
        'literature is pinned after the blind pass, with source mechanisms and exact controls '
        'kept distinct from receiver inputs. Advisory role; root sole promotion; '
        '`automatic_promotions=0`.\n')
    serialized = {OUTPUT_PATHS[0]: json.dumps(policy, indent=2, sort_keys=True)+'\n',
                  OUTPUT_PATHS[1]: policytext,
                  OUTPUT_PATHS[2]: json.dumps(conditioned, indent=2, sort_keys=True)+'\n',
                  OUTPUT_PATHS[3]: halotext}
    manifest = {
        'schema': 'Theory351HaloManifest-v1', 'parent': 'halo-deltas/theory350/manifest.json',
        'automatic_promotions': 0, 'blind': pin('theory351-blind-halo.json'),
        'conditioned': {'path': OUTPUT_PATHS[2], 'sha256': sha256(serialized[OUTPUT_PATHS[2]].encode()).hexdigest()},
        'policy': {'path': OUTPUT_PATHS[0], 'sha256': sha256(serialized[OUTPUT_PATHS[0]].encode()).hexdigest()},
        'producer': producer, 'canonical_registry': pin('benchmark-clients/manifest-v31.json'),
        'canonical_client_specs_unchanged': True,
        'clients': [{'client_id': client['client_id'], 'specification': client['specification'],
                     'no_change_receipt': client['no_change_receipt']} for client in clients],
        'new_hard_discharges': 0, 'standing_gates_open': 15, 'local_constructions': component,
        'root_binding': 'Separate later native activation/manual adjudication receipt; not supplied by this advisory role'}
    serialized[OUTPUT_PATHS[4]] = json.dumps(manifest, indent=2, sort_keys=True)+'\n'
    for relative, content in serialized.items():
        destination = out / relative; destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open('x') as stream: stream.write(content)
    print(json.dumps({'proposal_rows': len(rows), 'terminal_counts': terminals,
        'proposal_checkers': policy['execution']['proposal_checker_calls'],
        'receiver_calls': policy['execution']['receiver_calls'], 'equal_budget': True,
        'hard_gates_open': 15, 'producer_sha256': producer['sha256'],
        'policy_sha256': sha256(serialized[OUTPUT_PATHS[0]].encode()).hexdigest()}))


if __name__ == '__main__':
    main()
