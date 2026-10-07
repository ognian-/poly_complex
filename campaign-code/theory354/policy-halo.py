#!/usr/bin/env python3
"""Frozen bounded Theory354 verifier policy and conditioned halo producer.

Imports do not write or execute native checks. Twenty literal proposals and
the complete new producer are frozen before receiver execution. Two cheap
static baselines and one deterministic replay use identical symbolic budgets.
Only three new advisory receipts may be created; root alone adjudicates.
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
import theory354_geometry_v2 as geometry
import theory354_clock as clock

CAMPAIGN = 'Theory354'
BASELINE = '9ef0e2609e53f266b7eb6433288313f7a7193581'
BLIND_SHA = '536d997013d5d5f5adc0e76b754a6ecfc1761e6a06179fe0dcc96edb910f1148'
SOURCE_SHA = 'bad3e67785ec4c78055ca4de55ad21c64695893363b63f4b1d4ccbb50d17a7cf'
# Owner-frozen current native candidates; superseded draft evidence is retained.
FRONTIER_FROZEN = {
    'apoly/theory354_geometry_v2.py': '5d28ba257a163851c803a3ef4078fc37e01a0dd018fb237ea48d104fdf88435b',
    'theory354-geometry_v2.md': 'e5bf709de43f72af41854da357eed96c58c848af8a048ecd59ba3a0baf386448',
    'theory354-geometry_v2-evidence.json': '801dcc2ecdfae52c0fd121559f37b7495a9e1bc5234cecf5502e2fa2815d3dd1',
    'apoly/theory354_clock.py': '5e6292b3afe04c91b00d8c44dcb5fe5065e082a38be4e39baaec0ad7b9169d4f',
    'theory354-clock.md': '5e03815ca8ab8d9a70d2added6d91d259c204b7251eb6fad93b7f72c745e3ebe',
    'theory354-clock-evidence.json': '5c5ef8b9c24d9b5bcca8ddc60f51dcb3a5a3351f72ef82c61d0f2c287b577c66',
    'theory354-main-integration.md': '31c35fccc1a0d487addb1eb5cc6b087353048032c7a2780a38f61a4226b14b23',
    'theory354-publication-spec.json': 'af674a2e44fd860f84877b27db9f63d5a3074588c96937915f6fd413106f53a2',
    'theory354-mechanism-contracts.json': '8167384a6330b493f3983e8c98f18c50d615e57c14bc3e68f5718e127cfa38ee',
    'theory354-mathematical-tests.json': 'a393159ce0d52626156ac6f8852e7422871f418b8eb4517f5a045589a4a3d5df',
}
OUTPUTS = ('theory354-policy-lane.json', 'theory354-conditioned-halo.json',
           'halo-deltas/theory354/manifest.json')
FAMILIES = {'geometry': 'fixed-quadric-filtered-cycles-periods-and-scheme-lengths',
            'clock': 'actual-Gamma-law-on-retained-cochain-vertex-quantum-and-radial-carriers'}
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
    return geometry if family == 'geometry' else clock


def changed(packet, **values):
    return dict(deepcopy(packet), **values)


def action(family, label, question, packet, *, expected='accepted', claim=None,
           source_sort=None, target_sort=None, probes=(), accepted_probes=(), partial=False):
    module = module_for(family)
    return {'family': family, 'label': label, 'question': question,
            'expected': expected, 'partial': partial,
            'ast': {'op': 'receiver-local-proposal',
                    'source_sort': source_sort or module.INPUT_SORT,
                    'target_sort': target_sort or module.OUTPUT_SORT,
                    'packet': deepcopy(packet), 'retained_claim_check': deepcopy(claim),
                    'additional_rejection_probes': deepcopy(list(probes)),
                    'additional_construction_probes': deepcopy(list(accepted_probes))}}


def equality(path, value):
    return {'op': 'value-equality', 'path': path, 'value': value}


def suite():
    """Twenty bounded literal proposals. This function executes zero checks."""
    g = geometry.fixture(powers=[2, 3], after_powers=[3, 2], cycle_coefficients=[1, 2, -1, 3])
    rational = geometry.fixture(geometry.MODES[1], hodge_coordinates=['1/2', '-2/3'])
    fibers = geometry.fixture(geometry.MODES[2], powers=[2, 3], after_powers=[2, 1])
    derived = geometry.fixture(geometry.MODES[2], powers=[8, 8], after_powers=[8, 8])
    cochain = clock.fixture('cochain-clock'); cochain['u'] = '2/3'
    vertex = clock.fixture('vertex-law'); vertex['u'] = '2/3'
    quantum = clock.fixture('quantum-channel'); quantum['u'] = '2/3'
    radial = clock.fixture('radial-quotient'); radial['u'] = '2/3'
    source = {'schema': 'LiteratureMechanismCard', 'claim': 'scheme length and normalized positive law recipes'}
    rows = [
        action('geometry', 'source-card-standing-cast',
            'Does a source card construct the full standing filtered Chow-period receiver?',
            source, expected='rejected', source_sort='LiteratureMechanismCard',
            target_sort='FilteredPeriodComparison', probes=[source]),
        action('geometry', 'actual-filtered-PD-variance-square',
            'Do actual cycles and U/W primitives retain normalized periods, PD exchange and opposite flat/Gysin variance?',
            g, claim={'op': 'filtered-PD-variance-envelope'}),
        action('geometry', 'rational-clear-before-divide',
            'Does denominator clearing construct the actual integral numerator before typed rational division?',
            rational, claim={'op': 'rational-clearing-envelope'}),
        action('geometry', 'integral-divide-native-hostile',
            'Can rational division or nonintegral coefficients enter the integral Chow port?',
            changed(rational, division_receiver='CH^1(Q) over Z -> H^2(Q,Z)'), expected='rejected', probes=[
                changed(g, cycle_coefficients=[1, '1/2', -1, 3]),
                changed(g, cycle_coefficients=[1, 0.5, -1, 3]),
                changed(g, cycle_coefficients=[1, True, -1, 3]),
                changed(g, cycle_coefficients=[1, 2**65, -1, 3])]),
        action('geometry', 'saturation-inverse-integral-hostile',
            'Does the cleared rational class supply an integral realization of its original nonintegral periods?',
            rational, expected='rejected', claim=equality(
                ['rational_cycle_construction', 'integral_realization_of_original_class'], True)),
        action('geometry', 'zero-versus-unit-actual-fibers',
            'Do the actual zero and unit fiber algebras retain equal length with distinct support and nilpotence?',
            fibers, claim={'op': 'fiber-multiplicity-envelope'}, accepted_probes=[
                {'packet':geometry.fixture(geometry.MODES[2],powers=[1,1],after_powers=[1,1]),
                 'claim':{'op':'identity-unit-fiber-local-envelope'}}]),
        action('geometry', 'reduced-support-multiplicity-hostile',
            'May a one-point reduced support replace the ramified length-six zero fiber?',
            fibers, expected='rejected', claim=equality(['scheme_fibers', 'ramified_zero_fiber', 'length'], 1)),
        action('geometry', 'derived-fiber-allocation-useful-partial',
            'Does exact composition retain degree4096 while declining derived allocation above64?',
            derived, partial=True, claim={'op': 'derived-fiber-debt-envelope'}),
        action('geometry', 'native-cycle-period-guards',
            'Can coefficient, domain, orientation, variance or filtration substitutions enter this fixed native port?',
            changed(g, variance='all maps covariant'), expected='rejected', probes=[
                changed(g, coefficient='C cycles; integral lattice inferred'),
                changed(g, domain='arbitrary smooth projective family'),
                changed(g, orientation='negative product orientation'),
                changed(g, filtration='integral subgroup F on Z'),
                changed(g, realization='arbitrary integral cochain compiler'),
                changed(g, powers=[True, 3]), changed(g, powers=[9, 3]),
                changed(g, after_powers=[2, 9]), changed(g, automatic_promotions=True)]),
        action('geometry', 'smooth-square-general-filler-hostile',
            'Does the fixed-Q smooth exact comparison remove the general ambient seven-filler obligation?',
            g, expected='rejected', claim={'op': 'require-general-geometric-fillers'}),
        action('clock', 'actual-retained-homotopy-periods',
            'Do actual retained incidences and Fourier blocks supply homotopy while preserving84 primitive and85 entered periods?',
            cochain, claim={'op': 'cochain-retained-envelope'}),
        action('clock', 'g0-continuity-hostile',
            'Is the finite-spectrum g(0)=0 convention a continuous extension at positive time?',
            cochain, expected='rejected', claim=equality(['g_continuous_at_zero_for_positive_u'], True)),
        action('clock', 'completion-before-clock-hostile',
            'Can completing C4 preserve the retained clock on the actual nonzero original top cycle?',
            clock.fixture('completion-hostile'), expected='rejected',
            claim=equality(['observer_before_vs_after_completion_do_not_agree'], False)),
        action('clock', 'actual-positive-vertex-law',
            'Does the actual positive normalized law give mass one, convolution and finite positive off-identity rates?',
            vertex, claim={'op': 'positive-vertex-envelope'}),
        action('clock', 'negative-Laplace-native-guards',
            'Can changed Laplace sign, branch, carrier, metric, realization, trace or finite domain preserve native ingress?',
            changed(vertex, sign='positive-Laplace'), expected='rejected', probes=[
                changed(vertex, branch='unmatched-upper-Gamma'),
                changed(vertex, clock='unnormalized-F353'),
                changed(vertex, subordinator='Thorin-half-mass-law'),
                changed(vertex, carrier='completed-four-torus'),
                changed(vertex, metric='weighted-cell-metrics'),
                changed(vertex, realization='abstract-spectral-multiplicities-only'),
                changed(vertex, domain='unbounded-diffuse-Psi(A)-domain'),
                changed(vertex, trace='ordinary-Tr81'),
                changed(vertex, coefficient='integral-cell-map'),
                changed(vertex, grading='attached-degree4'),
                changed(vertex, orientation='reverse-axis-wedge'),
                changed(vertex, u='2/2'), changed(vertex, u=0.5),
                changed(vertex, u='65'), changed(vertex, automatic_promotions=True)]),
        action('clock', 'whole-quantum-fixed-versus-diagonal',
            'Does the actual M81 channel retain whole fixed dimension81, diagonal fixed dimension1 and normalized trace?',
            quantum, claim={'op': 'quantum-fixed-envelope'}),
        action('clock', 'primitive-entropy-and-RDIC-cast-hostile',
            'Does scalar diagonal equilibrium imply a primitive whole quantum entropy or normalized diffuse RDIC theorem?',
            quantum, expected='rejected', claim={'op': 'require-primitive-entropy-RDIC'}),
        action('clock', 'single-u0-versus-semigroup-fixed',
            'Does the supplied u0 identity channel fix6561 dimensions while the whole semigroup fixes81?',
            changed(quantum, u='0'), claim={'op': 'quantum-zero-envelope'}),
        action('clock', 'actual-weighted-radial-lumping',
            'Does actual isotropic strong lumping retain pi=(1,8,24,32,16)/81 and functional calculus intertwining?',
            radial, claim={'op': 'weighted-radial-envelope'}),
        action('clock', 'uniform-and-anisotropic-radial-hostiles',
            'Can uniform five-state trace or anisotropic axis rates replace the actual weighted isotropic quotient?',
            changed(radial, radial_weights='uniform1/5-five-state-trace'), expected='rejected', probes=[
                changed(radial, radial_lumping='anisotropic-axis-rates-1,2,3,4'),
                changed(radial, trace='uniform-five-state-trace')]),
    ]
    if len(rows) != 20: raise ArithmeticError('bounded twenty proposal suite')
    return rows


def rank_features(row):
    """Static literal type/guard/cost hints; no receiver or outcome features."""
    ast = row['ast']; packet = ast['packet']; module = module_for(row['family'])
    compatible = (ast['source_sort'] == module.INPUT_SORT and ast['target_sort'] == module.OUTPUT_SORT
                  and type(packet) is dict and packet.get('schema') == module.SCHEMA
                  and packet.get('mode') in module.MODES)
    if not compatible:
        return {'static_ingress_compatible': False, 'structural_cost_hint': 100000}
    template = module.fixture(packet['mode'])
    variable = ({'powers', 'after_powers', 'cycle_coefficients', 'hodge_coordinates'}
                if row['family'] == 'geometry' else {'u'})
    compatible = set(packet) == set(template)
    for key in set(template)-variable:
        compatible = compatible and type(packet.get(key)) is type(template[key]) and packet.get(key) == template[key]
    if row['family'] == 'geometry':
        for key in ('powers', 'after_powers'):
            value = packet.get(key)
            compatible = compatible and type(value) is list and len(value) == 2
            if type(value) is list:
                compatible = compatible and all(type(v) is int and 1 <= v <= 8 for v in value)
        if packet['mode'] == geometry.MODES[0]:
            values = packet.get('cycle_coefficients')
            compatible = compatible and type(values) is list and len(values) == 4
            if type(values) is list:
                compatible = compatible and all(type(v) is int and abs(v).bit_length() <= 64 for v in values)
        elif packet['mode'] == geometry.MODES[1]:
            values = packet.get('hodge_coordinates')
            compatible = compatible and type(values) is list and len(values) == 2
            if type(values) is list:
                for value in values:
                    try:
                        q = Q(value) if type(value) is str else None
                        ok = q is not None and max(abs(q.numerator).bit_length(), q.denominator.bit_length()) <= 64
                    except ERRORS: ok = False
                    compatible = compatible and ok
        cost = dict(zip(geometry.MODES, (4, 3, 2)))[packet['mode']]
    else:
        value = packet.get('u')
        try:
            q = Q(value) if type(value) is str and len(value) <= 64 else None
            ok = q is not None and str(q) == value and 0 <= q <= 64
            ok = ok and abs(q.numerator) <= 10**6 and q.denominator <= 10**6
        except ERRORS: ok = False
        compatible = compatible and ok
        cost = dict(zip(clock.MODES, (5, 2, 4, 3, 2)))[packet['mode']]
    return {'static_ingress_compatible': bool(compatible), 'structural_cost_hint': cost}


def at_path(value, path):
    for part in path: value = value[part]
    return value


def claim_atomic_count(result):
    if result is None: return 0
    return len(result['exact_checks']) if 'exact_checks' in result else int(result['op']=='value-equality')


def claim_check(claim, construction, packet):
    if claim is None: return None
    op = claim['op']
    if op == 'value-equality':
        value = at_path(construction, claim['path'])
        return {'op': op, 'actual_value': value, 'proposed_value': claim['value'], 'passed': value == claim['value']}
    if op == 'filtered-PD-variance-envelope':
        t = construction['integral_transport']; f = construction['filtered_period_comparison']
        tests = {'PD_exchange': f['PD_cycle_to_cohomology'] == [[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]],
            'normalized_class': t['normalized_class'] == ['1','-1','2','3'],
            'flat_cycle_variance': t['graded_cycle_flat_pullback_diagonal'] == [1,3,2,6],
            'Gysin_variance': t['graded_Gysin_diagonal'] == [6,3,2,1],
            'cohomology_pullback': t['graded_cohomology_pullback_diagonal'] == [1,2,3,6],
            'actual_smooth_differentials': t['form_square']['actual_differentials_checked'],
            'full_period_matrix': f['integral_period_matrix'] == [[int(i==j) for j in range(4)] for i in range(4)],
            'F2_keeps_only_top': f['filtration_projectors']['2'] == [0,0,0,1],
            'actual_composition': t['strict_cycle_map_composition_checked']}
    elif op == 'rational-clearing-envelope':
        r = construction['rational_cycle_construction']
        tests = {'denominator6': r['least_common_denominator'] == 6,
            'actual_signed_integral_numerator': r['integral_cycle_coefficients_Q_L1_L2_P'] == [0,-4,3,0],
            'normalized_numerator_class': r['integral_cycle_class'] == ['0','3','-4','0'],
            'division_only_in_Q': r['rational_cycle']['receiver'] == 'CH^1(Q) tensor Q',
            'original_nonintegral_period_obstruction': not r['integral_realization_of_original_class'],
            'signed_not_effective': not r['effectivity']}
    elif op == 'fiber-multiplicity-envelope':
        f = construction['scheme_fibers']; zero = f['ramified_zero_fiber']; unit = f['unramified_unit_fiber']
        tests = {'length6_both': zero['length'] == unit['length'] == 6,
            'zero_one_support_nonreduced': zero['geometric_support_count'] == 1 and not zero['reduced'],
            'unit_six_reduced_supports': unit['geometric_support_count'] == 6 and unit['reduced'],
            'zero_nilpotence': zero['exact_operator_relation'] == 'Mz^m=Mw^n=0',
            'unit_wrap': unit['exact_operator_relation'] == 'Mz^m=Mw^n=I',
            'generic_ruling_lengths': [f['actual_ruling_pullbacks'][k]['length'] for k in ('L1','L2')] == [3,2],
            'both_operator_relations_checked': zero['relation_checked'] and unit['relation_checked']}
    elif op == 'derived-fiber-debt-envelope':
        f = construction['scheme_fibers']; d = f['composition']['derived_zero_fiber']
        tests = {'exact_powers64': d['powers'] == [64,64], 'exact_length4096': d['exact_length'] == 4096,
            'no_derived_allocation': not d['allocated'], 'budget64_retained': d['dimension_budget'] == 64,
            'named_reopening_residual': 'explicit larger allocation budget' in d['bounded_residual'],
            'source_length64_still_allocated': f['ramified_zero_fiber']['length'] == 64,
            'composed_graph_degree_retained': f['composition']['exact_composed_graph']['degree'] == 4096}
    elif op == 'identity-unit-fiber-local-envelope':
        a = construction['scheme_fibers']['unramified_unit_fiber']
        tests = {'actual_field_Q': a['length'] == 1 and a['reduced'],
                 'degree_one_local': a['local'], 'one_support': a['geometric_support_count'] == 1,
                 'unit_operator_is_identity': a['multiplication_matrices']['z'] == [[0,0,1]]
                     and a['multiplication_matrices']['w'] == [[0,0,1]]}
    elif op == 'require-general-geometric-fillers':
        missing = construction['unchanged_obligations']
        tests = {'general_ambient_seven_filler_supplied': 'general ambient seven-filler' not in missing,
            'general_ruling_five_filler_supplied': 'general ruling triple five-filler' not in missing,
            'standing_global_Hodge_supplied': 'standing global filtered Hodge benchmark' not in missing}
    elif op == 'cochain-retained-envelope':
        v = construction['validation']
        tests = {'attached_C4_zero': v['attached_C4'] == 0, 'actual_Betti': v['Betti'] == ['1','4','6','84'],
            'primitive84': construction['primitive_top_period_coordinates_preserved'] == 84,
            'entered85': construction['entered_original_period_rows_preserved'] == 85,
            'all_original_integral_d': construction['all_original_integral_differentials_preserved'],
            'isolated_g0_not_continuous': not construction['g_continuous_at_zero_for_positive_u'],
            'actual_homotopy_blocks324': v['exact_Hermitian_projector_homotopy_blocks_checked'] == 324,
            'native_integral_cell_cast_absent': not construction['integral_cell_map_claimed']}
    elif op == 'positive-vertex-envelope':
        v = construction['validation']
        tests = {'actual81': v['actual_vertices'] == 81,
            'mass_coefficients': v['mass_coefficient_vector'] == ['1','0','0','0','0'],
            'all_positive_at_supplied_positive_u': construction['positive_time_all_vertices_strictly_positive'] and Q(packet['u']) > 0,
            'off_identity_finite_positive': construction['total_exit_rate_positive_and_finite'],
            'identity_not_positive_jump': construction['identity_rate_is_not_positive_jump'],
            'no_numeric_sampler': not construction['numerical_evaluation'] and not construction['sampler_supplied']}
    elif op in ('quantum-fixed-envelope', 'quantum-zero-envelope'):
        v = construction['validation']; zero = op == 'quantum-zero-envelope'
        tests = {'native_M81': v['actual_M'] == 'M81(C)', 'normalized_trace': v['normalized_trace'] == 'Tr81/81',
            'whole_fixed81': v['whole_fixed_dimension'] == 81, 'diagonal_fixed1': v['scalar_diagonal_fixed_dimension'] == 1,
            'semigroup_fixed81': v['semigroup_fixed_dimension_including_u_zero'] == 81,
            'single_supplied_fixed': construction['fixed_at_supplied_u'] == (6561 if zero else 81),
            'all81_actual_permutations': v['actual_permutation_count'] == 81,
            'CP_unital_trace': construction['completely_positive'] and construction['unital'] and construction['trace_preserving'],
            'quadratic_HS_only': v['exact_HS_dissipation'] and not construction['normalized_diffuse_RDIC_entropy_closure']}
    elif op == 'require-primitive-entropy-RDIC':
        tests = {'whole_primitive_fixed_dimension1': construction['validation']['whole_fixed_dimension'] == 1,
                 'normalized_diffuse_RDIC_supplied': construction['normalized_diffuse_RDIC_entropy_closure']}
    elif op == 'weighted-radial-envelope':
        v = construction['validation']; expected = ['1/81','8/81','8/27','32/81','16/81']
        tests = {'actual_shell_weights': construction['stationary_weights'] == expected,
            'shell_sizes': v['actual_shell_sizes'] == [1,8,24,32,16],
            'native_all6561_counting': v['all_origin_target_counting_pairs_checked'] == 6561,
            'actual405_intertwiner': v['actual_incidence_intertwiner_entries_checked'] == 405,
            'weighted_selfadjoint_only': v['weighted_selfadjoint'] and not v['uniformly_weighted_selfadjoint'],
            'mass_and_balance': construction['mass_preserving'] and construction['detailed_balance'],
            'functional_calculus': construction['functional_calculus_intertwining'],
            'isotropy_guard': v['isotropic_axis_rates_required'] and not construction['anisotropic_cast_allowed'],
            'uniform_trace_cast_rejected': not construction['changed_uniform_five_state_trace_allowed']}
    else: raise ValueError('unreviewed retained claim operation')
    return {'op': op, 'exact_checks': tests, 'passed': all(tests.values())}


def witness(family, result):
    """Hashes of full native output plus selected witnesses, never full arrays."""
    c = result['construction']
    if family == 'geometry':
        w = {'actual_graph_sha256': digest(c['actual_graph']), 'actual_cycles_sha256': digest(c['actual_named_cycles']),
             'filtered_comparison_sha256': digest(c['filtered_period_comparison']),
             'native_budgets': c['native_budgets'], 'unchanged_obligations': c['unchanged_obligations'],
             'formal_verification': c['formal_verification']}
        for key in ('integral_transport', 'integral_numerator_transport'):
            if key in c:
                t = c[key]
                w[key] = {k: t[k] for k in ('normalized_class','pushforward_cycle','flat_pullback_cycle',
                    'graded_cohomology_pullback_diagonal','graded_Gysin_diagonal','graded_cycle_flat_pullback_diagonal',
                    'exact_composed_powers','strict_cycle_map_composition_checked')}
                w[key]['form_square_sha256'] = digest(t['form_square'])
        if 'rational_cycle_construction' in c:
            r = c['rational_cycle_construction']
            w['rational_cycle'] = {k:r[k] for k in ('least_common_denominator','integral_cycle_coefficients_Q_L1_L2_P',
                'normalized_rational_periods_on_L1_L2','integral_realization_of_original_class','effectivity','integral_obstruction')}
            w['actual_numerator_cycle_sha256'] = digest(r['actual_integral_cycle'])
        for key in ('scheme_fibers','scheme_multiplicity_witnesses'):
            if key in c:
                f = c[key]; w[key] = {}
                for name in ('ramified_zero_fiber','unramified_unit_fiber'):
                    a = f[name]; w[key][name] = {k:a[k] for k in ('length','local','reduced','geometric_support_count','exact_operator_relation')}
                    w[key][name]['actual_algebra_sha256'] = digest(a)
                d = f['composition']['derived_zero_fiber']
                w[key]['derived'] = {k:v for k,v in d.items() if k != 'zero_fiber'}
                w[key]['composed_graph_sha256'] = digest(f['composition']['exact_composed_graph'])
        return w
    w = {'clock_functions_sha256': digest(result['clock_functions']),
         'retained_nonclaims': {k:result[k] for k in ('numerical_Gamma_evaluation','sampler_supplied',
            'normalized_diffuse_RDIC_entropy_closure','formal_verification','standing_hard_gate_discharged')}}
    if 'validation' in c:
        v = c['validation']; w['validation_sha256'] = digest(v)
        w['validation'] = {k:v[k] for k in v if not k.startswith('actual_') and type(v[k]) not in (dict,list)}
        for k in ('actual_M','normalized_trace','Betti','attached_C4','actual_vertices','actual_shell_sizes',
                  'actual_stationary_weights','primitive_top_period_coordinates_preserved','entered_original_period_rows_preserved',
                  'actual_integral_top_basis_count','actual_permutation_count'):
            if k in v: w['validation'][k] = v[k]
        w['emitted_validation_check_counts'] = {k:v[k] for k in v if k.endswith('_checked') and type(v[k]) is int}
    for key in ('primitive_top_period_coordinates_preserved','entered_original_period_rows_preserved',
        'g_at_zero','g_continuous_at_zero_for_positive_u','all_original_integral_differentials_preserved',
        'integral_cell_map_claimed','original_inf_norm_improvement_claimed','mass',
        'positive_time_all_vertices_strictly_positive','total_exit_rate_positive_and_finite',
        'fixed_at_supplied_u','stationary_weights','functional_calculus_intertwining',
        'changed_uniform_five_state_trace_allowed','anisotropic_cast_allowed',
        'retained_source_C4','retained_top_coordinate','retained_Su_fixes_witness',
        'completed_Su_damps_witness_for_positive_u','original_H3_classes_lost_by_completion',
        'observer_before_vs_after_completion_do_not_agree'):
        if key in c: w[key] = c[key]
    for key in ('actual_boundary_columns','actual_Fourier_coboundaries','actual_clock_and_homotopy_blocks',
                'actual_vertex_law','actual_sparse_permutation_matrices','actual_radial_clock_coefficients',
                'actual_nonzero_retained_top_cycle'):
        if key in c: w[key+'_pin'] = {'sha256':digest(c[key]), 'canonical_bytes':len(canonical(c[key]).encode())}
    return w


def execute(row):
    ast = row['ast']; module = module_for(row['family']); calls = 0
    output = None; compact = None; claim_result = None; guard_results = []; construction_probes = []
    for packet in ast['additional_rejection_probes']:
        calls += 1
        try: module.receive_packet(deepcopy(packet))
        except ERRORS as error:
            guard_results.append({'packet_sha256':digest(packet), 'status':'rejected',
                                  'error_class':type(error).__name__, 'error':str(error)})
        else: raise ArithmeticError('additional hostile packet unexpectedly accepted')
    for probe in ast['additional_construction_probes']:
        calls += 1
        probe_output = module.receive_packet(deepcopy(probe['packet']))
        probe_result = probe_output['analysis']['result']
        checked = claim_check(probe['claim'],probe_result['construction'],probe['packet'])
        if (probe_output.get('accepted') is not True or probe_result['output_sort'] != module.OUTPUT_SORT
                or type(probe_output.get('automatic_promotions')) is not int
                or probe_output['automatic_promotions'] != 0 or not checked['passed']):
            raise ArithmeticError('additional exact construction probe failed')
        construction_probes.append({'packet_sha256':digest(probe['packet']),'status':'accepted',
            'output_sha256':digest(probe_output),'exact_witness':witness(row['family'],probe_result),
            'retained_claim_result':checked})
    try:
        if ast['source_sort'] != module.INPUT_SORT or ast['target_sort'] != module.OUTPUT_SORT:
            raise ValueError('literal source/target sort mismatch; no source-to-standing-native cast')
        calls += 1; output = module.receive_packet(deepcopy(ast['packet']))
        result = output['analysis']['result']
        if output.get('accepted') is not True or result['output_sort'] != module.OUTPUT_SORT:
            raise ArithmeticError('receiver output contract')
        if type(output.get('automatic_promotions')) is not int or output['automatic_promotions'] != 0:
            raise ArithmeticError('automatic promotion invariant')
        compact = witness(row['family'], result)
        claim_result = claim_check(ast['retained_claim_check'], result['construction'], ast['packet'])
        if claim_result is not None and not claim_result['passed']:
            raise ValueError('exact retained receiver witness falsifies the stronger claim')
        feedback = {'status':'accepted', 'terminal_class':'useful-partial' if row['partial'] else 'validated'}
    except ERRORS as error:
        feedback = {'status':'rejected', 'terminal_class':'invalid', 'error_class':type(error).__name__, 'error':str(error)}
    feedback.update(receiver_calls=calls, proposal_checker_calls=1, additional_guard_results=guard_results,
                    additional_construction_probes=construction_probes,
                    retained_claim_checker_calls=int(claim_result is not None)+len(construction_probes))
    if output is not None:
        payload = canonical(output).encode()
        feedback.update(output_sha256=sha256(payload).hexdigest(), output_canonical_bytes=len(payload),
                        exact_witness=compact, retained_claim_result=claim_result)
    return feedback


def baseline(name, rows, order):
    results = []; first = None
    for position, index in enumerate(order, 1):
        result = execute(rows[index]); results.append((index,result))
        if first is None and result['status'] == 'accepted': first = position
    return {'name':name, 'proposal_order':order, 'checker_budget':len(rows),
        'proposal_checker_calls':len(results), 'receiver_calls':sum(r['receiver_calls'] for _,r in results),
        'retained_claim_checker_calls':sum(r['retained_claim_checker_calls'] for _,r in results),
        'accepted':sum(r['status']=='accepted' for _,r in results),
        'hostile_rejections':sum(r['status']=='rejected' for _,r in results),
        'checker_calls_to_first_useful_result':first,
        'result_digests_in_original_order':{str(i):digest(r) for i,r in results}}


def trajectory(index, row, result, pins):
    ast = deepcopy(row['ast']); action_sha = digest(ast)
    debt = (['nonconstant filtered relative cycle/period producer','general ruling triple five-filler',
             'general ambient seven-filler','standing global filtered Hodge receiver'] if row['family']=='geometry' else
            ['certified Gamma evaluation and sampling','native nonabelian or infinite carrier',
             'unbounded diffuse Psi(A) domain','normalized diffuse RDIC entropy closure','original infinity-norm improvement'])
    residual = ({'op':'exact-guard-or-retained-claim-rejection','error':result['error']} if result['status']=='rejected'
        else {'op':'remaining-native-producer','missing':debt})
    if row['partial'] and result['status']=='accepted':
        residual = {'op':'allocation-budget-stop','exact_derived_powers':[64,64], 'exact_derived_dimension':4096,
                    'current_dimension_budget':64,'missing':'derived fiber basis/operators','mathematical_obstruction':False}
    before = {'source_sort':ast['source_sort'],'target_sort':ast['target_sort'],
        'packet_sha256':digest(ast['packet']),'remaining_checker_budget':1,
        'guards':{k:ast['packet'].get(k) for k in ('coefficient','domain','branch','orientation','grading',
            'variance','filtration','sign','trace','radial_lumping','radial_weights')}, 'standing_native_output_inferred':False}
    after = {'status':result['status'],'remaining_checker_budget':0,
             'output_sha256':result.get('output_sha256'),'residual_ast':residual}
    record = {'schema':'AtlasTrajectory-v1','trajectory_id':f't354-{index:02d}','campaign':CAMPAIGN,
        'frozen_commit':BASELINE,'companion_group':FAMILIES[row['family']],'question':row['question'],
        'canonical_construction_ast':ast,'canonical_action_sha256':action_sha,
        'dependency_partial_order':[['typed-proposal','exact-receiver-and-retained-claim-check']],
        'source_interface':ast['source_sort'],'target_interface':ast['target_sort'],
        'version_pins':{k:pins[k] for k in ('atlas','grammar','coordinates','benchmark_manifest')},
        'environment_digest':pins['environment_sha256'],
        'visible_slice':'two fixed Theory354 native receivers; no global route search or matching standing hard-gate adapter',
        'state_hashes':[digest(before),digest(after)],
        'steps':[{'action':'typed-proposal','action_sha256':action_sha,'state':before,
                  'substitutions':{},'guards':rank_features(row)},
                 {'action':'exact-receiver-and-retained-claim-check','action_sha256':digest({'op':'check','ast':action_sha}),
                  'state':after,'checker_request_ast_sha256':action_sha,'checker_result':result}],
        'terminal_class':result['terminal_class'],'authority_before':'proposal',
        'authority_after':'advisory exact execution; root manual adjudication required',
        'automatic_promotions':0,'benchmark_discharge':False,
        'provenance':{'label':row['label'],'expected_result':row['expected'],'blind':False,
            'literature_exposed':True,'retrieval_used':False,'learned_model':None,'decoding_budget':1,
            'manual_decision':'separate root publication binding'},
        'reopening':'changed admitted guards, explicit larger allocation budget or new actual producer with receiver-local proof; no global negative'}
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
        by_id = {r['obligation_id']:r['ast'] for r in spec['normalized_residuals']}
        old_by_id = {g['obligation_id']:g for g in old['native_gates']}; gates = []
        for i, gate in enumerate(spec['hard_obligations']):
            ast = by_id[gate['id']]; previous = old_by_id[gate['id']]
            if gate['status'] != 'open' or ast != {'op':'missing-native-output','expected_type':gate['expected_type'],'test':gate['discharge_test']}:
                raise SystemExit('native gate declaration/test mismatch')
            if ast != previous['residual_ast_before'] or ast != previous['residual_ast_after'] or digest(gate) != previous['native_declaration_digest']:
                raise SystemExit('blind native declaration/residual mismatch')
            gates.append({'id':gate['id'],'expected_type':gate['expected_type'],'exact_discharge_test':gate['discharge_test'],
                'status':'unchanged-open','hard_discharge':False,'discharge_test_executed':False,
                'native_declaration_path':path,'native_declaration_pointer':f'/hard_obligations/{i}',
                'native_declaration_sha256':digest(gate),'residual_ast_before':ast,'residual_ast_after':ast,
                'residual_sha256_before':digest(ast),'residual_sha256_after':digest(ast)})
        reason = ('new actual filtered cycle-class square on fixed split Q is a local component; no supplied full target class family or the named global standing receiver'
            if spec['client_id']=='classical-hodge' else
            'fixed-Q cycles and finite retained Gamma clocks do not supply this named standing native output or its discharge test')
        receipt = {'schema':'ConditionedNoChangeReceipt-v1','client_id':spec['client_id'],'spec_version':31,
            'status':'unchanged-open','hard_gate_count':len(gates),'hard_discharges':0,
            'spec_digest_before':old['spec_digest_before'],'spec_digest_after':spec['digest'],
            'spec_file_sha256_before':old['exact_source_pins']['raw_file_sha256'],'spec_file_sha256_after':specpin['sha256'],
            'residual_digest_before':old['normalized_residuals_digest_before'],'residual_digest_after':residual_sha,
            'guard_digest_before':old['guard_digest_before'],'guard_digest_after':guard_sha,
            'changed_standing_inputs':[],'reason':reason,'automatic_promotions':0,
            'bounded_conclusion':'exact spec/declaration consistency and fixed-native-output mismatch; no global route impossibility or native discharge assertion',
            'reopening_condition':old['reopening_condition']}
        receipt['digest'] = digest(receipt)
        clients.append({'client_id':spec['client_id'],'specification':specpin,'no_change_receipt':receipt,'hard_gates':gates})
    if len(clients)!=4 or sum(len(c['hard_gates']) for c in clients)!=15:
        raise SystemExit('four clients/fifteen gates invariant')
    return clients


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-root',type=Path,default=ROOT)
    parser.add_argument('--review-only',action='store_true',help='static suite review; zero receiver calls and writes')
    args = parser.parse_args(); out = args.output_root.resolve()
    rows = suite(); proposal_sha = digest([r['ast'] for r in rows])
    ranking = sorted(range(len(rows)),key=lambda i:(not rank_features(rows[i])['static_ingress_compatible'],
        rank_features(rows[i])['structural_cost_hint'],i))
    producer = pin(str(Path(__file__).resolve().relative_to(ROOT)))
    if args.review_only:
        print(canonical({'proposal_rows':len(rows),'proposal_set_sha256':proposal_sha,
            'producer':producer,'ranking':ranking,'receiver_calls':0,'writes':0})); return
    if any((out/path).exists() for path in OUTPUTS): raise SystemExit('refuse to overwrite frozen Theory354 receipts')
    if not {'apoly/theory354_clock.py','theory354-clock.md','theory354-clock-evidence.json'} <= set(FRONTIER_FROZEN):
        raise SystemExit('owner clock freeze pins not yet supplied; no native execution')
    for path, expected in FRONTIER_FROZEN.items():
        if pin(path)['sha256'] != expected: raise SystemExit('frozen frontier mismatch: '+path)
    if pin('theory354-blind-halo.json')['sha256'] != BLIND_SHA or pin('theory354-source-packet.json')['sha256'] != SOURCE_SHA:
        raise SystemExit('frozen blind or source packet mismatch')
    blind = load('theory354-blind-halo.json'); base = load('theory354-baseline.json'); source = load('theory354-source-packet.json')
    if base['commit'] != BASELINE or blind['repository_commit'] != BASELINE: raise SystemExit('baseline mismatch')
    baseline_pins = {p['path']:p['sha256'] for p in base['pins']}
    for path in (base['data']['atlas'],base['data']['grammar'],base['data']['coordinates'],'benchmark-clients/manifest-v31.json'):
        if pin(path)['sha256'] != baseline_pins[path]: raise SystemExit('baseline atlas/grammar/client pin drift')
    pinpaths = list(FRONTIER_FROZEN) + ['tests/test_theory354_geometry_v2.py','tests/test_theory354_clock.py',
        'theory354-geometry-correction.json','theory354-source-packet.json','theory354-source-reading.md',
        'campaign-code/theory354/source-controls.py','theory354-baseline.json','theory354-scope.md','theory354-blind-halo.json',
        'apoly/theory353_geometry.py','theory353-geometry.md','apoly/theory353_levy.py','theory353-levy.md',
        'apoly/theory348_integral.py','apoly/theory345_overlap.py',
        'atlas-trajectory-synthesis-protocol.md','benchmark-halo-protocol.md','AGENTS.md']
    optional = ['theory354-independent-review.json']
    pinpaths += [p for p in optional if (ROOT/p).exists()]
    initial = [pin(path) for path in pinpaths]
    pins = {'repository_commit':BASELINE,'atlas':pin(base['data']['atlas']),'grammar':pin(base['data']['grammar']),
        'coordinates':pin(base['data']['coordinates']),'benchmark_manifest':pin('benchmark-clients/manifest-v31.json'),
        'source_packet':pin('theory354-source-packet.json'),'blind_packet':pin('theory354-blind-halo.json'),
        'baseline_snapshot':pin('theory354-baseline.json'),'frontier_code_proof_pins':initial,
        'producer':producer,'python':platform.python_version(),
        'local_backend':'stdlib native receive_packet; deterministic retained-claim guards; separate root binding',
        'publication_inputs_available_at_freeze':['theory354-main-integration.md','theory354-publication-spec.json']
            + [p for p in optional if p in pinpaths]}
    pins['environment_sha256'] = digest(pins)
    clients = benchmark_clients(blind)
    print(canonical({'event':'full-producer-and-literal-AST-freeze-before-native-execution',
        'producer_sha256':producer['sha256'],'proposal_set_sha256':proposal_sha,
        'environment_sha256':pins['environment_sha256'],'receiver_calls_so_far':0}),flush=True)
    ordered = baseline('supplied-order-symbolic',rows,list(range(len(rows))))
    typed = baseline('typed-ingress-then-structural-cost',rows,ranking)
    results = [execute(row) for row in rows]
    mismatches = [(r['label'],v['status'],v.get('retained_claim_result')) for r,v in zip(rows,results) if v['status'] != r['expected']]
    if mismatches: raise SystemExit('expected outcome mismatch: '+str(mismatches))
    hashes = {str(i):digest(r) for i,r in enumerate(results)}
    if hashes != ordered['result_digests_in_original_order'] or hashes != typed['result_digests_in_original_order']:
        raise SystemExit('deterministic replay mismatch')
    masked = deepcopy(rows)
    for row in masked: row.update(label='MASKED',question='MASKED',expected='MASKED',partial=False,
        filename='MASKED',successor='MASKED',benchmark_verdict='MASKED')
    mask_pass = all(rank_features(row)==rank_features(other) for row,other in zip(rows,masked))
    if not mask_pass: raise SystemExit('ranking metadata leakage')
    if initial != [pin(path) for path in pinpaths] or producer != pin(producer['path']):
        raise SystemExit('dependency drift; no output frozen')
    if clients != benchmark_clients(blind): raise SystemExit('standing specification drift during execution')
    trajectories = [trajectory(i,row,result,pins) for i,(row,result) in enumerate(zip(rows,results))]
    terminals = {kind:sum(r['terminal_class']==kind for r in results) for kind in ('validated','useful-partial','invalid')}
    readiness = {'supervised_training_run':False,'learned_model':None,'return_conditioned_training':'closed',
        'reinforcement_training':'closed','learned_holdout_gain':'unavailable','sufficient_independent_samples':False,
        'root_manual_training_adjudication_completed':False}
    policy = {'schema':'Theory354TrajectoryLane-v1','campaign':CAMPAIGN,
        'role':'fresh bounded conditioned verifier-constrained trajectory evaluator',
        'authority':'advisory exact execution; root manual adjudication sole promotion boundary','automatic_promotions':0,
        'version_pins':pins,
        'investigation_feedback':{'question':'Which actual filtered-cycle and retained finite Gamma-clock actions survive exact native guards?',
            'proposal_set_sha256':proposal_sha,'proposal_freeze_order':'full new producer and literal AST hashes before all receiver calls',
            'probe':'two equal-budget static baselines and independent-order deterministic replay',
            'feedback':{'accepted':terminals['validated']+terminals['useful-partial'],'rejected':terminals['invalid'],
                'all_named_expected_outcomes_pass':True},'unexamined_routes_are_negative_training_labels':False},
        'canonical_trajectories':trajectories,
        'canonicalization':{'raw_records':len(rows),'canonical_records':len(rows),'action_steps':2*len(rows),
            'companion_quotient_families':2,'family_packet_counts':{FAMILIES[f]:sum(r['family']==f for r in rows) for f in FAMILIES},
            'terminal_class_counts':terminals,'serialization':'sorted JSON; exact rationals, oriented named schemes and symbolic Gamma coefficients',
            'alpha_renaming':'no free variables','commuting_orders':'no unproved action-order quotient',
            'companion_receipts_are_independent_samples':False,'distinct_hostile_witnesses_retained':True},
        'effective_sample_size':{'upper_bound_distinct_mathematical_families':2,'conservative_independent_campaigns':1,
            'training_effective_sample_claim':'insufficient: two correlated local mathematical families'},
        'baselines':[ordered,typed],
        'symbolic_baseline_definitions':{'supplied-order-symbolic':'fixed diverse supplied order',
            'typed-ingress-then-structural-cost':'static literal ingress then fixed mode cost; no outcome features',
            'equal_budget':'same20 proposals and hostile subprobes; proposal, native invocation and retained-claim costs separately metered'},
        'execution':{'scope':'one canonical producer invocation; three executions of same frozen suite; no historical producer replay',
            'suite_rows':len(rows),'proposal_checker_calls':3*len(rows),
            'receiver_calls':sum(r['receiver_calls'] for r in results)+ordered['receiver_calls']+typed['receiver_calls'],
            'native_receiver_calls_are_actual_invocations':True,
            'retained_claim_checker_calls':3*sum(r['retained_claim_checker_calls'] for r in results),
            'accepted_literal_constructions':terminals['validated']+terminals['useful-partial'],'hostile_rejections':terminals['invalid'],
            'additional_guard_subprobes_per_execution':sum(len(r['additional_guard_results']) for r in results),
            'additional_constructive_subprobes_per_execution':sum(len(r['additional_construction_probes']) for r in results),
            'retained_claim_atomic_tests_per_execution':sum(claim_atomic_count(r.get('retained_claim_result')) for r in results)
                + sum(claim_atomic_count(p['retained_claim_result']) for r in results for p in r['additional_construction_probes']),
            'receiver_validation_counts_emitted_per_execution':sum(sum(r.get('exact_witness',{}).get('emitted_validation_check_counts',{}).values()) for r in results),
            'receiver_validation_counts_are_actual_reexecution_counts':False,
            'receiver_internal_assertions_instrumented':False,
            'caching':'native functools caches may reuse exact finite validation within this single process; every reported receiver call is still an actual receive_packet invocation',
            'expected_guard_outcomes_pass':True,
            'equal_checker_budget_pass':ordered['proposal_checker_calls']==typed['proposal_checker_calls']==len(rows) and ordered['receiver_calls']==typed['receiver_calls'],
            'hostile_abstention':'all frozen bounded hostiles rejected; no global reliability claim',
            'useful_partial':'derived(64,64) graph and degree4096 retained; scheme basis/operators unallocated above64 with explicit reopening',
            'complete_route_recovery':None,
            'compact_output_contract':'native returned-envelope hashes/bytes plus selected witnesses and array/descriptor hashes; no full cycle, Fourier, S or permutation arrays replicated',
            'native_discharge_tests_executed':0},
        'deterministic_replay':{'executions_per_proposal':3,'all_exact_result_hashes_equal':True,'changed_input_dependencies':False},
        'holdouts':{'temporal':'unavailable: no learned model update','whole_lineage':'unavailable: two correlated local families',
            'learned_performance':'unavailable: no model, training or learned predictions'},
        'leakage_audit':{'ranking_features':['static_ingress_compatible','structural_cost_hint'],
            'excluded':['labels','expected outcomes','work IDs','claim numbers','filenames','successor prose','benchmark verdicts'],
            'masked_metadata_feature_equality_executed':mask_pass,'training_dataset_use':'pending separate versioned root adjudication; no training'},
        'readiness_gate':readiness,'readiness':readiness,
        'final_publication_binding':'Separate root native-activation/manual-adjudication receipt; frozen advisory outputs remain immutable'}
    policy['digest'] = digest(policy)
    component = {'client':'classical-hodge','authority':'advisory fixed-object filtered component',
        'input':'named actual Q-rational cycles, Segre power graphs, finite-flat fiber algebras and normalized integral periods',
        'output':'actual fixed-Q filtered cycle-class square with PD/Gysin/flat variance, U/W primitive and rational/integral obstruction',
        'hard_gates_discharged':0,'missing_producer':'full named standing target class family and coefficient-correct global filtered comparison receiver',
        'new_precise_residual':'fixed split Q component does not supply nonconstant-family specialization, monodromy or general integral chain fillers'}
    conditioned = {'schema':'Theory354ConditionedBenchmarkHaloAdvisory-v1','campaign':CAMPAIGN,
        'role':'fresh bounded conditioned sentinel','authority':'advisory; root sole promotion','automatic_promotions':0,
        'version_pins':pins,'policy_artifact':{'path':OUTPUTS[0],'digest':policy['digest']},'clients':clients,
        'summary':{'standing_clients':4,'standing_hard_gates':15,'unchanged_open':15,'hard_discharges':0,
            'no_change_specification_receipts':4,'conditioned_native_families':2,'same_object_partial_components':1},
        'trigger_review':{'bounded_component_trigger':component,'exact_same_receiver_hard_output_triggers':0,
            'deep_attacks_run':0,'native_discharge_tests_executed':0,
            'false_trigger_controls':['fixed-Q filtered square does not construct the full standing target family',
                'rational saturation and denominator clearing do not erase integral-period obstruction',
                'reduced support point is not the actual ramified scheme length',
                'degree-one unit fiber is Q and local; v2 corrects the frozen unpromoted draft',
                'retained C4=0 clock differs from completion on80 top classes',
                '84 primitive coordinates and85 entered rows are distinct',
                'complex Hilbert homotopy does not improve original integral infinity-norm radius',
                'whole M81 fixed algebra81 differs from scalar diagonal dimension1',
                'singleu0 fixes6561 while semigroup fixes81; no primitive entropy or normalized diffuse RDIC cast',
                'radial quotient uses actual shell weights and isotropic strong lumpability'],
            'actual_hostile_source_casts_rejected':True},
        'literature':{'packet':pins['source_packet'],'consumed_after_blind_freeze':True,
            'contract_operations_read':[c['mechanism_id'] for c in source['contracts']],
            'exact_controls':{'code':source['exact_controls']['code'],'command':source['exact_controls']['command'],
                'receipt_sha256':digest(source['exact_controls']['receipt'])},
            'source_candidate_math_notes_sha256':digest(source['candidate_math_notes']),
            'source_reading_is_full_paper_absorption':False,
            'adapter_boundary':'source-scoped recipes are proposals; exact native witnesses and separate receiver-local proof retain authority boundaries'},
        'atlas_realization_boundary':'actual cycles, smooth primitives, complex cochain clocks, scalar Markov laws and full quantum channels retain distinct native sorts',
        'strongest_successor':{'geometry':'actual filtered relative cycle/period construction on a named nonconstant family with specialization and monodromy guards',
            'analytic':'native nonabelian/infinite carrier or an independently proved diffuse domain/entropy adapter; certified Gamma evaluation remains separate',
            'standing_clients':'reopen only for matching native output, strict native residual reduction or exactly applicable source theorem'}}
    conditioned['digest'] = digest(conditioned)
    serialized = {OUTPUTS[0]:json.dumps(policy,indent=2,sort_keys=True)+'\n',
                  OUTPUTS[1]:json.dumps(conditioned,indent=2,sort_keys=True)+'\n'}
    manifest = {'schema':'Theory354HaloManifest-v1','parent':'halo-deltas/theory353/manifest.json','automatic_promotions':0,
        'blind':pins['blind_packet'],'conditioned':{'path':OUTPUTS[1],'sha256':sha256(serialized[OUTPUTS[1]].encode()).hexdigest()},
        'policy':{'path':OUTPUTS[0],'sha256':sha256(serialized[OUTPUTS[0]].encode()).hexdigest()},'producer':producer,
        'canonical_registry':pins['benchmark_manifest'],'canonical_client_specs_unchanged':True,
        'clients':[{'client_id':c['client_id'],'specification':c['specification'],'no_change_receipt':c['no_change_receipt']} for c in clients],
        'new_hard_discharges':0,'standing_gates_open':15,'local_constructions':component,
        'root_binding':'Separate later root native-activation/manual-adjudication receipt'}
    serialized[OUTPUTS[2]] = json.dumps(manifest,indent=2,sort_keys=True)+'\n'
    for relative,content in serialized.items():
        destination = out/relative; destination.parent.mkdir(parents=True,exist_ok=True)
        with destination.open('x') as stream: stream.write(content)
    print(canonical({'proposal_rows':len(rows),'terminal_counts':terminals,
        'proposal_checkers':policy['execution']['proposal_checker_calls'],'receiver_calls':policy['execution']['receiver_calls'],
        'retained_claim_checkers':policy['execution']['retained_claim_checker_calls'],
        'guard_subprobes_each':policy['execution']['additional_guard_subprobes_per_execution'],
        'equal_budget':policy['execution']['equal_checker_budget_pass'],'hard_gates_open':15,
        'producer_sha256':producer['sha256'],'proposal_set_sha256':proposal_sha,
        'receipts':[{'path':p,'sha256':sha256(serialized[p].encode()).hexdigest(),'bytes':len(serialized[p].encode())} for p in OUTPUTS]}))


if __name__ == '__main__':
    main()
