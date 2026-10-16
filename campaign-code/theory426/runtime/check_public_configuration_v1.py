"""Exercise immutable public configuration without changing any current alias."""
from pathlib import Path
import json,subprocess,sys,hashlib,concurrent.futures,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;P=D/'public-configuration-v1';P.mkdir(exist_ok=True)
CONFIG='theory426-search-current-v1.json';MANUAL='theory426-search-manual-v1.md'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R))if p.is_absolute()else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cfg=json.loads((R/CONFIG).read_text());registry=json.loads((R/cfg['checked_source_services']['manifest']['path']).read_text());old=json.loads((R/'atlas-deltas/theory425/checked-source-services-v1.json').read_text())
assert registry['services'][:314]==old['services'] and len(registry['services'])==325
new=registry['services'][314:];assert len(new)==11 and all(r['native_source_port']is False and r['native_composable']is False and r['automatic_promotions']==0 for r in new)
cases=[]
for r in new:
 for name,input in [('positive',r['positive']['path']),('changed',r['changed']['path']),('hostile','campaign-code/theory426/runtime/requests/'+r['family']+'-wrong-receiver.json')]:
  cmd=[sys.executable,'-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute',r['id'],'--input',input];cases.append((r['id']+'-'+name,cmd,name!='hostile'))
def call(case):
 name,cmd,accept=case;started=time.monotonic();p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=180);out=P/(name+'.json');err=P/(name+'.stderr');out.write_text(p.stdout);err.write_text(p.stderr)
 v=json.loads(p.stdout or p.stderr);status=v.get('status');passed=(p.returncode==0 and status=='checked')if accept else(p.returncode==2 and status=='guard-rejected')
 if accept:
  assert v['native_source_port']is False and v['automatic_promotions']==0 and v['atlas_mutated']is False
  if name=='t426-c49-period-coordinates-checked-v1-changed':assert v['output']['conditional']is True and v['output']['existence_certified']is False and v['output']['result']['result']['existence_certified']is False
 return dict(name=name,command=cmd,returncode=p.returncode,status=status,expected_accept=accept,pass_check=passed,seconds=time.monotonic()-started,stdout=pin(out),stderr=pin(err))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:results=list(ex.map(call,cases))
out=dict(schema='Theory426PublicServiceConfigurationChecks-v1',status='PASS'if all(r['pass_check']for r in results)else'FAIL',current_configuration=pin(R/CONFIG),current_manual=pin(R/MANUAL),service_count=325,unchanged_old_prefix=314,new_services=11,actual_public_CLI_calls=len(results),checks=results,automatic_promotions=0)
(D/'public-service-configuration-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],calls=len(results),failed=[r['name']for r in results if not r['pass_check']])))
