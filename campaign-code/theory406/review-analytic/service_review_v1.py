from pathlib import Path
import json,subprocess,sys,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
p={'receiver':'theory403-simple-af','transition':1,'rotation':[0,1,2]}
cases={
 'positive':p,
 'changed':dict(p,transition=3),
 'bounded':dict(p,transition=4),
 'wrong-receiver':dict(p,receiver='binary-quarter-cantor'),
 'wrong-rotation':dict(p,rotation=[1,0,2]),
 'unknown-field':dict(p,claim_native=True),
 'missing-rotation':{k:v for k,v in p.items()if k!='rotation'},
 'boolean-depth':dict(p,transition=True),
 'float-depth':dict(p,transition=1.0),
 'float-rotation':dict(p,rotation=[0.0,1,2]),
 'boolean-rotation':dict(p,rotation=[False,1,2]),
 'non-object':[],
 'null':None,
}
raw={k:json.dumps(v)for k,v in cases.items()}
raw['duplicate-key']='{"receiver":"theory403-simple-af","transition":4,"transition":1,"rotation":[0,1,2]}'
raw['nonfinite-extra']='{"receiver":"theory403-simple-af","transition":1,"rotation":[0,1,2],"foo":NaN}'
raw['malformed']='{"receiver":'
raw['oversize']=json.dumps(dict(p,ignored='a'*5000))
rows=[]
for key,data in raw.items():
 request=D/('service-'+key+'-request-v1.json');request.write_text(data+'\n')
 row={'case':key,'expect_accept':key in ['positive','changed'],'runs':{}}
 for name,path in [('authored',ROOT/'campaign-code/theory406/analytic/af_repair_v1.py'),('strict',D/'af_strict_service_v1.py')]:
  run=subprocess.run([sys.executable,str(path),str(request)],capture_output=True,text=True,cwd=ROOT)
  try:result=json.loads(run.stdout)
  except json.JSONDecodeError:result={'non_json_stdout':run.stdout,'stderr':run.stderr}
  response=D/('service-'+key+'-'+name+'-response-v1.json')
  response.write_text(json.dumps({'exit_code':run.returncode,'response':result},indent=2)+'\n')
  row['runs'][name]={'exit_code':run.returncode,'status':result.get('status'),'response':str(response.relative_to(ROOT))}
 strict=row['runs']['strict'];assert (strict['exit_code']==0 and strict['status']=='checked-instance')==row['expect_accept']
 if not row['expect_accept']:assert strict['exit_code']==2 and strict['status']=='rejected'
 rows.append(row)
# A changed dependency is a separate rejection, not another malformed request.
import importlib.util
sys.dont_write_bytecode=True
spec=importlib.util.spec_from_file_location('strict',D/'af_strict_service_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
k=next(iter(m.DEPENDENCIES));m.DEPENDENCIES[k]='0'*64
try:m.check_request(p)
except RuntimeError as e:dependency={'rejected':True,'guard':str(e)}
else:raise AssertionError('changed dependency accepted')
out={'schema':'Theory406IndependentAFServiceReview-v1','cases':rows,'changed_dependency_guard':dependency,'strict_revision':'t406-review-analytic-af-strict-v1','all_strict_cases_pass':True,'mathematical_result_unchanged':True,'automatic_promotions':0}
(D/'service-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(rows),'CLI cases; changed dependency rejected; authored unsafe cases',[r['case']for r in rows if not r['expect_accept'] and r['runs']['authored']['status']=='checked-instance'])
