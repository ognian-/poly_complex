"""Freeze only the new reviewed closure; preserve all inherited pins."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 old=json.loads((ROOT/'theory322-runtime-dependencies.json').read_text())['pins']
 for r in old:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
 paths={r['path'] for r in old}|{'theory322-runtime-dependencies.json','apoly/theory322_services.py','apoly/theory322_interfaces.py','apoly/theory323_dependencies.py'}
 for n in ('specialization','rdic','fold','hodge'):
  paths.update([f'apoly/theory323_{n}.py',f'theory323-{n}.md',f'theory323-{n}-v2.json' if n=='hodge' else f'theory323-{n}.json'])
 paths.update(['theory323-specialization-clarification.md','theory323-review-root.md','theory323-specialization-review.md','theory323-rdic-review.md','theory323-fold-review.md','theory323-runtime-review.md'])
 paths.update('apoly/theory323_'+n+'.py' for n in ('cache','source','source_index','search'))
 install('theory323-runtime-dependencies.json',json_data({'schema':'Theory323RuntimeDependencies-v1','pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],'automatic_promotions':0}))
 print(file_sha(ROOT/'theory323-runtime-dependencies.json'))
if __name__=='__main__':build()
