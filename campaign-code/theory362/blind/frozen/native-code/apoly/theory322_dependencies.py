"""Pin the reviewed new receiver closure without changing inherited source guards."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 old=json.loads((ROOT/'theory321-runtime-dependencies-v2.json').read_text())['pins']
 for r in old:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
 paths={r['path'] for r in old}|{'theory321-runtime-dependencies-v2.json','apoly/theory321_services.py','apoly/theory321_interfaces.py','apoly/theory322_dependencies.py'}
 for n in ('specialization','rdic','fold','hodge'):
  paths.update([f'apoly/theory322_{n}.py',f'theory322-{n}.md',f'theory322-{n}.json'])
 paths.update(['theory322-specialization-clarification.md','theory322-review-root.md','theory322-review-specialization.md','theory322-review-rdic.md','theory322-review-hodge-fold.md'])
 install('theory322-runtime-dependencies.json',json_data({'schema':'Theory322RuntimeDependencies-v1','pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],'automatic_promotions':0}))
 print(file_sha(ROOT/'theory322-runtime-dependencies.json'))
if __name__=='__main__':build()
