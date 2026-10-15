from common417_v1 import *
import subprocess,time,copy

def main():
 suite=read(D/'detached-suite-v1.json');services={s['family']:s for s in read(D/'candidate-service-contract-proposals-v1.json')['services']};rows=[]
 for case in suite['cases']:
  service=services[case['family']];cmd=([str(ROOT/'campaign-code/theory361/run-python.sh')] if service['environment']=='sage' else ['python'])+[str(ROOT/service['implementation']['path']),'--input',str(ROOT/case['input']['path'])]
  start=time.monotonic();proc=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=200);elapsed=time.monotonic()-start
  try:out=json.loads(proc.stdout)
  except Exception:out={'parse_failed':True,'stdout':proc.stdout,'stderr':proc.stderr}
  assert (proc.returncode==0)==case['expected_success'],(case,proc.returncode,out,proc.stderr)
  ref=put('detached/'+case['family']+'-'+case['label']+'-response-v1.json',out);rows.append(dict(case,exit_code=proc.returncode,wall_seconds=elapsed,response=ref,status='PASS'))
  print(case['family'],case['label'],proc.returncode,round(elapsed,3),flush=True)
 reg=read(D/'proposed-service-registry-v1.json');old=read(reg['previous_registry']['path']);assert reg['services'][:len(old['services'])]==old['services']
 put('standalone-runtime-audit-v1.json',dict(schema='Theory417DetachedAudit-v1',status='PASS',cases=rows,inherited_rows_exact=len(old['services']),new_services=5,total_services=len(reg['services']),automatic_promotions=0))
if __name__=='__main__':main()
