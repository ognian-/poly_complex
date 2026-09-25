"""Single equal-budget comparison; durable append-only capture before summary."""
import ast
import json
from pathlib import Path
import resource
import sys
import time

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory272_live_search_current import AtlasObjectBoundSearch, CURRENT
from theory273_retrieval import LIBRARY, ReceiverPortfolio, shared_global_pool, validate_selected_sources

FREEZE = 'theory273-retrieval-freeze.json'
QUESTIONS = 'theory273-independent-questions.json'
SCOPES = ['higher-chow-localization', 'solid-module-comparison', 'ordinary-AC-ordered-relators',
          'mellin-residue-contour', 'counterfactual-response-observer', 'finite-equivariant-graph-chains']


def code_pins():
    pending = [Path(__file__).resolve(), ROOT/'apoly/theory273_retrieval.py', ROOT/'apoly/test_theory273_retrieval.py']
    seen = {}
    while pending:
        path = pending.pop()
        if path in seen:
            continue
        seen[path] = file_sha(path)
        for node in ast.walk(ast.parse(path.read_bytes())):
            names = ([node.module] if isinstance(node, ast.ImportFrom) and node.module else
                     [a.name for a in node.names] if isinstance(node, ast.Import) else [])
            for name in names:
                candidate = ROOT/'apoly'/(name.split('.')[0]+'.py')
                if candidate.is_file():
                    pending.append(candidate)
    return {str(path.relative_to(ROOT)): digest for path, digest in seen.items()}


def freeze():
    library = ReceiverPortfolio()
    packet = json.loads((ROOT/QUESTIONS).read_text())
    questions = packet['questions']
    if len(questions) != 6 or [q['id'] for q in questions] != [f'T273-Q{i}' for i in range(1, 7)]:
        raise ValueError('six correctly ordered independent question IDs required')
    tests = json.loads((ROOT/'theory273-retrieval-tests.json').read_text())
    if tests['errors'] or tests['failures'] or tests['code_sha256'] != file_sha(ROOT/'apoly/theory273_retrieval.py'):
        raise ValueError('passing exact implementation tests required before freeze')
    rows = [{**q, 'reading_scope': scope,
             'scope_relation': 'adjacent reading family; native adapter still missing' if i >= 4
                               else 'named source-reading family; not a native sort'}
            for i, (q, scope) in enumerate(zip(questions, SCOPES))]
    pins = {**code_pins(), **library.pins,
            **{path: file_sha(ROOT/path) for path in [*CURRENT.values(), QUESTIONS,
                'theory273-reading-library.md', 'theory273-retrieval-tests.json']}}
    return {'schema': 'Theory273RetrievalFreeze-v1',
        'baseline_commit': '9818c18f346d2bcf818899c29c0610f5afb654ae',
        'questions': rows, 'config': CURRENT, 'pins': pins, 'budget_per_arm': 8,
        'baseline': 'unchanged Theory272 ReceiverPortfolio,75 cards and30 aliases',
        'candidate': 'Theory273 parent-frontier overlay,87 cards and72 aliases',
        'global_pool_policy': 'one metadata64 plus reviewed-role64 pool shared verbatim per question',
        'instance_policy': 'one T272 backend, one global metadata/role index pair, no parallel or second large index',
        'capture_policy': 'write full run via append-only installer before printing only a small summary',
        'question_author_exposure': 'independent fresh questions before campaign conclusions, source intake and implementation',
        'curator_exposure': 'questions and current mathematical frontier known; additions/statuses restricted to parentT272; no retrieval outcomes yet',
        'not_a_blind_holdout': True, 'not_equal_human_curation_budget': True,
        'same_parent_global_data': True, 'native_bindings': 0, 'native_checker_calls': 0,
        'automatic_promotions': 0, 'usefulness_labels': 'not assigned by runner'}


def verify_frozen(packet):
    if packet['config'] != CURRENT or packet['budget_per_arm'] != 8 or packet['automatic_promotions'] != 0:
        raise ValueError('frozen receiver or allowance changed')
    for path, expected in packet['pins'].items():
        if file_sha(ROOT/path) != expected:
            raise ValueError('frozen dependency changed: '+path)


def run():
    frozen = json.loads((ROOT/FREEZE).read_text())
    verify_frozen(frozen)
    started = time.perf_counter()
    backend = AtlasObjectBoundSearch(config=frozen['config'], use_catalogue=False)
    candidate = ReceiverPortfolio()
    rows = []
    try:
        source = backend.source
        initialization = time.perf_counter()-started
        for question in frozen['questions']:
            backend.verify(); candidate.verify()
            before = time.perf_counter()
            pool, counts = shared_global_pool(source, question['question'])
            pool_time = time.perf_counter()-before
            before = time.perf_counter()
            baseline = backend.reading.select(question['question'], question['reading_scope'], pool, 8)
            baseline['selected_source_pins'] = validate_selected_sources(baseline)
            baseline['selected_sources_checked_at_issuance'] = True
            baseline_time = time.perf_counter()-before
            before = time.perf_counter()
            proposed = candidate.select(question['question'], question['reading_scope'], pool, 8)
            candidate_time = time.perf_counter()-before
            rows.append({'id': question['id'], 'question': question['question'],
                'reading_scope': question['reading_scope'], 'scope_relation': question['scope_relation'],
                'global_pool_counts': counts, 'shared_global_pool': pool,
                'baseline': baseline, 'candidate': proposed,
                'timing_seconds': {'shared_pool': pool_time, 'baseline_selection': baseline_time, 'candidate_selection': candidate_time}})
            print(json.dumps({'completed_question': question['id'],
                'baseline_cards': len(baseline['portfolio']), 'candidate_cards': len(proposed['portfolio'])}), flush=True)
        verify_frozen(frozen)
        return {'schema': 'Theory273RetrievalRun-v1', 'freeze_sha256': file_sha(ROOT/FREEZE),
            'rows': rows, 'config': frozen['config'], 'global_index_instances': 1,
            'global_initialization_seconds': initialization, 'elapsed_seconds': time.perf_counter()-started,
            'maxrss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            'displayed_cards': {arm: sum(len(row[arm]['portfolio']) for row in rows) for arm in ('baseline', 'candidate')},
            'successful_full_runs': 1, 'prior_failed_full_runs': 0, 'discarded_full_runs': 0,
            'native_bindings': 0, 'native_checker_calls': 0, 'automatic_promotions': 0,
            'authoritative_usefulness_labels': False, 'independent_source_adjudication_pending': True,
            'scope': 'one prospective curated parent-frontier comparison, not blind generalization or equal curation cost'}
    finally:
        backend.close()


if __name__ == '__main__':
    if sys.argv[1:] == ['freeze']:
        result = freeze(); name = FREEZE
    elif sys.argv[1:] == ['run']:
        result = run(); name = 'theory273-retrieval-run.json'
    else:
        raise SystemExit('usage: theory273_retrieval_experiment.py freeze|run')
    path = install(name, json_data(result))
    print(json.dumps({'artifact': path.name, 'sha256': file_sha(path),
        'displayed_cards': result.get('displayed_cards'), 'elapsed_seconds': result.get('elapsed_seconds'),
        'pinned_files': len(result.get('pins', {}))}))
