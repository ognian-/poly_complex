from common419_v1 import *
import subprocess,time,sys,concurrent.futures

def run(c,services):
 s=services[c['family']];out=D/'responses'/(c['family']+'-'+c['label']+'-v1.json');cmd=(['bash','campaign-code/theory361/run-python.sh']if s['environment']=='sage'else[sys.executable])+[s['implementation']['path'],'--input',c['input']['path']]
 start=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=s['timeout_seconds']);out.write_text(p.stdout);(out.with_suffix('.stderr')).write_text(p.stderr)
 try:r=json.loads(p.stdout)
 except Exception:r={}
 ok=(p.returncode==0 and r.get('schema')==s['output_schema'])if c['expected_success']else(p.returncode==2 and r.get('status')=='GUARD_REJECTED')
 return dict(c,command=cmd,exit_code=p.returncode,passed=ok,response=pin(out),stderr=pin(out.with_suffix('.stderr')),elapsed_wall_seconds=round(time.monotonic()-start,3),actual_status=r.get('status'),reason=r.get('reason'))
def main():
 services={r['family']:r for r in read(D/'candidate-service-contract-proposals-v1.json')['services']};cases=read(D/'detached-suite-v1.json')['cases'];rows=[]
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:
  for r in pool.map(lambda c:run(c,services),cases):rows.append(r);print(r['family'],r['label'],r['passed'],r['elapsed_wall_seconds'],flush=True)
 put('standalone-runtime-audit-v1.json',dict(schema='Theory419StandaloneRuntimeAudit-v1',status='PASS'if all(r['passed']for r in rows)else'FAIL',rows=rows,actual_invocations=len(rows),automatic_promotions=0));assert all(r['passed']for r in rows)
if __name__=='__main__':main()
