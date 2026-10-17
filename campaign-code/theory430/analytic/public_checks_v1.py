from pathlib import Path
import subprocess,concurrent.futures,json,copy,hashlib
D=Path(__file__).parent
spec={
 'period':('period_continuation_v1.py',json.load(open(D/'period-changed-request-v1.json')),'level',0),
 'cm':('cm_period_v1.py',dict(degree=7,scale='3/2'),'degree',4),
 'gamma':('gamma_density_v1.py',dict(alpha='3/4',x='3/2',cutoff='48'),'alpha','5/4'),
 'entropy':('entropy_boundary_v1.py',dict(head_pair=[2,42],tail_level=3,time='1/4096',regularization='1/16'),'tail_level',0),
 'af':('cable_core_v1.py',dict(level=2,laplace_parameter='2',retained_vertex=40),'level',0),
 'pd':('witt_transport_v1.py',dict(thickness=30,length=5,h_coefficients=[1,2,1],specialize=1),'thickness',31),
 'bits':('gamma_bits_v1.py',dict(shape='3/2',x='2',precision=40),'fresh_independent_uniform',False),
 'npt':('npt_product_v1.py',dict(delta='1/2000',corner_weight='11/20'),'delta','1/2'),
 'physical':('physical_stationary_guard_v1.py',dict(pair=[9,11]),'pair',[0,1])}
tasks=[]
for k,(code,changed,bkey,bval)in spec.items():
 old=json.load(open(D/(k+'-original-request-v1.json')));changed=dict(old,**changed)
 cases={'original':old,'changed':changed,'wrong-receiver':dict(old,receiver='otherreceiver'),'extra':dict(old,extra=0),'boolean':dict(old,**{('precision' if k=='bits'else bkey):True}),'guard':dict(old,**{bkey:bval})}
 for case,z in cases.items():tasks.append((k,code,case,json.dumps(z),case in['original','changed']))
 tasks.extend([(k,code,'duplicate','{"schema":"x","schema":"y"}',False),(k,code,'nonfinite','{"x":NaN}',False)])
def go(task):
 k,code,case,body,pos=task;req=D/(k+'-public-'+case+'-request-v1.json');req.write_text(body+'\n');cmd=(['python3','-B']if k in['pd','physical']else['bash','campaign-code/theory361/run-python.sh'])+[str(D/code),str(req)];p=subprocess.run(cmd,capture_output=True,text=True);out=D/(k+'-public-'+case+'-output-v1.json');out.write_text(p.stdout);err=D/(k+'-public-'+case+'-stderr-v1.txt');err.write_text(p.stderr)
 try:z=json.loads(p.stdout)
 except Exception:z={}
 ok=(p.returncode==0 and z.get('status')=='PASS')if pos else(p.returncode==2 and z.get('status')=='REJECT')
 row=dict(service=k,case=case,command=cmd,expected_positive=pos,returncode=p.returncode,status=z.get('status'),PASS=ok,output=str(out),stderr=str(err));print(k,case,ok,flush=True);return row
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:rows=list(ex.map(go,tasks))
(D/'public-checks-v1.json').write_text(json.dumps(dict(schema='Theory430AnalyticPublicChecks-v1',rows=rows,calls=len(rows),positive_count=sum(x['expected_positive']for x in rows),all_pass=all(x['PASS']for x in rows),automatic_promotions=0),indent=2)+'\n');print('PASS'if all(x['PASS']for x in rows)else'FAIL',len(rows))
