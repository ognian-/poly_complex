from common421_v1 import *
import subprocess,time,concurrent.futures

def invoke(case):
 services=read(D/'candidate-service-contract-proposals-v1.json')['services'];s=next(s for s in services if s['family']==case['family']);start=time.monotonic()
 p=subprocess.run(['bash','campaign-code/theory361/run-python.sh',s['implementation']['path'],'--input',case['input']['path']],cwd=ROOT,capture_output=True,text=True,timeout=300)
 op=D/'responses'/(case['family']+'-'+case['label']+'-v1.json');op.parent.mkdir(exist_ok=True);op.write_text(p.stdout)
 try:o=json.loads(p.stdout);ok=p.returncode==0 and o.get('status')=='PASS'
 except Exception:o={};ok=False
 return dict(**case,exit_code=p.returncode,actual_success=ok,expectation_met=ok==case['expected_success'],response=pin(op),stderr=p.stderr,elapsed_seconds=round(time.monotonic()-start,4),actual_status=o.get('status'),automatic_promotions=0)
def main():
 cases=read(D/'detached-suite-v1.json')['cases']
 with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
  rows=list(ex.map(invoke,cases))
 out=dict(schema='Theory421DetachedServiceTests-v1',status='PASS'if all(r['expectation_met']for r in rows)else'FAIL',cases=rows,case_count=len(rows),success_count=sum(r['actual_success']for r in rows),hostile_rejections=sum(not r['actual_success']and not r['expected_success']for r in rows),native_composable=False,automatic_promotions=0)
 put('service-tests-v1.json',out);print(out['status'],len(rows));print([(r['family'],r['label'],r['stderr'][-200:])for r in rows if not r['expectation_met']])
if __name__=='__main__':main()
