"""Freeze new reviewed dependencies without changing inherited evidence."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 old=json.loads((ROOT/'theory323-runtime-dependencies.json').read_text())['pins']
 for r in old:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
 paths={r['path'] for r in old}|{'theory323-runtime-dependencies.json','apoly/theory323_services.py','apoly/theory323_interfaces.py','apoly/theory324_dependencies.py'}
 for n in ('specialization','rdic','fold','hodge'):
  paths.update([f'apoly/theory324_{n}.py',f'theory324-{n}.md',f'theory324-{n}-v2.json' if n=='specialization' else f'theory324-{n}.json'])
 paths.update(['theory324-review-root.md','theory324-specialization-review.md','theory324-rdic-review.md','theory324-fold-review.md','theory324-runtime-review.md'])
 paths.update(['apoly/theory324_search.py','apoly/theory324_live_search_current.py','apoly/theory324_chart_guard.py','theory324-chart-code-pins-v1.json','theory324-chart.md'])
 install('theory324-runtime-dependencies.json',json_data({'schema':'Theory324RuntimeDependencies-v1',
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],'automatic_promotions':0}))
 print(file_sha(ROOT/'theory324-runtime-dependencies.json'))
if __name__=='__main__':build()
