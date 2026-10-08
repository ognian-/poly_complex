"""Reviewed service-only failure-boundary repair, retaining immutable v1."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    p='theory330-runtime-dependencies-v1.json';old=json.loads((ROOT/p).read_text())
    rows={}
    for r in old['pins']:
        assert file_sha(ROOT/r['path'])==r['sha256'],r['path'];rows[r['path']]=r['sha256']
    historical='apoly/history/theory330_services-v1.py'
    activated=json.loads((ROOT/'theory330-runtime-activation-v1.json').read_text())
    assert file_sha(ROOT/historical)==activated['activated_service']['sha256']
    for path in (p,'theory330-runtime-activation-v1.json',historical,
                 'theory330-runtime-rejection-review.md','apoly/theory330_runtime_revision.py'):
        rows[path]=file_sha(ROOT/path)
    service='apoly/theory330_services.py'
    assert (ROOT/service).read_text().count("DEPENDENCY_SHA='PENDING'")==1
    target='theory330-runtime-dependencies-v2.json'
    install(target,json_data({'schema':'Theory330RuntimeDependencies-v2',
      'pins':[{'path':p,'sha256':h} for p,h in sorted(rows.items())],
      'main_review':old['main_review'],'additional_review':pin('theory330-runtime-rejection-review.md'),
      'inherited_flattened_manifest':old['inherited_flattened_manifest'],
      'inherited_flattened_pin_count':old['inherited_flattened_pin_count'],
      'reviewed_unactivated_service_draft':pin(service),'historical_service':pin(historical),
      'v1_activation':pin('theory330-runtime-activation-v1.json'),
      'failed_hostile_control':{'interface':'cut-and-contraction-comparison','added_input':'promote_to_global_theorem=true',
       'local_reader':'accepted=false','old_outer_status':'constructed',
       'new_boundary':'raise before generic native wrap','record_promotion_occurred':False},
      'activation_allowed_change':'sole PENDING dependency hash replacement',
      'mathematical_claims_changed':False,'automatic_promotions':0}))
    print('PASS v2 rejection boundary closure',len(rows),'pins',file_sha(ROOT/target))
if __name__=='__main__':build()
