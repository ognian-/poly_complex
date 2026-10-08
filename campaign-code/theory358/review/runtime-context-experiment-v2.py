"""Guard-aware continuation of the immutable first contextual query plan."""
from pathlib import Path
from hashlib import sha256
import importlib
import json
import shlex
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT), str(ROOT / 'apoly')]


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return {'path': str(path), 'sha256': sha256((ROOT / path).read_bytes()).hexdigest()}


def save(name, value):
    path = OUT / name
    assert not path.exists(), 'Preserve existing evidence'
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return pin(path.relative_to(ROOT))


def freeze():
    old = read('campaign-code/theory358/review/runtime-context-questions-before-retrieval.json')
    save('runtime-context-initial-query-guard.json', {
        'schema': 'Theory358ContextInitialQueryGuard-v1',
        'original_plan': pin('campaign-code/theory358/review/runtime-context-questions-before-retrieval.json'),
        'first_case': old['cases'][0]['case'],
        'first_context_token_count': len(tuple(dict.fromkeys(shlex.split(old['cases'][0]['contextual_question'])))),
        'original_slot_max_tokens': 32,
        'error': 'ValueError: query needs terms or a paper-id filter',
        'guard_location': 'apoly/theory356_intake_backlog.py:442',
        'source_queries_completed': 0, 'native_checker_calls': 0,
        'explanation': 'The appended declaration exceeded the retained original-slot token bound. The actual current aggregate query aborted after partial source retrieval; no returned binding ranking or semantic no-path result is claimed.',
        'automatic_promotions': 0})
    contexts = {
        'period': 'Full-period affine Pochhammer receiver: actual SNC triple torus marked integral period; input ActualSNCTripleTorusInput358; output ActualSNCTripleTorusConstruction358.',
        'forcing': 'Native chain forcing observer receiver: actual finite-table smooth side-six local-viscosity forcing; input ActualFiniteTableSide6SmoothForcingInput358; output ActualFiniteTableSide6SmoothForcingOutput358.',
        'thorin': 'Intrinsic atomic Gamma representative-chart receiver: certified actual Thorin Laplace-exponent quadrature; input Theory358ThorinQuadratureInput; output Theory358ThorinQuadratureConstruction.',
        'sparse-ancilla': 'Complete Gamma amplification receiver: actual SparsePlusIdentity all-finite ancilla; input Theory358SparseAncillaInput; output Theory358SparseAncillaConstruction.'}
    for case in old['cases']:
        case['contextual_question'] = contexts[case['case']]
        count = len(tuple(dict.fromkeys(shlex.split(case['contextual_question']))))
        assert 0 < count <= 32
        case['unique_shlex_tokens'] = count
    old['schema'] = 'Theory358KnownBindingContextFrozenPlan-v2'
    old['preceding_plan_preserved'] = pin('campaign-code/theory358/review/runtime-context-questions-before-retrieval.json')
    old['pins']['campaign-code/theory358/review/runtime-context-experiment-v2.py'] = pin('campaign-code/theory358/review/runtime-context-experiment-v2.py')['sha256']
    ref = save('runtime-context-questions-before-retrieval-v2.json', old)
    print(json.dumps({'frozen': True, 'cases': 4, 'plan': ref}), flush=True)


def ranked(result):
    return [{'rank': index, 'id': row['id'], 'lexical_overlap': row['lexical_overlap'],
             'output_sort': row['native_binding']['output_sort']}
            for index, row in enumerate(result['current_manual_receiver_bindings']['matches'], 1)]


def execute():
    plan = read('campaign-code/theory358/review/runtime-context-questions-before-retrieval-v2.json')
    assert all(pin(path)['sha256'] == digest for path, digest in plan['pins'].items())
    backend = importlib.import_module(plan['config']['backend'])
    live = backend.AtlasObjectBoundSearch(given=[], use_catalogue=False, config=plan['config']['data'])
    comparisons = []
    try:
        for case in plan['cases']:
            live.verify()
            original = read(case['original_receipt']['path'])
            assert pin(case['original_receipt']['path'])['sha256'] == case['original_receipt']['sha256']
            result = live.source.query(case['contextual_question'], limit=plan['limit'])
            manual = result['current_manual_receiver_bindings']
            assert manual['automatic_promotions'] == 0 and manual['query_executes_constructors'] is False
            ref = save('runtime-context-' + case['case'] + '-v2.json', result)
            before, after = ranked(original), ranked(result)
            expected = case['expected_binding_id']
            old_rank = next((row['rank'] for row in before if row['id'] == expected), None)
            new_rank = next((row['rank'] for row in after if row['id'] == expected), None)
            comparisons.append({'case': case['case'], 'commitment_id': case['commitment_id'],
                                'original_ranking': before, 'contextual_ranking': after,
                                'expected_binding_id': expected,
                                'original_partial_port_rank': old_rank,
                                'contextual_partial_port_rank': new_rank,
                                'context_receipt': ref,
                                'full_receiver_residual': case['full_receiver_residual'],
                                'native_inputs_inferred': False, 'parent_closed': False})
            print(json.dumps({'case': case['case'], 'old_rank': old_rank, 'context_rank': new_rank}), flush=True)
    finally:
        live.close()
    assert all(pin(path)['sha256'] == digest for path, digest in plan['pins'].items())
    save('runtime-context-comparison-v2.json', {
        'schema': 'Theory358KnownBindingContextExperiment-v2', 'comparisons': comparisons,
        'source_queries': 4, 'native_checker_calls': 0, 'automatic_promotions': 0,
        'interpretation': 'Declared metadata tests visibility of already known partial ports within top-four lexical retrieval. No inferred operands, full-question completion, first-origin discovery or general semantic ranking gain.',
        'reopening_debt': 'Preserve terse original full questions and guards while testing declared receiver/sort-aware binding ranking. Retain the32-token aggregate source limit and fail-closed behavior; do not narrow parent obligations or cast sources into inputs.'})


if __name__ == '__main__':
    if sys.argv[1:] == ['freeze']:
        freeze()
    elif sys.argv[1:] == ['execute']:
        execute()
    else:
        raise SystemExit('freeze or execute')
