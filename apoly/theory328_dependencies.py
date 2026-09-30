"""Freeze unchanged parent and final reviewed mathematical inputs."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 old=json.loads((ROOT/'theory327-runtime-dependencies.json').read_text())['pins']
 for r in old:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
 paths={r['path'] for r in old}|{'theory327-runtime-dependencies.json',
  'apoly/theory327_services.py','apoly/theory327_interfaces.py',
  'apoly/theory328_dependencies.py','apoly/theory328_interfaces.py',
  'apoly/theory328_live_search_current.py','apoly/theory328_search.py'}
 for n in ('compiler','incident','marked','spectral','trace','artin','hodge','geometric'):
  paths.update({'apoly/theory328_'+n+'.py','theory328-'+n+'.md'})
 paths.update('theory328-'+s for s in ['compiler-evidence.json','incident-evidence.json',
  'marked-evidence.json','spectral-evidence-v2.json','trace-evidence.json','artin-evidence.json',
  'hodge-data.json','geometric-evidence.json','independent-compiler.json',
  'independent-compiler-review.md','independent-hodge-review.md',
  'independent-trace-geometric-review.md','review-root.md','runtime-review.md',
  'main-integration.md','hodge-source-review.json','trace-artin-corpus.json','geometric-corpus.json'])
 paths.update({'theory328-spectral-correction.json','history/theory328-spectral-v1.md',
  'theory328-spectral-evidence.json'})
 install('theory328-runtime-dependencies-v2.json',json_data({'schema':'Theory328RuntimeDependencies-v2',
  'supersedes_unactivated_draft':{'path':'theory328-runtime-dependencies.json',
   'sha256':file_sha(ROOT/'theory328-runtime-dependencies.json'),
   'reason':'crossing-specific prose correction and explicit versioned spectral evidence'},
  'reviewed_unactivated_service_draft':{'path':'apoly/theory328_services.py',
   'sha256':file_sha(ROOT/'apoly/theory328_services.py'),'activation_change':'only replace PENDING dependency digest'},
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],'automatic_promotions':0}))
 print(file_sha(ROOT/'theory328-runtime-dependencies-v2.json'))
if __name__=='__main__':build()
