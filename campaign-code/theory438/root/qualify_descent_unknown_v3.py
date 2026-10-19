"""Root corrects an unproved strict-inequality phrasing before publication."""
from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3];P='campaign-code/theory438/root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,v):
 b=(json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 assert not f.exists() or f.read_bytes()==b
 f.write_bytes(b)
def canon(v):return json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def fix(s):return s.replace('The norm image is not the entire integral Chow descent image.','The full integral Chow descent image has not been determined; the computed norm image supplies transfer classes only.').replace('The norm image is not the entire integral Chow descent image;','The full integral Chow descent image has not been determined; the computed norm image supplies transfer classes only;')
a=read(P+'mathematical-admission-v1.json');a['receiver_local_decisions']=[fix(s) for s in a['receiver_local_decisions']];a['supersedes']=pin(P+'mathematical-admission-v1.json');a['correction']='Unknown integral Chow descent image is not an established strict inequality with the computed norm image.'
save(P+'mathematical-admission-v2.json',a)
old=pin(P+'mathematical-admission-v1.json');new=pin(P+'mathematical-admission-v2.json')
def rep(v):
 if isinstance(v,dict):return new if v==old else {k:rep(w) for k,w in v.items()}
 if isinstance(v,list):return [rep(w) for w in v]
 if isinstance(v,str):return fix(v)
 return v
r=rep(read(P+'selected-records-v1.json'));save(P+'selected-records-v2.json',r)
s=rep(read(P+'selected-services-v1.json'));save(P+'selected-services-v2.json',s)
o=rep(read(P+'receiver-overlay-v2.json'));by={q['id']:q for q in r['records']}
for q in o['qualifications']:
 if q['record_id'] in by:q['historical_record_sha256']=hashlib.sha256(canon(by[q['record_id']])).hexdigest()
save(P+'receiver-overlay-v3.json',o)
a=read(P+'publication-admission-v2.json');a.update(mathematical_adjudication=new,selected_records=pin(P+'selected-records-v2.json'),selected_services=pin(P+'selected-services-v2.json'),receiver_overlay=pin(P+'receiver-overlay-v3.json'))
a['independent_reviews'].append(pin('campaign-code/theory438/review-runtime/publication-engineering-review-v2.json'))
save(P+'publication-admission-v3.json',a)
save(P+'descent-qualification-decision-v3.json',dict(schema='Theory438DescentQualification-v3',adjudicated_by='root',root_adjudicated=True,mathematical_admission=new,publication_admission=pin(P+'publication-admission-v3.json'),reason='Semantic review distinguished an unknown full integral Chow descent image from a proved strict inequality. NormSmith and index256 are unchanged. Historical uninstalled stage1/2 andv1records retained; onlystage3 may be installed.',automatic_promotions=0))
