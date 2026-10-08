"""Known-binding context experiment, source queries only, frozen before retrieval."""
from hashlib import sha256
from pathlib import Path
import importlib
import json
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
    assert not path.exists(), f'Preserve existing evidence: {path}'
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return pin(path.relative_to(ROOT))


def freeze():
    original = read('campaign-code/theory358/review/runtime-full-question-revisit.json')
    assert len(original['queries']) == 64
    rows = [json.loads(line) for line in (ROOT / 'adjudication/theory358/records.jsonl').read_text().splitlines()]
    profiles = {row['native_binding']['profile']: row for row in rows}
    cases = []
    declarations = [
        (64, 'period', 'snc-triple-torus', 'actual SNC triple torus marked integral period construction',
         'Only the primitive rank24 boundary sublattice is supplied; the other60 native integral period classes, twisted/Pochhammer cycles and weight extensions remain pending.'),
        (62, 'forcing', 'forcing-steady-ramp', 'actual finite-table smooth side-six local-viscosity forcing construction',
         'A literal finite table and its guarded forcing producer remain distinct from native singular chains, observer compatibility and a universal machine.'),
        (37, 'thorin', 'thorin-quadrature', 'certified actual Thorin Laplace-exponent quadrature construction',
         'Thorin quadrature weights are not law atoms or a unique representative chart; the atomic Gamma identifiability question remains pending.'),
        (9, 'sparse-ancilla', 'sparse-ancilla-257', 'actual Gamma SparsePlusIdentity all-finite ancilla construction',
         'The native finite real-Gram positive-floor schema is supplied; complex/support-zero, diffuse/infinite and optimal-entropy extensions remain distinct pending questions.'),
    ]
    for index, name, profile, technical_name, residual in declarations:
        question = original['queries'][index - 1]
        row = profiles[profile]
        binding = row['native_binding']
        context = (question['literal_full_question'] + ' Declared candidate partial receiver: '
                   + technical_name + '; interface ' + binding['interface'] + '; input sort '
                   + binding['input_sort'] + '; output sort ' + binding['output_sort'] + '.')
        cases.append({'case': name, 'original_question_index': index,
                      'commitment_id': question['commitment_id'],
                      'original_question': question['literal_full_question'],
                      'original_receipt': question['receipt'],
                      'contextual_question': context,
                      'declared_native_binding': binding,
                      'expected_binding_id': row['id'], 'full_receiver_residual': residual})
    plan = {'schema': 'Theory358KnownBindingContextFrozenPlan-v1',
            'cases': cases, 'config': read('search-current.json'), 'limit': 4,
            'source_only': True, 'native_inputs_inferred': False, 'native_checker_calls': 0,
            'known_binding_visibility_experiment': True, 'first_origin_credit': False,
            'general_semantic_gain_claimed': False, 'automatic_promotions': 0,
            'pins': {path: pin(path)['sha256'] for path in [
                'search-current.json', 'apoly/theory358_live_search_current.py',
                'adjudication/theory358/records.jsonl',
                'campaign-code/theory358/review/runtime-full-question-revisit.json',
                'campaign-code/theory358/review/runtime-context-experiment.py']}}
    ref = save('runtime-context-questions-before-retrieval.json', plan)
    print(json.dumps({'frozen': True, 'cases': 4, 'plan': ref}), flush=True)


def ranked(result):
    return [{'rank': index, 'id': row['id'], 'lexical_overlap': row['lexical_overlap'],
             'output_sort': row['native_binding']['output_sort']}
            for index, row in enumerate(result['current_manual_receiver_bindings']['matches'], 1)]


def execute():
    plan = read('campaign-code/theory358/review/runtime-context-questions-before-retrieval.json')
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
            ref = save('runtime-context-' + case['case'] + '.json', result)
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
    save('runtime-context-comparison.json', {
        'schema': 'Theory358KnownBindingContextExperiment-v1', 'comparisons': comparisons,
        'source_queries': 4, 'native_checker_calls': 0, 'automatic_promotions': 0,
        'interpretation': 'Declared metadata tests visibility of already known partial ports in top-four lexical retrieval. It neither infers native operands nor establishes full-question completion, first-origin discovery or general semantic ranking gain.',
        'reopening_debt': 'Preserve terse original questions and full obligations while testing declared receiver/sort-aware binding ranking. Improve visibility without making source-to-input casts or narrowing parent questions.'})


if __name__ == '__main__':
    if sys.argv[1:] == ['freeze']:
        freeze()
    elif sys.argv[1:] == ['execute']:
        execute()
    else:
        raise SystemExit('freeze or execute')
