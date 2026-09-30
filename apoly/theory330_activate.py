"""Main-owned checked sole digest activation, with inherited pins flattened."""
import json
from hashlib import sha256
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory330_services import DEPENDENCY_PATH,DEPENDENCY_SHA,verify
def build():
    m=json.loads((ROOT/DEPENDENCY_PATH).read_text());p=m['reviewed_unactivated_service_draft']['path']
    raw=(ROOT/p).read_bytes();token=("DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'").encode()
    assert raw.count(token)==1
    assert sha256(raw.replace(token,b"DEPENDENCY_SHA='PENDING'",1)).hexdigest()==m['reviewed_unactivated_service_draft']['sha256']
    verify()
    install('theory330-runtime-activation-v2.json',json_data({'schema':'Theory330RuntimeActivation-v2',
      'dependencies':{'path':DEPENDENCY_PATH,'sha256':DEPENDENCY_SHA},
      'activated_service':{'path':p,'sha256':file_sha(ROOT/p)},
      'sole_change_verified':True,'main_review':m['main_review'],
      'inherited_flattened_pin_count':m['inherited_flattened_pin_count'],
      'automatic_promotions':0}))
    print('PASS reviewed sole-change activation')
if __name__=='__main__':build()
