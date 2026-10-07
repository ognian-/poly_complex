#!/usr/bin/env python3
"""Freeze bounded Theory352 proposals, exact feedback and unchanged clients.

Imports have no effects. A run refuses every existing output, pins local
dependencies before execution and rejects drift. Compact witnesses replace
large chain copies; literal proposal ASTs and reproducible checkers remain.
No atlas mutation, training, source download or archival producer replay.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
import theory352_geometry as geometry
import theory352_gamma as gamma

CAMPAIGN = 'Theory352'
BASELINE = '8742b766df6e2e8ce3bb7321fe990cbe5fcba402'
BLIND_SHA = 'ecf773063386a84af801d02657cac43edc20820a32efc8629dde6e61d5b78dbe'
OUTPUT_PATHS = ('theory352-policy-lane.json', 'theory352-policy-lane.md',
                'theory352-conditioned-halo.json', 'theory352-conditioned-halo.md',
                'halo-deltas/theory352/manifest.json')
FAMILIES = {'geometry': 'actual-integral-whole-quadric-transport',
            'gamma': 'actual-diffuse-principal-Gamma-determinant'}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def pin(path):
    payload = (ROOT / path).read_bytes()
    return {'path': path, 'sha256': sha256(payload).hexdigest(), 'bytes': len(payload)}


def load(path):
    return json.loads((ROOT / path).read_text())


def module_for(family):
    return geometry if family == 'geometry' else gamma


def changed(packet, **values):
    return dict(deepcopy(packet), **values)


def action(family, label, question, packet, *, expected='accepted', claim=None,
           source_sort=None, output_sort=None, guard_probes=(), partial=False):
    module = module_for(family)
    return {'family': family, 'label': label, 'question': question,
            'expected': expected, 'partial': partial,
            'ast': {'op': 'receiver-local-proposal',
                    'source_sort': source_sort or module.INPUT_SORT,
                    'target_sort': output_sort or module.OUTPUT_SORT,
                    'packet': deepcopy(packet), 'retained_claim_check': deepcopy(claim),
                    'additional_rejection_probes': deepcopy(list(guard_probes))}}


def suite():
    """Twenty diverse literal actions, hashed before any checker execution."""
    g = geometry.fixture(powers=[2, 1], after_powers=[2, 1], filler_cover_degrees=[1, 1])
    f = changed(g, mode='ambient-composition-six-filler')
    p = gamma.fixture(); p.update(parameter='1/2', x='3/2')
    source = {'schema': 'LiteratureMechanismCard', 'claim': 'abstract rational shuffle realization'}
    rows = [
        action('geometry', 'source-card-to-filtered-period-cast',
               'Does a source mechanism card construct the named filtered Chow-period square?',
               source, expected='rejected', source_sort='LiteratureMechanismCard',
               output_sort='FilteredPeriodComparison', guard_probes=[source]),
        action('geometry', 'actual-whole-carrier-five-correction',
               'Can E_(2,1) bound f_(2,1)#Omega-2Omega with integral actual maps?', g),
        action('geometry', 'coefficient-cast',
               'Can the complex integral singular producer accept an F4 coefficient cast?',
               changed(g, coefficient='F4 algebraic maps and complex singular chains'), expected='rejected'),
        action('geometry', 'domain-cast',
               'Can the same ambient producer run on a finite-field quadric?',
               changed(g, domain='Q(F4)'), expected='rejected'),
        action('geometry', 'delete-pole-caps',
               'Does deleting constant pole products retain the literal five-boundary?',
               g, expected='rejected', claim={'op': 'mutated-chain-boundary', 'mutation': 'delete-pole-caps'}),
        action('geometry', 'erase-ordered-shuffle-signs',
               'Does erasing ordered shuffle orientation retain the literal five-boundary?',
               g, expected='rejected', claim={'op': 'mutated-chain-boundary', 'mutation': 'erase-shuffle-signs'}),
        action('geometry', 'ruling-only-ambient-extension',
               'Does a ruling restriction alone supply the named whole-carrier map?',
               changed(g, ambient_extension='first ruling p_m only'), expected='rejected'),
        action('geometry', 'actual-native-six-filler',
               'Can first-factor A_(2,2) produce an actual ambient six-filler at inner and outer (2,1)?', f),
        action('geometry', 'ambient-six-to-ruling-triple-five',
               'Does the new ambient F emit the earlier ruling triple five-filler?',
               f, expected='rejected', claim={'op': 'require-native-producer',
                   'required_field': 'actual_integral_ruling_triple_five_chain'}),
        action('geometry', 'ambient-six-to-seven-filler',
               'Does F emit an explicit seven-filler for its next associativity residual?',
               f, expected='rejected', claim={'op': 'require-native-producer',
                   'required_field': 'actual_integral_seven_chain'}),
        action('geometry', 'negative-integral-ambient-choice',
               'Can a negative integral H4 choice be transported by a literal five-boundary?',
               changed(g, mode='ambient-choice-transport', ambiguity_multiple=-2)),
        action('geometry', 'pullback-gysin-variance-collapse',
               'Do the retained cohomological pullback and Gysin coincide in degree two?',
               g, expected='rejected', claim={'op': 'pullback-equals-gysin'}),
        action('geometry', 'literal-ingress-boundaries',
               'Can supplied powers exceed eight, be Boolean or floating, or lose marked orientation?',
               changed(g, powers=[9, 1]), expected='rejected', guard_probes=[
                   changed(g, powers=[True, 1]), changed(g, powers=[2.0, 1]),
                   changed(g, orientation='unmarked complex orientation'),
                   changed(g, chain_convention='normalized chains; constant caps discarded')]),
        action('gamma', 'actual-principal-determinant',
               'Can the normalized actual diffuse family construct its matched-principal determinant at c=1/2?',
               p, guard_probes=[changed(p, parameter='0'), changed(p, parameter=0.5),
                   changed(p, parameter='9'), changed(p, parameter='2/2'),
                   changed(p, coefficient='Q')]),
        action('gamma', 'actual-positive-response-partial',
               'Can exact positive-a response expressions retain the actual noncommuting fibre and endpoint debt?',
               changed(p, mode='positive-response', parameter_kind='a', parameter='2/3'), partial=True),
        action('gamma', 'principal-branch-control',
               'Can exact branch-change companions expose a nonzero sheet falsifier?',
               changed(p, mode='branch-control')),
        action('gamma', 'unmatched-branch',
               'Can an independently shifted upper-Gamma sheet pass the principal branch port?',
               changed(p, branch='unmatched-Gamma-minus-2pi-i'), expected='rejected'),
        action('gamma', 'actual-operator-receiver-domain',
               'Can a finite matrix receiver or compact-resolvent domain replace the diffuse operator?',
               changed(p, receiver='M2(C)'), expected='rejected', guard_probes=[
                   changed(p, domain='compact-resolvent-domain'),
                   changed(p, operator='A_a=A0+aI'), changed(p, trace='ordinary-matrix-trace'),
                   changed(p, grading='chain-degree-two'), changed(p, automatic_promotions=True),
                   changed(p, input_sort='SourceGammaMetadata'),
                   dict(p, source_tag='source-proved')]),
        action('gamma', 'Gamma-to-heat-FoxH-promotion',
               'Does a determinant expression produce the positive-a heat Fox-H formula?',
               p, expected='rejected', claim={'op': 'value-equality', 'path': ['heat_FoxH_formula'], 'value': True}),
        action('gamma', 'Gamma-to-normalized-RDIC-promotion',
               'Does a determinant expression produce a normalized RDIC identity?',
               p, expected='rejected', claim={'op': 'value-equality', 'path': ['normalized_RDIC_identity'], 'value': True}),
    ]
    assert len(rows) == 20
    return rows


def rank_features(row):
    """Static ingress and mode costs only. No execution or outcome features."""
    ast = row['ast']; p = ast['packet']; module = module_for(row['family'])
    compatible = (ast['source_sort'] == module.INPUT_SORT and ast['target_sort'] == module.OUTPUT_SORT
                  and type(p) is dict and p.get('schema') == module.SCHEMA and p.get('mode') in module.MODES)
    if row['family'] == 'geometry':
        template = geometry.fixture()
        compatible = compatible and set(p) == set(template)
        for name in set(template)-{'mode', 'powers', 'after_powers', 'filler_cover_degrees', 'ambiguity_multiple'}:
            compatible = compatible and type(p.get(name)) is type(template[name]) and p.get(name) == template[name]
        for name in ('powers', 'after_powers', 'filler_cover_degrees'):
            v = p.get(name)
            compatible = compatible and type(v) is list and len(v) == 2
            if type(v) is list:
                compatible = compatible and all(type(k) is int and 1 <= k <= 8 for k in v)
        compatible = compatible and type(p.get('ambiguity_multiple')) is int and abs(p['ambiguity_multiple']) <= 8
        cost = {'whole-carrier-five-correction': 8, 'ambient-choice-transport': 12,
                'ambient-composition-six-filler': 24}.get(p.get('mode'), 100000)
    else:
        template = gamma.fixture()
        compatible = compatible and set(p) == set(template)
        for name in set(template)-{'mode', 'parameter_kind', 'parameter', 'x'}:
            compatible = compatible and type(p.get(name)) is type(template[name]) and p.get(name) == template[name]
        compatible = compatible and p.get('parameter_kind') in ('a', 'c')
        for name in ('parameter', 'x'):
            try:
                v = p.get(name); q = Fraction(v) if type(v) is str and len(v) <= 64 else None
                ok = q is not None and str(q) == v and 0 < q <= 8 and abs(q.numerator) <= 10**6 and q.denominator <= 10**6
            except (TypeError, ValueError, ZeroDivisionError):
                ok = False
            compatible = compatible and ok
        cost = {'principal-determinant': 2, 'positive-response': 3, 'branch-control': 4}.get(p.get('mode'), 100000)
    return {'static_ingress_compatible': bool(compatible), 'structural_cost_hint': cost}


def complete_map_key(factors):
    """Independent literal-map normalization, including poles and integer phases."""
    out = []
    for factor in factors:
        values = [(Fraction(v['u']), Fraction(v['exponent']), Fraction(v['phase'])) for v in factor]
        if all(u == 0 for u, _, _ in values): out.append(('pole', 0)); continue
        if all(u == 1 for u, _, _ in values): out.append(('pole', 1)); continue
        first_phase = values[0][2]
        shift = first_phase.numerator // first_phase.denominator
        out.append(('complete-map', tuple(str(u) for u, _, _ in values),
                    tuple(str(e) for _, e, _ in values), tuple(str(a-shift) for _, _, a in values)))
    return (len(factors[0])-1, *out)


def collect(chain, boundary=False):
    out = defaultdict(int)
    for row in chain:
        factors = row['factor_affine_vertex_values']
        if boundary:
            for i in range(row['dimension']+1):
                out[complete_map_key([factor[:i]+factor[i+1:] for factor in factors])] += row['coefficient']*(-1)**i
        else:
            out[complete_map_key(factors)] += row['coefficient']
    return {key: value for key, value in out.items() if value}


def map_digest(dictionary):
    return digest(sorted([[canonical(key), value] for key, value in dictionary.items()]))


def chain_pin(chain):
    payload = canonical(chain).encode()
    return {'sha256': sha256(payload).hexdigest(), 'canonical_bytes': len(payload),
            'simplex_count': len(chain), 'dimensions': sorted({row['dimension'] for row in chain})}


def witness(family, construction):
    if family == 'gamma':
        return {key: construction[key] for key in ('selected_analytic_construction', 'actual_fibre',
            'endpoint', 'inherited_heat_mellin_strips', 'numerical_Gamma_evaluation',
            'heat_FoxH_formula', 'normalized_RDIC_identity', 'formal_verification')} | {
                'exact_symbolic_companion_sha256': digest(construction['exact_symbolic_companion']),
                'exact_symbolic_checks': construction['exact_symbolic_companion']['checks']}
    result = {'finite_flat_degree': construction['actual_ambient_map']['finite_flat_degree'],
              'full_graded_integral_transport': construction['full_graded_integral_transport'],
              'complete_map_boundary_verified': construction['complete_map_boundary_verified'],
              'actual_chain_pins': {}}
    for key, value in construction.items():
        if key.startswith('actual_') and type(value) is list:
            result['actual_chain_pins'][key] = chain_pin(value)
        elif key in ('actual_integral_six_chain',):
            result['finite_shuffle_descriptor_sha256'] = digest(value)
            result['finite_shuffle_descriptor_canonical_bytes'] = len(canonical(value).encode())
        elif key in ('five_simplex_count', 'expanded_six_simplex_count', 'composed_powers',
                     'literal_strict_E_coherence', 'strict_actual_double_postcomposition', 'higher_coherence_guard',
                     'input_ambient_H4_choice_coordinate', 'transported_ambient_H4_choice_coordinate',
                     'same_first_ruling_extensions', 'ambient_four_filler_choices_mod_five_boundaries',
                     'five_correction_choices_mod_six_boundaries', 'retained_Work2_guard'):
            result[key] = value
    if 'actual_integral_five_chain' in construction:
        got = collect(construction['actual_integral_five_chain'], boundary=True)
        target = collect(construction['actual_four_boundary'])
        if got != target: raise ArithmeticError('independent complete-map five-boundary')
        result['independent_five_boundary'] = {'equal': True, 'nonzero_classes': len(got), 'sha256': map_digest(got)}
    if 'actual_integral_five_choice_witness' in construction:
        first = construction['actual_alternate_postcomposed_four_filler']
        second = [dict(row, coefficient=-row['coefficient']) for row in construction['actual_canonical_class_adjusted_four_filler']]
        got = collect(construction['actual_integral_five_choice_witness'], boundary=True)
        target = collect(first+second)
        if got != target: raise ArithmeticError('independent complete-map choice boundary')
        result['independent_choice_boundary'] = {'equal': True, 'nonzero_classes': len(got), 'sha256': map_digest(got)}
    return result


def claim_check(claim, construction, packet):
    if not claim: return None
    op = claim['op']
    if op == 'value-equality':
        value = construction
        for part in claim['path']: value = value[part]
        return {'op': op, 'actual_value': value, 'proposed_value': claim['value'], 'passed': value == claim['value']}
    if op == 'require-native-producer':
        field = claim['required_field']
        return {'op': op, 'required_field': field, 'present': field in construction,
                'retained_guard': construction['higher_coherence_guard'], 'passed': field in construction}
    if op == 'pullback-equals-gysin':
        cohomology = construction['full_graded_integral_transport']['cohomology']['2']
        return {'op': op, 'pullback': cohomology['pullback'], 'gysin': cohomology['gysin'],
                'passed': cohomology['pullback'] == cohomology['gysin']}
    if op == 'mutated-chain-boundary':
        chain = deepcopy(construction['actual_integral_five_chain'])
        original = collect(chain, boundary=True)
        if claim['mutation'] == 'delete-pole-caps':
            chain = [row for row in chain if all(len({v['u'] for v in factor}) > 1
                     for factor in row['factor_affine_vertex_values'])]
        elif claim['mutation'] == 'erase-shuffle-signs':
            m, n = packet['powers']
            first, second = geometry.sphere_correction(m), geometry.factor_power(geometry.sphere_cycle(), n)
            if geometry.sphere_correction(n): raise ValueError('sign control frozen to n=1')
            # Ten ordered (3,2) shuffles for each factor-simplex pair.
            for pair in range(len(first)*len(second)):
                coefficient = first[pair//len(second)][0]*second[pair%len(second)][0]
                for row in chain[10*pair:10*(pair+1)]: row['coefficient'] = coefficient
        else:
            raise ValueError('unreviewed mutation')
        got = collect(chain, boundary=True)
        difference = defaultdict(int, got)
        for key, value in original.items(): difference[key] -= value
        difference = {key: value for key, value in difference.items() if value}
        return {'op': op, 'mutation': claim['mutation'], 'mutated_chain': chain_pin(chain),
                'original_boundary_sha256': map_digest(original), 'mutated_boundary_sha256': map_digest(got),
                'difference_nonzero_classes': len(difference), 'difference_sha256': map_digest(difference),
                'passed': got == original}
    raise ValueError('unreviewed claim operation')


def execute(row):
    """One proposal checker, with separately metered local native calls."""
    ast = row['ast']; module = module_for(row['family'])
    calls = 0; output = None; compact = None; claim_result = None; guard_results = []
    for packet in ast['additional_rejection_probes']:
        calls += 1
        try:
            module.receive_packet(deepcopy(packet))
        except (ValueError, TypeError, KeyError, ArithmeticError, ZeroDivisionError) as error:
            guard_results.append({'packet_sha256': digest(packet), 'status': 'rejected',
                                  'error_class': type(error).__name__, 'error': str(error)})
        else:
            raise ArithmeticError('additional literal hostile packet unexpectedly accepted')
    try:
        if ast['source_sort'] != module.INPUT_SORT or ast['target_sort'] != module.OUTPUT_SORT:
            raise ValueError('literal source/target sort mismatch; source or standing-native cast absent')
        calls += 1
        output = module.receive_packet(deepcopy(ast['packet']))
        result = output['analysis']['result']
        if output.get('accepted') is not True or result['output_sort'] != module.OUTPUT_SORT:
            raise ArithmeticError('receiver output contract')
        if type(output.get('automatic_promotions')) is not int or output['automatic_promotions'] != 0:
            raise ArithmeticError('automatic promotion invariant')
        compact = witness(row['family'], result['construction'])
        claim_result = claim_check(ast['retained_claim_check'], result['construction'], ast['packet'])
        if claim_result and not claim_result['passed']:
            raise ValueError('exact retained output or complete-map boundary falsifies the stronger proposal')
        feedback = {'status': 'accepted', 'terminal_class': 'useful-partial' if row['partial'] else 'validated'}
    except (ValueError, TypeError, KeyError, ArithmeticError, ZeroDivisionError) as error:
        feedback = {'status': 'rejected', 'terminal_class': 'invalid',
                    'error_class': type(error).__name__, 'error': str(error)}
    feedback.update(receiver_calls=calls, proposal_checker_calls=1, additional_guard_results=guard_results)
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
            'accepted': sum(r['status'] == 'accepted' for _, r in results),
            'hostile_rejections': sum(r['status'] == 'rejected' for _, r in results),
            'checker_calls_to_first_useful_result': first,
            'complete_route_recovery': 'unavailable: receiver-local single-action constructions',
            'result_digests_in_original_order': {str(i): digest(r) for i, r in results},
            'output_digests': {str(i): r.get('output_sha256') for i, r in results}}


def trajectory(index, row, result, pins):
    ast = deepcopy(row['ast']); ast_hash = digest(ast)
    residual = ({'op': 'exact-guard-or-claim-rejection', 'error': result['error']}
                if result['status'] == 'rejected' else
                {'op': 'remaining-native-producer', 'missing': [
                    'earlier ruling triple five-filler', 'ambient seven-filler', 'generic geometric realization',
                    'named filtered Chow-period square'] if row['family'] == 'geometry' else [
                    'normalized Stieltjes/Thorin/Levy/process-law adapter', 'positive-a heat Fox-H', 'normalized RDIC']})
    before = {'source_sort': ast['source_sort'], 'target_sort': ast['target_sort'],
              'packet_sha256': digest(ast['packet']), 'remaining_checker_budget': 1,
              'retained_coefficient_domain_branch_orientation': {k: ast['packet'].get(k)
                  for k in ('coefficient', 'domain', 'branch', 'orientation', 'grading', 'ambient_extension')},
              'native_realization_debt': 'no standing native output inferred'}
    after = {'local_status': result['status'], 'remaining_checker_budget': 0,
             'residual_ast': residual, 'output_sha256': result.get('output_sha256')}
    record = {'schema': 'AtlasTrajectory-v1', 'trajectory_id': f't352-{index:02d}',
              'campaign': CAMPAIGN, 'frozen_commit': BASELINE, 'companion_group': FAMILIES[row['family']],
              'question': row['question'], 'canonical_construction_ast': ast,
              'canonical_action_sha256': ast_hash,
              'origin_class': 'receiver-local mathematical construction and adversarial mutation',
              'dependency_partial_order': [['typed-proposal', 'exact-receiver-and-claim-check']],
              'source_interface': ast['source_sort'], 'target_interface': ast['target_sort'],
              'version_pins': {k: pins[k] for k in ('atlas', 'grammar', 'coordinates', 'benchmark_manifest')},
              'environment_digest': pins['environment_sha256'],
              'visible_slice': 'two local Theory352 receivers and pinned baseline metadata; no global route search',
              'state_hashes': [digest(before), digest(after)],
              'steps': [{'action': 'typed-proposal', 'action_sha256': ast_hash, 'state': before,
                         'substitutions': {}, 'guards': rank_features(row)},
                        {'action': 'exact-receiver-and-claim-check', 'action_sha256': digest({'op': 'check', 'ast': ast_hash}),
                         'state': after, 'checker_request_ast_sha256': ast_hash, 'checker_result': result}],
              'terminal_class': result['terminal_class'], 'authority_before': 'proposal',
              'authority_after': 'advisory exact execution; root manual promotion required',
              'automatic_promotions': 0, 'benchmark_discharge': False,
              'provenance': {'label': row['label'], 'expected_result': row['expected'], 'blind': False,
                  'literature_exposed': True, 'retrieval_used': False, 'learned_model': None,
                  'decoding_budget': 1, 'manual_decision': 'separate root publication binding'},
              'reopening': 'new actual producer, changed admitted guard or receiver-local proof; no bounded global negative'}
    record['canonical_digest'] = digest(record)
    return record


def benchmark_clients(blind):
    clients = []
    blind_pins = {value['path']: value for value in blind['client_input_pins']}
    for old in blind['receipts']:
        path = f"benchmark-clients/{old['client_id']}-v31.json"
        spec = load(path); specpin = pin(path); frozen = blind_pins[path]
        if specpin['sha256'] != frozen['sha256'] or spec['digest'] != frozen['canonical_digest']:
            raise SystemExit('Standing specification changed: '+path)
        raw = deepcopy(spec); del raw['digest']
        if digest(raw) != spec['digest']: raise SystemExit('Standing specification self digest')
        residuals = spec['normalized_residuals']; residual_sha = digest(residuals)
        if residual_sha != old['residual_before_sha256'] or residual_sha != old['residual_after_sha256']:
            raise SystemExit('Standing residual changed: '+path)
        gates = spec['hard_obligations']
        if any(gate['status'] != 'open' for gate in gates): raise SystemExit('Standing gate changed')
        by_id = {r['obligation_id']: r['ast'] for r in residuals}
        hard_gates = []
        for gate in gates:
            ast = by_id[gate['id']]
            if ast != {'op': 'missing-native-output', 'expected_type': gate['expected_type'], 'test': gate['discharge_test']}:
                raise SystemExit('Native residual/test mismatch')
            hard_gates.append({'id': gate['id'], 'expected_type': gate['expected_type'],
                               'exact_discharge_test': gate['discharge_test'], 'status': 'unchanged-open',
                               'hard_discharge': False, 'normalized_residual': ast, 'residual_sha256': digest(ast)})
        reason = ('new actual integral whole-quadric chain and graded action components lack the named Chow-to-filtered-period square and global class coverage'
                  if spec['client_id'] == 'classical-hodge' else
                  'neither whole-quadric chain transport nor an actual diffuse determinant expression matches the standing native output and discharge test')
        receipt = {'schema': 'ConditionedNoChangeReceipt-v1', 'client_id': spec['client_id'],
                   'spec_version': 31, 'status': 'unchanged-open', 'hard_gate_count': len(gates), 'hard_discharges': 0,
                   'spec_digest_before': old['baseline_digest'], 'spec_digest_after': spec['digest'],
                   'spec_file_sha256_before': frozen['sha256'], 'spec_file_sha256_after': specpin['sha256'],
                   'residual_digest_before': old['residual_before_sha256'], 'residual_digest_after': residual_sha,
                   'changed_standing_inputs': [], 'reason': reason, 'automatic_promotions': 0,
                   'reopening_condition': spec['reopening_policy']}
        receipt['digest'] = digest(receipt)
        clients.append({'client_id': spec['client_id'], 'specification': specpin,
                        'no_change_receipt': receipt, 'hard_gates': hard_gates})
    if len(clients) != 4 or sum(len(c['hard_gates']) for c in clients) != 15:
        raise SystemExit('Four-client/fifteen-gate registry mismatch')
    return clients


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root', type=Path, default=ROOT)
    args = parser.parse_args(); out = args.output_root.resolve()
    if any((out/path).exists() for path in OUTPUT_PATHS):
        raise SystemExit('Refusing to overwrite a frozen Theory352 receipt')
    if pin('theory352-blind-halo.json')['sha256'] != BLIND_SHA:
        raise SystemExit('Frozen blind packet mismatch')
    blind = load('theory352-blind-halo.json'); base = load('theory352-baseline.json')
    if base['commit'] != BASELINE or blind['baseline']['repository_commit'] != BASELINE:
        raise SystemExit('Theory352 baseline mismatch')
    source = load('theory352-source-packet.json')
    pinpaths = ['apoly/theory352_geometry.py', 'apoly/theory352_gamma.py',
        'theory352-geometry.md', 'theory352-gamma.md', 'theory352-geometry-evidence.json',
        'theory352-gamma-evidence.json', 'theory352-source-packet.json', 'theory352-source-reading.md',
        'campaign-code/theory352/source-controls.py', 'theory352-main-integration.md',
        'theory352-publication-spec.json', 'theory352-blind-halo.json', 'theory352-baseline.json',
        'apoly/theory351_geometry.py', 'apoly/theory350_geometry.py', 'apoly/theory349_integral.py',
        'apoly/theory349_geometry.py', 'apoly/theory348_integral.py', 'apoly/theory348_diffuse.py',
        'theory348-diffuse.md', 'atlas-trajectory-synthesis-protocol.md', 'benchmark-halo-protocol.md']
    initial = [pin(path) for path in pinpaths]; producer = pin(str(Path(__file__).resolve().relative_to(ROOT)))
    pins = {'repository_commit': BASELINE,
            'atlas': pin(base['data']['atlas']), 'grammar': pin(base['data']['grammar']),
            'coordinates': pin(base['data']['coordinates']), 'benchmark_manifest': pin('benchmark-clients/manifest-v31.json'),
            'source_packet': pin('theory352-source-packet.json'), 'blind_packet': pin('theory352-blind-halo.json'),
            'baseline_snapshot': pin('theory352-baseline.json'), 'frontier_code_proof_pins': initial,
            'producer': producer, 'python': platform.python_version(),
            'local_backend': 'stdlib receive_packet and exact local map/claim guards; separate root active service binding'}
    pins['environment_sha256'] = digest(pins)
    rows = suite(); proposal_sha = digest([r['ast'] for r in rows])
    ordered = baseline('supplied-order-symbolic', rows, list(range(len(rows))))
    ranking = sorted(range(len(rows)), key=lambda i: (not rank_features(rows[i])['static_ingress_compatible'],
                     rank_features(rows[i])['structural_cost_hint'], i))
    typed = baseline('typed-ingress-then-structural-cost', rows, ranking)
    results = [execute(row) for row in rows]
    expected_passes = all(r['status'] == row['expected'] for row, r in zip(rows, results))
    if not expected_passes:
        raise SystemExit('Expected outcome mismatch: '+str([(row['label'], r['status']) for row, r in zip(rows, results)
                                                          if r['status'] != row['expected']]))
    hashes = {str(i): digest(r) for i, r in enumerate(results)}
    if hashes != ordered['result_digests_in_original_order'] or hashes != typed['result_digests_in_original_order']:
        raise SystemExit('Deterministic exact replay mismatch')
    # A real feature-mask test, without passing questions, filenames or verdicts.
    masked = deepcopy(rows)
    for row in masked:
        row.update(label='MASKED', question='MASKED', expected='MASKED', partial=False)
        row['filename'] = 'MASKED'; row['successor'] = 'MASKED'; row['benchmark_verdict'] = 'MASKED'
    mask_pass = all(rank_features(row) == rank_features(other) for row, other in zip(rows, masked))
    if not mask_pass: raise SystemExit('Masked feature leakage')
    clients = benchmark_clients(blind)
    if initial != [pin(path) for path in pinpaths] or producer != pin(producer['path']):
        raise SystemExit('Dependency drift during execution; no outputs frozen')
    trajectories = [trajectory(i, row, r, pins) for i, (row, r) in enumerate(zip(rows, results))]
    terminals = {kind: sum(r['terminal_class'] == kind for r in results)
                 for kind in sorted({r['terminal_class'] for r in results})}
    readiness = {'supervised_training_run': False, 'learned_model': None,
                 'return_conditioned_training': 'closed', 'reinforcement_training': 'closed',
                 'learned_holdout_gain': 'unavailable', 'sufficient_independent_samples': False,
                 'root_manual_training_adjudication_completed': False}
    policy = {'schema': 'Theory352TrajectoryLane-v1', 'campaign': CAMPAIGN,
        'role': 'fresh bounded conditioned verifier-constrained trajectory evaluator',
        'authority': 'advisory exact executions; root manual adjudication is sole promotion boundary',
        'automatic_promotions': 0, 'version_pins': pins,
        'investigation_feedback': {'question': 'Which guarded whole-carrier and principal-Gamma actions construct actual local outputs, and which tempting extensions fail?',
            'proposal_set_sha256': proposal_sha, 'proposal_freeze_order': 'literal ASTs hashed before any checker call',
            'probe': 'two complete equal-budget symbolic orderings plus deterministic replay',
            'feedback': {'accepted': sum(r['status'] == 'accepted' for r in results),
                         'rejected': sum(r['status'] == 'rejected' for r in results),
                         'all_named_expected_outcomes_pass': expected_passes},
            'unexamined_routes_are_negative_training_labels': False},
        'canonical_trajectories': trajectories,
        'canonicalization': {'raw_records': len(rows), 'canonical_records': len(rows), 'action_steps': 2*len(rows),
            'companion_quotient_families': 2,
            'family_packet_counts': {family: sum(FAMILIES[row['family']] == family for row in rows) for family in FAMILIES.values()},
            'terminal_class_counts': terminals,
            'serialization': 'sorted JSON; exact rationals; ordered complete-map descriptors and orientation retained',
            'alpha_renaming': 'no free variables', 'commuting_orders': 'no unproved action-order quotient',
            'companion_receipts_are_independent_samples': False, 'distinct_hostile_witnesses_retained': True},
        'effective_sample_size': {'upper_bound_distinct_mathematical_families': 2,
            'conservative_independent_campaigns': 1, 'training_effective_sample_claim': 'insufficient: two correlated local families'},
        'baselines': [ordered, typed],
        'symbolic_baseline_definitions': {'supplied-order-symbolic': 'fixed diverse supplied action order',
            'typed-ingress-then-structural-cost': 'static literal ingress compatibility then fixed mode cost; no outcome labels',
            'equal_budget': 'same 20 actions and same literal guard subprobes; proposal and receiver call counts metered separately'},
        'prepublication_attempts': [{'status': 'failed-before-writes',
            'cause': 'receipt assembly used operation_id; fresh source contract schema uses mechanism_id',
            'proposal_checker_calls': 60, 'receiver_calls': 111,
            'mathematical_expected_outcomes_and_replay_passed': True,
            'frozen_artifacts_written': 0,
            'rerun_reason': 'producer metadata schema correction; failed attempt excluded from canonical metrics'}],
        'execution': {'scope': 'one successful canonical producer invocation; failed prepublication attempt separately reported; no archival producer replay',
            'suite_rows': len(rows), 'proposal_checker_calls': 3*len(rows),
            'receiver_calls': sum(r['receiver_calls'] for r in results)+ordered['receiver_calls']+typed['receiver_calls'],
            'accepted_literal_constructions': sum(r['status'] == 'accepted' for r in results),
            'hostile_rejections': sum(r['status'] == 'rejected' for r in results),
            'additional_guard_subprobes_per_execution': sum(len(r['additional_guard_results']) for r in results),
            'expected_guard_outcomes_pass': expected_passes,
            'hostile_abstention': 'all named bounded hostiles and guard subprobes rejected; no global reliability claim',
            'equal_checker_budget_pass': ordered['proposal_checker_calls'] == typed['proposal_checker_calls'] == len(rows)
                                         and ordered['receiver_calls'] == typed['receiver_calls'],
            'useful_partial': 'actual positive-a response construction retains unbuilt Stieltjes/Thorin/process-law and heat/RDIC adapters',
            'complete_route_recovery': None, 'compact_output_contract': 'canonical output hash+byte size and essential exact witnesses; full outputs reproducible from frozen ASTs/code',
            'native_six_control': 'inner [2,1], outer [2,1] activates A_(2,2); deep both-factor/mixed-sign constructor controls are separately pinned, not replayed'},
        'deterministic_replay': {'executions_per_proposal': 3, 'all_exact_result_hashes_equal': True,
                                 'changed_input_dependencies': False},
        'holdouts': {'temporal': 'unavailable: no learned model update',
                     'whole_lineage': 'unavailable: two correlated mathematical families',
                     'learned_performance': 'unavailable: no model, training or learned predictions'},
        'leakage_audit': {'ranking_features': ['static_ingress_compatible', 'structural_cost_hint'],
            'excluded': ['labels', 'expected outcomes', 'work IDs', 'claim numbers', 'filenames', 'successor prose', 'benchmark verdicts'],
            'masked_metadata_feature_equality_executed': mask_pass, 'schema_versions_are_execution_metadata': True,
            'features_depend_on_literal_ingress_only': True,
            'training_dataset_use': 'pending separate versioned root adjudication; no training'},
        'readiness_gate': readiness, 'readiness': readiness,
        'final_publication_binding': 'Separate root receipt binds later native activation and adjudication without rewriting frozen advisory packets'}
    policy['digest'] = digest(policy)
    component = {'client': 'classical-hodge', 'authority': 'advisory same-quadric component',
        'input': 'named actual integral Segre product maps and capped complete-map correction chains',
        'output': 'whole-carrier five-correction, ambient composition six-filler, full graded integral actions and literal H4 choice transport',
        'hard_gates_discharged': 0, 'missing_producer': 'global cycle-family coverage and named coefficient-correct Chow-to-filtered-period square',
        'new_precise_residual': 'ambient associativity six-cycle and actual seven-filler; earlier ruling triple five-filler remains separate'}
    conditioned = {'schema': 'Theory352ConditionedBenchmarkHaloAdvisory-v1', 'campaign': CAMPAIGN,
        'role': 'fresh bounded conditioned sentinel', 'authority': 'advisory; root sole promotion',
        'automatic_promotions': 0, 'version_pins': pins,
        'policy_artifact': {'path': OUTPUT_PATHS[0], 'digest': policy['digest']}, 'clients': clients,
        'summary': {'standing_clients': 4, 'standing_hard_gates': 15, 'unchanged_open': 15,
                    'hard_discharges': 0, 'no_change_specification_receipts': 4,
                    'conditioned_native_families': 2, 'same_object_partial_components': 1},
        'trigger_review': {'bounded_component_trigger': component, 'exact_same_receiver_hard_output_triggers': 0,
            'deep_attacks_run': 0, 'false_trigger_controls': [
                'whole-quadric five/six chains lack the standing Chow-period square',
                'geometric chains do not change original Work2 C4=0',
                'ruling-only maps do not determine ambient transport',
                'ambient six-filler emits neither earlier ruling triple five-filler nor seven-filler',
                'principal Gamma determinant emits neither positive-a heat Fox-H nor normalized RDIC',
                'Q=P1 x P1 fails the source Calabi-Yau hypothesis'],
            'actual_hostile_source_casts_rejected': True},
        'literature': {'packet': pins['source_packet'], 'consumed_after_blind_freeze': True,
            'adapter_boundary': 'source results keep rational/normalized and categorical hypotheses; local integral chains and actual-operator analytic proof require separate receiver mathematics',
            'contract_operations_read': [contract['mechanism_id'] for contract in source['contracts']],
            'exact_controls': {'code': source['exact_controls']['code'], 'command': source['exact_controls']['command'],
                               'receipt_sha256': digest(source['exact_controls']['receipt'])},
            'source_candidate_math_notes_sha256': digest(source['candidate_math_notes']),
            'source_reading_is_full_paper_absorption': False},
        'atlas_realization_boundary': 'actual singular chain outputs require a carrier/source/target realization adapter before becoming polygraphic generators',
        'strongest_successor': {'geometry': 'Construct the ambient F associativity six-cycle, then an actual seven-filler with full maps; retain separate ruling triple five-filler debt.',
            'analytic': 'Construct normalized Stieltjes/Thorin density and Levy integrability on the actual operator before a process-law producer.',
            'standing_clients': 'Reopen only for matching native output, strict residual reduction or exactly applicable source theorem.'}}
    conditioned['digest'] = digest(conditioned)
    policytext = (f'# Theory352 bounded trajectory lane\n\nThe frozen portfolio has {len(rows)} literal question → proposal → probe → feedback records: '
        f'{terminals.get("validated", 0)} validated local constructions, {terminals.get("useful-partial", 0)} useful partial and '
        f'{terminals.get("invalid", 0)} hostile rejections. The JSON retains literal ASTs, state/action hashes, exact guard witnesses, '
        'checker costs and canonical output hashes/sizes. Large chain outputs are reproducible from the frozen code and ASTs.\n\n'
        f'Each symbolic baseline spends exactly {len(rows)} proposal checkers and {ordered["receiver_calls"]} local receiver calls. '
        f'Supplied order reaches the first useful result after {ordered["checker_calls_to_first_useful_result"]} proposal checks; '
        f'static ingress/cost order after {typed["checker_calls_to_first_useful_result"]}. Three executions per proposal agree exactly. '
        f'The canonical run spends {3*len(rows)} proposal checkers and {policy["execution"]["receiver_calls"]} receiver calls; '
        f'{policy["execution"]["additional_guard_subprobes_per_execution"]} extra literal rejection probes run in each ordering. '
        'An earlier attempt completed 60 proposal checks and 111 receiver calls, then failed before writes on a source-contract metadata key; '
        'the corrected producer reran the checks. That attempt is separately recorded and excluded from canonical metrics.\n\n'
        'Cap deletion, shuffle sign erasure, variance collapse, changed domains/coefficient/ambient extension, principal-sheet shifts, '
        'source and receiver casts, triple-five/seven-filler, heat Fox-H and RDIC promotion controls fail exactly. '
        'The small six-filler case activates the first A factor; constructor evidence separately pins the mixed-term check.\n\n'
        'The two mathematical families are correlated; independent-family upper bound is two and conservative campaign sample size one. '
        'Masked metadata leaves ranking features unchanged. No model or training ran; temporal, whole-lineage and learned performance '
        'are unavailable and return-conditioned/reinforcement readiness remains closed. '
        'All fifteen standing gates remain open. Root manual adjudication alone promotes evidence; `automatic_promotions=0`.\n\n'
        'Reproduce into a fresh output directory with '
        '`python campaign-code/theory352/conditioned-policy-producer.py --output-root /tmp/theory352-replay`. '
        'The producer refuses existing receipts and rejects dependency drift.\n')
    halotext = ('# Theory352 conditioned benchmark halo\n\nAll four v31 clients and fifteen hard gates remain unchanged and open. '
        'The JSON retains exact native types/tests and residual ASTs, byte pins and equal before/after specification/residual digests. '
        'No standing-native output trigger warrants a deep benchmark attack.\n\n'
        'Actual whole-quadric five-correction, composition six-filler, full graded actions and H4 choice transport advance a bounded '
        'same-quadric Hodge component. They supply no global class-coverage family or filtered Chow-period square. '
        'The actual principal Gamma determinant and positive-a response retain the diffuse receiver, normalized trace, maximal domain '
        'and matched branch; they supply no categorical/building/condensed native output, heat Fox-H or normalized RDIC. '
        'Other clients receive compact unchanged receipts.\n\n'
        'The exact portfolio rejects source casts and false triple-five/seven-filler promotions. Selected source reading remains '
        'source-scoped: rational normalized shuffle statements need the local integral unnormalized construction, and the named '
        'quadric fails a Calabi-Yau source hypothesis. Both mirrors remain read-only. '
        'The strongest successor is an actual higher comparison producer on the full carrier and a normalized Stieltjes/Thorin/Levy '
        'adapter for the actual diffuse response. Advisory role; root sole promotion; `automatic_promotions=0`.\n')
    serialized = {OUTPUT_PATHS[0]: json.dumps(policy, indent=2, sort_keys=True)+'\n', OUTPUT_PATHS[1]: policytext,
                  OUTPUT_PATHS[2]: json.dumps(conditioned, indent=2, sort_keys=True)+'\n', OUTPUT_PATHS[3]: halotext}
    manifest = {'schema': 'Theory352HaloManifest-v1', 'parent': 'halo-deltas/theory351/manifest.json',
        'automatic_promotions': 0, 'blind': pin('theory352-blind-halo.json'),
        'conditioned': {'path': OUTPUT_PATHS[2], 'sha256': sha256(serialized[OUTPUT_PATHS[2]].encode()).hexdigest()},
        'policy': {'path': OUTPUT_PATHS[0], 'sha256': sha256(serialized[OUTPUT_PATHS[0]].encode()).hexdigest()},
        'producer': producer, 'canonical_registry': pin('benchmark-clients/manifest-v31.json'),
        'canonical_client_specs_unchanged': True,
        'clients': [{'client_id': c['client_id'], 'specification': c['specification'],
                     'no_change_receipt': c['no_change_receipt']} for c in clients],
        'new_hard_discharges': 0, 'standing_gates_open': 15, 'local_constructions': component,
        'root_binding': 'Separate later native activation/manual adjudication receipt'}
    serialized[OUTPUT_PATHS[4]] = json.dumps(manifest, indent=2, sort_keys=True)+'\n'
    for relative, content in serialized.items():
        destination = out/relative; destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open('x') as stream: stream.write(content)
    print(json.dumps({'proposal_rows': len(rows), 'terminal_counts': terminals,
        'proposal_checkers': policy['execution']['proposal_checker_calls'], 'receiver_calls': policy['execution']['receiver_calls'],
        'guard_subprobes_each': policy['execution']['additional_guard_subprobes_per_execution'],
        'equal_budget': policy['execution']['equal_checker_budget_pass'], 'hard_gates_open': 15,
        'producer_sha256': producer['sha256'], 'policy_sha256': sha256(serialized[OUTPUT_PATHS[0]].encode()).hexdigest(),
        'policy_bytes': len(serialized[OUTPUT_PATHS[0]].encode())}))


if __name__ == '__main__':
    main()
