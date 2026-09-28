"""Pin the actual reviewed mathematical dependency closure."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    paths={f'theory313-{n}.{ext}' for n in ('hodge','geometry','hom','metric') for ext in ('md','json')}
    paths|={f'apoly/theory313_{n}.py' for n in ('hodge','geometry','hom','metric')}
    paths|={r['path'] for r in json.loads((ROOT/'theory313-hodge.json').read_text())['dependency_pins']}
    paths|={'apoly/theory312_geometric_work2.py','apoly/theory312_rank_laws.py',
            'theory312-rank-laws.md','theory312-geometric-work2.md','theory311-metric.md'}
    for p in ('theory312-runtime-dependencies.json',):
        paths.add(p)
        paths|={r['path'] for r in json.loads((ROOT/p).read_text())['pins']}
    install('theory313-runtime-dependencies.json',json_data({
        'schema':'Theory313RuntimeDependencies-v1',
        'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],
        'automatic_promotions':0}))
    print(file_sha(ROOT/'theory313-runtime-dependencies.json'))

if __name__=='__main__':build()
