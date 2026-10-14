import json,subprocess,copy,pathlib,hashlib
P=pathlib.Path(__file__).parent
base=json.load(open(P/'reconstruction-positive-v1.json'));changed=json.load(open(P/'reconstruction-changed-v1.json'))
cases=[('positive',base,0),('changed',changed,0)]
inv=copy.deepcopy(base);inv['marking']='rho18-S-times-Eplus-Eomega-Ctransport-diagonal-inverse-v1';cases.append(('inverse',inv,0))
for name,key,value in [('old-marking','marking','rho18-S-times-Eplus-Eomega-Ctransport-v1'),('wrong-schema','schema','Theory403MarkedHodgeInput-v1'),('wrong-field','coefficient_field','Q'),('wrong-ambient','ambient','S-times-S')]:
 q=copy.deepcopy(base);q[key]=value;cases.append((name,q,2))
for name,index,value in [('mixed',38,'1'),('matrix-offdiagonal',121,'1'),('float',22,0.5),('boolean',22,True)]:
 q=copy.deepcopy(base);q['coordinates'][index]=value;cases.append((name,q,2))
rows=[]
for name,q,code in cases:
 p=subprocess.run(['python',str(P/'reconstruction_service_v2.py')],input=json.dumps(q),text=True,capture_output=True);assert p.returncode==code,(name,p.stdout,p.stderr)
 o=json.loads(p.stdout);rows.append({'name':name,'exit_code':p.returncode,'status':o['status'],'reason':o.get('reason'),'output_sha256':hashlib.sha256(p.stdout.encode()).hexdigest(),'cycle_count':len(o.get('signed_ideal_cycles',[]))})
 if code==0:(P/('reconstruction-'+name+'-output-v2.json')).write_text(json.dumps(o,indent=2)+'\n')
 if name=='inverse':assert {x['cycle_id']:x['coefficient']for x in o['signed_ideal_cycles']}=={'D0_times_F1':'1','D1_times_F1':'1','R0_times_F1':'-1'}
text=json.dumps(base);text=text[:-1]+',"schema":"Theory404MarkedHodgeInput-v1"}'
p=subprocess.run(['python',str(P/'reconstruction_service_v2.py')],input=text,text=True,capture_output=True);assert p.returncode==2
rows.append({'name':'duplicate-key','exit_code':2,'status':'rejected','reason':json.loads(p.stdout)['reason']})
(P/'reconstruction-validation-v2.json').write_text(json.dumps({'schema':'Theory404ReconstructionValidation-v2','status':'PASS','cases':rows,'automatic_promotions':0},indent=2)+'\n');print('PASS',len(rows),'final service cases')
