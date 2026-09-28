"""Freeze mathematical dependencies after review; service digest set separately."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    names=['graph-arithmetic','rank-laws','geometric-work2','integral-composition']
    paths={f'theory312-{n}.md' for n in names}
    paths|={'theory312-graph-arithmetic.json','theory312-rank-computational.json',
            'theory312-geometric-work2.json','theory312-integral-composition.json'}
    paths|={f'apoly/theory312_{n}.py' for n in ('graph_arithmetic','rank_laws','geometric_work2','integral_composition')}
    graph=json.loads((ROOT/'theory312-graph-arithmetic.json').read_text())
    paths|={r['path'] for r in graph['pins']}
    rank=json.loads((ROOT/'theory312-rank-validation.json').read_text())
    paths|=set(rank['pins'])
    # These inherited proofs are actual inputs to the new obstruction/extension.
    paths|={'theory298-native-work2.md','theory300-native.md','theory311-metric.md'}
    data={'schema':'Theory312RuntimeDependencies-v1',
          'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],
          'automatic_promotions':0}
    install('theory312-runtime-dependencies.json',json_data(data))
    print(file_sha(ROOT/'theory312-runtime-dependencies.json'))

if __name__=='__main__':build()
