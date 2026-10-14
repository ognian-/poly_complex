from pathlib import Path
import json,subprocess,hashlib
D=Path(__file__).parent;rows=[]
def run(label,entry,z,code):
 p=D/(label+'-input-v1.json');p.write_text(z if isinstance(z,str)else json.dumps(z)+'\n');r=subprocess.run(['python',str(D/entry),'--input',str(p)],capture_output=True,text=True);(D/(label+'-output-v1.json')).write_text(r.stdout);assert r.returncode==code,(label,r.returncode,r.stderr[-1000:]);o=json.loads(r.stdout);rows.append({'label':label,'exit_code':r.returncode,'status':o['status'],'input':str(p),'output':str(D/(label+'-output-v1.json'))});print(label,r.returncode,flush=True)
a=json.load(open(D/'recorder-changed-input-v1.json'));run('allpair-cli-changed','allpair_recorder_v1.py',a,0)
for label,z in [('allpair-unknown',dict(a,unknown=1)),('allpair-bool',dict(a,counts=[True]+a['counts'][1:])),('allpair-negative',dict(a,counts=[-1]+a['counts'][1:])),('allpair-emptyhistory',dict(a,history=[])),('allpair-noninteger',dict(a,counts=[0.5]+a['counts'][1:])),('allpair-duplicate','{"schema":0,"schema":1}'),('allpair-nonfinite','{"schema":NaN}')]:run(label,'allpair_recorder_v1.py',z,2)
for label,p,S in [('conditional-positive',0,[0]),('conditional-changed',3,[1])]:run(label,'conditional_kernel_recorder_v1.py',{'schema':'Theory409ConditionalDPPMachineRequest-v1','partition_index':p,'conditioned_vertices':S},0)
parts=[r['partition']for r in json.load(open('campaign-code/theory402/root/positive-retained-work2-output-v1.json'))['changed_metrics']];bad=next(g for g in parts[0]if len(g)>1)[:2];base={'schema':'Theory409ConditionalDPPMachineRequest-v1','partition_index':0,'conditioned_vertices':[0]}
for label,z in [('conditional-singular',dict(base,conditioned_vertices=bad)),('conditional-bool',dict(base,partition_index=True)),('conditional-duplicatevertices',dict(base,conditioned_vertices=[0,0])),('conditional-unknown',dict(base,unknown=1)),('conditional-duplicatekeys','{"schema":0,"schema":1}'),('conditional-nonfinite','{"schema":NaN}')]:run(label,'conditional_kernel_recorder_v1.py',z,2)
(D/'service-validation-v1.json').write_text(json.dumps({'schema':'Theory409IntegralServicesValidation-v1','rows':rows,'automatic_promotions':0},indent=2)+'\n')
