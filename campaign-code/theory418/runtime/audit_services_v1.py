from common418_v1 import *
import subprocess,sys
sys.path.insert(0,str(ROOT/'apoly'))
import checked_source_service as core

def main():
 ss=read(D/'candidate-service-contract-proposals-v1.json')['services'];by={s['family']:s for s in ss};rows=[]
 for c in read(D/'detached-suite-v1.json')['cases']:
  s=by[c['family']];command=['bash','campaign-code/theory361/run-python.sh',s['implementation']['path'],'--input',c['input']['path']];r=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=180)
  op=D/'responses'/(c['family']+'-'+c['label']+'-v1.json');op.parent.mkdir(exist_ok=True);op.write_text(r.stdout);(op.with_suffix('.stderr')).write_text(r.stderr)
  obj=json.loads(r.stdout);success=r.returncode==0;assert success==c['expected_success'],(c,r.stdout,r.stderr)
  assert not r.stderr,(c,r.stderr)
  if success:assert obj['schema']==s['output_schema'] and obj['automatic_promotions']==0 and obj['native_composable'] is False
  else:assert r.returncode==2 and obj['status']=='GUARD_REJECTED'
  rows.append(dict(family=c['family'],label=c['label'],expected_success=c['expected_success'],returncode=r.returncode,response=pin(op),status='PASS'));print(c['family'],c['label'],'PASS',flush=True)
 put('standalone-runtime-audit-v1.json',dict(schema='Theory418StandaloneRuntimeAudit-v1',status='PASS',cases=rows,automatic_promotions=0))
 backend=[]
 for s in ss:
  for label in ['positive','changed','hostile']:
   out,code=core.execute(s,read(s[label]['path']));assert(code==0)==(label!='hostile');p=put('responses/'+s['family']+'-'+label+'-backend-v1.json',out);backend.append(dict(family=s['family'],label=label,returncode=code,response=p))
 put('backend-compatibility-v1.json',dict(schema='Theory418BackendCompatibility-v1',status='PASS',calls=backend,automatic_promotions=0,public_registry_mutated=False))
 print('PASS backend6')
if __name__=='__main__':main()
