"""Actual candidate-wrapper CLI checks, distinct from installed public execution."""
from common_v1 import *
from concurrent.futures import ThreadPoolExecutor
import subprocess,sys
def main():
 s=Store();cp=pin(OWN+'service-inputs-v1/candidate-service-contracts.json');contracts=s.checked(cp)['services'];tasks=[]
 for r in contracts:
  for kind in ['positive','changed']:tasks.append((r,kind,r[kind],0,'checked'))
 integral=[r for r in contracts if r['id'].startswith('t429-integral-')]
 for i,r in enumerate(integral):tasks.append((r,'wrong-operation',integral[(i+1)%len(integral)]['positive'],2,'guard-rejected'))
 duplicate=write_owned(OWN+'service-checks-v1/duplicate-request.json',b'{"schema":"x","schema":"y"}\n',True)
 nonfinite=write_owned(OWN+'service-checks-v1/nonfinite-request.json',b'{"x":NaN}\n',True)
 for r in [contracts[0],integral[0],contracts[-1]]:
  tasks.extend([(r,'duplicate',duplicate,2,'guard-rejected'),(r,'nonfinite',nonfinite,2,'guard-rejected')])
 def call(task):
  r,kind,p,code,status=task;cmd=[sys.executable,'-B',r['implementation']['path'],r['id'],p['path']];out=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=300);value=parse(out.stdout)
  result=dict(id=r['id'],case=kind,input=p,command=cmd,returncode=out.returncode,response=value,stderr=out.stderr.decode(),expected_returncode=code,expected_status=status,passed=out.returncode==code and value.get('status')==status)
  pinout=write_owned(OWN+'service-checks-v1/'+r['id']+'-'+kind+'.json',result);return dict(id=r['id'],case=kind,passed=result['passed'],receipt=pinout)
 with ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(call,tasks))
 result=write_owned(OWN+'service-checks-v1/validation.json',dict(schema='Theory429StagedServiceValidation-v1',status='PASS'if all(r['passed']for r in rows)else'FAIL',contracts=cp,checks=len(rows),positive_and_changed=28,wrong_operation=4,raw_json_refusals=6,rows=rows,actual_public_dispatcher_execution=False,automatic_promotions=0));s.finish();print(json.dumps(result,indent=2));need(all(r['passed']for r in rows),'A staged service call failed')
if __name__=='__main__':main()
