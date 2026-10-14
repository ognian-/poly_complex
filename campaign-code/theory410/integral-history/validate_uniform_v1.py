from pathlib import Path
import json,subprocess,copy
D=Path(__file__).parent;z=json.load(open(D/'uniform-dispatcher-v1.json'))['rows'][0]['request'];cases=[('positive',z,0),('changed',dict(z,partition_index=1,history=[1,0,1]),0)]
for name,change in [('bool',{'counts':[True]+[1]*80}),('negative',{'counts':[-1]+[1]*80}),('unknown',{'extra':1}),('emptyhistory',{'history':[]}),('badpartition',{'partition_index':4}),('zero',{'counts':[0]*81}),('too-long',{'history':[0]*9})]:cases.append((name,dict(z,**change),2))
rows=[]
for name,q,code in cases:
 ip=D/('uniform-'+name+'-input-v1.json');ip.write_text(json.dumps(q)+'\n');r=subprocess.run(['python3','-B',str(D/'uniform_recorder_v1.py'),'--input',str(ip)],capture_output=True,text=True);assert r.returncode==code,(name,r.stderr);out=json.loads(r.stdout);(D/('uniform-'+name+'-output-v1.json')).write_text(json.dumps(out,indent=2)+'\n');rows.append({'name':name,'exit_code':code,'status':out['status']})
for name,raw in [('duplicate','{"schema":"x","schema":"y"}'),('nonfinite','{"x":NaN}')]:
 ip=D/('uniform-'+name+'-input-v1.json');ip.write_text(raw);r=subprocess.run(['python3','-B',str(D/'uniform_recorder_v1.py'),'--input',str(ip)],capture_output=True,text=True);assert r.returncode==2;out=json.loads(r.stdout);(D/('uniform-'+name+'-output-v1.json')).write_text(json.dumps(out)+'\n');rows.append({'name':name,'exit_code':2,'status':out['status']})
(D/'uniform-service-validation-v1.json').write_text(json.dumps({'schema':'Theory410UniformServiceValidation-v1','rows':rows,'automatic_promotions':0},indent=2)+'\n');print('PASS actualuniformCLI',len(rows))
