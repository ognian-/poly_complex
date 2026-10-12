"""Propose literal bounded contracts; no root registry admission occurs."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory391/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);b=(json.dumps(v,indent=2,sort_keys=True)+'\n').encode()
 if q.exists():assert q.read_bytes()==b, 'Frozen proposal changed '+p
 else:q.write_bytes(b)
 return pin(p)
rows=[]
def add(sid,name,script,inschema,outschema,pos,changed,hostile,deps,evidence,guards,env='python',args=None,timeout=120):
 rows.append(dict(id=sid,name=name,input_schema=inschema,output_schema=outschema,implementation=pin(script),arguments=args or ['--input','{input}'],environment=env,dependencies=[pin(p)for p in sorted(set(deps))if p!=script],evidence=[pin(p)for p in evidence],guards=guards,positive_example=pin(pos),changed_example=pin(changed),hostile_example=pin(hostile),max_input_bytes=4000,timeout_seconds=timeout,capability='checked-instance',native_source_port=False,native_composable=False,automatic_promotions=0,source_mechanisms=[],command='python3 apoly/checked_source_service_qualified.py execute '+sid+' --input PATH.json',authority='Candidate bounded exact instance; accompanying written geometry/analysis remains separately scoped. Root admission pending.'))
closure=read('campaign-code/theory390/root/cube-dependency-closure-v1.json')
add('t391-adjacent-cube-scale-gluing','Actual adjacent Work2 cube scales and integral gluing',D+'root/adjacent_cube_gluing_v1.py','AdjacentCubeScaleGluingInput-v1','AdjacentCubeScaleGluingResult-v1',D+'root/experiments/glue3-input-v1.json',D+'root/experiments/glue2-wrap-input-v1.json',D+'root/experiments/service-retained-four-cell-input-v1.json',['campaign-code/theory361/run-python.sh']+[p['path']for p in closure['repository_modules']]+closure['explicit_data'],[D+'root/root-derivations-v1.md',D+'root/experiments/service-validation-v1.json'],['Only two adjacent actual addressed cubes, one to three sorted axes; full85/95 attachment and closing third edge absent.','Three integral scale lattices differ; positive scales on connected local cubes do not identify disconnected Cantor cohomology.'],env='sage')
q=dict(read(D+'geometry/service-proposals-v1.json')['services'][0]['input_example'],schema='Theory391BoundedChowProjectorInput-v1')
fixtures={}
for name,changes in [('positive',{}),('changed',dict(t=2,base='F3',transport='diagonal-order2-quotient',coefficient_ring='Q')),('hostile',dict(receiver='arbitrary-CM15'))]:
 z=dict(q,**changes);fixtures[name]=write(D+'root/experiments/chow-'+name+'-public-input-v2.json',z)['path']
add('t391-relative-product-chow-projector-degree-check','Actual relative product Chow projector coefficient check',D+'root/chow_public_service_v2.py','Theory391BoundedChowProjectorInput-v1','Theory391BoundedChowProjectorCheck-v1',fixtures['positive'],fixtures['changed'],fixtures['hostile'],[D+'geometry/chow_projector_service_v1.py'],[D+'geometry/geometry-derivations-v1.md',D+'geometry/quotient-primitivity-proof-v1.md',D+'geometry/service-validation-v1.json'],['Declared C7xC11 relative receiver, dimension8 and cohomological-pushforward variance; source curves and quotient norm line justified by written proof.','Retain signed choice t. Diagonal2quotient half normalization is not integral; no originalCM15 H1 or arbitrary Hodge cycle produced.'])
for s in read(D+'analytic/callable-contracts-v1.json')['services']:
 src=pin(s['source']['path'])['path'];deps=['campaign-code/theory361/run-python.sh']+([s['dependency']['path']]if s.get('dependency')else[])
 add(s['id'],s['id'].replace('-',' '),D+'root/analytic_public_service_v1.py',s['schema'],s['schema'].replace('-v1','Result-v1'),s['valid_input']['path'],s['valid_changed_input']['path'],s['hostile_input']['path'],deps+[src,D+'analytic/joint_gamma_v1.py',D+'analytic/canonical_pb_v1.py'],[D+'analytic/primary-proofs-v1.md',D+'analytic/callable-contracts-v1.json'],[s['domain'],s['guards'],'Written canonical state/domain or probability law proof is distinct from finite exact checker arithmetic; no native realization or physical-stream cast.'],env='sage')
s=read(D+'integral-history/service-proposals-v1.json')['services'][0]
add(s['id'],'Addressed Conduche subdivision and retained phase components',s['script']['path'],s['input_schema'],s['output_schema'],s['positive_input']['path'],s['changed_input']['path'],s['hostile_input']['path'],[],[D+'integral-history/integral-derivations-v1.md',D+'integral-history/validation-v1.json'],[s['guard'],'Unique factorization is on declared positive two-colour paths; product adjacency is reducible and originalG boundary remains absent.'])
old=read('atlas-deltas/theory390/checked-source-services-v1.json');assert len(rows)==5
write(D+'root/proposed-service-registry-v2.json',dict(schema='Theory391CandidateCheckedServiceRegistry-v1',previous_registry=pin('atlas-deltas/theory390/checked-source-services-v1.json'),inherited_services=len(old['services']),new_services=5,services=old['services']+rows,receiver_qualifications=old['receiver_qualifications'],required_qualification_service_ids=old['required_qualification_service_ids'],root_adjudicated=False,automatic_promotions=0,native_ports=0))
print('Frozen five candidate contracts,182total; not admitted.')
