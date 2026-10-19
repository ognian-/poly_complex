"""Freeze exact advisory proposal inventory without selecting or promoting records."""
from common_v1 import *
SOURCES=[D+'geometry/proposed-records-v1.json',D+'analytic/proposed-records-v1.json',D+'integral-history/mathematical-family-records-v1.json',D+'root/proposed-records-v1.json']
def inspect(paths):
 s=Store();families=[];ids=set();missing=[];unresolved=[]
 for path in paths:
  if not (ROOT/path).exists():missing.append(path);continue
  p=pin(path);doc=s.checked(p)
  need(type(doc.get('records')) is list,'Record list required')
  for i,r in enumerate(doc['records']):
   need(r['id'] not in ids,'Duplicate proposal id');ids.add(r['id'])
   evidence=[]
   for v in r.get('evidence',[]):
    try:evidence.append(s.observe(v))
    except ValueError as error:unresolved.append(dict(record_id=r['id'],evidence=v,reason=str(error),root_resolution_required=True))
   families.append(dict(id=r['id'],proposal=ref(p,'/records/'+str(i)),evidence=evidence,actual_receiver_explicit=bool(r.get('actual_receiver')),original_receiver_explicit=bool(r.get('original_receiver')),proposed_authority=r.get('authority_class',r.get('authority')),root_adjudicated=False,automatic_promotions=0))
 s.finish()
 return dict(schema='Theory434AdvisoryCandidateInventory-v1',status='ADVISORY-NOT-SELECTED',proposal_count=len(families),proposals=families,missing_inputs=missing,unresolved_evidence=unresolved,inputs=list(s.pins.values()),root_admission_required=True,automatic_promotions=0)
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();need(a.version>0,'Positive version');print(json.dumps(write_owned(OWN+f'advisory-candidate-inventory-v{a.version}.json',inspect(SOURCES)),indent=2))
