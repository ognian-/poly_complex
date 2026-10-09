"""Actual Theory342 validation using the separately versioned v2 manual.

All shared validators remain immutable. This campaign-local variant changes
only the manual snapshot address and adds explicit v2-runtime pin checks.
The existing lossless capture and closure adapters remain in use.
"""
import argparse
import importlib
import json
import re
import sys
from time import perf_counter
import autonomous_campaign_validate as base
from autonomous_sequence_validation import capture, verify
from theory257_adjudication import ROOT, file_sha, json_data
from theory329_validation_run import run_command, passed_command


read, pin, need = base.read, base.pin, base.need


def validate(n):
    need(n == 342, 'campaign-local validator')
    tag = 'theory342'
    spec, pub = read(tag+'-publication-spec.json'), read(tag+'-publication.json')
    cfg = read(tag+'-current-config.json')
    paths = set()
    for pattern in (tag+'*.md', tag+'*.json', tag+'*.jsonl'):
        paths.update(str(p.relative_to(ROOT)) for p in ROOT.glob(pattern))
    paths.update(str(p.relative_to(ROOT)) for p in (ROOT/'apoly').glob(tag+'*.py'))
    paths.update(str(p.relative_to(ROOT)) for p in (ROOT/'tests').glob('test_'+tag+'*.py'))
    paths.update(str(p.relative_to(ROOT)) for p in (ROOT/'search-examples').glob('t342-*.json'))
    paths.update(('search-current.json', 'search-manual.md', 'global-relation-complex-roadmap.md',
                 'apoly/autonomous_campaign_publication.py', 'apoly/autonomous_campaign_review.py',
                 'apoly/autonomous_campaign_validate.py', 'env-lean/EnvLean/Theory342Core.lean'))
    before, start = [pin(p) for p in sorted(paths)], perf_counter()
    need(cfg == read('search-current.json'), 'current configuration drift')
    need((ROOT/(tag+'-search-manual-snapshot-v2.md')).read_bytes()
         == (ROOT/'search-manual.md').read_bytes(), 'v2 manual drift')
    from theory342_services import DEPENDENCY_PATH, DEPENDENCY_SHA, verify as runtime_verify
    need(DEPENDENCY_PATH == 'theory342-runtime-dependencies-v2.json', 'v2 dependency routing')
    need(file_sha(ROOT/DEPENDENCY_PATH) == DEPENDENCY_SHA, 'v2 dependency digest')
    runtime_verify()
    runs, tests = [], 0
    for p in sorted((ROOT/'tests').glob('test_theory342*.py')):
        r = run_command(p.name, [sys.executable, '-m', 'unittest', 'discover', '-s', str(p.parent), '-p', p.name, '-v'])
        passed_command(r)
        m = re.search(r'Ran (\d+) tests?\b', r['output'])
        need(m and r['output'].rstrip().endswith('OK'), 'test result/inventory missing')
        r['observed_tests'] = int(m[1]); tests += int(m[1]); runs.append(r)
    formal = 'env-lean/EnvLean/Theory342Core.lean'
    src = (ROOT/formal).read_text()
    kernels = re.findall(r'^theorem\s+(\w+)', src, re.MULTILINE)
    need(kernels and not re.search(r'\bsorry\b|Prop\s*:=\s*True', src), 'formal authority')
    lean = run_command('selective-Lean', [str(ROOT/'lean-env.sh'), 'lake', 'env', 'lean', 'EnvLean/Theory342Core.lean'])
    passed_command(lean); need('sorryAx' not in lean['output'], 'sorry axiom')
    reported = re.findall(r"(?:'|\b)Theory342\.(\w+)(?:'|\b) (?:depends on axioms:|does not depend on any axioms)", lean['output'])
    need(reported == kernels, 'formal report inventory')
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from atlas_delta_adapter import digest_value
    old, new = fast_materialize(pub['parent']['atlas']), fast_materialize(pub['current']['atlas'])
    for col in ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures'):
        need(new[col][:len(old[col])] == old[col], 'changed atlas prefix '+col)
        need(len(new[col])-len(old[col]) == pub['new_counts'][col], 'atlas delta count '+col)
    og, ng = reconstruct_grammar(pub['parent']['grammar']), reconstruct_grammar(pub['current']['grammar'])
    need(ng[:len(og)] == og and len(ng)-len(og) == pub['grammar_added'], 'grammar prefix/count')
    for c in read(pub['current']['coordinates'])['records']:
        need(digest_value({k:v for k,v in c.items() if k != 'semantic_hash'}) == c['semantic_hash'], 'coordinate semantic hash')
        need(digest_value(c['values']) == c['raw_value_hash'], 'coordinate value hash')
    entry, config = str(ROOT/cfg['entrypoint']), str(ROOT/(tag+'-current-config.json'))
    modes = [('info', ['info']),
             ('query', ['query', 'signed tertiary module section forcing covariance', '--limit', '2']),
             ('grammar', ['grammar', '--output-sort', spec['components'][0]['output_sort'], '--limit', '2']),
             ('coordinates', ['coordinates', '--id', 'coord-t342-'+spec['coordinates'][0]['slug'], '--limit', '2']),
             ('chart', ['chart', '--request', str(ROOT/'search-examples/t324-chart.json')])]
    native = read(tag+'-native-probes.json')
    for e in native['events']+native['hostiles']:
        pref = str(ROOT/e['prefix'])
        budget = '0' if e['label'].endswith('zero-budget') else '1'
        modes.append(('native-'+e['label'], ['native', '--request', pref+'-request.json', '--given', pref+'-inputs.json',
                      '--execute', '--goal', pref+'-goal.json', '--reviewer', 'Theory342 main',
                      '--evidence', 'reviewed literal receiver; exact local proof with retained debt', '--checker-budget', budget]))
    cli = []
    for name, args in modes:
        r = run_command(name, [sys.executable, entry, '--config', config]+args); passed_command(r)
        obj = json.loads(r['stdout'])
        need(obj['data'] == cfg['data'] and obj['backend'] == cfg['backend'], 'CLI routing')
        need(obj['automatic_promotions'] == 0 and obj['atlas_mutated'] is False, 'CLI authority')
        if name.startswith('native-'):
            e = next(x for x in native['events']+native['hostiles'] if name == 'native-'+x['label'])
            need(obj['result']['result']['status'] == e['probe']['status'], 'native outcome drift')
            if e['probe']['status'] == 'constructed':
                need(obj['result']['result']['result'] == e['probe']['result'], 'native value drift')
        r['response'] = obj; cli.append(r)
    need(all(file_sha(ROOT/p['path']) == p['sha256'] for p in before), 'source changed during validation')
    importlib.import_module('theory342_interfaces').pins()
    from theory323_cache import ManagedAtlasCache
    cache = ManagedAtlasCache()
    with cache._locked():
        entries, size = cache._inventory()
    need(not str(cache.root).startswith('/tmp/') and size <= cache.max_bytes and len(entries) <= cache.max_snapshots, 'cache cap')
    result = dict(schema='Theory342Validation-v2', status='passed', wall_seconds=perf_counter()-start,
                  publication=pin(tag+'-publication.json'), tests=runs, Python_tests=tests,
                  formal_kernels=kernels, formal_run=lean, actual_CLI_recipes=len(cli), CLI=cli,
                  cache=dict(root=str(cache.root), bytes=size, snapshots=len(entries)), source_pins=before,
                  runtime_manifest=pin(DEPENDENCY_PATH), manual_snapshot=pin(tag+'-search-manual-snapshot-v2.md'),
                  validation_adapter=pin('apoly/theory342_validate.py'), automatic_promotions=0,
                  authority='executed finite checks, written proofs, source guards and selective kernels remain distinct')
    base.install(tag+'-validation.json', json_data(result))
    print('PASS executed validation', n, tests, 'tests', len(cli), 'CLI', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=('validate', 'verify', 'close'))
    action = parser.parse_args().action
    if action == 'validate':
        original = base.validate
        base.validate = validate
        try:
            capture(342)
        finally:
            base.validate = original
    elif action == 'verify':
        verify(342)
    else:
        verify(342); base.close(342)
