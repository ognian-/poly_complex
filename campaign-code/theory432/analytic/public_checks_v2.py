from pathlib import Path
import json,subprocess,hashlib,copy,concurrent.futures
D=Path(__file__).parent
codes={'cm':'cm_divisor_v1.py','period':'period_inverse_v1.py','entropy':'entropy_logdomain_v1.py','af':'cable_memory_bound_v1.py','gamma':'gamma_fisher_v1.py','pd':'witt_fitting_v1.py','physical':'physical_quadratic_v1.py','bits':'erlang_machine_v1.py','npt':'npt_global_v1.py'}
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
deps=json.load(open(D/'runtime-inputs-before-period-fix-v1.json'))['dependencies'];deps=[r for r in deps if '/analytic/'not in r['path']or 'theory432'not in r['path']];deps +=[pin(D/f)for f in list(codes.values())+['service_common_v1.py']]
for p in ['campaign-code/theory430/analytic/sources/5.12.E1.txt','campaign-code/theory401/analytic/james-roynette-yor-0708.3932v2.pdf','campaign-code/theory424/analytic/physical_gaussian_jet_v1.py','campaign-code/theory429/analytic/physical-output-v1.json','campaign-code/theory428/analytic/noncentral_entropy_v1.py']:deps.append(pin(p))
save('runtime-inputs-v1.json',dict(schema='Theory432AnalyticRuntimePins-v1',dependencies=deps,automatic_promotions=0))
changed={'cm':dict(profile='exceptional'),'period':dict(sector=2,center='3/2',observation_offset=['-1/25000','1/50000']),'entropy':dict(head_pair=[1,60],levels=6),'af':dict(vertex=40,time='1/16',derivative_order=3,shift='2'),'gamma':dict(alpha='5/4',selection_shape='1/2'),'pd':dict(offdiagonal=3,reduction_exponent=4),'physical':dict(amplitude=2,branch='power-three-halves-B-minus-half'),'bits':dict(shapes=[3,5],prefixes=['100101011011010110011010','001100110010101010101011'],grid_bits=5),'npt':dict(cells=1200,delta='1/20000')}
fields={'cm':'map_pair','period':'sector','entropy':'levels','af':'vertex','gamma':'alpha','pd':'offdiagonal','physical':'amplitude','bits':'grid_bits','npt':'cells'}
guards={'cm':dict(polarization='restricted-theta-equals-divisor'),'period':dict(center='-1'),'entropy':dict(faithfulness='uniform-lower-bound-claimed'),'af':dict(time='0'),'gamma':dict(alpha='1'),'pd':dict(offdiagonal=2),'physical':dict(amplitude=0),'bits':dict(shapes=[0,3]),'npt':dict(cells=10)}
tasks=[]
for k,code in codes.items():
 base=json.load(open(D/f'{k}-request-v1.json'))
 for case in ['original','changed','guard','boolean','extra','wrong-receiver','duplicate','nonfinite']:
  z=copy.deepcopy(base)
  if case=='changed':z.update(changed[k])
  if case=='guard':z.update(guards[k])
  if case=='boolean':z[fields[k]]=[False,1]if k=='cm'else True
  if case=='extra':z['unexpected']=1
  if case=='wrong-receiver':z['receiver']='unrelated-original-receiver'
  raw=json.dumps(z)
  if case=='duplicate':raw=raw[:-1]+',"schema":"duplicate"}'
  if case=='nonfinite':raw=raw[:-1]+',"nonfinite":NaN}'
  req=D/f'{k}-public-{case}-request-v2.json';req.write_text(raw+'\n');tasks.append((k,case,code,req))
# Critical genuine partial result with all-one prefix.
z=copy.deepcopy(json.load(open(D/'bits-request-v1.json')));z['prefixes']=['11111111','01010101'];req=D/'bits-public-refine-request-v2.json';req.write_text(json.dumps(z)+'\n');tasks.append(('bits','refine',codes['bits'],req))
def work(task):
 k,case,code,req=task;cmd=['bash','campaign-code/theory361/run-python.sh',str(D/code),str(req)];r=subprocess.run(cmd,capture_output=True,text=True,timeout=120);o=D/f'{k}-public-{case}-output-v2.json';e=D/f'{k}-public-{case}-stderr-v2.txt';o.write_text(r.stdout);e.write_text(r.stderr)
 try:x=json.loads(r.stdout);status=x['status'];passed=(status=='PASS'and r.returncode==0)if case in['original','changed','refine']else(status=='REJECT'and r.returncode==2)
 except Exception:status='ERROR';passed=False
 if case=='refine':passed=passed and x.get('original_result',{}).get('status')=='REFINE'
 print(k,case,status,passed,flush=True);return dict(service=k,case=case,command=cmd,request=pin(req),output=pin(o),stderr=pin(e),returncode=r.returncode,status=status,pass_check=passed)
with concurrent.futures.ThreadPoolExecutor(max_workers=4)as pool:rows=list(pool.map(work,tasks))
save('public-checks-v2.json',dict(schema='Theory432AnalyticPublicChecks-v1',rows=rows,calls=len(rows),all_pass=all(r['pass_check']for r in rows),automatic_promotions=0))
assert all(r['pass_check']for r in rows)
