"""Read-only final checks, then append a scoped campaign validation receipt."""
import gzip
import json
import os
import re
import subprocess
from time import perf_counter
from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory261_live_search import CURRENT
from theory261_publication import PARENT, COLS


def load(p): return json.loads((ROOT / p).read_text())
def pin(p): return {'path': p, 'sha256': file_sha(ROOT / p)}


def main():
    start = perf_counter()
    checks = []
    def check(name, value):
        if not value: raise AssertionError(name)
        checks.append(name)
    def check_pin(spec):
        check('pin:' + spec['path'], file_sha(ROOT/spec['path']) == spec['sha256'])

    pub = load('theory261-publication.json')
    for k in ('atlas','grammar','coordinates'): check_pin(pub[k])
    old = fast_materialize(PARENT['atlas'])
    atlas = fast_materialize(CURRENT['atlas'])
    am = load(CURRENT['atlas'])
    check('atlas target semantic digest', digest_value(atlas) == am['target_semantic_digest'])
    for c in COLS:
        check(c + ' old prefix', atlas[c][:len(old[c])] == old[c])
        check(c + ' unique IDs', len({r['id'] for r in atlas[c]}) == len(atlas[c]))
        check(c + ' new count', len(atlas[c])-len(old[c]) == am['top_level_overlay']['new_counts'][c])
    nodes = {r['id'] for r in atlas['nodes']}
    edges = {r['id'] for r in atlas['edges']}
    check('new edge endpoints', all(e['source'] in nodes and e['target'] in nodes
                                     for e in atlas['edges'][len(old['edges']):]))
    check('new higher-cell incidence', all(set(c['incidence']) <= edges
                                           for c in atlas['higher_cells'][len(old['higher_cells']):]))
    check('current live entrypoint', atlas['active_search']['entrypoint'] == 'apoly/theory261_live_search.py')
    check('no universal binding', atlas['active_search']['all_atlas_records_are_composable'] is False)
    del old, atlas

    oldg = reconstruct_grammar(PARENT['grammar']); newg = reconstruct_grammar(CURRENT['grammar'])
    check('grammar prefix and count', newg[:len(oldg)] == oldg and len(newg)-len(oldg) == 16)
    check('grammar unique IDs', len({r['id'] for r in newg}) == len(newg))
    check('new grammar authority', all(r['semantic_executable'] is False and r['executor'] is None
                                      for r in newg[len(oldg):]))
    check('eight explicitly scoped native APIs', sum(bool(r['manual_native_api']) for r in newg[len(oldg):]) == 8)
    del oldg, newg

    coords = load(CURRENT['coordinates'])
    check('coordinate counts', (coords['parent_count'],coords['new_count'],coords['target_count']) == (492,10,502))
    check('coordinate serialization', file_sha(ROOT/coords['jsonl']) == coords['jsonl_sha256'])
    for c in coords['records']:
        check_pin(c['provenance'])
        typed = {k:c[k] for k in ('carrier','coefficient','coordinate_type','values','axes')}
        check(c['id']+' hashes', c['raw_value_hash'] == digest_value(c['values'])
              and c['shape_hash'] == digest_value(c['shape'])
              and c['typed_value_hash'] == digest_value(typed)
              and c['semantic_hash'] == digest_value({'typed':typed,'guards':c['guards'],'authority':c['authority']}))

    coverage = load('adjudication/theory261/coverage-v1.json')
    for k in ('old_registry','new_registry','combined_registry','main_inputs','selection_manifest'):
        check_pin(coverage[k])
    # Streaming equality avoids loading hundreds of MB just to compare a prefix.
    seen = set(); count = 0
    with gzip.open(ROOT/coverage['combined_registry']['path'],'rt') as combined:
        for k in ('old_registry','new_registry'):
            with gzip.open(ROOT/coverage[k]['path'],'rt') as part:
                for line in part:
                    row = json.loads(line); counterpart = json.loads(next(combined))
                    if row != counterpart or row['id'] in seen:
                        raise AssertionError('registry preservation or uniqueness')
                    seen.add(row['id']); count += 1
        check('combined registry exhausted', next(combined, None) is None)
    check('139935 unique reviewed source roles', count == 139935)
    check('not fresh mathematical reproofs', coverage['new_native_mathematical_checks'] == 0)
    cfg = load('theory261-reviewed-inputs.json')
    for s in [cfg['main_review'],cfg['strict_native_memory_audit'],cfg['rejection_classification']] + cfg['inputs']:
        check_pin(s)
    for s in cfg['inputs']:
        check_pin({'path':s['main_review_argument'],'sha256':s['argument_sha256']})

    for p in ('theory261-search-freeze-v2.json','theory261-native-evidence.json'):
        for path, h in load(p)['sources'].items(): check_pin({'path':path,'sha256':h})
    check_pin(load('theory261-formal-kernel.json'))
    check('Lean compiled successfully', load('theory261-formal-kernel.json')['exit_code'] == 0)
    for n in range(38455,38491): check('work '+str(n), (ROOT/f'work-{n}.md').is_file())
    halo = load('halo-deltas/theory261/manifest.json')
    for p in halo['packets']: check_pin(p)
    check('all hard gates still open', halo['all_fifteen_hard_gates_remain_open'] is True)
    adjud = load('theory261-search-adjudication.json')
    check('20 scoped search dispositions', adjud['correct_scoped_dispositions'] == 20)
    smoke = load('theory261-live-smoke.json')
    check('actual live constructions', len(smoke['constructed']) == 4)
    check('actual source-card abstention', smoke['source_card_input_control']['translation']['status'] == 'unresolved-input')
    check('modified envelope rejected', smoke['rehashed_modified_envelope_rejected'] is True)

    commands = [
        ['python','-m','unittest','discover','-s','tests','-p','test_theory261_*.py'],
        ['python','-m','unittest','test_theory261_lattices','test_theory261_extensions',
         'test_theory260_planner','test_theory260_live_search'],
        ['git','diff','--check'],
    ]
    runs = []
    env = dict(os.environ, PYTHONPATH=str(ROOT/'apoly'))
    for command in commands:
        r = subprocess.run(command,cwd=ROOT,env=env,capture_output=True,text=True)
        check('command:'+' '.join(command), r.returncode == 0)
        runs.append({'command':command,'PYTHONPATH':'apoly','exit_code':r.returncode,
                     'stdout':r.stdout,'stderr':r.stderr})
    test_counts = [int(re.search(r'Ran (\d+) tests',r['stderr']).group(1)) for r in runs[:2]]
    check('test counts', test_counts == [71,37])
    receipt = {'schema':'Theory261Validation-v1','automatic_promotions':0,
      'checks':checks,'commands':runs,'new_test_count':89,'necessary_parent_dependency_tests':19,
      'test_executions':108,'elapsed_seconds':perf_counter()-start,
      'scope':'publication integrity, source-role preservation, current constructor/live behavior; not proof of general Hodge',
      'known_corrections':['cached CM recipes detached before heldout freeze',
        'cube projection rank and floating-phase authority narrowed append-only',
        'general Roos cochain-map hypotheses made explicit before publication',
        'duplicate bulk-join writer was refused by append-only install; valid first receipt preserved'],
      'pins':[pin(p) for p in ('theory261-publication.json','theory261-live-smoke.json',
        'theory261-search-adjudication.json','theory261-formal-kernel.json',
        'adjudication/theory261/coverage-v1.json','apoly/theory261_validate.py')]}
    install('theory261-validation.json',json_data(receipt))
    print({'checks':len(checks),'tests':sum(test_counts),'elapsed_seconds':receipt['elapsed_seconds']})


if __name__ == '__main__': main()
