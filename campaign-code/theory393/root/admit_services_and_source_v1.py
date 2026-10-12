from pathlib import Path
import json,hashlib,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory393/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,j):
 t=R/p;t.parent.mkdir(parents=True,exist_ok=True);assert not t.exists(),p;t.write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
runtime=read(D+'review-runtime/review-v1.json');assert runtime['status']=='PASS'and runtime['new_services']==2
path=H+'proposed-service-registry-v2.json';reg=read(path);old=read('atlas-deltas/theory392/checked-source-services-v1.json')
assert reg['services'][:186]==old['services']and len(reg['services'])==188 and runtime['candidate_registry']==pin(path)
reg.update(schema='CheckedSourceServiceRegistry-v2',root_adjudicated=True,candidate_registry=pin(path))
regpath='atlas-deltas/theory393/checked-source-services-v1.json';write(regpath,reg)
sys.path.insert(0,str(R/'apoly'));from checked_source_service import canonical
write(H+'checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-CHECKED-INSTANCES',registry=pin(regpath),runtime_validation=pin(D+'review-runtime/review-v1.json'),new_native_ports=0,decisions=[dict(id=row['id'],record_sha256=hashlib.sha256(canonical(row)).hexdigest(),authority='Inherited exact checked contract'if i<186 else'Receiver-local separately callable exact checker; written geometry/analysis and native composition remain distinct',full_parent_closed=False,native_ports=0)for i,row in enumerate(reg['services'])]))
oldp=read('campaign-code/theory392/root/successor-test-portfolio-v1.json');newp=read(H+'successor-test-portfolio-v1.json');newsrc=read(newp['source_followups']['path']);oldsrc=read(oldp['source_followups']['path'])
assert newsrc['source_actions']==oldsrc['source_actions']and newsrc['additional_source_followups'][:13]==oldsrc['additional_source_followups']and len(newsrc['additional_source_followups'])==17
selected={r['ordinal']:r for r in read(H+'selected-records-input-v1.json')['records']}
accepted=[]
for sid,n in [('conditional-dpp-2609.20556',72),('cantor-af-2610.01460',71),('tate-1966-integral-hom',69),('catanese-dettweiler-2016-semipositivity',18)]:
 r=selected[n];accepted.append(dict(id=sid,record_id=r['id'],successor_test_id=r['id'].replace('t393-','t394-',1),evidence=[pin(H+'mathematical-adjudication-v1.md'),*r['evidence']]))
write(H+'source-growth-admission-v1.json',dict(schema='Theory393RootSourceGrowthAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_sources=oldp['source_followups'],new_sources=newp['source_followups'],accepted=accepted,reason='Conditional projection on the actual gasket, balanced AF versus graph expectations, integral Tate Hom and actual semipositivity source applications; all46literal and13supplemental predecessors preserved, no native original-client cast.'))
print('Root admitted2checked services with exact186prefix and4new persistent source obligations.')
