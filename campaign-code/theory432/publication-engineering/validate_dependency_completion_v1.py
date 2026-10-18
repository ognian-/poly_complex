"""Exact v1-to-v2 adapter delta; no mathematical or admission authority."""
from common_v1 import *

def run():
 s=Store();a=OWN+'service-inputs-v1/';b=OWN+'service-inputs-v2/'
 old=s.read(a+'candidate-service-contracts.json');new=s.read(b+'candidate-service-contracts.json')
 oldspec=s.read(a+'service-specifications.json');newspec=s.read(b+'service-specifications.json')
 oldpin=pin(a+'service-specifications.json');newpin=pin(b+'service-specifications.json')
 completion=pin(OWN+'runtime-dependency-completion-v1.json');body=s.checked(completion);checks=[]
 def check(label,ok):need(ok,label);checks.append(label)
 check('Same twelve service identities',[r['id']for r in old['services']]==[r['id']for r in new['services']])
 check('Same top-level specification metadata',{k:v for k,v in oldspec.items()if k!='services'}=={k:v for k,v in newspec.items()if k!='services'})
 for prior,current in zip(old['services'],new['services']):
  ident=current['id'];extra=([completion,*body['services'][ident]]if ident in body['services']else[])
  aa=oldspec['services'][ident];bb=newspec['services'][ident]
  check(ident+' same child semantics',{k:v for k,v in aa.items()if k!='dependencies'}=={k:v for k,v in bb.items()if k!='dependencies'})
  check(ident+' only declared child dependencies added',{canonical(p)for p in bb['dependencies']}=={canonical(p)for p in aa['dependencies']+extra})
  check(ident+' same admitted metadata candidates',{k:v for k,v in prior.items()if k not in ['implementation','dependencies']}=={k:v for k,v in current.items()if k not in ['implementation','dependencies']})
  before=[newpin if p==oldpin else p for p in prior['dependencies']]+extra
  check(ident+' only declared public dependencies changed',{canonical(p)for p in current['dependencies']}=={canonical(p)for p in before})
  for p in [current['implementation'],*current['dependencies'],*current['evidence']]:s.observe(p)
 oldwrapper=(ROOT/a/'checked_services_v1.py').read_text();newwrapper=(ROOT/b/'checked_services_v1.py').read_text()
 check('Wrapper changes only specification digest',oldwrapper.replace(oldpin['sha256'],newpin['sha256'])==newwrapper)
 check('All frozen source evidence unchanged',s.resolve(body['exact_frozen_provenance'])==body['services']['t432-cm-checked-v1'][0])
 s.finish()
 return write_owned(OWN+'dependency-completion-validation-v1.json',dict(schema='Theory432DependencyCompletionValidation-v1',status='PASS',checks=checks,earlier_bundle=pin(a+'service-normalization-report.json'),current_bundle=pin(b+'service-normalization-report.json'),completion=completion,mathematical_reproof_claimed=False,earlier_runtime_cases_not_replayed=True,root_admission_required=True,protected_paper_to_execution_credit=0,automatic_promotions=0,implementation=pin(OWN+Path(__file__).name)))

if __name__=='__main__':print(json.dumps(run(),indent=2))
