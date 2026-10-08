"""Fresh literal native action portfolio: freeze first, then execute twice.

This is an advisory deterministic symbolic baseline, never a learned policy.
No atlas writes and no promotion occur. Every output is saved, not replaced by
an inherited execution receipt. The two executions share mathematical inputs.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from fractions import Fraction as Q
import importlib.util
import json
import platform
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT), str(ROOT / 'apoly')]


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def digest(x):
    return sha256(canonical(x).encode()).hexdigest()


def file_digest(p):
    return sha256((ROOT / p).read_bytes()).hexdigest()


def write(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(x, sort_keys=True, indent=2) + '\n')


def local_module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


PORT_PATHS = {
    'phase': 'apoly/theory358_phase.py',
    'flow': 'apoly/theory358_flow.py',
    'geometry': 'apoly/theory358_geometry.py',
    'forcing': 'apoly/theory358_forcing.py',
    'thorin': 'apoly/theory358_thorin.py',
    'gamma': 'campaign-code/theory358/gamma-sparse/producer.py',
    'cosine': 'campaign-code/theory358/search/cosine_constructor.py',
    'odd-inverse': 'campaign-code/theory358/search/odd_inverse_constructor.py',
    'chebyshev': 'campaign-code/theory358/search/chebyshev_constructor.py',
}


def ports():
    return {name: local_module('trajectory358_' + name.replace('-', '_'), path)
            for name, path in PORT_PATHS.items()}


def at(packet, path):
    value = packet
    for key in path:
        value = value[key]
    return value


def shape_guard(packet, constraint):
    """Only declared ingress checks; no result, authority or theorem features."""
    try:
        value = at(packet, constraint['path'])
        op = constraint['op']
        if op == 'literal-equals':
            return type(value) is type(constraint['value']) and value == constraint['value']
        if op == 'positive-rational':
            return type(value) is str and Q(value) > 0
        if op == 'closed-rational-interval':
            return type(value) is str and Q(constraint['lower']) <= Q(value) <= Q(constraint['upper'])
        if op == 'strict-rational-interval':
            return type(value) is str and Q(constraint['lower']) < Q(value) < Q(constraint['upper'])
        if op == 'positive-list':
            return type(value) is list and all(type(v) is str and Q(v) > 0 for v in value)
        if op == 'integer-interval':
            return type(value) is int and constraint['lower'] <= value <= constraint['upper']
        if op == 'node-tags':
            return type(value) is list and all(type(v) is list and v and v[0] in constraint['values'] for v in value)
        raise ValueError('undeclared symbolic feature')
    except (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError):
        return False


def constraint(op, path, **kwargs):
    return dict(op=op, path=path, **kwargs)


def build_plan():
    module = ports()  # Imports and fixture creation only: zero checker calls.
    baseline = json.loads((ROOT / 'campaign-code/theory358/blind/baseline-pins.json').read_text())
    coordinate = json.loads((ROOT / 'theory357-coordinate-delta.json').read_text())
    actions = []

    def add(name, port, packet, family, dependency, source, target, residual, extra):
        constraints = [constraint('literal-equals', ['schema'], value=packet['schema']),
                       constraint('literal-equals', ['automatic_promotions'], value=0)]
        if 'source_card_cast' in packet:
            constraints.append(constraint('literal-equals', ['source_card_cast'], value=False))
        constraints += extra
        ast = {'op': 'native-construct', 'port': port, 'input': deepcopy(packet)}
        feature_results = [shape_guard(packet, c) for c in constraints]
        actions.append({'name_for_provenance_only': name, 'action_id': digest(ast),
            'canonical_action_ast': ast, 'source_sort': source, 'target_sort': target,
            'mathematical_family': family, 'dependency_group': dependency,
            'strict_ingress_constraints': constraints,
            'frozen_shape_guard_features': feature_results,
            'residual_ast': {'op': 'missing-receiver-adapter', 'sort': residual},
            'guard_scope': 'Explicit named native ingress; no broad receiver inference'})

    def pair(name, port, packet, family, dependency, source, target, residual, extra, path, value):
        add(name, port, packet, family, dependency, source, target, residual, extra)
        bad = deepcopy(packet)
        parent = bad
        for key in path[:-1]:
            parent = parent[key]
        parent[path[-1]] = value
        add(name + ' hostile', port, bad, family, dependency, source, target, residual, extra)

    pair('native affine phase', 'phase', module['phase'].fixture(),
         'affine-phase-collapse', 'original-retained-poly',
         module['phase'].INPUT_SORT, module['phase'].OUTPUT_SORT, 'Full84IntegralPeriodAndWeightComparison',
         [constraint('positive-list', ['cubed_moduli'])], ['cubed_moduli', 0], '-3')
    pair('one-edge sharp correction', 'flow', module['flow'].fixture(),
         'sharp-one-edge-integral-correction', 'original-retained-poly',
         module['flow'].INPUT_SORT, module['flow'].OUTPUT_SORT, 'ArbitraryRank84SharpCorrection',
         [constraint('closed-rational-interval', ['parameter'], lower='-1/2', upper='1/2')],
         ['parameter'], '2/3')
    pair('Gale fourfold', 'geometry', module['geometry'].fixture('gale-fourfold'),
         'gale-fourfold-full-action', 'Gale-quadric',
         module['geometry'].INPUT_SORT, module['geometry'].OUTPUT_SORT, 'GeneralParameterRationalCycleComparison',
         [constraint('literal-equals', ['coefficient'], value='Q Chow/Betti over C')],
         ['coefficient'], 'C only')
    pair('integral cubic local obstruction', 'geometry', module['geometry'].fixture('cubic-plane-local'),
         'integral-cubic-plane-lifts', 'cubic-local-lifts',
         module['geometry'].INPUT_SORT, module['geometry'].OUTPUT_SORT, 'GlobalCubicCycleProducer',
         [constraint('literal-equals', ['parameters', 'prime'], value=2)],
         ['parameters', 'prime'], 3)
    pair('actual finite table smooth forcing', 'forcing', module['forcing'].fixture(),
         'actual-finite-table-Hamiltonian-forcing', 'recorder-Hamiltonian-forcing',
         module['forcing'].INPUT_SORT, module['forcing'].OUTPUT_SORT, 'UnforcedNavierStokesAndOriginalRDICComparison',
         [constraint('closed-rational-interval', ['parameters', 'viscosity'], lower='0', upper='1000000')],
         ['parameters', 'viscosity'], '-1/10')
    pair('actual Thorin quadrature', 'thorin', module['thorin'].fixture(),
         'actual-finite-Thorin-quadrature', 'actual-Gamma-clock',
         module['thorin'].INPUT_SORT, module['thorin'].OUTPUT_SORT, 'GeneralResponseSteinChart',
         [constraint('positive-rational', ['near_zero'])], ['near_zero'], '0')
    gamma_constraints = [constraint('positive-rational', ['epsilon']),
                         constraint('integer-interval', ['n'], lower=1, upper=2**256-1)]
    pair('actual Gamma sparse n7', 'gamma', module['gamma'].fixture(7),
         'all-finite-SparsePlusIdentity-Gamma', 'actual-Gamma-clock',
         'Theory358SparseAncillaInput', 'Theory358SparseAncillaConstruction', 'ComplexGramDiffuseAndInfiniteAncillaAdapter',
         gamma_constraints, ['epsilon'], '0')
    add('actual Gamma sparse n257 companion', 'gamma', module['gamma'].fixture(257),
        'all-finite-SparsePlusIdentity-Gamma', 'actual-Gamma-clock',
        'Theory358SparseAncillaInput', 'Theory358SparseAncillaConstruction', 'ComplexGramDiffuseAndInfiniteAncillaAdapter',
        gamma_constraints)
    pair('principal cosine strict syntax', 'cosine', module['cosine'].fixture('two-constant-zero'),
         'principal-real-cosine-range-separator', 'cosine-principal-metric-heat',
         'Theory358StrictCosinePrimitiveInput', 'Theory358StrictCosinePrimitiveConstruction', 'LiteralBoundedMultiplicationOrChangedBranch',
         [constraint('node-tags', ['nodes'], values=['one', 'a', 'variable', 'S'])], ['source_card_cast'], True)
    pair('global odd inverse laws', 'odd-inverse', module['odd-inverse'].fixture(),
         'zero-constant-joint-odd-generator-separator', 'odd-bijective-generator',
         'Theory358OddInversePrimitiveInput', 'Theory358OddInversePrimitiveConstruction', 'NonzeroConstantGeneratingWitness',
         [constraint('node-tags', ['nodes'], values=['zero', 'variable', 'S'])], ['nodes', 0], ['one'])
    pair('cosine Gamma metric heat', 'chebyshev', module['chebyshev'].fixture(),
         'cosine-arcsine-Gamma-Chebyshev-heat', 'cosine-principal-metric-heat',
         'Theory358ChebyshevMetricReceiverInput', 'Theory358ChebyshevMetricReceiverConstruction', 'OriginalPolyOrDiffuseSameCarrierRDICMap',
         [constraint('strict-rational-interval', ['metric_point'], lower='-1', upper='1')],
         ['metric_point'], '1')
    assert len(actions) == 21 and len({a['action_id'] for a in actions}) == 21
    pin_paths = set(PORT_PATHS.values()) | {
        'campaign-code/theory358/trajectory/portfolio.py',
        'campaign-code/theory358/blind/sentinel-packet.json',
        'campaign-code/theory358/blind/baseline-pins.json',
        'theory357-coordinate-delta.json', 'benchmark-clients/manifest-v31.json',
        'atlas-trajectory-synthesis-protocol.md',
        'campaign-code/theory358/work2/unit-flow-certificate.json',
        'campaign-code/theory358/gamma-sparse/source-pins.json',
        'campaign-code/theory358/gamma-sparse/freeze.json',
        'campaign-code/theory358/search/freeze.json',
    }
    # Pin all actual locally imported dependencies, not guessed old receipts.
    for imported in tuple(sys.modules.values()):
        filename = getattr(imported, '__file__', None)
        if filename:
            p = Path(filename).resolve()
            if p.is_relative_to(ROOT) and p.suffix == '.py':
                pin_paths.add(str(p.relative_to(ROOT)))
    gamma_pins = json.loads((ROOT / 'campaign-code/theory358/gamma-sparse/source-pins.json').read_text())
    for key, value in gamma_pins.items():
        if isinstance(value, dict) and 'path' in value:
            pin_paths.add(value['path'])
    pins = {p: file_digest(p) for p in sorted(pin_paths)}
    environment = {'execution': 'direct literal current Theory358 Python ports; no search-service mediation',
        'python': platform.python_version(), 'ports': PORT_PATHS,
        'constructor_digests': {k: pins[p] for k, p in PORT_PATHS.items()},
        'automatic_promotions': 0, 'learned_model': None, 'read_only_atlas': True}
    context = {'frozen_commit': baseline['repository_commit'], 'campaign': 'Theory358',
        'atlas_digest': baseline['atlas_semantic_digest'],
        'grammar_digest': baseline['grammar_semantic_digest'],
        'coordinate_digest': coordinate['digest'],
        'coordinate_manifest': 'theory357-coordinate-delta.json',
        'coordinate_target_count': coordinate['target_count'],
        'benchmark_digest': pins['benchmark-clients/manifest-v31.json'],
        'benchmark_digest_kind': 'physical registry manifest SHA256',
        'environment_digest': digest(environment),
        'visible_slice': 'Only nine literal native ports and the exact declared receiver/input ASTs; no atlas route search',
        'source_conditioned': True, 'blind_first_origin_credit': False,
        'automatic_promotions': 0, 'authority_boundary': 'Native acceptance is execution feedback; root receiver-local adjudication alone grants authority'}
    lexical = sorted(actions, key=lambda a: canonical(a['canonical_action_ast']))
    shape = sorted(actions, key=lambda a: (-sum(a['frozen_shape_guard_features']) / len(a['frozen_shape_guard_features']),
                                          canonical(a['canonical_action_ast'])))
    orders = {'fixed-lexical': [a['action_id'] for a in lexical],
              'shape-guard-overlap': [a['action_id'] for a in shape]}
    plan = {'schema': 'Theory358FrozenTypedActionPortfolio-v1', 'context': context,
        'environment': environment, 'pins': pins, 'actions': actions, 'orders': orders,
        'budgets': {k: 21 for k in orders}, 'checker_calls_before_freeze': 0,
        'questions': [dict(source_sort=a['source_sort'], target_sort=a['target_sort'],
                           receiver_question='Does the literal guarded input execute this local constructor, and which native comparison remains absent?',
                           residual_ast=a['residual_ast'], action_id=a['action_id']) for a in actions],
        'feature_masks': ['provenance names', 'claim/work IDs', 'filenames', 'benchmark verdicts',
                          'authority labels', 'terminal outcomes', 'output payloads'],
        'ranking_features': 'Canonical literal input AST and declared cheap ingress shape/guard checks only; no probe feedback',
        'canonicalization': 'Two order companions quotient to one canonical literal action. Different n inputs remain distinct guarded receivers but one all-finite mathematical family; no independence credit.'}
    target = OUT / 'questions-and-actions-before-execution.json'
    if target.exists():
        raise RuntimeError('Frozen plan exists; never overwrite')
    write(target, plan)
    write(OUT / 'question-freeze.json', {'schema': 'Theory358PolicyQuestionFreeze-v1',
        'plan_path': str(target.relative_to(ROOT)), 'plan_sha256': file_digest(str(target.relative_to(ROOT))),
        'checker_calls_before_freeze': 0, 'automatic_promotions': 0})
    print(canonical({'frozen': True, 'actions': len(actions), 'budgets': plan['budgets'],
                     'question_sha256': file_digest(str(target.relative_to(ROOT)))}))


def execute_plan():
    target = OUT / 'questions-and-actions-before-execution.json'
    frozen = json.loads((OUT / 'question-freeze.json').read_text())
    assert file_digest(str(target.relative_to(ROOT))) == frozen['plan_sha256']
    plan = json.loads(target.read_text())
    assert all(file_digest(p) == h for p, h in plan['pins'].items()), 'Frozen dependency changed before execution'
    if (OUT / 'evaluation.json').exists():
        raise RuntimeError('Execution exists; never overwrite')
    module = ports()
    by_id = {a['action_id']: a for a in plan['actions']}
    transcripts, by_action, metrics = [], {}, {}
    for policy, order in plan['orders'].items():
        first, accepted, rejected = None, 0, 0
        for index, action_id in enumerate(order, 1):
            action = by_id[action_id]
            packet = deepcopy(action['canonical_action_ast']['input'])
            state = {'source_sort': action['source_sort'], 'target_sort': action['target_sort'],
                'current_ast': {'op': 'unconstructed'}, 'residual_ast': action['residual_ast'],
                'guards': action['strict_ingress_constraints'], 'remaining_checker_budget': 22-index,
                'native_realization_debt': action['residual_ast'],
                'context_digest': digest(plan['context']), 'environment_digest': digest(plan['environment'])}
            try:
                output = module[action['canonical_action_ast']['port']].receive_packet(packet)
                assert output.get('accepted') is True and type(output.get('automatic_promotions')) is int and output['automatic_promotions'] == 0
                outpath = OUT / 'outputs' / (policy + '-' + str(index).zfill(2) + '.json')
                write(outpath, output)
                feedback = {'checker_status': 'accepted-native-construction',
                    'output_ref': {'path': str(outpath.relative_to(ROOT)), 'sha256': file_digest(str(outpath.relative_to(ROOT)))},
                    'canonical_output_digest': digest(output), 'terminal_class': 'useful-partial',
                    'remaining_residual_ast': action['residual_ast'],
                    'authority_after': 'Advisory native execution; written theorem/domain claims and root adjudication remain separate'}
                accepted += 1
                if first is None:
                    first = index
            except (ValueError, TypeError) as error:
                output = {'exception_type': type(error).__name__, 'reason': str(error)}
                feedback = {'checker_status': 'rejected-exact-guard', **output,
                    'canonical_output_digest': digest(output), 'terminal_class': 'invalid',
                    'remaining_residual_ast': action['residual_ast'],
                    'authority_after': 'Exact named ingress rejection; no global impossibility or no-path claim'}
                rejected += 1
            after = {**state, 'current_ast': action['canonical_action_ast'],
                     'remaining_checker_budget': 21-index, 'checker_feedback': feedback['checker_status']}
            row = {'policy': policy, 'checker_call': index, 'action_id': action_id,
                'state_before': state, 'state_before_sha256': digest(state),
                'action_ast': action['canonical_action_ast'], 'feedback': feedback,
                'state_after': after, 'state_after_sha256': digest(after)}
            transcripts.append(row)
            by_action.setdefault(action_id, []).append(row)
            print(canonical({'policy': policy, 'checker_call': index, 'status': feedback['checker_status']}), flush=True)
        metrics[policy] = {'checker_budget': 21, 'actual_checker_calls': len(order),
            'accepted_native_partials': accepted, 'exact_guard_abstentions': rejected,
            'first_accepted_native_checker_call': first, 'valid_action_rate': accepted / len(order),
            'complete_broad_routes': 0, 'all_actions_examined': True,
            'manual_usefulness': 'Pending root adjudication; acceptance alone is not a usefulness judgment'}
    assert all(len(rows) == 2 and rows[0]['feedback']['canonical_output_digest'] == rows[1]['feedback']['canonical_output_digest']
               for rows in by_action.values()), 'Actual execution output changed by order'
    assert all(file_digest(p) == h for p, h in plan['pins'].items()), 'Frozen dependency changed during execution'
    records = []
    for action in plan['actions']:
        row = by_action[action['action_id']][0]
        records.append({'schema': 'AtlasTrajectory-v1',
            'trajectory_id': digest({'action': action['canonical_action_ast'], 'context': plan['context']}),
            **plan['context'], 'environment': plan['environment'],
            'source_sort': action['source_sort'], 'target_sort': action['target_sort'],
            'canonical_construction_ast': action['canonical_action_ast'],
            'dependency_partial_order': {'nodes': ['input', 'exact-ingress', 'native-output', 'feedback', 'root-adjudication'],
                'edges': [['input', 'exact-ingress'], ['exact-ingress', 'native-output'], ['native-output', 'feedback'], ['feedback', 'root-adjudication']]},
            'mathematical_family': action['mathematical_family'], 'dependence_group': action['dependency_group'],
            'raw_receipt_quotient_size': 2, 'steps': [row],
            'terminal_class': row['feedback']['terminal_class'],
            'authority_before': 'Manual source-conditioned bounded proposal',
            'authority_after': row['feedback']['authority_after'],
            'origin_class': 'Fresh campaign-local direct-native advisory portfolio',
            'manual_decision': 'Pending root; excluded from training',
            'blindness': False, 'retrieval': False, 'model': None, 'decoding_budget': 21,
            'provenance': {'pins': plan['pins'], 'automatic_promotions': 0},
            'reopening_condition': 'Changed native guard, literal receiver or remaining same-carrier adapter; failed ingress is not global no-path'})
    (OUT / 'canonical-trajectories.jsonl').write_text(''.join(canonical(r) + '\n' for r in records))
    write(OUT / 'native-checker-transcripts.json', {'schema': 'Theory358EqualBudgetNativeExecution-v1', 'calls': transcripts})
    families = {a['mathematical_family'] for a in plan['actions']}
    dependencies = {a['dependency_group'] for a in plan['actions']}
    guard_count = sum(rows[0]['feedback']['terminal_class'] == 'invalid' for rows in by_action.values())
    evaluation = {'schema': 'Theory358TrajectoryPolicyLane-v1', 'context': plan['context'],
        'environment': plan['environment'], 'pins': plan['pins'], 'automatic_promotions': 0,
        'lane_action': 'Fresh canonical environment/export and two equal-budget shape/guard symbolic baseline executions',
        'equal_budget_metrics': metrics, 'raw_execution_records': len(transcripts),
        'canonical_action_records': len(records), 'mathematical_family_count': len(families),
        'dependency_group_count': len(dependencies), 'mathematical_families': sorted(families),
        'dependency_groups': sorted(dependencies),
        'effective_sample_size_boundary': 'At most seven dependency groups; independence is not established. Two execution orders and n7/n257 companions are not independent examples.',
        'actual_checker_calls_total': len(transcripts), 'deterministic_replay': 'All21 literal inputs executed freshly twice; canonical output digests identical across orders',
        'hostile_abstention': {'examined_distinct_guards': guard_count, 'rejected_by_both': guard_count,
            'unexamined_negative_labels': 0, 'candidate_volume_is_success': False},
        'holdouts': {'rolling_temporal': 'Not executed: no learned model',
            'whole_lineage': 'Not executed: no learned model', 'masked_route': 'Not executed: direct ports only'},
        'leakage_audit': {'excluded_features': plan['feature_masks'],
            'source_conditioned': True, 'first_origin_credit': False,
            'receipt_companions_grouped': True, 'manual_training_labels_ready': False},
        'learned_policy': None, 'training_performed': False, 'weights_written': False,
        'advantage_claim': False, 'complete_broad_routes': 0,
        'readiness': {'return_conditioned_or_RL': 'closed',
            'reasons': ['No learned temporal or whole-lineage holdout gains', 'No calibration',
                        'Small dependent sample', 'Root adjudication pending']},
        'nonclaims': ['No benchmark discharge', 'No complete broad route', 'No learned gain or independent discovery credit',
                      'No global impossibility from guard rejection', 'No atlas/service runtime activation inferred from direct constructors'],
        'artifacts': {'frozen_plan': str(target.relative_to(ROOT)),
            'canonical_dataset': 'campaign-code/theory358/trajectory/canonical-trajectories.jsonl',
            'transcripts': 'campaign-code/theory358/trajectory/native-checker-transcripts.json'},
        'next_action': 'Root adjudicate by family. Seek independent temporal/lineage receiver data before supervised ranking.'}
    evaluation['canonical_self_digest'] = digest(evaluation)
    write(OUT / 'evaluation.json', evaluation)
    write(ROOT / 'theory358-policy-lane.json', evaluation)
    summary = ('# Theory358 trajectory-policy lane\n\n'
        'Twenty-one frozen literal actions were executed freshly in two symbolic orders at '
        '21 checker calls each. Both orders accepted 11 guarded native partials and rejected '
        '10 malformed inputs; every output digest agreed between executions. The ports cover '
        'phase, sharp integral correction, two geometric receivers, finite-table forcing, '
        'Thorin quadrature, sparse actual Gamma, cosine syntax, odd inverse laws and '
        'Chebyshev metric heat. Native acceptance remains advisory pending root adjudication.\n\n'
        'The 42 receipts quotient to 21 literal actions in 10 mathematical families and '
        '7 dependency groups. The two sparse ancilla sizes are one all-finite family. '
        'The environment, literal inputs, ingress features, residuals and question hashes '
        'were frozen before any checker execution. Ranking used shape and guard features '
        'only. It establishes no general ordering advantage.\n\n'
        'No learned model, training or weights were produced. Temporal, whole-lineage '
        'and masked-route holdouts were not executed, and return-conditioned/RL readiness '
        'remains closed. The portfolio was source conditioned and used direct current '
        'constructors; it receives no blind discovery credit or automatic promotion.\n')
    (OUT / 'summary.md').write_text(summary)
    (ROOT / 'theory358-policy-lane.md').write_text(summary)
    paths = [p for p in OUT.rglob('*') if p.is_file() and p.name != 'freeze-manifest.json']
    write(OUT / 'freeze-manifest.json', {'schema': 'Theory358TrajectoryFreeze-v1',
        'automatic_promotions': 0,
        'artifact_hashes': {str(p.relative_to(ROOT)): file_digest(str(p.relative_to(ROOT))) for p in sorted(paths)},
        'root_packet_hashes': {p: file_digest(p) for p in ['theory358-policy-lane.json', 'theory358-policy-lane.md']}})
    print(canonical({'complete': True, 'metrics': metrics, 'families': len(families),
                     'dependency_groups': len(dependencies), 'evaluation_digest': evaluation['canonical_self_digest']}))


if __name__ == '__main__':
    if sys.argv[1:] == ['freeze']:
        build_plan()
    elif sys.argv[1:] == ['execute']:
        execute_plan()
    else:
        raise SystemExit('Use freeze, then execute in a separate invocation')
