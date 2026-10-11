from pathlib import Path
import json,subprocess,hashlib,time,copy
P=Path(__file__).resolve().parent;ROOT=P.parents[2];G=P.parent/'geometry';runner=ROOT/'campaign-code/theory361/run-python.sh';rows=[]
for label,script in [('codim2','cm11_codim2_lattice_v1.py'),('quotient','cm11_stable_quotient_v1.py')]:
 positive=json.loads((G/f'cm11-{label}-positive-input-v1.json').read_text());changed=json.loads((G/f'cm11-{label}-changed-input-v1.json').read_text())
 if label=='quotient':changed['coefficient_flag']=[1,3,6,8]
 else:changed['coefficient_prime']=2
 cases=[('positive',json.dumps(positive),0),('reviewer-changed',json.dumps(changed),0)]
 hostile=json.loads((G/f'cm11-{label}-hostile-input-v1.json').read_text());cases.append(('hostile',json.dumps(hostile),2))
 for key,val in [('prime',True),('coefficient_prime',True)]:
  x=copy.deepcopy(positive);x[key]=val;cases.append(('boolean-'+key,json.dumps(x),2))
 x=copy.deepcopy(positive);x['claim']=True;cases.append(('extra-key',json.dumps(x),2))
 cases.extend([('null','null',2),('bad-json','{',2),('duplicate-key',json.dumps(positive)[:-1]+',"prime":23}',2),('input-budget',' '*100001+json.dumps(positive),2)])
 if label=='quotient':
  for key,val in [('unsorted',[3,1]),('boolean-flag',[0,True]),('flag-budget',[9])]:
   x=copy.deepcopy(positive);x['coefficient_flag']=val;cases.append((key,json.dumps(x),2))
 else:
  for key,val in [('power',3),('codimension',1),('marking','physical')]:
   x=copy.deepcopy(positive);x[key]=val;cases.append(('wrong-'+key,json.dumps(x),2))
 for name,raw,expected in cases:
  ip=P/f'{label}-{name}-input-v1.json';ip.write_text(raw);start=time.time()
  proc=subprocess.run([str(runner),str(G/script),'--input',str(ip)],cwd='/tmp',capture_output=True,text=True,timeout=250)
  assert proc.returncode==expected,(label,name,proc.returncode,proc.stderr)
  out=json.loads(proc.stdout);assert out['status']==('checked' if expected==0 else 'guard-rejected')
  if expected==0:(P/f'{label}-{name}-output-v1.json').write_text(proc.stdout)
  rows.append({'service':label,'case':name,'returncode':proc.returncode,'status':out['status'],'reason':out.get('reason'),'seconds':time.time()-start,'input_sha256':hashlib.sha256(raw.encode()).hexdigest(),'output_sha256':hashlib.sha256(proc.stdout.encode()).hexdigest(),'cwd':'/tmp'})
  print(label,name,out['status'],flush=True)
P.joinpath('service-checks-v1.json').write_text(json.dumps({'status':'PASS','checks':rows,'automatic_promotions':0},indent=2))
