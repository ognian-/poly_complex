#!/usr/bin/env python3
"""Freeze bounded Theory350 proposal/check trajectories and four-client receipts.

No atlas mutation, promotion, learning, source download, or archival replay.
Importing this file performs no checker calls or writes. A run refuses every existing output before
executing checkers. Mathematical addresses, signs and ordered faces are retained.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
import theory350_geometry as geometry
import theory350_period as period

BLIND_SHA = 'ba5d22ef911424e889551d6f4baa648319bc2eb9ed171ea8acd973f09c9fb723'
GEOMETRY_FINAL_PINS = {
    'apoly/theory350_geometry.py': '1168399ad7c3daa97c427fc3dd6d9c9539e2491ef0fa637ea5577b012f3a0922',
    'theory350-geometry.md': '836d57531d04f53cd4a4d475277b7aa9cdf5d80ff14293959bf0f5b45a8f5615',
    'theory350-geometry-evidence.json': '32edba4428448bda979903d3297a7abdb9b81d7658d20cea4ae86cce6f1cdf20',
}
CAMPAIGN = 'Theory350'
OUTPUT_PATHS = (
    'theory350-policy-lane.json', 'theory350-policy-lane.md',
    'theory350-conditioned-halo.json', 'theory350-conditioned-halo.md',
    'halo-deltas/theory350/manifest.json',
)
FAMILIES = {
    'period': 'coupled-retained-period-Latin-cut',
    'geometry': 'actual-Segre-finite-map-integral-chain',
}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def pin(path):
    return {'path': path, 'sha256': sha256((ROOT / path).read_bytes()).hexdigest()}


def load(path):
    return json.loads((ROOT / path).read_text())


def action(family, label, packet, *, expected='accepted', claim=None, output_sort=None):
    module = period if family == 'period' else geometry
    return {
        'family': family, 'label': label, 'expected': expected,
        'ast': {
            'op': 'receiver-local-proposal', 'source_sort': module.INPUT_SORT,
            'target_sort': output_sort or module.OUTPUT_SORT,
            'packet': deepcopy(packet), 'retained_claim_check': deepcopy(claim),
        },
    }


def suite():
    rows = []
    p = period.fixture()
    # Hostiles are interleaved with valid inputs; labels never enter ranking.
    bad = deepcopy(p); bad['receiver'] = 'completed Work2 torus with C4=81'
    rows.append(action('period', 'completed-receiver-cast', bad, expected='rejected'))
    rows.append(action('period', 'prior-restricted-hostile-now-coupled', p))
    bad = deepcopy(p); bad['axis'] = True
    rows.append(action('period', 'boolean-flux-axis', bad, expected='rejected'))
    p3 = deepcopy(p); p3['axis'] = 3
    p3['cochain'] = period.prior.cochain_rows(period.family_input(Fraction(-7, 31), 3, -1))
    rows.append(action('period', 'opposite-attachment-polarity-axis3', p3))
    bad = deepcopy(p); bad['root'] = False
    rows.append(action('period', 'boolean-retained-root', bad, expected='rejected'))
    bad = deepcopy(p); bad['cochain'][0][1] = 0.125
    rows.append(action('period', 'floating-coefficient', bad, expected='rejected'))
    pmax = deepcopy(p)
    pmax['cochain'] = period.prior.cochain_rows(period.family_input(Fraction(1, 2)))
    rows.append(action('period', 'single-flux-family-maximum', pmax))
    bad = deepcopy(p); bad['cochain'][1][0] = bad['cochain'][0][0]
    rows.append(action('period', 'duplicate-native-cell-address', bad, expected='rejected'))
    bad = deepcopy(p); bad['cochain'] = period.prior.cochain_rows({})
    rows.append(action('period', 'generic-attachment-phase-outside-family', bad, expected='rejected'))
    # Constant axis1 signed flow changes its torus phase without attachment phases.
    bad = deepcopy(p)
    f = period.prior.decode_cochain(p['cochain'])
    for point in period.old.VERTICES:
        address = period.prior.edge_address(1, point)
        f[address] = f.get(address, Fraction(0)) - Fraction(1, 54)
    bad['cochain'] = period.prior.cochain_rows(f)
    rows.append(action('period', 'second-nonzero-torus-flux', bad, expected='rejected'))
    bad = deepcopy(p); bad['retained_four_cells'] = 1
    rows.append(action('period', 'adjoined-four-cell-extra-field', bad, expected='rejected'))
    rows.append(action('period', 'source-card-is-not-building-chain-map',
        {'schema': 'LiteratureMechanismCard', 'source': '2609.24917v1', 'claim': 'incidence zonotope'},
        expected='rejected', output_sort='EquivariantChainMap'))

    g = geometry.fixture()
    bad = deepcopy(g); bad['powers'] = [0, 3]
    rows.append(action('geometry', 'zero-cover-degree', bad, expected='rejected'))
    rows.append(action('geometry', 'actual-finite-flat-map', g))
    bad = deepcopy(g); bad['powers'] = [True, 3]
    rows.append(action('geometry', 'boolean-cover-degree', bad, expected='rejected'))
    rows.append(action('geometry', 'proper-push-and-flat-pull-distinct',
        geometry.fixture('integral-class-transport', target_class=['1/2', '-2/3'])))
    bad = deepcopy(g); bad['powers'] = [9, 3]
    rows.append(action('geometry', 'power-outside-frozen-input-budget', bad, expected='rejected'))
    rows.append(action('geometry', 'coprime-normalization-literal-relation',
        geometry.fixture('literal-image-relation')))
    rows.append(action('geometry', 'gcd-two-reduced-image-versus-pushforward',
        geometry.fixture('literal-image-relation', powers=[2, 4])))
    bad = deepcopy(g); bad['chain_convention'] = 'normalized singular chains; discard caps'
    rows.append(action('geometry', 'erase-constant-caps', bad, expected='rejected'))
    rows.append(action('geometry', 'strict-postcomposition-with-closed-choice-residual',
        geometry.fixture('composition-coherence')))
    bad = deepcopy(g); bad['coefficient'] = 'F4 algebraic maps and complex singular chains'
    rows.append(action('geometry', 'finite-field-to-complex-coefficient-cast', bad, expected='rejected'))
    rows.append(action('geometry', 'identity-map-preserves-integral-cycle',
        geometry.fixture('literal-image-relation', powers=[1, 1])))
    rows.append(action('geometry', 'source-existential-chain-homotopy-is-not-literal-input',
        {'schema': 'LiteratureMechanismCard', 'source': '2610.02987', 'coefficient': 'R'},
        expected='rejected'))
    rows.append(action('geometry', 'quadric-output-is-not-filtered-period-square',
        g, expected='rejected', output_sort='FilteredPeriodComparison'))
    rows.append(action('geometry', 'reverse-push-pull-variance',
        geometry.fixture('integral-class-transport'), expected='rejected',
        claim={'op': 'matrix-equality', 'field': 'flat_pullback_divisor_matrix', 'matrix': [[2, 0], [0, 3]]}))
    rows.append(action('geometry', 'erase-gcd-cover-multiplicity',
        geometry.fixture('literal-image-relation', powers=[2, 4]), expected='rejected',
        claim={'op': 'value-equality', 'path': ['image', 'gcd_cover_multiplicity'], 'value': 1}))
    rows.append(action('geometry', 'replace-parameterization-by-degree-without-correction',
        geometry.fixture('literal-image-relation', powers=[2, 4]), expected='rejected',
        claim={'op': 'uncorrected-prism-is-canonical-degree-relation'}))
    return rows


def rank_features(row):
    """Static ingress shape features, never outcome/label/provenance features."""
    ast = row['ast']; p = ast['packet']
    module = period if row['family'] == 'period' else geometry
    compatible = ast['source_sort'] == module.INPUT_SORT and ast['target_sort'] == module.OUTPUT_SORT
    compatible = compatible and type(p) is dict and p.get('schema') == module.SCHEMA and p.get('mode') in module.MODES
    if row['family'] == 'period':
        compatible = compatible and p.get('receiver') == period.RETAINED
        compatible = compatible and type(p.get('axis')) is int and p['axis'] in range(4)
        compatible = compatible and type(p.get('root')) is int and p['root'] in range(81)
        compatible = compatible and set(p) == {'schema', 'mode', 'receiver', 'axis', 'root', 'cochain'}
        cost = len(p.get('cochain', [])) if type(p.get('cochain')) is list else 100000
    else:
        powers = p.get('powers')
        compatible = compatible and type(powers) is list and len(powers) == 2
        if compatible:
            compatible = all(type(v) is int and 1 <= v <= geometry.MAX_INPUT_POWER for v in powers)
        compatible = compatible and p.get('receiver') == 'fixed smooth Segre quadric'
        compatible = compatible and p.get('coefficient') == 'Z singular chains and Q algebraic maps embedded in C'
        compatible = compatible and p.get('chain_convention') == 'unnormalized singular chains with actual map interpolation'
        cost = {'finite-power-map': 1, 'integral-class-transport': 2,
                'literal-image-relation': 8, 'composition-coherence': 16}.get(p.get('mode'), 100000)
    return {'static_ingress_compatible': bool(compatible), 'structural_cost_hint': cost}


def execute(row):
    """One exact proposal checker; count inner receiver calls separately."""
    ast = row['ast']; module = period if row['family'] == 'period' else geometry
    calls = 0
    output = None
    try:
        if ast['source_sort'] != module.INPUT_SORT or ast['target_sort'] != module.OUTPUT_SORT:
            raise ValueError('literal source/target sort mismatch: no source card or standing-native output cast')
        calls += 1
        output = module.receive_packet(deepcopy(ast['packet']))
        if output.get('accepted') is not True or output['analysis']['result']['output_sort'] != module.OUTPUT_SORT:
            raise ArithmeticError('receiver acceptance/output-sort contract')
        if output.get('automatic_promotions') != 0:
            raise ArithmeticError('automatic promotion invariant')
        c = output['analysis']['result']['construction']
        claim = ast['retained_claim_check']
        if claim:
            if claim['op'] == 'matrix-equality':
                if c[claim['field']] != claim['matrix']:
                    raise ValueError('actual proper-push/flat-pull matrix falsifies requested variance')
            elif claim['op'] == 'value-equality':
                value = c
                for part in claim['path']: value = value[part]
                if value != claim['value']:
                    raise ValueError('actual normalization gcd falsifies erased cover multiplicity')
            elif claim['op'] == 'uncorrected-prism-is-canonical-degree-relation':
                m, n = ast['packet']['powers']; d = gcd(m, n)
                target = tuple((d*k, v) for k, v in geometry.canonical_cycle(reduced=(m//d, n//d)))
                target += tuple((-m*k, v) for k, v in geometry.canonical_cycle(axis=0))
                target += tuple((-n*k, v) for k, v in geometry.canonical_cycle(axis=1))
                if geometry.boundary(geometry.pushed_quadric_prism((m, n))) != geometry.chain_dictionary(target):
                    raise ValueError('actual simplex boundary requires integral degree-comparison chains')
            else:
                raise ValueError('unreviewed claim-check operation')
        terminal = ('useful-partial' if row['family'] == 'geometry' and
                    ast['packet']['mode'] == 'composition-coherence' else 'validated')
        return {'status': 'accepted', 'terminal_class': terminal, 'output': output,
                'output_sha256': digest(output), 'receiver_calls': calls, 'proposal_checker_calls': 1}
    except (ValueError, TypeError, KeyError, ArithmeticError, ZeroDivisionError) as e:
        rejection = {'status': 'rejected', 'terminal_class': 'invalid',
                'error_class': type(e).__name__, 'error': str(e),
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
    return {
        'name': name, 'proposal_order': order,
        'checker_budget': len(rows), 'proposal_checker_calls': len(results),
        'receiver_calls': sum(r['receiver_calls'] for _, r in results),
        'accepted': sum(r['status'] == 'accepted' for _, r in results),
        'hostile_rejections': sum(r['status'] == 'rejected' for _, r in results),
        'checker_calls_to_first_useful_result': first,
        'complete_route_recovery': 'unavailable: local single-action constructions only',
        'result_digests_in_original_order': {str(i): digest(r) for i, r in results},
        'output_digests': {str(i): r.get('output_sha256') for i, r in results},
    }


def trajectory(index, row, result, pins):
    module = period if row['family'] == 'period' else geometry
    ast = deepcopy(row['ast'])
    if row['family'] == 'period' and type(ast['packet'].get('cochain')) is list:
        ast['packet']['cochain'].sort(key=lambda v: v[0])
    before = {'source_sort': ast['source_sort'], 'target_sort': ast['target_sort'],
              'packet_sha256': digest(ast['packet']), 'remaining_checker_budget': 1,
              'native_realization_debt': 'no standing-client native output implied'}
    residual = ({'op': 'exact-guard-rejection', 'error': result['error']} if result['status'] == 'rejected'
        else {'op': 'remaining-native-producer', 'receiver': 'standing v31 clients',
              'missing': 'named filtered Chow-period square and other standing-native producers'})
    after = {'local_status': result['status'], 'residual_ast': residual,
             'remaining_checker_budget': 0, 'output_sha256': result.get('output_sha256')}
    record = {
        'schema': 'AtlasTrajectory-v1', 'trajectory_id': f't350-{index:02d}',
        'campaign': CAMPAIGN, 'frozen_commit': pins['repository_commit'],
        'origin_class': 'receiver-local mathematical construction and adversarial mutation',
        'companion_group': FAMILIES[row['family']], 'canonical_construction_ast': ast,
        'dependency_partial_order': [['typed-proposal', 'exact-receiver-and-claim-check']],
        'source_interface': module.INPUT_SORT, 'target_interface': ast['target_sort'],
        'version_pins': {'atlas': pins['atlas'], 'grammar': pins['grammar'],
                         'coordinates': pins['coordinates'], 'benchmarks': pins['benchmark_manifest'],
                         'environment': pins['environment_sha256']},
        'visible_slice': 'two local Theory350 receivers; frozen349 metadata; no global route search',
        'state_hashes': [digest(before), digest(after)],
        'steps': [{'action': 'typed-proposal', 'state': before, 'ast': ast,
                   'substitutions': {}, 'guards': rank_features(row)},
                  {'action': 'exact-receiver-and-claim-check', 'state': after,
                   'checker_request': ast, 'checker_result': result}],
        'terminal_class': result['terminal_class'],
        'authority_before': 'proposal',
        'authority_after': 'advisory receiver execution; root manual adjudication required',
        'automatic_promotions': 0, 'benchmark_discharge': False,
        'provenance': {'label': row['label'], 'expected_result': row['expected'],
                       'blind': False, 'literature_exposed': True,
                       'learned_model': None, 'manual_decision': 'root publication boundary pending'},
    }
    record['canonical_digest'] = digest(record)
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root', type=Path, default=ROOT)
    args = parser.parse_args(); out = args.output_root.resolve()
    if any((out / p).exists() for p in OUTPUT_PATHS):
        raise SystemExit('Refusing to overwrite a frozen Theory350 receipt.')
    blind = load('theory350-blind-halo.json')
    if pin('theory350-blind-halo.json')['sha256'] != BLIND_SHA:
        raise SystemExit('Frozen blind packet mismatch.')
    if any(pin(path)['sha256'] != expected for path, expected in GEOMETRY_FINAL_PINS.items()):
        raise SystemExit('Stable final geometric construction pin mismatch.')
    baseline_input = load('theory350-baseline.json')
    if baseline_input['commit'] != '93c82422b215927d0861ab78d0a133f16ca4b210':
        raise SystemExit('Theory350 baseline mismatch.')
    pinpaths = [
        'apoly/theory350_period.py', 'apoly/theory350_geometry.py',
        'theory350-period.md', 'theory350-period-evidence.json',
        'theory350-geometry.md', 'theory350-geometry-evidence.json',
        'theory350-source-packet.json', 'theory350-source-reading.md',
        'theory350-blind-halo.json', 'theory350-baseline.json',
        'apoly/theory349_integral.py', 'apoly/theory348_integral.py',
        'apoly/theory349_geometry.py', 'atlas-trajectory-synthesis-protocol.md',
        'benchmark-halo-protocol.md',
    ]
    initial_pins = [pin(p) for p in pinpaths]
    producer = pin(str(Path(__file__).resolve().relative_to(ROOT)))
    pins = {
        'repository_commit': baseline_input['commit'],
        'atlas': pin(baseline_input['data']['atlas']),
        'grammar': pin(baseline_input['data']['grammar']),
        'coordinates': pin(baseline_input['data']['coordinates']),
        'benchmark_manifest': pin('benchmark-clients/manifest-v31.json'),
        'baseline_snapshot': pin('theory350-baseline.json'),
        'source_packet': pin('theory350-source-packet.json'),
        'frontier_code_proof_pins': initial_pins,
        'blind_packet': pin('theory350-blind-halo.json'), 'producer': producer,
        'local_backend': 'stdlib local receive_packet plus exact claim guards; no activated service call',
        'python': platform.python_version(),
    }
    pins['environment_sha256'] = digest(pins)
    rows = suite()
    frozen_proposal_sha256 = digest([row['ast'] for row in rows])
    ordered = baseline('supplied-order-symbolic', rows, list(range(len(rows))))
    ranking = sorted(range(len(rows)), key=lambda i: (
        not rank_features(rows[i])['static_ingress_compatible'],
        rank_features(rows[i])['structural_cost_hint'], i))
    typed = baseline('typed-ingress-then-structural-cost', rows, ranking)
    results = [execute(row) for row in rows]
    expected_passes = all(r['status'] == row['expected'] for row, r in zip(rows, results))
    if not expected_passes:
        raise SystemExit('Hostile/valid expectation mismatch: '+str([
            (row['label'], r['status'], row['expected']) for row, r in zip(rows, results)
            if r['status'] != row['expected']]))
    reference = {str(i): digest(r) for i, r in enumerate(results)}
    if reference != ordered['result_digests_in_original_order'] or reference != typed['result_digests_in_original_order']:
        raise SystemExit('Deterministic local replay mismatch.')
    final_pins = [pin(p) for p in pinpaths]
    if initial_pins != final_pins or producer != pin(producer['path']):
        raise SystemExit('Inputs or producer changed during execution; no receipts frozen.')
    trajectories = [trajectory(i, row, result, pins) for i, (row, result) in enumerate(zip(rows, results))]
    counts = {family: sum(FAMILIES[row['family']] == family for row in rows) for family in FAMILIES.values()}
    terminals = {kind: sum(r['terminal_class'] == kind for r in results)
                 for kind in sorted({r['terminal_class'] for r in results})}
    policy = {
        'schema': 'Theory350TrajectoryLane-v1', 'campaign': CAMPAIGN,
        'role': 'fresh bounded conditioned verifier-constrained trajectory evaluator',
        'authority': 'advisory local executions; root adjudication is sole promotion boundary',
        'automatic_promotions': 0, 'version_pins': pins,
        'investigation_feedback': {
            'question': 'Which new coupled-period and actual-quadric map proposals execute with retained guards, and which advertised receiver/cycle substitutions fail?',
            'proposal_set_sha256': frozen_proposal_sha256,
            'proposal_freeze_order': 'literal AST set hashed in memory before any evaluation call',
            'probe': 'two complete equal-budget symbolic orderings followed by exact deterministic replay',
            'feedback': {'accepted': sum(r['status'] == 'accepted' for r in results),
                         'rejected': sum(r['status'] == 'rejected' for r in results),
                         'all_named_expected_outcomes_pass': expected_passes},
            'unexamined_routes_are_negative_training_labels': False,
        },
        'canonical_trajectories': trajectories,
        'canonicalization': {
            'raw_records': len(rows), 'canonical_records': len(trajectories),
            'action_steps': 2*len(rows), 'companion_quotient_families': 2,
            'family_packet_counts': counts, 'terminal_class_counts': terminals,
            'serialization': 'sorted JSON; exact rationals; native row addresses sorted; ordered faces and signs retained',
            'alpha_renaming': 'no free AST variables in this suite',
            'commuting_orders': 'no unproved action-order quotient',
            'companion_receipts_are_independent_samples': False,
            'distinct_hostile_witnesses_retained': True,
        },
        'effective_sample_size': {
            'upper_bound_distinct_mathematical_families': 2,
            'conservative_independent_campaigns': 1,
            'training_effective_sample_claim': 'insufficient; bounded correlated constructions only',
        },
        'baselines': [ordered, typed],
        'symbolic_baseline_definitions': {
            'supplied-order-symbolic': 'fixed interleaved proposal order, one exact proposal checker per row',
            'typed-ingress-then-structural-cost': 'rank by static literal ingress compatibility and mode/term-count cost; no outcomes, labels, provenance or mathematical conclusion features',
            'equal_budget': 'both consume the same complete proposal set and one exact checker per proposal; inner receiver-call totals reported separately',
        },
        'execution': {
            'scope': 'one frozen producer invocation; development smoke checks excluded from canonical evaluation metrics',
            'suite_rows': len(rows), 'proposal_checker_calls': 3*len(rows),
            'receiver_calls': sum(r['receiver_calls'] for r in results)+ordered['receiver_calls']+typed['receiver_calls'],
            'accepted_literal_constructions': sum(r['status'] == 'accepted' for r in results),
            'hostile_rejections': sum(r['status'] == 'rejected' for r in results),
            'expected_guard_outcomes_pass': expected_passes,
            'hostile_abstention': 'all bounded named hostile proposals rejected; no global reliability claim',
            'equal_checker_budget_pass': ordered['proposal_checker_calls'] == typed['proposal_checker_calls'] == len(rows),
            'useful_partial': 'literal composition outputs preserve actual closed3chain and missing explicit4filler',
            'complete_route_recovery': None,
        },
        'deterministic_replay': {'replays': 3, 'all_exact_result_hashes_equal': True,
                                 'changed_input_dependencies': False},
        'holdouts': {'temporal': 'unavailable; no learned model update',
                     'whole_lineage': 'unavailable; two correlated local families',
                     'learned_performance': 'unavailable; no training or learned predictions'},
        'leakage_audit': {
            'ranking_features': ['static_ingress_compatible', 'structural_cost_hint'],
            'excluded': ['labels', 'expected outcomes', 'work IDs', 'claim numbers', 'filenames', 'successor prose', 'benchmark verdicts'],
            'schema_versions_are_execution_metadata': True,
            'features_depend_on_literal_ingress_only': True,
            'training_dataset_use': 'pending versioned root manual adjudication; no training performed',
        },
        'readiness_gate': {'supervised_training_run': False, 'learned_model': None,
            'return_conditioned_training': 'closed', 'reinforcement_training': 'closed',
            'learned_holdout_gain': 'unavailable', 'sufficient_independent_samples': False,
            'root_manual_training_adjudication_completed': False},
        'final_publication_binding': 'later root receipt may bind native activated services without rewriting this frozen local evaluation',
    }
    policy['digest'] = digest(policy)
    clients = []
    for blind_client in blind['clients']:
        path = blind_client['spec_path']; spec = load(path)
        specpin = pin(path)
        if specpin['sha256'] != blind_client['spec_file_sha256']:
            raise SystemExit('Standing specification changed: '+path)
        gates = spec['hard_obligations']
        if any(gate['status'] != 'open' for gate in gates):
            raise SystemExit('Standing gate baseline is no longer open: '+path)
        if [(g['id'], g['expected_type'], g['discharge_test']) for g in gates] != [
                (g['obligation_id'], g['expected_native_output_sort'], g['exact_discharge_test'])
                for g in blind_client['gates']]:
            raise SystemExit('Gate/type/test mismatch: '+path)
        reason = ('actual proper quadric maps, integral cycle transport, principal Chow relations and literal singular relations are a bounded same-object component; named filtered Chow-period comparison remains absent'
                  if spec['client_id'] == 'classical-hodge' else
                  'new outputs have neither the standing receiver nor its required native output and certificate')
        nochange = {
            'schema': 'ConditionedNoChangeReceipt-v1', 'client_id': spec['client_id'],
            'spec_version': 31, 'status': 'unchanged-open', 'hard_gate_count': len(gates),
            'hard_discharges': 0, 'spec_digest_before': blind_client['spec_embedded_digest'],
            'spec_digest_after': spec['digest'],
            'spec_file_sha256_before': blind_client['spec_file_sha256'],
            'spec_file_sha256_after': specpin['sha256'],
            'residual_digest_before': blind_client['no_change_receipt']['baseline_residual_sha256'],
            'residual_digest_after': blind_client['no_change_receipt']['blind_residual_sha256'],
            'changed_standing_inputs': [], 'reason': reason,
            'reopening_condition': spec['reopening_policy'], 'automatic_promotions': 0,
        }
        nochange['digest'] = digest(nochange)
        clients.append({'client_id': spec['client_id'], 'specification': specpin,
                        'no_change_receipt': nochange,
                        'hard_gates': [{'id': gate['id'], 'expected_type': gate['expected_type'],
                            'status': 'unchanged-open', 'hard_discharge': False,
                            'normalized_residual': blindgate['normalized_residual'],
                            'residual_sha256': blindgate['residual_sha256']}
                            for gate, blindgate in zip(gates, blind_client['gates'])]})
    if len(clients) != 4 or sum(len(c['hard_gates']) for c in clients) != 15:
        raise SystemExit('Four-client/fifteen-gate registry mismatch.')
    component = {
        'client': 'classical-hodge', 'authority': 'bounded same-quadric component; advisory',
        'input': 'actual named Segre quadric maps and complete two-ruling class coordinates',
        'output': 'actual proper/flat maps, explicit algebraic image ideals, actual principal Chow relations and distinct integral singular relation chains',
        'hard_gates_discharged': 0,
        'missing_producer': 'named Chow-to-filtered-period square, filtration, coefficients and native standing target coverage',
        'new_precise_residual': 'explicit integral4filler for degree-correction composition3cycle, followed by triple coherence',
    }
    conditioned = {
        'schema': 'Theory350ConditionedBenchmarkHaloAdvisory-v1', 'campaign': CAMPAIGN,
        'role': 'fresh bounded conditioned sentinel', 'authority': 'advisory; root sole promotion',
        'automatic_promotions': 0, 'version_pins': pins,
        'policy_artifact': {'path': OUTPUT_PATHS[0], 'digest': policy['digest']},
        'clients': clients,
        'summary': {'standing_clients': 4, 'standing_hard_gates': 15, 'unchanged_open': 15,
                    'hard_discharges': 0, 'no_change_specification_receipts': 4,
                    'conditioned_native_families': 2, 'same_object_partial_components': 1},
        'trigger_review': {
            'bounded_component_trigger': component, 'exact_same_receiver_hard_output_triggers': 0,
            'deep_attacks_run': 0,
            'false_trigger_controls': [
                'proper quadric cycle transport is not a filtered Chow-period square',
                'retained cubical coupled flow is not a registered equivariant building map',
                'integral singular chains are not categorical off-diagonal response or nonlinear moments',
                'finite cell/class transport is not solid completed-tensor infinite-tower descent'],
            'actual_hostile_source_casts_rejected': True,
        },
        'strongest_successor': {
            'geometry': 'emit actual integral4chain for B_kl - p_k#B_l - l*B_k and then triple-coherence witness; existence from H3=0 does not emit it',
            'Work2': 'simultaneous four fluxes and arbitrary attachment phases, retaining84coordinates and all85enteredperiods; sharp one-parameter family does not improve universal interval',
        },
    }
    conditioned['digest'] = digest(conditioned)
    policytext = (f'# Theory350 bounded trajectory lane\n\n'
        f'The suite freezes {len(rows)} canonical literal proposals in two mathematical families, '
        f'with {terminals.get("validated", 0)} validated local constructions, '
        f'{terminals.get("useful-partial", 0)} useful partial construction and '
        f'{terminals.get("invalid", 0)} exact hostile rejections. All outputs and inputs are retained '
        'in the JSON. Companion receipts are correlated: the independent-family upper bound is two '
        'and the conservative campaign sample size is one.\n\n'
        f'Both symbolic rankings use exactly {len(rows)} proposal checkers. Supplied order finds its '
        f'first useful output after {ordered["checker_calls_to_first_useful_result"]} calls; static '
        f'type/shape then cost ordering after {typed["checker_calls_to_first_useful_result"]}. '
        'Three executions preserve every exact result hash. This bounded ordering comparison is '
        'not learned-policy performance. No model or training ran; temporal and whole-lineage '
        'performance are unavailable, and return-conditioned/reinforcement gates remain closed.\n\n'
        'Hostiles cover zero/bool powers, C4/completed receiver casts, wrong coefficients and flux '
        'phases, duplicate addresses, caps, push/pull variance, gcd multiplicity, source-card casts '
        'and an uncorrected degree substitution. Mathematical face order, signs and native '
        'addresses are retained. Root manual adjudication alone can promote evidence; '
        '`automatic_promotions=0`.\n\n'
        'Full producer: `campaign-code/theory350/conditioned-policy-producer.py`, guarded by '
        '`main`, with overwrite refusal. The frozen local receipts precede root native service '
        'activation; a separate later binding can record native calls without rewriting them.\n')
    halotext = ('# Theory350 conditioned benchmark halo\n\n'
        'All four v31 clients and all fifteen hard gates remain unchanged and open. Each exact '
        'ID, required output type and normalized residual is retained in the JSON beside its '
        'blind digest. The standing specifications were not modified.\n\n'
        'Actual finite maps on the same Segre quadric transport complete ruling coordinates and '
        'produce principal Chow relations and distinct literal integral singular relations with '
        'gcd multiplicities. This strengthens a '
        'bounded Hodge component. The named filtered Chow-period square is absent, so no '
        'standing Hodge gate closes. The other three clients have no new native producer and '
        'receive compact no-change receipts. No deep attack was triggered.\n\n'
        'The strongest geometric successor is the explicit integral four-filler of the retained '
        'degree-correction composition three-cycle, then triple coherence. Work2 should pursue '
        'all four flux phases and nonuniform attachment phases; its exact new Latin family '
        'does not change the universal retained interval. The new corpus contracts sharpen '
        'these inputs without supplying either missing construction.\n\n'
        'Advisory fresh bounded role; root sole promotion; `automatic_promotions=0`.\n')
    # Serialize before writes, ensuring the halo manifest binds actual final byte digests.
    serialized = {OUTPUT_PATHS[0]: json.dumps(policy, indent=2, sort_keys=True)+'\n',
                  OUTPUT_PATHS[1]: policytext,
                  OUTPUT_PATHS[2]: json.dumps(conditioned, indent=2, sort_keys=True)+'\n',
                  OUTPUT_PATHS[3]: halotext}
    manifest = {
        'schema': 'Theory350HaloManifest-v1', 'parent': 'halo-deltas/theory349/manifest.json',
        'automatic_promotions': 0, 'blind': pin('theory350-blind-halo.json'),
        'conditioned': {'path': OUTPUT_PATHS[2], 'sha256': sha256(serialized[OUTPUT_PATHS[2]].encode()).hexdigest()},
        'policy': {'path': OUTPUT_PATHS[0], 'sha256': sha256(serialized[OUTPUT_PATHS[0]].encode()).hexdigest()},
        'producer': producer, 'canonical_registry': pin('benchmark-clients/manifest-v31.json'),
        'canonical_client_specs_unchanged': True,
        'clients': [{'client_id': c['client_id'], 'specification': c['specification'],
                     'no_change_receipt': c['no_change_receipt']} for c in clients],
        'new_hard_discharges': 0, 'standing_gates_open': 15,
        'local_constructions': component,
        'root_binding': 'separate later native activation/adjudication receipt; not supplied by this advisory role',
    }
    serialized[OUTPUT_PATHS[4]] = json.dumps(manifest, indent=2, sort_keys=True)+'\n'
    for relative, content in serialized.items():
        destination = out / relative; destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open('x') as stream: stream.write(content)
    print(json.dumps({'proposal_rows': len(rows), 'terminal_counts': terminals,
                      'proposal_checkers': policy['execution']['proposal_checker_calls'],
                      'receiver_calls': policy['execution']['receiver_calls'],
                      'equal_budget': True, 'hard_gates_open': 15,
                      'producer_sha256': producer['sha256'],
                      'policy_sha256': sha256(serialized[OUTPUT_PATHS[0]].encode()).hexdigest()}))


if __name__ == '__main__':
    main()
