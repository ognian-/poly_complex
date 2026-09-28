"""Pin inherited inputs for Theory297; generated evidence uses apply_patch."""
import json
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

def build():
    config = json.loads((ROOT / 'search-current.json').read_text())
    paths = ['AGENTS.md', 'SETUP.md', 'theory297-plan.md',
             'benchmark-halo-protocol.md', 'corpus-observatory.md',
             'atlas-trajectory-synthesis-protocol.md', 'mechanism-discovery-protocol.md',
             'search-current.json', 'search-manual.md', 'theory296.md',
             'theory296-successor-seed.md', 'theory296-validation.json',
             'theory296-main-integration.md', 'halo-deltas/theory296/manifest.json',
             'benchmark-clients/manifest-v31.json', 'theory200-trace-spectral-hilbert-complex.json',
             'theory186-psrdic-definition.json', 'theory177-RDIC-matrix-module-dimensions.json']
    paths += list(config['data'].values())
    paths += [f'theory296-{s}.md' for s in
              ['relative', 'integral', 'solid', 'work2', 'coherence', 'circulation', 'ac', 'search']]
    result = {'schema': 'Theory297Baseline-v1',
              'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
              'first_work':39752, 'authorized_campaigns':1, 'automatic_promotions':0,
              'inherited_hard_obligations':15, 'current_data':config['data'],
              'pins':[{'path':p, 'sha256':file_sha(ROOT/p)} for p in paths]}
    install('theory297-baseline.json', json_data(result))
    print(result['commit'], len(paths))

if __name__ == '__main__':
    build()
