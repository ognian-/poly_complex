"""Root-admitted append-only430 service-table schema correction; no math mutation."""
from pathlib import Path
import json,hashlib,copy
ROOT=Path.cwd();D=Path('campaign-code/theory430/root')
def rd(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(p,j,text=False):
 p=Path(p);assert not p.exists(),p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(j if text else json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n');return pin(p)
common=dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0)
oldq=D/'checked-service-receiver-qualifications-v1.json';inherited=Path('campaign-code/theory429/root/checked-service-receiver-qualifications-v2.json')
q=rd(inherited);assert len(q['qualifications'])==2 and rd(oldq)['qualifications'][:2]==q['qualifications']
repair=put(D/'service-qualification-repair-admission-v1.json',dict(schema='Theory430ServiceQualificationRepairAdmission-v1',decision='Remove incompatible generic rows from the current historical-correction table. Preserve the exact two inherited historical correction rows and every386service contract/hash/guard. New service guards remain mandatory through the retained context dispatcher. No mathematical statement or service execution authority changes.',failed_document=pin(oldq),inherited_exact_corrections=pin(inherited),failure=pin('campaign-code/theory430/review-publication/service-schema-failure-v1.json'),unchanged_contracts=pin(D/'checked-service-contracts-v1.json'),unchanged_dispatcher=pin('apoly/checked_source_service_context_429.py'),implementation=pin(__file__),historical_evidence_rewritten=False,**common))
q.update(previous_qualifications=pin(oldq),restored_historical_corrections=pin(inherited),new_services_guarded_in_contracts=pin(D/'checked-service-contracts-v1.json'),current_schema_repair=repair,**common)
qp=put(D/'checked-service-receiver-qualifications-v2.json',q)
a=rd(D/'publication-admission-v1.json');a.update(previous_admission=pin(D/'publication-admission-v1.json'),service_receiver_qualifications=qp,current_service_schema_repair=repair,installed_public_validation_pending=True)
ap=put(D/'publication-admission-v2.json',a)
r=rd('atlas-deltas/theory430/checked-source-services-v1.json');oldservices=copy.deepcopy(r['services']);r.update(previous_registry=pin('atlas-deltas/theory430/checked-source-services-v1.json'),receiver_qualifications=qp,required_qualification_service_ids=[z['service_id']for z in q['qualifications']],current_authority_decision=ap,current_service_schema_repair=repair)
assert r['services']==oldservices
rp=put('atlas-deltas/theory430/checked-source-services-v2.json',r)
a=rd(D/'checked-service-admission-v1.json');a.update(registry=rp,previous_admission=pin(D/'checked-service-admission-v1.json'),current_service_schema_repair=repair,current_runtime_review_pending=True)
sap=put(D/'checked-service-admission-v2.json',a)
c=rd('theory430-search-current-v1.json');c.update(documentation_revision='theory430-v2',immutable_configuration='theory430-search-current-v2.json',immutable_manual='theory430-search-manual-v2.md',manual='theory430-search-manual-v2.md',previous_documentation_configuration=pin('theory430-search-current-v1.json'),root_publication_admission=ap,current_service_schema_repair=repair,status='Theory430 reviewed mathematics with corrected service qualification schema; closure separate.')
c['checked_source_services'].update(manifest=rp,admission=sap)
c['current_documentation_ancestry']['publication_report']='theory430-scoped-math-publication-v2.json'
c['policy_bound_native_search']['prepare']=c['policy_bound_native_search']['prepare'].replace('theory430-search-current-v1.json','theory430-search-current-v2.json')
cf=put('theory430-search-current-v2.json',c)
m=Path('theory430-search-manual-v1.md').read_text().replace('theory430-search-current-v1.json','theory430-search-current-v2.json').replace('theory430-search-manual-v1.md','theory430-search-manual-v2.md')
m+='\nThe immutable430v1 configuration retains the failed service-table publication for provenance. Use430v2: the historical-correction table contains only its two actual historical corrections; all new services carry their current guards in their admitted contracts and execution context. No original output or failed receipt was rewritten.\n'
mf=put('theory430-search-manual-v2.md',m,True)
p=rd('theory430-scoped-math-publication-v1.json');p.update(previous_publication=pin('theory430-scoped-math-publication-v1.json'),root_publication_admission=ap,checked_service_registry=rp,current_service_schema_repair=repair,configuration=cf,manual=mf)
pp=put('theory430-scoped-math-publication-v2.json',p)
put(D/'service-schema-correction-installation-v1.json',dict(schema='Theory430ServiceSchemaCorrectionInstallation-v1',status='INSTALLED-V2-ALIASES-STILL429',repair=repair,configuration=cf,manual=mf,publication=pp,registry=rp,service_admission=sap,service_count=386,services_and_contract_hashes_unchanged=True,current_aliases_activated=False,**common))
print(json.dumps(dict(status='v2 installed; currentaliases untouched',configuration=cf,manual=mf),indent=2))
