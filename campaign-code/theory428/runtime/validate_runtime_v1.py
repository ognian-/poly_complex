"""Full-result comparison of frozen public 427 and staged 428 retrieval."""
from pathlib import Path
from hashlib import sha256
import datetime
import importlib.util
import json
import subprocess
import sys
import time

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def put(name, value):
    path = D / name
    path.write_text(json.dumps(value, sort_keys=True, indent=2) + '\n')
    return pin(path)


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def configuration():
    config = json.loads((R / 'theory427-search-current-v2.json').read_text())
    config['reviewed_frontier']['entrypoint'] = 'apoly/reviewed_frontier_qualified_428.py'
    config['reviewed_frontier']['combined_entrypoint'] = 'apoly/current_atlas_search_qualified_428.py'
    config['reviewed_frontier']['combined_operator'] = pin(D / 'current_atlas_search_qualified_428.py')
    config['reviewed_frontier']['operator_dependencies'] += [pin(D / name) for name in (
        'reviewed_frontier_qualified_428.py', 'current_atlas_search_qualified_428.py')]
    put('staged-compatibility-config-v1.json', config)
    return config


def main():
    questions = json.loads((D / 'question-proposal-freeze-v1.json').read_text())['queries']
    original = json.loads((R / 'theory427-search-current-v2.json').read_text())
    staged = configuration()
    old = module('baseline427', R / 'apoly/reviewed_frontier_qualified_427.py')
    new = module('candidate428', D / 'reviewed_frontier_qualified_428.py')
    results = []
    by_version = {}
    for version, mod, config in [('427', old, original), ('428-staged', new, staged)]:
        start = time.perf_counter()
        owner = mod.QualifiedReviewedFrontier(config)
        initialization = time.perf_counter() - start
        rows = []
        try:
            for number, q in enumerate(questions):
                start = time.perf_counter()
                result = owner.query(q['question'], q['limit'])
                elapsed = time.perf_counter() - start
                ref = put(f'queries/{version}-{number}.json', result)
                rows.append(dict(question=q, seconds=elapsed, result=ref))
                by_version[version, number] = result
        finally:
            owner.close()
        results.append(dict(version=version, initialization_seconds=initialization, queries=rows))
        print(json.dumps(dict(version=version, initialization=initialization,
                             query_seconds=[r['seconds'] for r in rows])), flush=True)
    comparisons = []
    for number, q in enumerate(questions):
        a, b = by_version['427', number], by_version['428-staged', number]
        assert a == b, q
        comparisons.append(dict(question=q, entire_json_equal=True, records=a['library_records'],
                                eligible=a['eligible_records'], top_ids=[r['id'] for r in a['matches']]))
    cli = []
    for route in ('standalone', 'combined-reviewed-only'):
        pair = []
        for version in ('427', '428-staged'):
            directory = R / 'apoly' if version == '427' else D
            suffix = '427' if version == '427' else '428'
            name = ('reviewed_frontier_qualified_' if route == 'standalone' else
                    'current_atlas_search_qualified_') + suffix + '.py'
            config = R / 'theory427-search-current-v2.json' if version == '427' else D / 'staged-compatibility-config-v1.json'
            cmd = [sys.executable, '-B', str(directory / name), '--config', str(config),
                   'query', questions[0]['question'], '--limit', '1']
            if route != 'standalone':
                cmd.append('--reviewed-only')
            start = time.perf_counter()
            child = subprocess.run(cmd, cwd=R, text=True, capture_output=True, timeout=240)
            elapsed = time.perf_counter() - start
            if child.returncode:
                raise RuntimeError(child.stderr)
            out = json.loads(child.stdout)
            ref = put(f'queries/cli-{route}-{version}.json', out)
            nested = out if route == 'standalone' else out['result']['reviewed_frontier']
            pair.append(nested)
            cli.append(dict(route=route, version=version, command=cmd, seconds=elapsed, result=ref))
            print(json.dumps(dict(route=route, version=version, seconds=elapsed)), flush=True)
        assert pair[0] == pair[1]
    result = dict(schema='Theory428RuntimeEquivalence-v1', created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  freeze=pin(D / 'question-proposal-freeze-v1.json'), baseline_configuration=pin(R / 'theory427-search-current-v2.json'),
                  staged_configuration=pin(D / 'staged-compatibility-config-v1.json'), query_comparisons=comparisons,
                  persistent_owner_timings=results, actual_cli=cli, native_checker_budget_each=0,
                  qualification_and_root_admission_checks='Full frozen library checked before and after each query; no selected-record-only bypass.',
                  performance_scope='This host and frozen4064-row library; timings are observations under possible concurrent campaign load.',
                  active_configuration_changed=False, root_adjudicated=False, automatic_promotions=0)
    put('equivalence-and-timings-v1.json', result)
    print(json.dumps(dict(status='PASS', full_query_comparisons=len(comparisons), cli_calls=len(cli))))


if __name__ == '__main__':
    (D / 'queries').mkdir(exist_ok=True)
    main()
