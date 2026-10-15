from common420_v1 import *
import subprocess,concurrent.futures,time,copy
def execute(case):
 family=case['family'];stem=family+'-'+case['label']+'-v1';p=D/'responses'/(stem+'.json');e=D/'responses'/(stem+'.stderr')
 cmd=['bash','campaign-code/theory361/run-python.sh',str(D/(family.replace('-','_')+'_service_v1.py')),'--input',str(path(case['input']['path']))];start=time.monotonic()
 r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=300);p.write_text(r.stdout);e.write_text(r.stderr)
 try:out=json.loads(r.stdout)
 except ValueError:out={}
 passed=(r.returncode==0 and out.get('status')in['PASS','budget-stop-reachable-checkpoint'])if case['expected_success']else(r.returncode==2 and out.get('status')=='GUARD_REJECTED')
 return dict(**case,passed=passed,returncode=r.returncode,status=out.get('status'),response=pin(p),stderr=pin(e),elapsed_seconds=round(time.monotonic()-start,3),command=cmd)
def main():
 suite=read(D/'detached-suite-v1.json');cases=suite['cases']
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(execute,cases))
 put('service-tests-v1.json',dict(schema='Theory420RuntimeTests-v1',all_pass=all(x['passed']for x in rows),cases=rows,automatic_promotions=0))
 print(json.dumps([(x['family'],x['label'],x['passed'])for x in rows]))
 assert all(x['passed']for x in rows)
 # Pause/resume and changed checkpoint are real state-dependent calls.
 base=read(D/'requests/fair-recorder-changed-v1.json');partial=dict(base,budget=100);pp=put('requests/fair-recorder-partial-v1.json',partial)
 row=execute(dict(family='fair-recorder',label='partial',input=pp,expected_success=True));part=read(row['response']['path']);assert part['status']=='budget-stop-reachable-checkpoint'
 resumed=dict(base,checkpoint=part['checkpoint']);rr=put('requests/fair-recorder-resumed-v1.json',resumed);rrow=execute(dict(family='fair-recorder',label='resumed',input=rr,expected_success=True));res=read(rrow['response']['path']);full=read(D/'responses/fair-recorder-changed-v1.json');assert res['checkpoint']==full['checkpoint']and res['events']==full['events']
 forged=copy.deepcopy(resumed);forged['checkpoint']['head']+=1;fr=put('requests/fair-recorder-forged-v1.json',forged);frow=execute(dict(family='fair-recorder',label='forged',input=fr,expected_success=False));assert frow['passed']
 put('resume-tests-v1.json',dict(schema='Theory420ResumeTests-v1',status='PASS',cases=[row,rrow,frow],same_terminal_checkpoint=True,same_source_event_streams=True,automatic_promotions=0))
if __name__=='__main__':main()
