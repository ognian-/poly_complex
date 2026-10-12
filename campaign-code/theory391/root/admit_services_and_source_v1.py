from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory391/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,j):
 t=R/p;t.parent.mkdir(parents=True,exist_ok=True);t.write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
runtime=read(D+'review-runtime/review-v1.json');assert runtime['status']=='PASS' and runtime['new_services']==5
path=D+'review-runtime/proposed-service-registry-v3.json';reg=read(path);old=read('atlas-deltas/theory390/checked-source-services-v1.json')
assert reg['services'][:177]==old['services'] and len(reg['services'])==182
reg.update(schema='CheckedSourceServiceRegistry-v2',root_adjudicated=True,candidate_registry=pin(path))
regpath='atlas-deltas/theory391/checked-source-services-v1.json';write(regpath,reg)
canonical=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
# The existing dispatcher canonical encoding includes its established newline policy.
import sys
sys.path.insert(0,str(R/'apoly'));from checked_source_service import canonical as dispatch_canonical
write(H+'checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-CHECKED-INSTANCES',registry=pin(regpath),runtime_validation=pin(D+'review-runtime/review-v1.json'),new_native_ports=0,decisions=[dict(id=row['id'],record_sha256=hashlib.sha256(dispatch_canonical(row)).hexdigest(),authority='Inherited exact checked contract'if i<177 else'Receiver-local separately callable exact checker; written geometry/analysis and native composition remain distinct',full_parent_closed=False,native_ports=0)for i,row in enumerate(reg['services'])]))
oldp=read('campaign-code/theory390/root/successor-test-portfolio-v1.json');newp=read(H+'successor-test-portfolio-v1.json');newsrc=read(newp['source_followups']['path']);oldsrc=read(oldp['source_followups']['path'])
assert newsrc['source_actions']==oldsrc['source_actions'] and newsrc['additional_source_followups'][:9]==oldsrc['additional_source_followups'] and len(newsrc['additional_source_followups'])==10
write(H+'source-growth-admission-v1.json',dict(schema='Theory391RootSourceGrowthAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_sources=oldp['source_followups'],new_sources=newp['source_followups'],accepted=[dict(id='qprocess-2609.22499v1',record_id='t391-qprocess-canonical-cantor-state-transform',successor_test_id='t392-qprocess-canonical-cantor-state-transform',evidence=[pin(D+'analytic/discovery-addendum-v1.json'),pin(D+'analytic/surprise-output-v1.json'),pin(D+'review-analytic-integral/advisory-review-v1.json'),pin(H+'qprocess-executable-boundary-v1.md')])],reason='Executed finite source mechanism with independently reconstructed state distinctions; persistent exact-algebraic PB successor, no original physical-event cast.'))
print('Root admitted5checked services with exact177prefix, and one appended source obligation.')
