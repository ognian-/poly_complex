"""Freeze reviewed changed receiver closure, preserving every inherited pin."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 old=json.loads((ROOT/'theory319-runtime-dependencies.json').read_text())['pins']
 for r in old:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
 paths={r['path'] for r in old}|{'theory319-runtime-dependencies.json','apoly/theory319_services.py','apoly/theory319_interfaces.py','apoly/theory320_dependencies.py'}
 for n in ('joint','rdic','fold','hodge','transfer','metric'):
  paths.update([f'apoly/theory320_{n}.py',f'theory320-{n}.md',f'theory320-{n}.json'])
 paths.update(['theory320-review-root.md','theory320-review-hodge.md','theory320-review-rdic.md','theory320-review-transfer.md',
  'theory320-rdic-review-joint.md','theory320-rdic-review-metric.md','theory320-rdic-clarification.md','theory320-rdic-clarification.json'])
 install('theory320-runtime-dependencies.json',json_data({'schema':'Theory320RuntimeDependencies-v1','pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],'automatic_promotions':0}))
 print(file_sha(ROOT/'theory320-runtime-dependencies.json'))
if __name__=='__main__':build()
