"""Record precisely the reviewed draft-to-activated service transition."""
import hashlib,json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory328_services import verify,DEPENDENCY_PATH,DEPENDENCY_SHA
def build():
 verify();dep=json.loads((ROOT/DEPENDENCY_PATH).read_text())
 p='apoly/theory328_services.py';text=(ROOT/p).read_text()
 draft=text.replace("DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'","DEPENDENCY_SHA='PENDING'")
 assert hashlib.sha256(draft.encode()).hexdigest()==dep['reviewed_unactivated_service_draft']['sha256']
 install('theory328-runtime-activation.json',json_data({'schema':'Theory328RuntimeActivation-v1',
  'review':{'path':'theory328-runtime-review.md','sha256':file_sha(ROOT/'theory328-runtime-review.md')},
  'dependencies':{'path':DEPENDENCY_PATH,'sha256':DEPENDENCY_SHA},
  'activated_service':{'path':p,'sha256':file_sha(ROOT/p)},
  'draft':dep['reviewed_unactivated_service_draft'],'only_mutation':'PENDING replaced by reviewed immutable digest',
  'verified_dependency_count':len(dep['pins']),'automatic_promotions':0}))
 print('PASS activated',len(dep['pins']),'transitive input pins')
if __name__=='__main__':build()
