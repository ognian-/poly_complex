from pathlib import Path
import json,subprocess,concurrent.futures,hashlib
D=Path(__file__).parent
S={
'octic-quotient-haar':('octic_quotient_haar_v1.py',dict(sector=2,t='1/2',level=3),('sector',0),('level',True)),
'selected-fractional':('selected_fractional_v1.py',dict(alpha='7/3',selection_shape='2/3',s='2/3',cutoff=24,difference_step='1/128'),('selection_shape','1'),('cutoff',True)),
'noncentral-entropy':('noncentral_entropy_v1.py',dict(head_pair=[2,42],level=3,epsilon='1/4',time='1/4'),('ancilla','typeIII-nontracial'),('level',True)),
'cartier-transition':('cartier_transition_v1.py',dict(target_thickness=28,scaling_index=2),('target_thickness',26),('scaling_index',True)),
'cable-cone':('cable_cone_v1.py',dict(vertex=17,scalar_shift='-2'),('vertex_mass','2'),('vertex',True)),
'reciprocal-bits':('reciprocal_bits_v1.py',dict(alpha='7/3',selection_shape='3/2',attempt=7,tape='101101101001010100110110101001010011001101100101010101010101'),('tape','012'),('attempt',True))}
def pin(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def execute(item):
 key,code,case,z,raw=item;rp=D/f'{key}-public-{case}-request-v1.json';rp.write_text(raw if raw is not None else json.dumps(z));cmd=['bash','campaign-code/theory361/run-python.sh',str(D/code),str(rp)];r=subprocess.run(cmd,capture_output=True,text=True);out=D/f'{key}-public-{case}-output-v1.json';out.write_text(r.stdout);err=D/f'{key}-public-{case}-stderr-v1.txt';err.write_text(r.stderr);v=json.loads(r.stdout);positive=case in ['original','changed'];assert r.returncode==(0 if positive else 2),(key,case,r.returncode,r.stdout,r.stderr);assert v['status']==('PASS'if positive else'REJECT');return dict(service=key,case=case,command=cmd,returncode=r.returncode,request=pin(rp),output=pin(out),stderr=pin(err))
items=[]
for key,(code,change,guard,boolean)in S.items():
 z=json.load(open(D/f'{key}-request-v1.json'))
 for case,mod in [('original',{}),('changed',change),('guard',dict([guard])),('boolean',dict([boolean])),('extra',{'unprovided':1}),('wrong-receiver',{'receiver':'unrelated-geometric-physical-receiver'})]:items.append((key,code,case,z|mod,None))
 raw=json.dumps(z);raw=raw[:-1]+',"receiver":"duplicate"}';items.append((key,code,'duplicate',z,raw))
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:rows=list(ex.map(execute,items))
(D/'public-checks-v1.json').write_text(json.dumps(dict(schema='Theory428AnalyticPublicChecks-v1',rows=rows,count=len(rows),automatic_promotions=0),indent=2)+'\n')
contracts=[]
for key,(code,*_)in S.items():
 rr={r['case']:r for r in rows if r['service']==key};contracts.append(dict(id='t428-'+key+'-checked-v1',kind='checked-instance',code=pin(D/code),request=rr['original']['request'],positive_output=rr['original']['output'],changed_request=rr['changed']['request'],changed_output=rr['changed']['output'],public_invocation=rr['original']['command'],hostile_cases=['guard','boolean','extra','wrong-receiver','duplicate'],validation=pin(D/'public-checks-v1.json'),root_adjudicated=False,automatic_promotions=0,native_composable=False))
(D/'candidate-contracts-v1.json').write_text(json.dumps(dict(schema='Theory428AnalyticCandidateContracts-v1',contracts=contracts,automatic_promotions=0),indent=2)+'\n');print('PASS',len(rows),'strict public CLI calls')
