from pathlib import Path
import json,subprocess,concurrent.futures,copy,hashlib
D=Path(__file__).parent
spec={'period':('period_linear_v1.py',dict(sector=2,t='3/2',level=3),'sector',0),'entropy':('entropy_form_v1.py',dict(head_pair=[2,42],epsilon='1/12',cutoff=7),'cutoff',1),'gamma':('gamma_score_v1.py',dict(alpha='3/2',selection_shape='1/2',x='2'),'x','0'),'af':('cable_memory_v1.py',dict(vertex=40,laplace_parameter='2'),'vertex',81),'pd':('witt_detector_v1.py',dict(target_thickness=30,witt_length=5,coefficient_at_one=2),'target_thickness',31),'bits':('elementary_bits_v1.py',dict(dyadic_numerator=3,dyadic_bits=12,power='3/2',precision=16),'dyadic_bits',1),'npt':('npt_global_v1.py',dict(coherence='1/8',corner_weight='3/5'),'coherence','0')}
alias={'af':'cable'};tasks=[]
spec={k:v for k,v in spec.items()if k=='bits'}
spec['bits']=('elementary_bits_v2.py',*spec['bits'][1:])
for k,(code,changed,bkey,bval)in spec.items():
 original=json.load(open(D/(alias.get(k,k)+'-original-request-v1.json')))
 cases={'original':original,'changed':dict(original,**changed),'wrong-receiver':dict(original,receiver='different-receiver'),'extra':dict(original,extra=0),'boolean':dict(original,**{bkey:True}),'guard':dict(original,**{bkey:bval})}
 for kind,r in cases.items():tasks.append((k,code,kind,json.dumps(r),kind in['original','changed']))
 tasks.extend([(k,code,'duplicate','{"schema":"x","schema":"y"}',False),(k,code,'nonfinite','{"x":NaN}',False)])
def go(task):
 k,code,kind,body,positive=task;req=D/(k+'-public-'+kind+'-request-v2.json');req.write_text(body+'\n');cmd=(['python3','-B']if k in['bits','pd']else['bash','campaign-code/theory361/run-python.sh'])+[str(D/code),str(req)];p=subprocess.run(cmd,capture_output=True,text=True);out=D/(k+'-public-'+kind+'-output-v2.json');out.write_text(p.stdout);err=D/(k+'-public-'+kind+'-stderr-v2.txt');err.write_text(p.stderr)
 try:z=json.loads(p.stdout)
 except Exception:z={}
 ok=(p.returncode==0 and z.get('status')=='PASS')if positive else(p.returncode==2 and z.get('status')=='REJECT')
 return dict(service=k,case=kind,command=cmd,expected_positive=positive,returncode=p.returncode,status=z.get('status'),PASS=ok,output=str(out),stderr=str(err))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:rows=list(ex.map(go,tasks))
(D/'public-checks-v2.json').write_text(json.dumps(dict(schema='Theory429AnalyticPublicChecks-v1',rows=rows,calls=len(rows),positive_count=sum(r['expected_positive']for r in rows),all_pass=all(r['PASS']for r in rows),automatic_promotions=0),indent=2)+'\n');print('PASS'if all(r['PASS']for r in rows)else'FAIL',len(rows),[r for r in rows if not r['PASS']])
