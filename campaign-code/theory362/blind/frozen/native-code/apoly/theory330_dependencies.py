"""Flatten inherited reviewed closure; activation is sole digest substitution."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
PARENT='theory329-runtime-dependencies-v2.json'
PATH='theory330-runtime-dependencies-v1.json'
SOURCES=('apoly/theory330_geometry.py','apoly/theory330_work2.py','apoly/theory330_hodge.py',
 'apoly/theory330_metric.py','apoly/theory330_completion.py','apoly/theory330_interfaces.py',
 'apoly/theory330_dependencies.py','apoly/theory330_probe.py','apoly/theory330_discovery.py',
 'theory330-main-integration.md','theory330-geometry.md','theory330-work2.md',
 'theory330-hodge.md','theory330-metric.md','theory330-completion.md','theory330-PDE-first-step.json')
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    parent=json.loads((ROOT/PARENT).read_text());rows={}
    for r in parent['pins']:
        assert file_sha(ROOT/r['path'])==r['sha256'],r['path'];rows[r['path']]=r['sha256']
    for p in SOURCES+(PARENT,'apoly/theory329_services.py'):
        h=file_sha(ROOT/p)
        assert p not in rows or rows[p]==h,p;rows[p]=h
    service='apoly/theory330_services.py'
    assert (ROOT/service).read_text().count("DEPENDENCY_SHA='PENDING'")==1
    install(PATH,json_data({'schema':'Theory330RuntimeDependencies-v1',
      'pins':[{'path':p,'sha256':h} for p,h in sorted(rows.items())],
      'main_review':pin('theory330-main-integration.md'),
      'inherited_flattened_manifest':pin(PARENT),'inherited_flattened_pin_count':len(parent['pins']),
      'reviewed_unactivated_service_draft':pin(service),
      'activation_allowed_change':'sole literal PENDING digest substitution',
      'not_a_malicious_code_sandbox':True,'automatic_promotions':0}))
    print('PASS flattened dependency closure',len(rows),'pins',file_sha(ROOT/PATH))
if __name__=='__main__':build()
