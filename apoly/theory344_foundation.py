"""Freeze the344 campaign baseline and open question decks, not answers."""
import json
import subprocess
from theory257_adjudication import ROOT, file_sha, install, json_data

BASELINE = '0f1ce7377c7e119d811b1a3617b83ff320656bc0'

def pin(path):
    return {'path': path, 'sha256': file_sha(ROOT/path)}

def main():
    head = subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert head == BASELINE
    configuration = json.loads((ROOT/'search-current.json').read_text())
    assert configuration['backend'] == 'theory343_live_search_current'
    paths = ['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
        'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
        'search-current.json','search-manual.md','theory343-current-config.json',
        'theory343-conditioned-halo.json','theory343-conditioned-trigger-clarification.json',
        'theory343-runtime-dependencies.json','theory343-successor-seed.md',
        'theory343-overlap.md','theory343-uniform.md','theory343-pole.md','theory343-cross.md',
        'theory344-scope.md','theory344-questions.json','theory344-blind-halo.json',
        'apoly/theory344_foundation.py']
    paths.extend(configuration['data'].values())
    install('theory344-baseline.json',json_data(dict(schema='Theory344Baseline-v1',
        commit=BASELINE,data=configuration['data'],configuration=pin('search-current.json'),
        pins=[pin(p) for p in sorted(set(paths))],inherited_hard_obligations=15,
        execution_release='native foundation committed plus explicit root release;exploration has a separate deck/code freeze and old343 visibility',
        recurrent_roles='fresh blind sentinel then read-only corpus, native cells author, prospective explorer, fresh skeptical review;root integration',
        automatic_promotions=0)))
    print('PASS prospective foundation344',BASELINE,flush=True)

if __name__ == '__main__':main()
