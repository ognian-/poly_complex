"""Root candidate contracts; no service or native admission occurs here."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory393/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,v):
 b=(json.dumps(v,sort_keys=True,indent=2)+'\n').encode();p=R/p
 if p.exists():assert p.read_bytes()==b,p
 else:p.write_bytes(b)
oldpath='atlas-deltas/theory392/checked-source-services-v1.json';old=read(oldpath)
for name,cells in [('positive',[]),('changed',[0]),('hostile',[0,1,2,3,4,5])]:
 freeze(D+'root/experiments/dpp-'+name+'-input-v1.json',dict(schema='Theory393ConditionalDPPInput-v1',selected_cells=cells))
rows=[]
def add(sid,name,module,env,inschema,outschema,examples,deps,proofs,guards):
 rows.append(dict(id=sid,name=name,input_schema=inschema,output_schema=outschema,
  implementation=pin(module),environment=env,arguments=['--input','{input}'],
  dependencies=[pin(p) for p in deps],evidence=[pin(p) for p in proofs],guards=guards,
  positive_example=pin(examples[0]),changed_example=pin(examples[1]),hostile_example=pin(examples[2]),
  max_input_bytes=4000,timeout_seconds=120,capability='checked-instance',native_source_port=False,
  native_composable=False,automatic_promotions=0,source_mechanisms=[],
  command='python3 apoly/checked_source_service_qualified.py execute '+sid+' --input PATH.json',
  authority='Candidate separately callable exact finite checker. Written infinite statements and native composition are separate; root admission pending.'))
add('t393-conditional-dpp-chain-checker','Actual gasket conditional DPP volume law and exact chain defect',
 D+'root/conditional_dpp_file_service_v1.py','sage','Theory393ConditionalDPPInput-v1','Theory393ConditionalDPPWitness-v1',
 [D+'root/experiments/dpp-'+n+'-input-v1.json' for n in ['positive','changed','hostile']],
 [D+'root/conditional_dpp_service_v1.py','campaign-code/theory391/root/experiments/positive-c-input-v1.json','campaign-code/theory361/run-python.sh'],
 [D+'root/root-derivations-v1.md',D+'root/conditional-dpp-service-validation-v1.json'],
 ['Literal six-cell retained gasket and sorted distinct integer coordinate conditions only. Source selected principal matrix must be nonsingular.',
  'Positive DPP probability law does not imply a chain map: the returned commutator and chain_compatible flag must be inspected.',
  'No geometric realization, choice-free metric, native composition or full parent closure.'])
s=read(D+'integral-history/service-proposals-v1.json')['services'][0]
add(s['id'],'Actual four-colour conditional return-prefix source Laplacian',s['module']['path'],'python',
 s['input_schema'],'Theory393ConditionalLaplacianOutput-v1',[s[k]['path'] for k in ['positive_input','changed_input','hostile_input']],[],
 [D+'integral-history/integral-derivations-v1.md',D+'integral-history/conditional-laplacian-service-validation-v1.json'],
 ['Four literal branchings2..4, period3 and at most96 leaves; retained-start conditional return prefixes only.',
  'Telescoping forced phase edges preserves actual endpoint starts; conditioning changes the global source operator.',
  'No global Dixmier state, original physical law, PF root coupling or native recorder cast.'])
freeze(D+'root/proposed-service-registry-v1.json',dict(schema='Theory393CandidateCheckedServiceRegistry-v1',
 previous_registry=pin(oldpath),inherited_services=len(old['services']),new_services=len(rows),services=old['services']+rows,
 receiver_qualifications=old['receiver_qualifications'],required_qualification_service_ids=old['required_qualification_service_ids'],
 root_adjudicated=False,automatic_promotions=0,native_ports=0))
print(len(old['services']),'+',len(rows),'candidate services; no admission')
