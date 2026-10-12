from pathlib import Path
import json,hashlib,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory392/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,j):
 t=R/p;t.parent.mkdir(parents=True,exist_ok=True);assert not t.exists(),p;t.write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
runtime=read(D+'review-runtime/review-v1.json');assert runtime['status']=='PASS'and runtime['new_services']==4
path=H+'proposed-service-registry-v3.json';reg=read(path);old=read('atlas-deltas/theory391/checked-source-services-v1.json')
assert reg['services'][:182]==old['services']and len(reg['services'])==186 and runtime['candidate_registry']==pin(path)
reg.update(schema='CheckedSourceServiceRegistry-v2',root_adjudicated=True,candidate_registry=pin(path))
regpath='atlas-deltas/theory392/checked-source-services-v1.json';write(regpath,reg)
sys.path.insert(0,str(R/'apoly'));from checked_source_service import canonical
write(H+'checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-CHECKED-INSTANCES',registry=pin(regpath),runtime_validation=pin(D+'review-runtime/review-v1.json'),new_native_ports=0,decisions=[dict(id=row['id'],record_sha256=hashlib.sha256(canonical(row)).hexdigest(),authority='Inherited exact checked contract'if i<182 else'Receiver-local separately callable exact checker; written geometry/analysis and native composition remain distinct',full_parent_closed=False,native_ports=0)for i,row in enumerate(reg['services'])]))
oldp=read('campaign-code/theory391/root/successor-test-portfolio-v1.json');newp=read(H+'successor-test-portfolio-v1.json');newsrc=read(newp['source_followups']['path']);oldsrc=read(oldp['source_followups']['path'])
assert newsrc['source_actions']==oldsrc['source_actions']and newsrc['additional_source_followups'][:10]==oldsrc['additional_source_followups']and len(newsrc['additional_source_followups'])==13
selected={r['ordinal']:r for r in read(H+'selected-records-input-v1.json')['records']}
accepted=[]
for sid,n in [('chambers-2010-relative-gauge',71),('complex-heat-math0609429',34),('holomorphic-subordination-1408.1417',34)]:
 r=selected[n];accepted.append(dict(id=sid,record_id=r['id'],successor_test_id=r['id'].replace('t392-','t393-',1),evidence=[pin(H+'mathematical-adjudication-v1.md'),*r['evidence']]))
write(H+'source-growth-admission-v1.json',dict(schema='Theory392RootSourceGrowthAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_sources=oldp['source_followups'],new_sources=newp['source_followups'],accepted=accepted,reason='New exact relative-gauge expectation on actual endpoint/PF paths and two original complete analytic source applications; all46literal and10supplemental predecessors preserved, no native original-client cast.'))
print('Root admitted4checked services with exact182prefix and3new persistent source obligations.')
