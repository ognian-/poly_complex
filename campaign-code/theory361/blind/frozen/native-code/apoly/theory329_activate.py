"""Record the sole reviewed service-draft hash substitution; main-only."""
import json
from hashlib import sha256
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory329_services import DEPENDENCY_PATH,DEPENDENCY_SHA,verify
from theory329_runtime_revision import ACTIVATION_PATH
def build():
    manifest=json.loads((ROOT/DEPENDENCY_PATH).read_text())
    path=manifest['reviewed_unactivated_service_draft']['path']
    raw=(ROOT/path).read_bytes()
    token=("DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'").encode()
    assert raw.count(token)==1
    draft=raw.replace(token,b"DEPENDENCY_SHA='PENDING'",1)
    assert sha256(draft).hexdigest()==manifest['reviewed_unactivated_service_draft']['sha256']
    verify()
    install(ACTIVATION_PATH,json_data({
        'schema':'Theory329MainActivation-v2','dependencies':{'path':DEPENDENCY_PATH,'sha256':DEPENDENCY_SHA},
        'service':{'path':path,'sha256':file_sha(ROOT/path)},
        'sole_change_verified':'literal PENDING dependency digest replaced by reviewed manifest digest',
        'main_review':manifest['main_review'],
        'inherited_flattened_manifest':manifest['inherited_flattened_manifest'],
        'inherited_flattened_pin_count':manifest['inherited_flattened_pin_count'],
        'supersedes_incomplete_activation':{'path':'theory329-runtime-activation.json',
                                          'sha256':file_sha(ROOT/'theory329-runtime-activation.json')},
        'mathematical_claims_changed':False,'automatic_promotions':0}))
    print('PASS main-reviewed v2 sole-change activation')
if __name__=='__main__':build()
