"""Root pins unchanged parent and reviewed actual mathematical inputs."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 old=json.loads((ROOT/'theory326-runtime-dependencies.json').read_text())['pins']
 for r in old:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
 paths={r['path'] for r in old}|{'theory326-runtime-dependencies.json','apoly/theory326_services.py','apoly/theory326_interfaces.py',
  'apoly/theory327_dependencies.py','apoly/theory327_search.py','apoly/theory327_live_search_current.py'}
 for n in ('tropical','hodge','spectral','artin','geometric'):paths.add(f'apoly/theory327_{n}.py')
 paths.update('theory327-'+s for s in ['tropical.md','hodge.md','relative.md','spectral.md','trace.md','artin-tower.md','geometric.md',
  'tropical-evidence.json','hodge-evidence.json','spectral-evidence-v2.json','artin-evidence.json','geometric-evidence.json',
  'review-root.md','independent-tropical-review.md','independent-hodge-geometric-review.md','independent-spectral-artin-review.md','runtime-review.md'])
 paths.update({'theory327-spectral-correction.json','theory327-spectral-evidence.json',
  'apoly/history/theory327_spectral-v1.py','apoly/history/test_theory327_spectral-v1.py'})
 install('theory327-runtime-dependencies.json',json_data({'schema':'Theory327RuntimeDependencies-v1',
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],'automatic_promotions':0}))
 print(file_sha(ROOT/'theory327-runtime-dependencies.json'))
if __name__=='__main__':build()
