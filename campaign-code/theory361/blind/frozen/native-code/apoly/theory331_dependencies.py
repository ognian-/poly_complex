"""Flatten inherited reviewed closure before sole-digest activation."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
PARENT='theory330-runtime-dependencies-v2.json'
PATH='theory331-runtime-dependencies-v1.json'
SOURCES=('apoly/theory331_geometry.py','apoly/theory331_work2.py','apoly/theory331_hodge.py',
 'apoly/theory331_metric.py','apoly/theory331_completion.py','apoly/theory331_interfaces.py',
 'apoly/theory331_dependencies.py','apoly/theory331_probe.py','apoly/theory331_discovery.py',
 'theory331-main-integration.md','theory331-geometry.md','theory331-work2.md',
 'theory331-hodge.md','theory331-metric.md','theory331-completion.md','theory331-geometry-cas.json')
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
 parent=json.loads((ROOT/PARENT).read_text());rows={}
 for r in parent['pins']:
  assert file_sha(ROOT/r['path'])==r['sha256'],r['path'];rows[r['path']]=r['sha256']
 for p in SOURCES+(PARENT,'apoly/theory330_services.py'):
  h=file_sha(ROOT/p);assert p not in rows or rows[p]==h,p;rows[p]=h
 service='apoly/theory331_services.py'
 assert (ROOT/service).read_text().count("DEPENDENCY_SHA='PENDING'")==1
 install(PATH,json_data({'schema':'Theory331RuntimeDependencies-v1','pins':[{'path':p,'sha256':h} for p,h in sorted(rows.items())],
  'main_review':pin('theory331-main-integration.md'),'inherited_flattened_manifest':pin(PARENT),
  'inherited_flattened_pin_count':len(parent['pins']),'reviewed_unactivated_service_draft':pin(service),
  'activation_allowed_change':'sole literal PENDING digest substitution','not_a_malicious_code_sandbox':True,'automatic_promotions':0}))
 print('PASS flattened dependency closure',len(rows),'pins',file_sha(ROOT/PATH))
if __name__=='__main__':build()
