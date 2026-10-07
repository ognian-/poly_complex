#!/usr/bin/env python3
"""Frozen, bounded Theory353 verifier policy and conditioned halo producer.

Imports have no writes. Literal proposals are hashed before receiver execution.
Three executions compare two equal-budget static baselines and exact replay.
Only this campaign's three advisory JSON receipts may be written, exclusively.
No model, training, atlas mutation, corpus management or archival replay occurs.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
import theory353_geometry as geometry
import theory353_levy as levy

CAMPAIGN = 'Theory353'
BASELINE = '937142c08b46b31496c58dabea421c98d2379122'
BLIND_SHA = 'ca7c40e74dec98094189b3ded2ad6b311866f9d4e697e27a22bf8fd94300eeb9'
SOURCE_SHA = '3e21e657e9679b713020f0272497f983779ca137ba85d1712758b27c44d1324b'
OUTPUTS = ('theory353-policy-lane.json', 'theory353-conditioned-halo.json',
           'halo-deltas/theory353/manifest.json')
FAMILIES = {'geometry': 'fixed-quadric-actual-global-forms-and-higher-chains',
            'levy': 'actual-diffuse-Thorin-Levy-normalized-positive-law'}
ERRORS = (ValueError, TypeError, KeyError, ArithmeticError, ZeroDivisionError)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def pin(path):
    payload = (ROOT/path).read_bytes()
    return {'path': path, 'sha256': sha256(payload).hexdigest(), 'bytes': len(payload)}


def load(path):
    return json.loads((ROOT/path).read_text())


def module_for(family):
    return geometry if family == 'geometry' else levy


def changed(packet, **values):
    return dict(deepcopy(packet), **values)


def action(family, label, question, packet, *, expected='accepted', claim=None,
           source_sort=None, target_sort=None, probes=(), partial=False):
    module = module_for(family)
    return {'family': family, 'label': label, 'question': question,
            'expected': expected, 'partial': partial,
            'ast': {'op': 'receiver-local-proposal',
                    'source_sort': source_sort or module.INPUT_SORT,
                    'target_sort': target_sort or module.OUTPUT_SORT,
                    'packet': deepcopy(packet), 'retained_claim_check': deepcopy(claim),
                    'additional_rejection_probes': deepcopy(list(probes))}}


def equality(path, value):
    return {'op': 'value-equality', 'path': path, 'value': value}


def suite():
    """Twenty literal diverse proposals; no check is executed in this function."""
    g = geometry.fixture(powers=[2, 1], after_powers=[1, 1], third_powers=[1, 1])
    w = geometry.fixture(geometry.MODES[1], powers=[2, 2], after_powers=[1, 1], third_powers=[1, 1])
    t = geometry.fixture(geometry.MODES[2], powers=[2, 1], after_powers=[1, 2], third_powers=[1, 1])
    unit = geometry.fixture(geometry.MODES[3], powers=[1, 1], after_powers=[1, 1], third_powers=[1, 1])
    default = geometry.fixture(geometry.MODES[3])
    special = geometry.fixture(geometry.MODES[3], powers=[2, 2], after_powers=[1, 2], third_powers=[2, 1])
    p = levy.fixture(); p.update(a='2/3', u='3/2', x='2/3', t='1/4')
    source = {'schema': 'LiteratureMechanismCard', 'claim': 'local-potential source comparison'}
    rows = [
        action('geometry', 'source-card-standing-cast',
               'Does a source card construct the named coefficient-correct filtered Chow-period square?',
               source, expected='rejected', source_sort='LiteratureMechanismCard',
               target_sort='FilteredPeriodComparison', probes=[source]),
        action('geometry', 'reciprocal-global-U',
               'Do the reciprocal potential and actual U retain exact global gluing?',
               changed(g, charts=['reciprocal', 'reciprocal']), claim={'op': 'reciprocal-radial-identity'}),
        action('geometry', 'actual-product-W',
               'Does the actual three-form W retain its product-volume boundary?', w,
               claim=equality(['exact_local_check', 'product_derivative_matches'], True)),
        action('geometry', 'actual-composition-T',
               'Does actual T retain contravariant composition and strict higher form coherence?', t,
               claim=equality(['exact_local_check', 'composition_derivative_matches'], True)),
        action('geometry', 'wedge-orientation-hostile',
               'Does reversing the sign of T preserve the nonzero exact composition residual?',
               t, expected='rejected', claim={'op': 'negated-T-boundary'}),
        action('geometry', 'ramified-pullback-Kahler-hostile',
               'Is a ramified power map pullback positive definite everywhere?',
               changed(w, point=['0', '0', '0', '0']), expected='rejected',
               claim=equality(['global_forms', 'metric', 'positive_definite_on_whole_quadric'], True)),
        action('geometry', 'native-form-ingress-guards',
               'Can changed coefficients, orientation, domain, branch or realization enter the fixed form port?',
               changed(g, orientation='negative product orientation'), expected='rejected', probes=[
                   changed(g, ddc_convention='unscaled ddc'), changed(g, coefficient='integral cochains only'),
                   changed(g, log_branch='negative-real-sheet'), changed(g, domain='finite-field quadric'),
                   changed(g, realization='generic integral cochain compiler'), changed(g, powers=[True, 1]),
                   changed(g, point=[0, '0', '0', '0']), changed(g, automatic_promotions=True)]),
        action('geometry', 'unit-higher-to-general-seven-hostile',
               'Does a unit higher-chain construction justify the universal seven-filler claim?',
               unit, expected='rejected', claim=equality(['higher_chains', 'general_seven_filler_claim'], True)),
        action('geometry', 'default-higher-useful-partial',
               'Does the default actual six-cycle retain its seven-chain reduction and the nonzero ruling debt?',
               default, partial=True, claim={'op': 'default-higher-debt'}),
        action('geometry', 'bounded-nontrivial-seven',
               'Do the selected literal ruling cancellations construct the nontrivial seven-filler?',
               special, claim={'op': 'special-seven-envelope'}),
        action('levy', 'actual-Stieltjes-half-mass',
               'Does the actual normalized trace produce Thorin mass one half?', p,
               claim=equality(['stieltjes', 'thorin_total_mass'], '1/2')),
        action('levy', 'Thorin-probability-normalization-hostile',
               'Can doubling Thorin mass be mistaken for normalizing the positive law?',
               changed(p, thorin_mass='1'), expected='rejected', probes=[changed(p, law_mass='1/2')]),
        action('levy', 'positive-Levy-weighted-integrability',
               'Does the actual Levy kernel retain finite weighted jump bounds and infinite first moment?',
               changed(p, mode='levy'), claim={'op': 'Levy-integrability-envelope'}),
        action('levy', 'normalized-positive-law',
               'Does the independent positive jump-annulus construction retain probability mass one?',
               changed(p, mode='normalized-law'), claim=equality(['normalized_law', 'total_mass'], '1'),
               probes=[changed(p, a='2/2'), changed(p, u=0.5), changed(p, t='0'), changed(p, x='65')]),
        action('levy', 'positive-Laplace-sign-hostile',
               'Can the positive sign produce the same probability Laplace transform?',
               changed(p, mode='normalized-law', laplace_sign='positive'), expected='rejected'),
        action('levy', 'finite-mean-hostile',
               'Does probability mass one imply a finite first moment at positive law parameter?',
               changed(p, mode='normalized-law'), expected='rejected',
               claim=equality(['normalized_law', 'supplied_mean'], 'finite')),
        action('levy', 'actual-bounded-resolvent',
               'Can the actual bounded resolvent support exact order and concavity companions?',
               changed(p, mode='bounded-resolvent'), claim=equality(['bounded_operator', 'bounded'], True)),
        action('levy', 'actual-operator-and-domain-guards',
               'Can a scalar or finite matrix receiver replace the actual diffuse operator domain?',
               changed(p, receiver='M2(C)'), expected='rejected', probes=[
                   changed(p, domain='compact-resolvent-domain'), changed(p, operator='A0+aI'),
                   changed(p, trace='ordinary-matrix-trace'), changed(p, bounded_operator='A_a unbounded'),
                   changed(p, grading='chain-degree-two'), changed(p, automatic_promotions=True)]),
        action('levy', 'source-CBF-normalization-hostile',
               'Can source mu normalization omit its required one-over-pi prefactor?',
               changed(p, cbf_normalization='source-mu; missing-1/pi'), expected='rejected', probes=[
                   changed(p, branch='unmatched-upper-Gamma'), changed(p, coefficient='Q only')]),
        action('levy', 'unbuilt-process-domain-RDIC-hostile',
               'Does the normalized scalar law emit paths, an unbounded Psi(A) domain or normalized RDIC?',
               p, expected='rejected', claim={'op': 'require-unbuilt-analytic-adapters'}),
    ]
    if len(rows) != 20: raise ArithmeticError('bounded twenty proposal suite')
    return rows


def rank_features(row):
    """Cheap structural ingress/cost only; never call a receiver or use a label."""
    ast = row['ast']; packet = ast['packet']; module = module_for(row['family'])
    compatible = (ast['source_sort'] == module.INPUT_SORT and ast['target_sort'] == module.OUTPUT_SORT
                  and type(packet) is dict and packet.get('schema') == module.SCHEMA
                  and packet.get('mode') in module.MODES)
    if row['family'] == 'geometry':
        template = geometry.fixture()
        variable = {'mode', 'powers', 'after_powers', 'third_powers', 'point', 'charts'}
        compatible = compatible and set(packet) == set(template)
        for key in set(template)-variable:
            compatible = compatible and type(packet.get(key)) is type(template[key]) and packet.get(key) == template[key]
        bound = 2 if packet.get('mode') == geometry.MODES[3] else 8
        for key in ('powers', 'after_powers', 'third_powers'):
            value = packet.get(key)
            compatible = compatible and type(value) is list and len(value) == 2
            if type(value) is list:
                compatible = compatible and all(type(v) is int and 1 <= v <= bound for v in value)
        point = packet.get('point')
        compatible = compatible and type(point) is list and len(point) == 4
        if type(point) is list:
            for value in point:
                try:
                    q = Q(value) if type(value) is str else None
                    ok = q is not None and abs(q) <= 16 and max(abs(q.numerator).bit_length(), q.denominator.bit_length()) <= 64
                except ERRORS:
                    ok = False
                compatible = compatible and ok
        charts = packet.get('charts')
        compatible = compatible and type(charts) is list and len(charts) == 2
        if type(charts) is list:
            compatible = compatible and all(c in ('finite', 'reciprocal') for c in charts)
        cost = dict(zip(geometry.MODES, (2, 3, 4, 100))).get(packet.get('mode'), 100000)
    else:
        template = levy.fixture(); variable = {'mode', 'a', 'u', 'lambda', 't', 'x'}
        compatible = compatible and set(packet) == set(template)
        for key in set(template)-variable:
            compatible = compatible and type(packet.get(key)) is type(template[key]) and packet.get(key) == template[key]
        for key in ('a', 'u', 'lambda', 't', 'x'):
            value = packet.get(key)
            try:
                q = Q(value) if type(value) is str and len(value) <= 64 else None
                ok = q is not None and str(q) == value and q <= 64 and (q >= 0 if key in ('a', 'u') else q > 0)
                ok = ok and abs(q.numerator) <= 10**6 and q.denominator <= 10**6
            except ERRORS:
                ok = False
            compatible = compatible and ok
        cost = dict(zip(levy.MODES, (2, 3, 4, 5))).get(packet.get('mode'), 100000)
    return {'static_ingress_compatible': bool(compatible), 'structural_cost_hint': cost}


def at_path(value, path):
    for part in path: value = value[part]
    return value


def claim_check(claim, construction, packet):
    if claim is None: return None
    op = claim['op']
    if op == 'value-equality':
        value = at_path(construction, claim['path'])
        return {'op': op, 'actual_value': value, 'proposed_value': claim['value'], 'passed': value == claim['value']}
    if op == 'reciprocal-radial-identity':
        checks = []
        for axis, k in enumerate(packet['powers']):
            x, y = (Q(v) for v in packet['point'][2*axis:2*axis+2]); radius = x*x+y*y
            left = geometry.potential_argument(k, radius); right = geometry.potential_argument(k, 1/radius)
            # d(log(argument)) transforms under t -> 1/t without evaluating logarithms.
            derivative = geometry.radial_log_derivative(k, radius)
            reciprocal = -geometry.radial_log_derivative(k, 1/radius)/(radius*radius)
            checks.append({'axis': axis, 'power': k, 'radius': str(radius), 'positive_argument': str(left),
                           'argument_equal': left == right, 'radial_derivative_equal': derivative == reciprocal})
        return {'op': op, 'exact_checks': checks, 'passed': all(c['argument_equal'] and c['radial_derivative_equal'] for c in checks)}
    if op == 'negated-T-boundary':
        residual = construction['exact_local_check']['pi_squared_times_composition_residual']
        nonzero = bool(residual)
        return {'op': op, 'original_residual_sha256': digest(residual), 'nonzero': nonzero,
                'negated_boundary_equals_original': not nonzero, 'passed': not nonzero,
                'falsifier': '-dT equals the negative of the displayed nonzero dT'}
    if op == 'default-higher-debt':
        h = construction['higher_chains']
        tests = {'actual_six_boundary': h['complete_factor_map_boundary_zero'],
                 'exact_reduction': h['actual_reduction_identity_checked'],
                 'retained_nonzero_ruling_products': not h['literal_ruling_products_zero'],
                 'no_actual_seven_filler': not h['actual_seven_filler_emitted'],
                 'no_general_seven_claim': not h['general_seven_filler_claim'],
                 'separate_ruling_five_debt': not h['original_ruling_triple_five_filler_emitted']}
        return {'op': op, 'exact_checks': tests, 'passed': all(tests.values())}
    if op == 'special-seven-envelope':
        h = construction['higher_chains']
        tests = {'actual_seven_emitted': h['actual_seven_filler_emitted'],
                 'literal_ruling_cancellation': h['literal_ruling_products_zero'],
                 'reduction_verified': h['actual_reduction_identity_checked'],
                 'retained_general_debt': not h['general_seven_filler_claim'],
                 'seven_size': h['expanded_seven_simplex_count'] == 131040}
        return {'op': op, 'exact_checks': tests, 'seven_descriptor_sha256': digest(h['actual_integral_seven_filler']),
                'passed': all(tests.values())}
    if op == 'Levy-integrability-envelope':
        k = construction['levy']
        tests = {'weighted_bound': k['exact_rational_integrability_bounds']['min_one_t_total'] == '5/2',
                 'small_jump_first_moment_finite': k['small_jump_first_moment_finite'],
                 'large_jump_activity_finite': k['large_jump_activity_finite'],
                 'infinite_activity': k['total_activity'] == 'infinity',
                 'infinite_mean': k['first_moment'] == 'infinity'}
        return {'op': op, 'exact_checks': tests, 'continuum_authority': 'separate pinned receiver-local written proof',
                'passed': all(tests.values())}
    if op == 'require-unbuilt-analytic-adapters':
        requested = {'process_paths_constructed': construction['normalized_law']['process_paths_constructed'],
                     'unbounded_Psi_A_domain_supplied': construction['bounded_operator']['unbounded_Psi_A_domain_supplied'],
                     'normalized_RDIC_identity': construction['normalized_RDIC_identity'],
                     'heat_FoxH_formula': construction['heat_FoxH_formula']}
        return {'op': op, 'actual_values': requested, 'proposed_all_true': True, 'passed': all(requested.values())}
    raise ValueError('unreviewed retained claim operation')


def witness(family, construction):
    if family == 'geometry':
        local = construction['exact_local_check']
        result = {'actual_map_sha256': digest(construction['actual_quadric_map']),
                  'global_forms_sha256': digest(construction['global_forms']),
                  'local_check_sha256': digest(local),
                  'local_checks': {k: local[k] for k in ('product_derivative_matches', 'composition_derivative_matches',
                                                       'strict_T_associator_zero_at_exact_point')},
                  'metric': construction['global_forms']['metric'],
                  'retained_Work2_guard': construction['retained_Work2_guard'], 'formal_verification': False}
        if 'higher_chains' in construction:
            h = construction['higher_chains']
            result['higher_envelope'] = {k: v for k, v in h.items() if not k.startswith('actual_')}
            result['higher_envelope']['actual_seven_filler_emitted'] = h['actual_seven_filler_emitted']
            result['higher_envelope']['actual_reduction_identity_checked'] = h['actual_reduction_identity_checked']
            result['actual_chain_descriptor_pins'] = {k: {'sha256': digest(v), 'canonical_bytes': len(canonical(v).encode())}
                for k, v in h.items() if type(v) is dict and k.startswith('actual_')}
        return result
    companion = construction['exact_companions']
    return {'selected_analytic_sha256': digest(construction['selected_analytic_construction']),
            'exact_companion_sha256': digest(companion), 'exact_companion_checks': companion['checks'],
            'exact_companion_check_count': companion['exact_check_count'],
            'Thorin_mass': construction['stieltjes']['thorin_total_mass'],
            'probability_mass': construction['normalized_law']['total_mass'],
            'positive_u_mean': construction['normalized_law']['supplied_mean'],
            'bounded_operator': {k: construction['bounded_operator'][k] for k in
                ('positive', 'bounded', 'norm_upper_bound', 'unbounded_Psi_A_domain_supplied',
                 'Markov_killing_restriction_adapter', 'scalar_trace_determinant_identification')},
            'endpoint': construction['endpoint'],
            'retained_nonclaims': {k: construction[k] for k in ('formal_verification', 'numerical_Gamma_evaluation',
                'numerical_quadrature_performed', 'certified_numerical_evaluation', 'sampler_supplied',
                'heat_FoxH_formula', 'normalized_RDIC_identity', 'standing_hard_gate_discharged')}}


def execute(row):
    ast = row['ast']; module = module_for(row['family']); calls = 0
    output = None; compact = None; claim_result = None; guard_results = []
    for packet in ast['additional_rejection_probes']:
        calls += 1
        try:
            module.receive_packet(deepcopy(packet))
        except ERRORS as error:
            guard_results.append({'packet_sha256': digest(packet), 'status': 'rejected',
                                  'error_class': type(error).__name__, 'error': str(error)})
        else:
            raise ArithmeticError('additional hostile packet unexpectedly accepted')
    try:
        if ast['source_sort'] != module.INPUT_SORT or ast['target_sort'] != module.OUTPUT_SORT:
            raise ValueError('literal source/target sort mismatch; no source-to-standing-native cast')
        calls += 1
        output = module.receive_packet(deepcopy(ast['packet']))
        result = output['analysis']['result']
        if output.get('accepted') is not True or result['output_sort'] != module.OUTPUT_SORT:
            raise ArithmeticError('receiver output contract')
        if type(output.get('automatic_promotions')) is not int or output['automatic_promotions'] != 0:
            raise ArithmeticError('automatic promotion invariant')
        compact = witness(row['family'], result['construction'])
        claim_result = claim_check(ast['retained_claim_check'], result['construction'], ast['packet'])
        if claim_result is not None and not claim_result['passed']:
            raise ValueError('exact retained receiver witness falsifies the stronger claim')
        feedback = {'status': 'accepted', 'terminal_class': 'useful-partial' if row['partial'] else 'validated'}
    except ERRORS as error:
        feedback = {'status': 'rejected', 'terminal_class': 'invalid',
                    'error_class': type(error).__name__, 'error': str(error)}
    feedback.update(receiver_calls=calls, proposal_checker_calls=1, additional_guard_results=guard_results,
                    retained_claim_checker_calls=int(claim_result is not None))
    if output is not None:
        payload = canonical(output).encode()
        feedback.update(output_sha256=sha256(payload).hexdigest(), output_canonical_bytes=len(payload),
                        exact_witness=compact, retained_claim_result=claim_result)
    return feedback


def baseline(name, rows, order):
    results = []; first = None
    for position, index in enumerate(order, 1):
        result = execute(rows[index]); results.append((index, result))
        if first is None and result['status'] == 'accepted': first = position
    return {'name': name, 'proposal_order': order, 'checker_budget': len(rows),
            'proposal_checker_calls': len(results), 'receiver_calls': sum(r['receiver_calls'] for _, r in results),
            'retained_claim_checker_calls': sum(r['retained_claim_checker_calls'] for _, r in results),
            'accepted': sum(r['status'] == 'accepted' for _, r in results),
            'hostile_rejections': sum(r['status'] == 'rejected' for _, r in results),
            'checker_calls_to_first_useful_result': first,
            'result_digests_in_original_order': {str(i): digest(r) for i, r in results}}


def trajectory(index, row, result, pins):
    ast = deepcopy(row['ast']); action_sha = digest(ast)
    debt = (['general ambient seven-filler', 'separate ruling triple five-fillers', 'filtered Chow-period square']
            if row['family'] == 'geometry' else
            ['path-valued process', 'unbounded Psi(A) domain', 'native RDIC/heat Fox-H adapters'])
    residual = ({'op': 'exact-guard-or-retained-claim-rejection', 'error': result['error']}
                if result['status'] == 'rejected' else {'op': 'remaining-native-producer', 'missing': debt})
    before = {'source_sort': ast['source_sort'], 'target_sort': ast['target_sort'],
              'packet_sha256': digest(ast['packet']), 'remaining_checker_budget': 1,
              'guards': {k: ast['packet'].get(k) for k in ('coefficient', 'domain', 'branch', 'orientation',
                                                         'grading', 'thorin_mass', 'law_mass', 'laplace_sign')},
              'standing_native_output_inferred': False}
    after = {'status': result['status'], 'remaining_checker_budget': 0,
             'output_sha256': result.get('output_sha256'), 'residual_ast': residual}
    record = {'schema': 'AtlasTrajectory-v1', 'trajectory_id': f't353-{index:02d}',
              'campaign': CAMPAIGN, 'frozen_commit': BASELINE, 'companion_group': FAMILIES[row['family']],
              'question': row['question'], 'canonical_construction_ast': ast, 'canonical_action_sha256': action_sha,
              'dependency_partial_order': [['typed-proposal', 'exact-receiver-and-retained-claim-check']],
              'source_interface': ast['source_sort'], 'target_interface': ast['target_sort'],
              'version_pins': {k: pins[k] for k in ('atlas', 'grammar', 'coordinates', 'benchmark_manifest')},
              'environment_digest': pins['environment_sha256'],
              'visible_slice': 'two fixed Theory353 receivers; no global route search or native standing client adapter',
              'state_hashes': [digest(before), digest(after)],
              'steps': [{'action': 'typed-proposal', 'action_sha256': action_sha, 'state': before,
                         'substitutions': {}, 'guards': rank_features(row)},
                        {'action': 'exact-receiver-and-retained-claim-check',
                         'action_sha256': digest({'op': 'check', 'ast': action_sha}), 'state': after,
                         'checker_request_ast_sha256': action_sha, 'checker_result': result}],
              'terminal_class': result['terminal_class'], 'authority_before': 'proposal',
              'authority_after': 'advisory exact execution; root manual adjudication required',
              'automatic_promotions': 0, 'benchmark_discharge': False,
              'provenance': {'label': row['label'], 'expected_result': row['expected'], 'blind': False,
                             'literature_exposed': True, 'retrieval_used': False, 'learned_model': None,
                             'decoding_budget': 1, 'manual_decision': 'separate root publication binding'},
              'reopening': 'new actual producer or changed admitted guards with receiver-local proof; no global negative'}
    record['canonical_digest'] = digest(record)
    return record


def benchmark_clients(blind):
    clients = []
    if pin('benchmark-clients/manifest-v31.json')['sha256'] != blind['manifest_pin']['raw_file_sha256']:
        raise SystemExit('standing registry drift')
    for old in blind['clients']:
        path = old['specification_path']; spec = load(path); specpin = pin(path)
        if specpin['sha256'] != old['exact_source_pins']['raw_file_sha256'] or spec['digest'] != old['spec_digest_before']:
            raise SystemExit('standing specification drift: '+path)
        raw = deepcopy(spec); del raw['digest']
        if digest(raw) != spec['digest']: raise SystemExit('standing canonical self digest')
        residual_sha = digest(spec['normalized_residuals']); guard_sha = digest(spec['type_guards'])
        if residual_sha != old['normalized_residuals_digest_before'] or residual_sha != old['normalized_residuals_digest_after']:
            raise SystemExit('standing residual drift')
        if guard_sha != old['guard_digest_before'] or guard_sha != old['guard_digest_after']:
            raise SystemExit('standing guard drift')
        by_id = {r['obligation_id']: r['ast'] for r in spec['normalized_residuals']}
        old_by_id = {g['obligation_id']: g for g in old['native_gates']}
        gates = []
        for i, gate in enumerate(spec['hard_obligations']):
            ast = by_id[gate['id']]; previous = old_by_id[gate['id']]
            if gate['status'] != 'open' or ast != {'op': 'missing-native-output', 'expected_type': gate['expected_type'], 'test': gate['discharge_test']}:
                raise SystemExit('native gate declaration/test mismatch')
            if ast != previous['residual_ast_before'] or ast != previous['residual_ast_after']:
                raise SystemExit('blind native residual mismatch')
            if digest(gate) != previous['native_declaration_digest']:
                raise SystemExit('blind native declaration mismatch')
            gates.append({'id': gate['id'], 'expected_type': gate['expected_type'],
                          'exact_discharge_test': gate['discharge_test'], 'status': 'unchanged-open',
                          'hard_discharge': False, 'discharge_test_executed': False,
                          'native_declaration_path': path, 'native_declaration_pointer': f'/hard_obligations/{i}',
                          'native_declaration_sha256': digest(gate),
                          'residual_ast_before': ast, 'residual_ast_after': ast,
                          'residual_sha256_before': digest(ast), 'residual_sha256_after': digest(ast)})
        reason = ('actual global forms, fixed integral periods and bounded higher chains supply no named Chow-to-filtered-period square or full target class family'
                  if spec['client_id'] == 'classical-hodge' else
                  'fixed quadric forms/chains and actual diffuse positive laws do not emit the named standing native output or discharge test')
        receipt = {'schema': 'ConditionedNoChangeReceipt-v1', 'client_id': spec['client_id'],
                   'spec_version': 31, 'status': 'unchanged-open', 'hard_gate_count': len(gates), 'hard_discharges': 0,
                   'spec_digest_before': old['spec_digest_before'], 'spec_digest_after': spec['digest'],
                   'spec_file_sha256_before': old['exact_source_pins']['raw_file_sha256'], 'spec_file_sha256_after': specpin['sha256'],
                   'residual_digest_before': old['normalized_residuals_digest_before'], 'residual_digest_after': residual_sha,
                   'guard_digest_before': old['guard_digest_before'], 'guard_digest_after': guard_sha,
                   'changed_standing_inputs': [], 'reason': reason, 'automatic_promotions': 0,
                   'bounded_conclusion': 'exact spec/declaration consistency and local native-output mismatch; no global route impossibility or native discharge assertion',
                   'reopening_condition': old['reopening_condition']}
        receipt['digest'] = digest(receipt)
        clients.append({'client_id': spec['client_id'], 'specification': specpin, 'no_change_receipt': receipt, 'hard_gates': gates})
    if len(clients) != 4 or sum(len(c['hard_gates']) for c in clients) != 15:
        raise SystemExit('four clients/fifteen gates invariant')
    return clients


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root', type=Path, default=ROOT)
    parser.add_argument('--review-only', action='store_true', help='static suite/feature/metadata review; zero receiver calls and writes')
    args = parser.parse_args(); out = args.output_root.resolve()
    rows = suite(); proposal_sha = digest([r['ast'] for r in rows])
    ranking = sorted(range(len(rows)), key=lambda i: (not rank_features(rows[i])['static_ingress_compatible'],
                                                     rank_features(rows[i])['structural_cost_hint'], i))
    if args.review_only:
        print(canonical({'proposal_rows': len(rows), 'proposal_set_sha256': proposal_sha,
                         'producer': pin(str(Path(__file__).resolve().relative_to(ROOT))),
                         'ranking': ranking, 'receiver_calls': 0, 'writes': 0}))
        return
    if any((out/path).exists() for path in OUTPUTS): raise SystemExit('refuse to overwrite frozen Theory353 receipts')
    if pin('theory353-blind-halo.json')['sha256'] != BLIND_SHA or pin('theory353-source-packet.json')['sha256'] != SOURCE_SHA:
        raise SystemExit('frozen blind or source packet mismatch')
    blind = load('theory353-blind-halo.json'); base = load('theory353-baseline.json'); source = load('theory353-source-packet.json')
    if base['commit'] != BASELINE or blind['repository_commit'] != BASELINE: raise SystemExit('baseline mismatch')
    baseline_pins = {p['path']: p['sha256'] for p in base['pins']}
    for path in (base['data']['atlas'], base['data']['grammar'], base['data']['coordinates'],
                 'benchmark-clients/manifest-v31.json'):
        if pin(path)['sha256'] != baseline_pins[path]: raise SystemExit('baseline atlas/grammar/client pin drift')
    pinpaths = ['apoly/theory353_geometry.py', 'apoly/theory353_levy.py', 'theory353-geometry.md', 'theory353-levy.md',
        'theory353-geometry-evidence.json', 'theory353-levy-evidence.json', 'theory353-source-packet.json',
        'theory353-source-reading.md', 'campaign-code/theory353/source-controls.py', 'theory353-baseline.json',
        'theory353-blind-halo.json', 'theory353-main-integration.md', 'theory353-publication-spec.json',
        'theory353-mechanism-contracts.json', 'theory353-independent-review.json',
        'campaign-code/theory353/independent-review.py', 'apoly/theory352_geometry.py', 'apoly/theory351_geometry.py',
        'apoly/theory350_geometry.py', 'apoly/theory349_integral.py', 'apoly/theory349_geometry.py',
        'apoly/theory348_integral.py', 'apoly/theory348_diffuse.py', 'theory348-diffuse.md',
        'atlas-trajectory-synthesis-protocol.md', 'benchmark-halo-protocol.md', 'AGENTS.md']
    initial = [pin(path) for path in pinpaths]; producer = pin(str(Path(__file__).resolve().relative_to(ROOT)))
    pins = {'repository_commit': BASELINE, 'atlas': pin(base['data']['atlas']), 'grammar': pin(base['data']['grammar']),
            'coordinates': pin(base['data']['coordinates']), 'benchmark_manifest': pin('benchmark-clients/manifest-v31.json'),
            'source_packet': pin('theory353-source-packet.json'), 'blind_packet': pin('theory353-blind-halo.json'),
            'baseline_snapshot': pin('theory353-baseline.json'), 'frontier_code_proof_pins': initial,
            'producer': producer, 'python': platform.python_version(),
            'local_backend': 'stdlib native receive_packet; deterministic exact retained-claim guards; separate later root binding'}
    pins['environment_sha256'] = digest(pins)
    clients = benchmark_clients(blind)
    ordered = baseline('supplied-order-symbolic', rows, list(range(len(rows))))
    typed = baseline('typed-ingress-then-structural-cost', rows, ranking)
    results = [execute(row) for row in rows]
    if any(r['status'] != row['expected'] for row, r in zip(rows, results)):
        raise SystemExit('expected outcome mismatch: '+str([(row['label'], r['status']) for row, r in zip(rows, results) if r['status'] != row['expected']]))
    hashes = {str(i): digest(r) for i, r in enumerate(results)}
    if hashes != ordered['result_digests_in_original_order'] or hashes != typed['result_digests_in_original_order']:
        raise SystemExit('deterministic replay mismatch')
    masked = deepcopy(rows)
    for row in masked:
        row.update(label='MASKED', question='MASKED', expected='MASKED', partial=False,
                   filename='MASKED', successor='MASKED', benchmark_verdict='MASKED')
    mask_pass = all(rank_features(row) == rank_features(other) for row, other in zip(rows, masked))
    if not mask_pass: raise SystemExit('ranking metadata leakage')
    if initial != [pin(path) for path in pinpaths] or producer != pin(producer['path']):
        raise SystemExit('dependency drift; no output frozen')
    if clients != benchmark_clients(blind): raise SystemExit('standing specification drift during execution')
    trajectories = [trajectory(i, row, result, pins) for i, (row, result) in enumerate(zip(rows, results))]
    terminals = {kind: sum(r['terminal_class'] == kind for r in results) for kind in ('validated', 'useful-partial', 'invalid')}
    readiness = {'supervised_training_run': False, 'learned_model': None, 'return_conditioned_training': 'closed',
                 'reinforcement_training': 'closed', 'learned_holdout_gain': 'unavailable',
                 'sufficient_independent_samples': False, 'root_manual_training_adjudication_completed': False}
    policy = {'schema': 'Theory353TrajectoryLane-v1', 'campaign': CAMPAIGN,
        'role': 'fresh bounded conditioned verifier-constrained trajectory evaluator',
        'authority': 'advisory exact execution; root manual adjudication sole promotion boundary',
        'automatic_promotions': 0, 'version_pins': pins,
        'investigation_feedback': {'question': 'Which actual global-form/higher-chain and normalized-law actions survive exact receiver guards?',
            'proposal_set_sha256': proposal_sha, 'proposal_freeze_order': 'literal AST hash before all receiver calls',
            'probe': 'two equal-budget static baselines and independent-order deterministic replay',
            'feedback': {'accepted': terminals['validated']+terminals['useful-partial'], 'rejected': terminals['invalid'],
                         'all_named_expected_outcomes_pass': True}, 'unexamined_routes_are_negative_training_labels': False},
        'canonical_trajectories': trajectories,
        'canonicalization': {'raw_records': len(rows), 'canonical_records': len(rows), 'action_steps': 2*len(rows),
            'companion_quotient_families': 2, 'family_packet_counts': {FAMILIES[f]: sum(r['family'] == f for r in rows) for f in FAMILIES},
            'terminal_class_counts': terminals, 'serialization': 'sorted JSON; exact rational strings and oriented actual-map descriptors',
            'alpha_renaming': 'no free variables', 'commuting_orders': 'no unproved action-order quotient',
            'companion_receipts_are_independent_samples': False, 'distinct_hostile_witnesses_retained': True},
        'effective_sample_size': {'upper_bound_distinct_mathematical_families': 2, 'conservative_independent_campaigns': 1,
            'training_effective_sample_claim': 'insufficient: two correlated local mathematical families'},
        'baselines': [ordered, typed],
        'symbolic_baseline_definitions': {'supplied-order-symbolic': 'fixed diverse supplied order',
            'typed-ingress-then-structural-cost': 'static literal ingress followed by fixed mode cost; no outcome features',
            'equal_budget': 'same20 literal proposals and guard subprobes; proposal/receiver/retained-claim costs separately metered'},
        'execution': {'scope': 'one canonical producer invocation, three executions of the same frozen suite; no historical producer replay',
            'suite_rows': len(rows), 'proposal_checker_calls': 3*len(rows),
            'receiver_calls': sum(r['receiver_calls'] for r in results)+ordered['receiver_calls']+typed['receiver_calls'],
            'retained_claim_checker_calls': 3*sum(r['retained_claim_checker_calls'] for r in results),
            'accepted_literal_constructions': terminals['validated']+terminals['useful-partial'], 'hostile_rejections': terminals['invalid'],
            'additional_guard_subprobes_per_execution': sum(len(r['additional_guard_results']) for r in results),
            'receiver_companion_checks_emitted_per_execution': sum(r.get('exact_witness', {}).get('exact_companion_check_count', 0) for r in results),
            'receiver_internal_assertions_instrumented': False,
            'expected_guard_outcomes_pass': True,
            'equal_checker_budget_pass': ordered['proposal_checker_calls'] == typed['proposal_checker_calls'] == len(rows) and ordered['receiver_calls'] == typed['receiver_calls'],
            'hostile_abstention': 'all frozen bounded hostiles rejected; no global reliability claim',
            'useful_partial': 'default actual six-cycle and exact seven-chain reduction retain nonzero actual ruling products and separate five-filler debt',
            'complete_route_recovery': None,
            'compact_output_contract': 'canonical returned-envelope hash/byte size plus compact witnesses/chain descriptor hashes; no expanded output arrays retained',
            'higher_execution_scope': 'unit plus default46560six and special bounded seven; seven expansion stays a compact actual-factor producer'},
        'deterministic_replay': {'executions_per_proposal': 3, 'all_exact_result_hashes_equal': True, 'changed_input_dependencies': False},
        'holdouts': {'temporal': 'unavailable: no learned model update', 'whole_lineage': 'unavailable: two correlated local families',
                     'learned_performance': 'unavailable: no model, training or learned predictions'},
        'leakage_audit': {'ranking_features': ['static_ingress_compatible', 'structural_cost_hint'],
            'excluded': ['labels', 'expected outcomes', 'work IDs', 'claim numbers', 'filenames', 'successor prose', 'benchmark verdicts'],
            'masked_metadata_feature_equality_executed': mask_pass, 'training_dataset_use': 'pending separate versioned root adjudication; no training'},
        'readiness_gate': readiness, 'readiness': readiness,
        'final_publication_binding': 'Separate root native-activation/manual-adjudication receipt; frozen advisory receipts are not rewritten'}
    policy['digest'] = digest(policy)
    component = {'client': 'classical-hodge', 'authority': 'advisory fixed-object component',
        'input': 'actual Segre product power maps, normalized smooth forms and complete-map singular-chain descriptors',
        'output': 'global Phi/U/W/T, unit integral periods, actual six-cycle and bounded nontrivial seven-filler',
        'hard_gates_discharged': 0, 'missing_producer': 'named coefficient-correct Chow-to-filtered-period square and full target class family',
        'new_precise_residual': 'general seven-filler requires separate actual ruling triple five-fillers; strict smooth-form coherence supplies no chain cast'}
    conditioned = {'schema': 'Theory353ConditionedBenchmarkHaloAdvisory-v1', 'campaign': CAMPAIGN,
        'role': 'fresh bounded conditioned sentinel', 'authority': 'advisory; root sole promotion', 'automatic_promotions': 0,
        'version_pins': pins, 'policy_artifact': {'path': OUTPUTS[0], 'digest': policy['digest']}, 'clients': clients,
        'summary': {'standing_clients': 4, 'standing_hard_gates': 15, 'unchanged_open': 15, 'hard_discharges': 0,
                    'no_change_specification_receipts': 4, 'conditioned_native_families': 2, 'same_object_partial_components': 1},
        'trigger_review': {'bounded_component_trigger': component, 'exact_same_receiver_hard_output_triggers': 0,
            'deep_attacks_run': 0, 'native_discharge_tests_executed': 0,
            'false_trigger_controls': ['strict T form coherence supplies no general integral-chain seven-filler',
                'a bounded actual seven-filler does not emit separate ruling triple five-fillers',
                'unit normalized deRham periods supply no named filtered Chow-period square',
                'ramified pullback is semipositive with branch/metric/orientation guards retained',
                'normalized scalar law supplies no paths, unbounded Psi(A) domain or native RDIC',
                'bounded diffuse resolvent order does not emit categorical, building or condensed native outputs'],
            'actual_hostile_source_casts_rejected': True},
        'literature': {'packet': pins['source_packet'], 'consumed_after_blind_freeze': True,
            'contract_operations_read': [c['mechanism_id'] for c in source['contracts']],
            'exact_controls': {'code': source['exact_controls']['code'], 'command': source['exact_controls']['command'],
                               'receipt_sha256': digest(source['exact_controls']['receipt'])},
            'source_candidate_math_notes_sha256': digest(source['candidate_math_notes']),
            'source_reading_is_full_paper_absorption': False,
            'adapter_boundary': 'source recipes and normalization inform candidates; local written receiver proofs and exact guards decide authority'},
        'atlas_realization_boundary': 'actual smooth forms, chain maps and probability laws retain distinct native sorts; no automatic polygraphic or standing realization cast',
        'strongest_successor': {'geometry': 'Construct actual ruling triple five-fillers to remove the named general seven reduction residual.',
            'analytic': 'Construct a named path-valued process or unbounded Psi(A) form-domain/native comparison adapter with separate proof.',
            'standing_clients': 'Reopen only for matching native output, strict native residual reduction or exactly applicable source theorem.'}}
    conditioned['digest'] = digest(conditioned)
    serialized = {OUTPUTS[0]: json.dumps(policy, indent=2, sort_keys=True)+'\n',
                  OUTPUTS[1]: json.dumps(conditioned, indent=2, sort_keys=True)+'\n'}
    manifest = {'schema': 'Theory353HaloManifest-v1', 'parent': 'halo-deltas/theory352/manifest.json',
        'automatic_promotions': 0, 'blind': pins['blind_packet'],
        'conditioned': {'path': OUTPUTS[1], 'sha256': sha256(serialized[OUTPUTS[1]].encode()).hexdigest()},
        'policy': {'path': OUTPUTS[0], 'sha256': sha256(serialized[OUTPUTS[0]].encode()).hexdigest()},
        'producer': producer, 'canonical_registry': pins['benchmark_manifest'], 'canonical_client_specs_unchanged': True,
        'clients': [{'client_id': c['client_id'], 'specification': c['specification'], 'no_change_receipt': c['no_change_receipt']} for c in clients],
        'new_hard_discharges': 0, 'standing_gates_open': 15, 'local_constructions': component,
        'root_binding': 'Separate later root native-activation/manual-adjudication receipt'}
    serialized[OUTPUTS[2]] = json.dumps(manifest, indent=2, sort_keys=True)+'\n'
    for relative, content in serialized.items():
        destination = out/relative; destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open('x') as stream: stream.write(content)
    print(canonical({'proposal_rows': len(rows), 'terminal_counts': terminals,
        'proposal_checkers': policy['execution']['proposal_checker_calls'], 'receiver_calls': policy['execution']['receiver_calls'],
        'retained_claim_checkers': policy['execution']['retained_claim_checker_calls'],
        'guard_subprobes_each': policy['execution']['additional_guard_subprobes_per_execution'],
        'equal_budget': policy['execution']['equal_checker_budget_pass'], 'hard_gates_open': 15,
        'producer_sha256': producer['sha256'], 'proposal_set_sha256': proposal_sha,
        'receipts': [{'path': p, 'sha256': sha256(serialized[p].encode()).hexdigest(), 'bytes': len(serialized[p].encode())} for p in OUTPUTS]}))


if __name__ == '__main__':
    main()
