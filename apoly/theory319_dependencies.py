"""Pin changed receiver dependency closure after mathematical review."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    old=json.loads((ROOT/'theory318-runtime-dependencies.json').read_text())['pins']
    for r in old:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
    paths={r['path'] for r in old}|{'theory318-runtime-dependencies.json','apoly/theory318_services.py',
      'apoly/theory318_interfaces.py','apoly/theory319_dependencies.py'}
    for name in ('rdic','fold','geometry','hodge','transfer','metric','hyperkahler','producer'):
        paths.update([f'apoly/theory319_{name}.py',f'theory319-{name}.md',f'theory319-{name}.json'])
    paths.update(['theory319-review-root.md','theory319-review-rdic.md','theory319-review-integration.md',
      'theory319-review-metric.md','theory319-review-hodge.md'])
    install('theory319-runtime-dependencies.json',json_data({'schema':'Theory319RuntimeDependencies-v1',
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],
      'scope':'main-reviewed exact receiver sources and inherited runtime closure','automatic_promotions':0}))
    print(file_sha(ROOT/'theory319-runtime-dependencies.json'))
if __name__=='__main__':build()
