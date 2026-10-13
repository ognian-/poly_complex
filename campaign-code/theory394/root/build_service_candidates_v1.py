"""Candidate contracts only; fresh runtime review and root admission remain required."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory394/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,v):
    b=(json.dumps(v,sort_keys=True,indent=2)+'\n').encode();p=R/p
    if p.exists():assert p.read_bytes()==b,p
    else:p.write_bytes(b)
oldpath='atlas-deltas/theory393/checked-source-services-v1.json';old=read(oldpath)
base=dict(schema='Theory394GasketPerturbationInput-v1',receiver='declared-rational-perturbation-of-six-cell-gasket')
examples={
 'gasket-positive':dict(base,alpha='1',beta='1'),
 'gasket-changed':dict(base,alpha='2/3',beta='-4/5'),
 'gasket-hostile':dict(base,alpha='1',beta='1',receiver='original-unperturbed-gasket'),
 'trace-positive':dict(schema='Theory394TraceRequest-v1',receiver='classical',t=dict(real='-4',imag='1'),absolute_bits=30),
 'trace-changed':dict(schema='Theory394TraceRequest-v1',receiver='matrix',t=dict(real='3/2',imag='2/3'),absolute_bits=30),
 'trace-hostile':dict(schema='Theory394TraceRequest-v1',receiver='classical',t=dict(real='1/2',imag='0'),absolute_bits=30)}
for name,data in examples.items():freeze(H+'experiments/'+name+'-input-v1.json',data)
rows=[]
def add(sid,name,module,inschema,outschema,prefix,deps,proofs,guards,sources):
    rows.append(dict(id=sid,name=name,input_schema=inschema,output_schema=outschema,
      implementation=pin(H+module),environment='sage',arguments=['--input','{input}'],
      dependencies=[pin(p)for p in deps],evidence=[pin(p)for p in proofs],guards=guards,
      **{k+'_example':pin(H+'experiments/'+prefix+'-'+k+'-input-v1.json')for k in ('positive','changed','hostile')},
      max_input_bytes=4000,timeout_seconds=180,capability='checked-instance',native_source_port=False,
      native_composable=False,automatic_promotions=0,source_mechanisms=sources,
      command='python3 apoly/checked_source_service_qualified.py execute '+sid+' --input PATH.json',
      authority='Candidate separately callable checked instance. Mathematical proof and native composition remain separate; root admission pending.'))
add('t394-gasket-finite-perturbation-checker','Finite homological perturbation and changed-metric chain guard',
    'gasket_perturbation_file_service_v1.py','Theory394GasketPerturbationInput-v1','Theory394GasketPerturbationWitness-v1','gasket',
    [H+'gasket_perturbation_service_v1.py','campaign-code/theory391/root/experiments/positive-c-input-v1.json','campaign-code/theory361/run-python.sh'],
    [H+'root-derivations-v1.md',H+'gasket-perturbation-service-validation-v1.json'],
    ['Declared rational perturbation of the actual six-cell vector space; this does not realize an unspecified RDIC attachment.',
     'Finite nilpotent homological perturbation only; source geometry, locality and cyclic structure remain separate.',
     'Oblique chain retraction, Euclidean image projection and changed positive split metric have different guards; inspect the exact returned defects.'],
    ['finite-transfer-2609.27799'])
add('t394-certified-triangular-trace','Rigorous complex trace enclosure with distinct classical and matrix multiplicities',
    'trace_file_service_v1.py','Theory394TraceRequest-v1','Theory394TraceWitness-v1','trace',
    [D+'analytic/trace_service_v1.py','campaign-code/theory361/run-python.sh'],
    [D+'analytic/primary-proofs-v1.md',D+'analytic/trace-strict-validation-v1.json'],
    ['Exact rational complex time; declared classical or matrix receiver; absolute precision20..200 bits.',
     'Compact execution budget abs(Re t)+abs(Im t)<=10 and explicit pole-box rejection; no global execution claim.',
     'Rigorous integral and global-tail enclosure supplies the requested width; no original geometric trace or state map is inferred.'],
    ['pearson-bellissard-0802.1336v2','complex-heat-math0609429'])
freeze(H+'proposed-service-registry-v1.json',dict(schema='Theory394CandidateCheckedServiceRegistry-v1',
    previous_registry=pin(oldpath),inherited_services=len(old['services']),new_services=len(rows),services=old['services']+rows,
    receiver_qualifications=old['receiver_qualifications'],required_qualification_service_ids=old['required_qualification_service_ids'],
    root_adjudicated=False,automatic_promotions=0,native_ports=0))
print(len(old['services']),'+',len(rows),'candidate contracts; no admission')
