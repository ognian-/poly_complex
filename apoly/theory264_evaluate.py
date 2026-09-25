"""Compute the twelve supplied Theory264 probes; main adjudication is pending.

No file is written by this program. Emit a named JSON artifact to stdout and
install it with the repository's file-edit mechanism. V1 questions and key
remain unchanged; execution requires the explicit post-question V2 freeze.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def file_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(name):
    return json.loads((ROOT / name).read_text())


def canonical_sha(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def encoded(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {key: encoded(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [encoded(item) for item in value]
    return value


def matrix_rank(values):
    a = [list(map(Q, row)) for row in values]
    if not a:
        return 0
    pivot = 0
    for column in range(len(a[0])):
        found = next((i for i in range(pivot, len(a)) if a[i][column]), None)
        if found is None:
            continue
        a[pivot], a[found] = a[found], a[pivot]
        scale = a[pivot][column]
        a[pivot] = [x / scale for x in a[pivot]]
        for i in range(len(a)):
            if i != pivot:
                multiple = a[i][column]
                a[i] = [x - multiple*y for x, y in zip(a[i], a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def independent_covariance(p, features):
    """Different formula from receiver: second raw moment minus mean outer product."""
    d = len(features[0])
    mean = [sum(weight * row[i] for weight, row in zip(p, features)) for i in range(d)]
    cov = [[sum(weight * row[i] * row[j] for weight, row in zip(p, features))
            - mean[i] * mean[j] for j in range(d)] for i in range(d)]
    return mean, cov


def reconstruct_fisher(question):
    values = {row['id']: row['value'] for row in question['given']}
    m, s = (values[name] for name in question['names'])
    masses = [Q(v) for v in m['masses']]
    assert all(v > 0 for v in masses)
    p = [v / sum(masses) for v in masses]
    features = [[Q(v) for v in row] for row in m['features']]
    groups = {}
    for i, label in enumerate(s['labels']):
        groups.setdefault((type(label).__name__, label), []).append(i)
    block_p, block_features, fibres = [], [], []
    for (_, label), indices in groups.items():
        mass = sum(p[i] for i in indices)
        conditional = [p[i] / mass for i in indices]
        mean, covariance = independent_covariance(conditional, [features[i] for i in indices])
        block_p.append(mass)
        block_features.append(mean)
        fibres.append({'label': label, 'indices': indices, 'probability': mass,
                       'conditional_probabilities': conditional, 'conditional_covariance': covariance})
    mean, full = independent_covariance(p, features)
    _, coarse = independent_covariance(block_p, block_features)
    loss = [[a - b for a, b in zip(arow, brow)] for arow, brow in zip(full, coarse)]
    return encoded({'mean': mean, 'full': full, 'coarse': coarse, 'loss': loss,
                    'ranks': [matrix_rank(full), matrix_rank(coarse), matrix_rank(loss)],
                    'information_preserved': all(not v for row in loss for v in row), 'fibres': fibres})


def trace_reduce(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return stack


def reconstruct_three_move_trace(source, moves):
    """Handwritten checking slice for the two positive questions, not a new full kernel.

    Only ordinary IDs3,11 and stable ID15 are needed. The evaluator author
    also authored the AC receiver, so this remains disclosed self-review.
    """
    state = [list(word) for word in source]
    states = [[list(word) for word in state]]
    for move in moves:
        if move == 3:
            state[0] = trace_reduce(state[0] + [-a for a in reversed(state[1])])
        elif move == 11:
            state[1] = trace_reduce([-1] + state[1] + [1])
        elif move == 15:
            assert len(state[0]) == 1 and state[0][0] > 0
            generator = state[0][0]
            assert all(abs(a) != generator for word in state[1:] for a in word)
            state = [[a - (1 if a > 0 else -1) if abs(a) > generator else a for a in word]
                     for word in state[1:]]
        else:
            raise ValueError('checking slice has no other move producer')
        states.append([list(word) for word in state])
    return states


def execute(freeze_name='theory264-search-freeze-v2.json'):
    original = load('theory264-search-freeze.json')
    freeze = load(freeze_name)
    questions = load('theory264-independent-questions.json')
    key = load('theory264-independent-key.json')
    original_sha = file_sha(ROOT / 'theory264-search-freeze.json')
    if questions['strategy_freeze_sha256'] != original_sha or key['strategy_freeze_sha256'] != original_sha:
        raise ValueError('original strategy/question/key binding changed')
    if freeze['original_freeze']['sha256'] != original_sha:
        raise ValueError('execution freeze does not extend this original freeze')
    if freeze['question_sha256'] != file_sha(ROOT / 'theory264-independent-questions.json'):
        raise ValueError('post-question freeze question digest changed')
    if freeze['key_sha256'] != file_sha(ROOT / 'theory264-independent-key.json'):
        raise ValueError('post-question freeze key digest changed')
    mismatches = [{'path': path, 'expected': sha, 'actual': file_sha(ROOT / path)}
                  for path, sha in freeze['pins'].items() if file_sha(ROOT / path) != sha]
    if mismatches:
        raise ValueError('execution freeze mismatch: ' + json.dumps(mismatches))
    # Import target only after pins are authenticated.
    from theory264_search import engine, resolve_statistic
    rows = []
    for q in questions['questions']:
        row = {'id': q['id'], 'family': q['family'], 'execution_mode': q['execution'],
               'resolution': None, 'execution': None, 'execution_error': None}
        try:
            e = engine(q['given'])
            mode = q['execution']
            if mode != 'search':
                row['resolution'] = resolve_statistic(e, q['resolution_measure'])
            run_native = mode in ('search', 'resolve-and-explicit-search')
            if mode == 'resolve-then-search':
                resolution = row['resolution']
                run_native = resolution['status'] == 'resolved-input' and resolution['choices'] == [q['names'][1]]
                if not run_native:
                    row['binding_stop'] = 'unique resolver output did not equal the explicitly supplied coinput'
            if run_native:
                row['execution'] = e.search(e.bind(q['interface'], q['names']),
                    reviewer='Theory264 computation only; main review pending', evidence='supplied instance ' + q['id'],
                    checker_budget=q['checker_budget'])
        except Exception as exc:
            # Implementation escapes are recorded as failures, not mathematical obstructions.
            row['execution_error'] = {'type': type(exc).__name__, 'message': str(exc)}
        row['status'] = (row['execution']['status'] if row['execution'] else
                         row['resolution']['status'] if row['resolution'] else 'execution-error')
        rows.append(row)
    changed_pins = {path: {'v1': sha, 'execution': freeze['pins'].get(path)}
                    for path, sha in original['pins'].items() if freeze['pins'].get(path) != sha}
    return {'schema': 'Theory264IndependentRuns-v1', 'results': rows,
            'original_freeze_sha256': original_sha,
            'execution_freeze': {'path': freeze_name, 'sha256': file_sha(ROOT / freeze_name)},
            'post_question_changes': changed_pins,
            'questions_sha256': file_sha(ROOT / 'theory264-independent-questions.json'),
            'key_sha256': file_sha(ROOT / 'theory264-independent-key.json'),
            'evaluator_sha256': file_sha(Path(__file__)),
            'scope': 'computational evaluation under disclosed post-question guard patch; not unchanged-code blind evaluation',
            'AC_cap_scope': 'native default path cap2000 is conservative against official100000; word cap10000 and work5000000 agree; these short probes are within both scopes',
            'main_adjudication_pending': True, 'automatic_promotions': 0}


def compare(runs):
    questions = {q['id']: q for q in load('theory264-independent-questions.json')['questions']}
    answers = {q['id']: q for q in load('theory264-independent-key.json')['answers']}
    decisions = []
    for row in runs['results']:
        q = questions[row['id']]
        execution = row['execution']
        output = execution.get('result') if execution else None
        checks = []
        proofs = []
        def add(name, passed, observed=None):
            checks.append({'check': name, 'passed': bool(passed), 'observed': observed})
        add('no implementation exception', row['execution_error'] is None, row['execution_error'])
        add('native call cap', not execution or execution['checker_calls'] <= q['checker_budget'])
        add('zero automatic promotions', not execution or execution['automatic_promotions'] == 0)
        if execution and execution.get('certificate'):
            certificate = execution['certificate']
            add('exact occurrence bindings', list(certificate['input_bindings']) == q['names'], list(certificate['input_bindings']))
            add('bound goal expression', certificate['expression'] in execution['goal']['alternatives'])
        for expected in answers[row['id']]['checks']:
            kind = expected['kind']
            try:
                if kind == 'independent_reconstruction':
                    proofs.append({'argument': expected['method'], 'requires_main_mathematical_adjudication': True})
                elif kind == 'resolver':
                    result = row['resolution'] or {}
                    actual = result.get('choices')
                    choices = expected['choices']
                    if expected.get('order_irrelevant'):
                        actual, choices = sorted(actual or []), sorted(choices)
                    add('resolver choices', actual == choices, actual)
                    if 'rejected_ids' in expected:
                        add('resolver rejected occurrences', sorted(r['id'] for r in result.get('rejected', [])) == sorted(expected['rejected_ids']))
                    if expected.get('expected_ambiguity'):
                        add('explicit ambiguity retained', result.get('status') == 'ambiguous-input')
                elif kind == 'no_native_call':
                    add('no inferred native construction', execution is None)
                elif kind == 'guard_rejection':
                    terminal = execution['events'][-1]['result'] if execution and execution['events'] else {}
                    reason = terminal.get('value', {}).get('reason', '')
                    add('native guard rejection', terminal.get('status') == 'rejected' and not execution.get('certificate'), reason)
                    add('load-bearing guard reason', expected['reason_contains'] in reason, reason)
                elif kind == 'fisher_exact':
                    rebuilt = reconstruct_fisher(q)
                    for name in ('full', 'coarse', 'loss', 'mean'):
                        add('independent ' + name, rebuilt[name] == expected[name] == output[name], rebuilt[name])
                    actual_ranks = [output['full_rank'], output['coarse_rank'], output['loss_rank']]
                    add('independent ranks', rebuilt['ranks'] == expected['ranks'] == actual_ranks, actual_ranks)
                    add('information-loss guard', rebuilt['information_preserved'] == expected['information_preserved'] == output['full_information_preserved'])
                elif kind == 'conditional_probability_check':
                    rebuilt = reconstruct_fisher(q)['fibres']
                    for i, fibre in enumerate(expected['fibres']):
                        for name, wanted in fibre.items():
                            add('conditional ' + str(i) + '/' + name, rebuilt[i][name] == wanted == output['fibres'][i][name])
                elif kind == 'typed_fibres':
                    add('typed fibre indices', [f['indices'] for f in output['fibres']] == expected['indices'])
                    actual = [(type(f['label']).__name__, f['label']) for f in output['fibres']]
                    wanted = [(type(label).__name__, label) for label in expected['labels']]
                    add('typed labels not merged', actual == wanted, actual)
                elif kind == 'atomic_trace':
                    source = q['given'][0]['value']
                    trace = reconstruct_three_move_trace(source['source'], source['moves'])
                    add('literal atomic trace', trace == expected['states'], trace)
                    costs = [sum(map(len, state)) for state in trace]
                    derived = {'atomic_length': len(trace) - 1, 'peak_total_length': max(costs), 'work': sum(costs)}
                    for name, value in derived.items():
                        add('expanded ' + name, value == expected[name] == output[name], value)
                    for name in ('source', 'moves', 'target', 'spec'):
                        add('certificate ' + name, output[name] == source[name])
                    add('history digest', output['states_digest'] == canonical_sha(trace))
                elif kind == 'plane_scheme_transport':
                    for name, wanted in expected.items():
                        if name != 'kind':
                            add('plane ' + name, output[name] == wanted, output[name])
                    exponent = q['given'][0]['value']['unit_exponent']
                    add('signed finite-flat push coefficient', output['push_of_pulled_boundary'] == 64 * exponent)
                    add('bridge multiplicity restores degree', 4 * output['new_exceptional_multiplicity'] == output['generic_degree'])
                elif kind == 'all_zero_polynomial_residuals':
                    for name in expected['fields']:
                        value = output[name]
                        add('exact residual ' + name, all(not v for v in value.values()) if isinstance(value, dict) else not value)
                else:
                    add('known comparison kind', False, kind)
            except Exception as exc:
                add('comparison exception in ' + kind, False, {'type': type(exc).__name__, 'message': str(exc)})
        decisions.append({'id': row['id'], 'status': row['status'], 'checks': checks,
                          'all_computational_checks_pass': all(c['passed'] for c in checks),
                          'proof_obligations_for_main': proofs, 'main_adjudication_pending': True})
    return {'schema': 'Theory264CheckOnlyComparison-v1', 'decisions': decisions,
            'all_computational_checks_pass': all(d['all_computational_checks_pass'] for d in decisions),
            'discrepancies': [{'id': d['id'], 'failed': [c for c in d['checks'] if not c['passed']]}
                              for d in decisions if not d['all_computational_checks_pass']],
            'status_counts': dict(Counter(d['status'] for d in decisions)),
            'authority': 'computation and explicit guard checks, not final mathematical adjudication',
            'main_adjudication_pending': True, 'automatic_promotions': 0}


def artifacts(freeze_name='theory264-search-freeze-v2.json'):
    runs = execute(freeze_name)
    checks = compare(runs)
    questions = load('theory264-independent-questions.json')
    trajectories = {'schema': 'Theory264PendingPolicyTrajectories-v1', 'trajectories': [],
                    'main_adjudication_pending': True, 'automatic_promotions': 0}
    for row in runs['results']:
        execution = row['execution'] or {}
        trajectories['trajectories'].append({'question': row['id'], 'family': row['family'],
            'resolver': row['resolution'], 'goal': execution.get('goal'), 'events': execution.get('events', []),
            'status': row['status'], 'checker_calls': execution.get('checker_calls', 0),
            'partial_constructions': execution.get('partial_constructions', {}),
            'question_sha256': runs['questions_sha256'], 'execution_freeze': runs['execution_freeze'],
            'main_adjudication_pending': True, 'automatic_promotions': 0})
    readiness = {'schema': 'Theory264PendingPolicyReadiness-v1', 'questions': len(runs['results']),
        'correlation_groups': questions['exposure']['correlation_groups'],
        'effective_independent_samples': 'not estimated; four correlated groups, not twelve independent families',
        'temporal_holdout': 'questions after V1 strategy freeze, but guard-only V2 patch after questions; disclosed exposure, not unchanged-code heldout evaluation',
        'whole_lineage_holdout': False, 'source_exposure': questions['exposure'],
        'checker_budget_cap': 1, 'resolver_native_cost': 0,
        'total_native_calls': sum((r['execution'] or {}).get('checker_calls', 0) for r in runs['results']),
        'native_calls_by_question': {r['id']: (r['execution'] or {}).get('checker_calls', 0) for r in runs['results']},
        'hostile_or_abstention_outcomes': {r['id']: r['status'] for r in runs['results'] if r['status'] != 'constructed'},
        'useful_partial_constructions': 'resolver candidates/guard debt and explicit native event traces retained; no credit before main review',
        'equal_checker_budget_comparison': 'one-cap supplied-input conformance; no competing ranking arm here; AC search arms are in their separate receipt',
        'leakage_audit': 'source/old test exposure, AC implementer authorship, correlated mathematical families and post-question guard patch all disclosed',
        'AC_training_conformance_scope': 'all848 known training paths fit the local2000 path cap; this does not identify native defaults with the official100000 cap',
        'model_training': False, 'trained_models': 0, 'RL_ready': False, 'weights_written': False,
        'readiness_reason': 'too few independent families; final main adjudication still pending',
        'reopening': ['main receiver-local adjudication', 'new whole-lineage tasks', 'temporal split with unchanged code and logged checker costs'],
        'main_adjudication_pending': True, 'automatic_promotions': 0}
    summary = {'all_computational_checks_pass': checks['all_computational_checks_pass'],
               'status_counts': checks['status_counts'], 'discrepancies': checks['discrepancies'],
               'total_native_calls': readiness['total_native_calls'], 'main_adjudication_pending': True}
    return {'runs': runs, 'checks': checks, 'trajectories': trajectories, 'readiness': readiness, 'summary': summary}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', default='theory264-search-freeze-v2.json')
    parser.add_argument('--artifact', choices=('runs', 'checks', 'trajectories', 'readiness', 'summary', 'all'), default='summary')
    args = parser.parse_args()
    data = artifacts(args.freeze)
    print(json.dumps(encoded(data if args.artifact == 'all' else data[args.artifact]), sort_keys=True, separators=(',', ':')))
