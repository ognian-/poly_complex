"""Frozen raw requests -> disclosed canonical questions -> actual SearchEngine."""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import platform

from theory258_constructors import GuardError
from theory261_search import digest
from theory265_search_experiment import compact_execution, restore_plan
from theory266_search import engine, implementation_pins, transferred, compile_ac

ROOT = Path(__file__).resolve().parents[1]
BASELINE = '7f8af1f48d5d5d54c1e6497b3935e9834229eb29'
QUESTION_PINS = {
    'theory266-hodge-independent-review.json': '59ea027571a7868bf5ed0c650c18ed02f569de28b198140aa29ff304a1358427',
    'theory266-independent-native-freeze.json': '0a5849c65508da6e06ca81c46558d2b22c55c9b4d27832f6f0daaa46c5934558',
    'theory266-search-main-freeze.json': 'd139104376333fc06af7991595b73dd6f2f648d2e792f9df627ed6bf6cc6eb0c',
}
PLANNING = {'max_steps': 4, 'max_nodes': 16, 'max_candidates': 4}


def load(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    p = Path(path)
    return hashlib.sha256((p if p.is_absolute() else ROOT / p).read_bytes()).hexdigest()


def verify_pins(pins):
    for path, expected in pins.items():
        if sha(path) != expected:
            raise ValueError('frozen dependency changed: ' + path)


def given(name, kind, value):
    return {'id': name, 'type': kind, 'value': deepcopy(value)}


def requests():
    """Explicit curator translation from declared operation, never prose inference."""
    rows = []
    hodge = load('theory266-hodge-independent-review.json')
    for req in hodge['frozen_requests']:
        retraction = req['producer'] == 'polarized_retraction'
        kind = 'PolarizedRetractionInput' if retraction else 'NamedJoinInput'
        prefix = 'Construct the polarized retraction ' if retraction else 'Construct the named resolved join '
        rows.append({'id': req['id'], 'family_id': 'polarized-linear-splitting' if retraction else 'named-resolved-join',
                     'origin': 'independent-frozen-request', 'original_request': req, 'original_question': None,
                     'canonical_question': prefix + req['id'], 'given': [given(req['id'], kind, req['arguments'])],
                     'checker_budget': 1})
    packet = load('theory266-independent-native-freeze.json')
    opmap = {'tower_check': ('GrowingSolidTowerInput', 'Check the growing solid tower ', 'growing-solid-polynomial'),
             'nilpotent_inverse_check': ('SolidNilpotentInput', 'Check the solid nilpotent pilot ', 'nilpotent-completed-tail'),
             'DenominatorArray': ('GrowingDenominatorInput', 'Classify the growing denominator family ', 'denominator-quantifiers')}
    for req in packet['solid_requests']:
        kind, prefix, family = opmap[req['native_operation']]
        rows.append({'id': req['id'], 'family_id': family, 'origin': 'independent-frozen-request',
                     'original_request': req, 'original_question': req['question'],
                     'canonical_question': prefix + req['id'], 'given': [given(req['id'], kind, req['payload'])],
                     'checker_budget': 1})
    for req in packet['ac_requests']:
        value = {'source': req['source'], 'native_budget': req['native_budget'],
                 'acquisition_limits': packet['shared_ac_acquisition_limits'],
                 'native_limits': packet['shared_ac_limits']}
        rows.append({'id': req['id'], 'family_id': 'raw-unique-occurrence-acquisition',
                     'origin': 'independent-frozen-request', 'original_request': req, 'original_question': req['question'],
                     'canonical_question': 'Acquire and compile the raw AC presentation ' + req['id'],
                     'given': [given(req['id'], 'ACRawAcquisitionInput', value)], 'checker_budget': 2})
    packet = load('theory266-search-main-freeze.json')
    for req in packet['requests']:
        objects = [given('pairing', 'PolarizedRetractionInput', packet['pairing_input'])]
        if not req.get('omit_detector_operand'):
            objects.append(given('detector', 'SourceCoinvariantDetector',
                                 {k: req[k] for k in ('source_detector', 'source_vector')}))
        rows.append({'id': req['id'], 'family_id': 'polarized-linear-splitting',
                     'origin': 'main-authored-post-independent-freeze', 'original_request': req,
                     'original_question': req['question'], 'canonical_question': 'Transfer the detector pairing with detector',
                     'given': objects, 'checker_budget': req['checker_budget']})
    return rows


def execute(req):
    runner = engine(deepcopy(req['given']))
    original_translation = runner.translate(req['original_question']) if req['original_question'] is not None else None
    translation = runner.translate(req['canonical_question'])
    ex = None
    if translation['status'] == 'bound':
        ex = runner.search(translation['goal'], reviewer='Theory266 disclosed native execution; main adjudication retained',
                           evidence='Frozen/requested literal operands ' + req['id'],
                           checker_budget=req['checker_budget'], **PLANNING)
    return {**deepcopy(req), 'original_translation': original_translation, 'translation': translation,
            'translation_disclosure': 'Manual canonical question selected from the frozen declared producer and explicit object IDs; no general natural-language understanding or inferred payloads.',
            'execution': ex, 'status': ex['status'] if ex else translation['status'],
            'checker_calls': ex['checker_calls'] if ex else 0}


def check_row(row):
    ident, ex = row['id'], row['execution']
    value = ex['result'] if ex else None
    events = ex['events'] if ex else []
    checks = []
    def check(label, condition):
        checks.append({'check': label, 'passed': bool(condition)})
    original = row['original_request']
    if 'expected' in original and type(original['expected']) is dict:
        key = original['expected']
        check('independent frozen accept/refuse outcome', row['status'] == ('constructed' if key['accept'] else 'no-certificate'))
        if key['accept']:
            for field, expected in key.items():
                if field != 'accept':
                    check('exact frozen field ' + field, value is not None and value[field] == expected)
        else:
            check('exact intended native guard', bool(events) and key['reason_contains'] in events[-1]['result']['value']['reason'])
    elif ident in ('solid-stage-13', 'solid-tail-33', 'solid-row-denominator'):
        check('native finite request constructed', row['status'] == 'constructed')
        if ident == 'solid-stage-13':
            check('all-index authority not fabricated', value and not value['finite_prefix_proves_infinite_comparison'])
        if ident == 'solid-row-denominator':
            check('correct denominator quantifiers', value and value['membership'] == {'X_global_bound': False, 'Y_bound_per_degree': False, 'Z_unrestricted': True})
            check('frozen exponent17 falsifier', value and any(f['claimed_global_exponent'] == 17 and f['coordinate'] == [19, 0] for f in value['falsifiers']))
    elif ident in ('solid-overflow-stage', 'solid-boolean-stage', 'ac-boolean-letter'):
        check('typed native rejection', row['status'] == 'no-certificate' and events[-1]['result']['status'] == 'rejected')
    elif ident in ('ac-row-swap', 'ac-inverted-helper'):
        check('two actual checked nodes', row['status'] == 'constructed' and [e['step']['rule'] for e in events] == ['ac-acquire-witness', 'ac-compile-acquired'])
        if value:
            check('native empty target', value['certificate']['target'] == [])
            check('exact independent path cost', value['certificate']['atomic_length'] == (43 if ident == 'ac-row-swap' else 44))
            check('acquisition recomputation charged', value['validation_costs']['acquisition_recomputations'] == 1
                  and value['validation_costs']['recomputed_acquisition_counters'] == events[0]['result']['value']['acquisition']['costs'])
    elif ident == 'ac-nonunique-unimodular':
        check('bounded grammar stop, not impossibility', row['status'] == 'budget-stop' and events[0]['result']['value']['acquisition']['determinant'] == 1)
    elif ident == 'ac-exhausted-native-budget':
        check('acquisition retained after compile rejection', row['status'] == 'no-certificate' and len(ex['partial_constructions']) == 1 and len(events) == 2)
        check('one native probe and revalidation charged', events[-1]['result']['value']['partial_native']['atomic_probes'] == 1
              and events[-1]['result']['value']['validation_costs']['acquisition_recomputations'] == 1)
    elif ident == 'main-nonfixed-detection':
        check('nonfixed vector validly detected', row['status'] == 'constructed' and value['detected'] == ['3'] and not value['source_fixed_by_transport'])
        check('no geometry inferred', value and 'no geometry' in value['authority'])
    elif ident == 'main-incomplete-zero':
        check('zero remains inconclusive', row['status'] == 'constructed' and value['detected'] == ['0'] and 'inconclusive' in value['zero_means'])
    elif ident == 'main-noninvariant-detector':
        check('noninvariant detector rejected after useful retraction', row['status'] == 'no-certificate' and len(ex['partial_constructions']) == 1
              and 'annihilate' in events[-1]['result']['value']['reason'])
    elif ident == 'main-twohop-budget-one':
        check('retraction prefix retained, target absent', row['status'] == 'budget-stop' and len(ex['partial_constructions']) == 1 and ex['certificate'] is None and row['checker_calls'] == 1)
    elif ident == 'main-missing-detector':
        check('missing coinput not invented', row['status'] == 'unresolved-input' and ex is None and row['checker_calls'] == 0)
    if not checks or not all(c['passed'] for c in checks):
        raise AssertionError('request validation failed: ' + json.dumps({'id': ident, 'checks': checks, 'row': row}))
    return checks


def supplemental_checks(rows):
    byid = {r['id']: r for r in rows}
    pairing = deepcopy(byid['main-nonfixed-detection']['execution']['events'][0]['result']['value'])
    pairing['retraction'][0][0] = '999'
    try:
        transferred([pairing, {'source_detector': [[1, 0]], 'source_vector': [3, 7]}])
    except GuardError as error:
        forged_retraction = {'rejected': True, 'reason': str(error), 'native_retraction_recomputations': 1}
    else:
        raise AssertionError('forged retraction accepted')
    acquired = deepcopy(byid['ac-row-swap']['execution']['events'][0]['result']['value'])
    acquired['acquisition']['witness']['word'].append(1)
    acquired['acquisition_digest'] = digest(acquired['acquisition'])
    forged_acquisition = compile_ac([acquired])
    assert forged_acquisition['status'] == 'rejected'
    denied = []
    for sort in ('PolarizedRetraction', 'AcquiredACWitness'):
        try:
            engine([given('forged', sort, {})])
        except GuardError as error:
            denied.append({'sort': sort, 'rejected': True, 'reason': str(error)})
        else:
            raise AssertionError('raw intermediate sort admitted')
    return {'scope': 'separate post-freeze callback/registry boundary audits, not substituted for SearchEngine question execution',
            'forged_retraction': forged_retraction, 'forged_acquisition': forged_acquisition,
            'raw_intermediate_sort_rejections': denied,
            'extra_costs': {'callback_boundary_calls': 2, 'registry_guard_checks': 2,
                            'retraction_recomputations': 1, 'acquisition_recomputations': 1}}


def trajectory(row, environment_digest):
    ex = row['execution']
    aliases = {g['id']: 'input:' + str(i) for i, g in enumerate(row['given'])}
    def canonical(value):
        if type(value) is dict:
            if set(value) == {'object'}:
                return {'object': aliases[value['object']]}
            return {k: canonical(v) for k, v in value.items()}
        if type(value) is list:
            return [canonical(v) for v in value]
        return value
    initial = {'objects': [{k: g[k] for k in ('type', 'value')} for g in row['given']],
               'goal': canonical(row['translation'].get('goal')), 'checker_budget': row['checker_budget']}
    actions, prefix = [], []
    for event in ex['events'] if ex else []:
        before = digest({'initial': initial, 'event_prefix': prefix})
        prefix.append(event['result_hash'])
        actions.append({'rule': event['step']['rule'], 'native_step_id': event['step']['id'],
                        'input_hashes': event['input_hashes'], 'result_hash': event['result_hash'],
                        'status': event['result']['status'], 'result': event['result']['value'],
                        'state_before': before, 'state_after': digest({'initial': initial, 'event_prefix': prefix})})
    partial = bool(ex and ex['partial_constructions'] and ex['certificate'] is None)
    terminal = ('useful-partial' if partial or row['id'] == 'main-incomplete-zero' else
                'validated' if row['status'] == 'constructed' else
                'invalid' if row['status'] == 'no-certificate' else 'not-explored')
    return {'schema': 'AtlasTrajectory-Theory266-v1', 'id': row['id'], 'family_id': row['family_id'],
            'origin_class': row['origin'], 'environment_digest': environment_digest,
            'initial_state': initial, 'initial_state_hash': digest(initial), 'actions': actions,
            'terminal_class': terminal, 'native_status': row['status'],
            'residuals': {'translation': row['translation'] if not ex else None,
                          'attempts': ex['attempts'] if ex else [], 'planning': ex['planning_residuals'] if ex else []},
            'automatic_promotions': 0, 'authority_after': 'typed native construction only; source-scoped mathematical promotion remains manual'}


def build():
    verify_pins(QUESTION_PINS)
    source_pins = implementation_pins()
    authority_pins = {p: sha(p) for p in (
        'theory266-hodge.md', 'theory266-solid.md', 'theory266-ac.md',
        'theory266-hodge.json', 'theory266-solid.json', 'theory266-ac-v2.json',
        '../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex')}
    environment = {'baseline_commit': BASELINE, 'source_pins': source_pins, 'question_pins': QUESTION_PINS,
                   'source_pin_scope': 'transitive static local Python imports; no arbitrary dynamic imports or external runtime completeness',
                   'python_version': platform.python_version(), 'planning_budgets': PLANNING,
                   'evaluator_pins': {p: sha(p) for p in ('apoly/theory266_search_experiment.py', 'tests/test_theory266_search.py')},
                   'authority_pins': authority_pins,
                   'atlas_grammar_benchmark_baseline': load('theory266-blind-halo.json')['pins'],
                   'coordinate_baseline': {'path': 'theory265-coordinate-delta.json',
                                           'sha256': sha('theory265-coordinate-delta.json')},
                   'visible_slice': 'literal named raw operands and reviewed old/new interfaces; historical atlas records are not operands'}
    raw = requests()
    rows = [execute(req) for req in raw]
    for row in rows:
        row['key_checks'] = check_row(row)
    byid = {r['id']: r for r in rows}
    replay = []
    for req in raw:
        if req['id'] in ('ac-row-swap', 'main-nonfixed-detection', 'main-twohop-budget-one'):
            again = execute(req)
            assert again == {k: v for k, v in byid[req['id']].items() if k != 'key_checks'}
            replay.append({'id': req['id'], 'exact_equal': True, 'checker_calls': again['checker_calls'], 'digest': digest(again)})
    feedback_request = deepcopy(next(r for r in raw if r['id'] == 'main-twohop-budget-one'))
    feedback_request.update(id='feedback-reopen-detector-budget', checker_budget=2, origin='post-result-budget-feedback')
    feedback = execute(feedback_request)
    assert feedback['status'] == 'constructed' and feedback['checker_calls'] == 2
    audits = supplemental_checks(rows)
    verify_pins(source_pins)
    verify_pins(authority_pins)
    counts = dict(Counter(r['status'] for r in rows))
    cost = {'primary_checker_calls': sum(r['checker_calls'] for r in rows),
            'deterministic_replay_checker_calls': sum(r['checker_calls'] for r in replay),
            'feedback_checker_calls': feedback['checker_calls'],
            'calls_are_not_equal_CPU_work': True, 'extra_boundary_audit_costs': audits['extra_costs']}
    cost['total_search_checker_calls'] = sum(cost[k] for k in ('primary_checker_calls', 'deterministic_replay_checker_calls', 'feedback_checker_calls'))
    search = {'schema': 'Theory266-native-question-evaluation-v2', 'environment': environment,
              'retained_predecessors': ['theory266-search.json'],
              'revision': 'Serialized AC acquisition validation additionally compares canonical JSON digests for the whole packet, rejecting Python-equal boolean/integer or float/integer aliases. Frozen requests, paths, counts and authority outcomes unchanged.',
              'environment_digest': digest(environment), 'automatic_promotions': 0,
              'independent_frozen_request_count': 19, 'main_authored_post_freeze_request_count': 5,
              'canonical_translation': 'Original requests/reasons and free text retained verbatim. A disclosed manual map from declared native producer to reviewed question template supplies names only, not mathematical operands. No general NL comprehension claim.',
              'strategy': 'one deterministic reviewed-template symbolic baseline, actual SearchEngine translation/planning/execution',
              'rows': [compact_execution(r) for r in rows], 'status_counts': counts,
              'all_frozen_and_main_key_checks_pass': True, 'deterministic_replay': replay,
              'supplemental_boundary_checks': audits, 'cost': cost,
              'feedback': {'from_request': 'main-twohop-budget-one', 'change': 'increase checker budget1 to2; fresh execution and charged prefix recomputation',
                           'execution': compact_execution(feedback), 'automatic_promotions': 0},
              'no_path_scope': 'only frozen raw objects, imported old/new rule grammar, source pins, planning/checker/native/acquisition budgets; reopen on changed inputs, guards, grammar, ordering or budgets',
              'authority_boundary': 'no atlas mutation or promotion; solid finite pilots do not prove infinite claims; named geometry relies on separately adjudicated proof; stable AC paths are not ordinary AC proofs'}
    all_rows = rows + [feedback]
    families = sorted({r['family_id'] for r in all_rows})
    policy = {'schema': 'Theory266-verifier-constrained-policy-v2', 'environment': environment,
              'retained_predecessors': ['theory266-policy.json'],
              'revision': 'Pins the strengthened exact-JSON acquisition guard and companion search v2; no new requests or training examples.',
              'environment_digest': digest(environment), 'source_search_receipt_canonical_digest': digest(search),
              'automatic_promotions': 0,
              'minimum_lane_action': 'version-pinned canonical trajectories, exact hostile/partial retention, deterministic symbolic baseline and fresh budget feedback',
              'primary_requests': len(rows), 'independent_frozen_requests': 19, 'main_authored_post_freeze_requests': 5,
              'post_result_feedback_requests': 1, 'canonical_episode_records': len(all_rows),
              'primary_status_counts': counts, 'cost': cost,
              'family_grouping': {f: [r['id'] for r in all_rows if r['family_id'] == f] for f in families},
              'effective_independent_samples': 'not estimated; six declared receiver families are correlated, with exposed mathematics and implementation; companion traces are not new independent examples',
              'trajectories': [trajectory(row, digest(environment)) for row in all_rows],
              'canonicalization': 'object aliases normalized and JSON keys canonically hashed; no general diagram/coherence equivalence canonicalizer claimed',
              'baseline': {'arms': 1, 'strategy': search['strategy'],
                           'equal_checker_budget_comparison': 'identical-budget deterministic replay only; no competing learned arm, equal-CPU claim or policy-gain claim'},
              'holdouts': {'temporal': 'request freezes precede binding runs but mathematics and direct producer outputs are exposed; no clean temporal model holdout',
                           'whole_lineage': 'none; all six receiver families are explicitly reviewed and visible'},
              'leakage_audit': {'independent_request_expected_keys_exposed': True, 'canonical_translation_manually_authored': True,
                                'post_freeze_implementation_changes_disclosed': True, 'same_family_companions_grouped': True},
              'hostile_abstention': {'no_certificate_requests': [r['id'] for r in rows if r['status'] == 'no-certificate'],
                                    'bounded_stops': [r['id'] for r in rows if r['status'] == 'budget-stop'],
                                    'missing_input': ['main-missing-detector'], 'inconclusive_zero': ['main-incomplete-zero'],
                                    'forged_intermediate_boundaries': audits},
              'training': {'model_training': False, 'new_weights': False, 'supervised_ready': False,
                           'return_conditioned_ready': False, 'RL_ready': False,
                           'reason': 'small correlated exposed suite; no defensible holdout gain or equal-budget learned comparison'},
              'reopening': ['new whole-lineage construction requests', 'prospective unchanged-code temporal evaluation',
                            'equal-checker-budget competing symbolic/learned rankings with preserved hostile abstention']}
    return search, policy


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--artifact', choices=('search', 'policy', 'summary'), default='summary')
    args = parser.parse_args()
    search, policy = build()
    selected = search if args.artifact == 'search' else policy if args.artifact == 'policy' else {
        'counts': search['status_counts'], 'cost': search['cost'], 'all_checks_pass': search['all_frozen_and_main_key_checks_pass'],
        'source_pin_count': len(search['environment']['source_pins'])}
    print(json.dumps(selected, indent=2, sort_keys=True))
