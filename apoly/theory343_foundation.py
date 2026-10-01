"""Pin the prospective baseline; no mathematical inference or promotion."""
import json
import subprocess
from theory257_adjudication import ROOT, file_sha, install, json_data

BASELINE = '384ff2f444a2b35aecf5aff5aaba4991aaaea181'

def pin(path):
    return {'path': path, 'sha256': file_sha(ROOT/path)}

def main():
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    assert head == BASELINE, (head, BASELINE)
    config = json.loads((ROOT/'search-current.json').read_text())
    assert config['backend'] == 'theory342_live_search_current'
    paths = ['search-current.json', 'search-manual.md', 'theory342-conditioned-halo.json',
             'theory342-runtime-dependencies-v2.json', 'theory342-successor-seed.md',
             'theory342-overlap.md', 'theory342-uniform.md', 'theory342-pole.md',
             'theory343-scope.md', 'theory343-questions.json', 'theory343-blind-halo.json',
             'theory343-exploration-questions.json', 'theory343-exploration-plan.md',
             'apoly/theory343_foundation.py']
    paths.extend(config['data'].values())
    record = {'schema': 'Theory343Baseline-v1', 'commit': BASELINE,
              'data': config['data'], 'configuration': pin('search-current.json'),
              'pins': [pin(p) for p in sorted(set(paths))],
              'inherited_hard_obligations': 15, 'automatic_promotions': 0,
              'execution_release': 'only after foundation commit and explicit root message',
              'recurrent_roles': 'fresh blind halo, fresh prospective explorer, native geometry attacker, post-blind read-only corpus challenge; root adjudication'}
    install('theory343-baseline.json', json_data(record))
    print('PASS prospective foundation', BASELINE, len(record['pins']))

if __name__ == '__main__':
    main()
