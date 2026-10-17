from common_v1 import *
import subprocess,copy,concurrent.futures,tempfile,shutil
Q=D/'requests';Q.mkdir(exist_ok=True);reqs=[]
def save(n,z,code=0,child=None):
 p=Q/(n+'.json');p.write_text(json.dumps(z,indent=2)+'\n'if not isinstance(z,str)else z);reqs.append((n,p,code,child))
base=dict(schema='Theory431IntegralServiceRequest-v1',operation='twisted-frame-cupi',receiver='original-puncture-module-mod2-frames',claim='scoped-checked-instance',input=dict(frames=[0,3,7,2,6,1,4],seed=71))
save('twisted-valid-0',base);b=copy.deepcopy(base);b['input']['frames']=[2,5,1,7,3,6,0];b['input']['seed']=83;save('twisted-valid-1',b)
for suffix in ['changed-valid2','refine-empty','reject-dependent']:
 z=dict(base,operation='joint-seven-rule-recorder',receiver='original411-joint-finite-machine',input=read(D/f'recorder-request-{suffix}-v1.json'));save('recorder-'+suffix,z,child={'changed-valid2':'PASS','refine-empty':'REFINE','reject-dependent':'REJECT'}[suffix])
for name,field,value in [('badreceiver','receiver','unmarked-surrogate'),('overclaim','claim','global-Postnikov-proof'),('unknown','operation','unregistered')]:
 z=copy.deepcopy(base);z[field]=value;save(name,z,2)
z=copy.deepcopy(base);z['input']['frames'][0]=8;save('bad-frame',z,2)
z=copy.deepcopy(base);z['input']['seed']=True;save('bad-seed',z,2)
save('duplicate','{"schema":1,"schema":2}',2);save('nonfinite','{"x":NaN}',2);save('oversize',' '*32769,2)
def run(row):
 name,p,code,child=row;c=subprocess.run(['python','-B',str(D/'checked_services_v1.py'),str(p)],cwd=R,capture_output=True,text=True,timeout=360);out=json.loads(c.stdout);assert c.returncode==code,(name,c.returncode,c.stderr,c.stdout)
 if child:assert out['result']['original_result']['status']==child
 return dict(name=name,input=pin(p),exitcode=c.returncode,output=out,child_expected=child)
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:rows=list(ex.map(run,reqs))
# Isolated corruption checks preserve every actual source file.
for kind in ['manifest','dependency']:
 root=D/f'hostile-{kind}-root';svc=root/'campaign-code/theory431/integral-history';svc.mkdir(parents=True,exist_ok=True)
 shutil.copy2(D/'checked_services_v1.py',svc/'checked_services_v1.py');shutil.copy2(D/'service-pins-v1.json',svc/'service-pins-v1.json')
 for p in read(D/'service-pins-v1.json')['pins']:
  dest=root/p['path'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/p['path'],dest)
 target=svc/'service-pins-v1.json'if kind=='manifest'else root/read(D/'service-pins-v1.json')['pins'][0]['path'];target.write_bytes(target.read_bytes()+b'\n');c=subprocess.run(['python','-B',str(svc/'checked_services_v1.py'),str(Q/'twisted-valid-0.json')],cwd=R,capture_output=True,text=True);o=json.loads(c.stdout);assert c.returncode==2 and ('changed'in o['error']);rows.append(dict(name='isolated-'+kind,exitcode=c.returncode,output=o))
write('public-service-checks-v1.json',dict(schema='Theory431PublicServiceChecks-v1',status='PASS',rows=rows,calls=len(rows),native=False,automatic_promotions=0));print('PASS',len(rows),'publicCLI checks',flush=True)
