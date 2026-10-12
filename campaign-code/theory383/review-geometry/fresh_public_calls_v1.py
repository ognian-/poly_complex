import json,pathlib,subprocess,hashlib,time
P=pathlib.Path(__file__).parent;G=P.parent/'geometry';rows=[]
services=[('bar3','bar_degree3_v1.py','sage'),('k3-product','k3_product_correspondence_v1.py','python'),('supported-rees','supported_rees_v1.py','python')]
for name,script,env in services:
 positive=json.loads((G/(name+'-positive-input-v1.json')).read_text());changed=dict(positive)
 if name=='bar3':changed.update(rank=3,scale=5);invalid=[dict(positive,rank=True),dict(positive,requested_comparison='strict-Frobenius-DGA'),dict(positive,rank=11)]
 elif name=='k3-product':changed.update(finite_branch_points=[-5,-2,0,7,11],coefficient_ring='Z[1/6]');invalid=[dict(positive,finite_branch_points=[0,1,2,3,3]),dict(positive,claim_integral_isomorphism=True),dict(positive,exponent=True)]
 else:changed.update(a=-2,b=3,torus_mode='two-boundary-axes');invalid=[dict(positive,a=0,b=0),dict(positive,claim_logCY=True),dict(positive,full_boundary=False)]
 cases=[('positive',positive,0),('fresh-changed',changed,0)]+[('fresh-hostile-'+str(i),v,2)for i,v in enumerate(invalid)]
 cases+=[('duplicate',None,2),('nondict',[],2)]
 for label,value,expected in cases:
  raw=json.dumps(value)if label!='duplicate'else '{"schema": "bad",'+json.dumps(positive)[1:]
  inp=P/(name+'-'+label+'-input-v1.json');inp.write_text(raw+'\n');cmd=(['campaign-code/theory361/run-python.sh']if env=='sage'else['python3'])+[str(G/script),'--input',str(inp)]
  start=time.monotonic();r=subprocess.run(cmd,capture_output=True,text=True,timeout=60);elapsed=time.monotonic()-start
  out=P/(name+'-'+label+'-output-v1.json');out.write_text(r.stdout);parsed=json.loads(r.stdout)
  assert r.returncode==expected,(cmd,r.returncode,r.stderr,parsed)
  assert parsed['automatic_promotions']==0
  if expected==0:assert parsed['native_ports']==0
  if name=='bar3'and label=='fresh-changed':assert parsed['cohomology_ranks']==[3,3,1]
  if name=='supported-rees'and label=='fresh-changed':assert parsed['central_integral']is False and parsed['central_reduced_components']==2
  rows.append({'service':name,'case':label,'command':cmd,'exit_code':r.returncode,'status':parsed['status'],'elapsed_seconds':elapsed})
(P/'fresh-public-calls-v1.json').write_text(json.dumps({'status':'PASS','direct_CLI_calls':rows,'count':len(rows),'scope':'Direct child CLI, not a claim that a separately parsing public dispatcher rejects duplicate keys.','automatic_promotions':0},indent=2)+'\n');print('PASS',len(rows),flush=True)
