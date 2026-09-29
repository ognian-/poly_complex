"""Main-reviewed mathematical runtime closure; excludes its own hash carrier."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
 old=json.loads((ROOT/'theory317-runtime-baseline.json').read_text())['source_pins']
 for p,h in old.items():assert file_sha(ROOT/p)==h,p
 paths=set(old)
 paths.update(['apoly/theory317_dependencies.py','apoly/theory317_runtime.py',
  'theory317-runtime-baseline.json','theory317-psrdic-sector.md'])
 for name in ('hodge','transfer','geometry','charts','metric','spectral','quotient','corner'):
  paths.update([f'apoly/theory317_{name}.py',f'theory317-{name}.md',
    'theory317-spectral-v2.json' if name=='spectral' else f'theory317-{name}.json'])
 for p in ('root-math','hodge-transfer','charts-geometry','spectral'):
  paths.update([f'theory317-review-{p}.md',f'theory317-review-{p}.json'])
 install('theory317-runtime-dependencies.json',json_data({'schema':'Theory317RuntimeDependencies-v1',
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],
  'authority':'main-reviewed local proofs, retained inherited sources and finite receivers; no source-to-port automatic binding',
  'automatic_promotions':0}))
 print(file_sha(ROOT/'theory317-runtime-dependencies.json'))
if __name__=='__main__':build()
