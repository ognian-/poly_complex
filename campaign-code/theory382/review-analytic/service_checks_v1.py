"""Direct CLI tests of the proposed reviewed entrypoints, including early stops."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import copy,json,subprocess
P=Path(__file__).resolve().parent;ROOT=P.parents[2];A=ROOT/'campaign-code/theory382/analytic'
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':sha256(b).hexdigest()}
cases=[]
def add(service,label,path,status,code=0):cases.append((service,label,path,status,code))
for label in ['positive','changed','normalizer-stop','refine','equal-rate-tie','common-shift']:
 add('unequal',label,A/f'unequal-{label}-input-v1.json','budget-stop-normalizer-unresolved' if label=='normalizer-stop' else 'checked')
stop=json.loads((A/'unequal-normalizer-stop-input-v1.json').read_text())
for label,key,value in [('stop-string','proposal_intervals','bad'),('stop-bool','proposal_intervals',[[True,'1']]*3),
 ('stop-simplex','proposal_intervals',[['0','0']]*3),('stop-uniform','uniform_interval',['2','3']),
 ('stop-half-input','uniform_interval',None),('stop-uniform-bool','uniform_interval',[False,'1']),
 ('stop-order-bool','order',True),('stop-total-float','total',1.0)]:
 d=copy.deepcopy(stop);d[key]=value;p=P/f'unequal-{label}-input-v1.json';p.write_text(json.dumps(d,indent=2)+'\n')
 add('unequal',label,p,'guard-rejected',2)
for service in ['unequal','radial','stein']:
 for label in ['duplicate','deep','oversize','hostile']:
  add(service,label,A/f'{service}-{label}-input-v1.json','guard-rejected',2)
for label in ['shape-3-2','shape-1-2','zero']:
 add('radial',label,A/f'radial-{label}-input-v1.json','checked')
for label in ['positive','changed']:
 add('stein',label,A/f'stein-{label}-input-v1.json','checked')
for service,base,field,value in [('radial','radial-shape-1-input-v1.json','time',0.5),
 ('radial','radial-shape-1-input-v1.json','terms',True),
 ('stein','stein-positive-input-v1.json','clock',True),
 ('stein','stein-positive-input-v1.json','left_samples',[False]),
 ('stein','stein-positive-input-v1.json','subdivisions',32.0)]:
 d=json.loads((A/base).read_text());d[field]=value;label='typed-'+field
 p=P/f'{service}-{label}-input-v1.json';p.write_text(json.dumps(d,indent=2)+'\n');add(service,label,p,'guard-rejected',2)
scripts={'unequal':P/'unequal_gamma_v2.py','radial':A/'radial_correlation_v1.py','stein':A/'two_leg_stein_v1.py'}
def execute(case):
 service,label,p,status,code=case
 launcher=['python3'] if service=='unequal' else ['./campaign-code/theory361/run-python.sh']
 command=launcher+[str(scripts[service].relative_to(ROOT)),'--input',str(p.relative_to(ROOT))]
 proc=subprocess.run(command,cwd=ROOT,text=True,capture_output=True,timeout=300)
 output=P/f'{service}-{label}-output-v1.json';output.write_text(proc.stdout)
 result=json.loads(proc.stdout);assert proc.returncode==code,(label,proc.returncode,proc.stderr)
 assert result['status']==status,(label,result)
 assert result.get('automatic_promotions')==0
 return {'service':service,'label':label,'command':command,'input':pin(p),'output':pin(output),
         'exit_code':proc.returncode,'status':status,'stderr':proc.stderr}
with ThreadPoolExecutor(max_workers=3) as pool:rows=list(pool.map(execute,cases))
result={'schema':'Theory382AnalyticReviewedCLIChecks-v1','status':'PASS','checks':rows,
        'case_count':len(rows),'guard_rejections':sum(x['exit_code']==2 for x in rows),
        'valid_arithmetic_stops':sum(x['status'].startswith('budget-stop') for x in rows),
        'primary_files_changed':False,'automatic_promotions':0}
(P/'service-checks-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','case_count','guard_rejections','valid_arithmetic_stops']}))
