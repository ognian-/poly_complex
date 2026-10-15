from pathlib import Path
import subprocess,json,hashlib,sys
D=Path(__file__).parent;rows=[]
for script,glob in [('multiplication_recorder_v1.py','multiply-request-*-v1.json'),('retained_coupling_sampler_v1.py','sampler-request-*-v1.json')]:
 for p in sorted(D.glob(glob)):
  cmd=[sys.executable,str(D/script),'--input',str(p)];r=subprocess.run(cmd,capture_output=True,text=True);out=json.loads(r.stdout);expected='GUARD_REJECTED'if'hostile'in p.name else'BUDGET_EXHAUSTED'if'budget'in p.name else'NEEDS_MORE_BITS'if'short'in p.name else'PASS'if'multiply'in p.name else'SAMPLED';assert out['status']==expected,(p,out)
  (D/p.name.replace('request-','response-')).write_text(r.stdout)
  if out['status']=='PASS':
   a,b=out['left'],out['right'];T=a*a*b*b+2*a*b*b+2*a*a+5*a*b+5*a+2;assert out['source_steps']==T
   assert out['recorder_steps']==T*T+7*T-2*sum(z['next_head']for z in out['source_macro_history'])
  rows.append({'command':cmd,'exit_code':r.returncode,'expected_status':expected,'actual_status':out['status'],'stdout_sha256':hashlib.sha256(r.stdout.encode()).hexdigest(),'stderr':r.stderr})
(D/'public-cli-validation-v1.json').write_text(json.dumps({'schema':'Theory414IntegralPublicCLIValidation-v1','status':'PASS','rows':rows,'automatic_promotions':0},indent=2)+'\n');print('PASS',len(rows),'actual public CLI changed/zero/hostile/budget/prefix checks')
