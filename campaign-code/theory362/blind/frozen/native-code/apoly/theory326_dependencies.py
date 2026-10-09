"""Pin immutable parent closure and reviewed new mathematical receivers."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 old=json.loads((ROOT/'theory325-runtime-dependencies.json').read_text())['pins']
 for r in old:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
 paths={r['path'] for r in old}|{'theory325-runtime-dependencies.json','apoly/theory325_services.py','apoly/theory325_interfaces.py',
  'apoly/theory326_dependencies.py','apoly/theory326_search.py','apoly/theory326_live_search_current.py'}
 for n in ('tropical','artin','hodge','spectral','wave41'):paths.add(f'apoly/theory326_{n}.py')
 paths.update('theory326-'+s for s in ['tropical.md','artin-tower.md','hodge.md','relative.md','spectral.md','trace.md','wave41-native.md',
  'tropical-evidence.json','artin-evidence.json','hodge-evidence.json','spectral-evidence.json','wave41-evidence.json',
  'review-root.md','independent-tropical-review.md','independent-hodge-review.md','independent-wave41-review.md','runtime-review.md'])
 install('theory326-runtime-dependencies.json',json_data({'schema':'Theory326RuntimeDependencies-v1',
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],'automatic_promotions':0}))
 print(file_sha(ROOT/'theory326-runtime-dependencies.json'))
if __name__=='__main__':build()
