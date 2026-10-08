"""Freeze reviewed changed receiver closure, preserving every inherited pin."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 old=json.loads((ROOT/'theory320-runtime-dependencies.json').read_text())['pins']
 for r in old:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
 paths={r['path'] for r in old}|{'theory320-runtime-dependencies.json','apoly/theory320_services.py','apoly/theory320_interfaces.py','apoly/theory321_dependencies.py'}
 for n in ('joint','rdic','fold','hodge','atomic','metric'):
  paths.update([f'apoly/theory321_{n}.py',f'theory321-{n}.md',f'theory321-{n}.json'])
 paths.update(['theory321-atomic-v2.json','theory321-review-root.md','theory321-review-hodge-joint.md','theory321-review-rdic.md','theory321-review-metric-atomic.md'])
 install('theory321-runtime-dependencies.json',json_data({'schema':'Theory321RuntimeDependencies-v1','pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],'automatic_promotions':0}))
 print(file_sha(ROOT/'theory321-runtime-dependencies.json'))
if __name__=='__main__':build()
