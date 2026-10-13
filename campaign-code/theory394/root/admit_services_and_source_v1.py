from pathlib import Path
import json,hashlib,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory394/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,j):
 t=R/p;t.parent.mkdir(parents=True,exist_ok=True);assert not t.exists(),p;t.write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
runtime=read(D+'review-runtime/review-v1.json');assert runtime['status']=='PASS'and runtime['new_services']==2
path=H+'proposed-service-registry-v1.json';reg=read(path);old=read('atlas-deltas/theory393/checked-source-services-v1.json')
assert reg['services'][:188]==old['services']and len(reg['services'])==190 and runtime['candidate_registry']==pin(path)
reg.update(schema='CheckedSourceServiceRegistry-v2',root_adjudicated=True,candidate_registry=pin(path))
regpath='atlas-deltas/theory394/checked-source-services-v1.json';write(regpath,reg)
sys.path.insert(0,str(R/'apoly'));from checked_source_service import canonical
write(H+'checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-CHECKED-INSTANCES',registry=pin(regpath),runtime_validation=pin(D+'review-runtime/review-v1.json'),new_native_ports=0,decisions=[dict(id=row['id'],record_sha256=hashlib.sha256(canonical(row)).hexdigest(),authority='Inherited exact checked contract'if i<188 else'Receiver-local separately callable exact checker; written geometry/analysis and native composition remain distinct',full_parent_closed=False,native_ports=0)for i,row in enumerate(reg['services'])]))
oldp=read('campaign-code/theory393/root/successor-test-portfolio-v1.json');newp=read(H+'successor-test-portfolio-v1.json');newsrc=read(newp['source_followups']['path']);oldsrc=read(oldp['source_followups']['path'])
assert newsrc['source_actions']==oldsrc['source_actions']and newsrc['additional_source_followups'][:17]==oldsrc['additional_source_followups']and len(newsrc['additional_source_followups'])==18
selected={r['ordinal']:r for r in read(H+'selected-records-input-v1.json')['records']}
accepted=[]
for sid,n in [('finite-transfer-2609.27799',73)]:
 r=selected[n];accepted.append(dict(id=sid,record_id=r['id'],successor_test_id=r['id'].replace('t394-','t395-',1),evidence=[pin(H+'mathematical-adjudication-v1.md'),*r['evidence']]))
write(H+'source-growth-admission-v1.json',dict(schema='Theory394RootSourceGrowthAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_sources=oldp['source_followups'],new_sources=newp['source_followups'],accepted=accepted,reason='Finite homological perturbation executed on the declared changed gasket boundary, with independently reviewed original-metric obstruction; all46literal and17supplemental predecessors preserved, no native original-client cast.'))
print('Root admitted2checked services with exact188prefix and1new persistent source obligations.')
