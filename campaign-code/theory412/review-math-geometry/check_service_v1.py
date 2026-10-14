import json,subprocess,pathlib,hashlib
D=pathlib.Path(__file__).parent
p=pathlib.Path('campaign-code/theory412/root/marking/principal_function_service_v1.py');d=json.load(open('campaign-code/theory412/root/marking/norm-branch-principal-data-v1.json'))
r=[sum(((-1)**i*(i+2))*row[j] for i,row in enumerate(d['relation_basis'])) for j in range(36)]
base={'schema':'Theory412PrincipalFunctionRequest-v1','receiver':d['receiver'],'divisor_coefficients':r};cases={'changed_combination':base,'boolean':{**base,'divisor_coefficients':[True]+r[1:]},'old_width':{**base,'divisor_coefficients':r[:24]},'nonrelation':{**base,'divisor_coefficients':[1]+[0]*35},'wrong_receiver':{**base,'receiver':'other'}};rows=[]
for name,req in cases.items():
 request=D/(name+'-request-v1.json');request.write_text(json.dumps(req)+'\n');run=subprocess.run(['python3','-B',str(p),'--input',str(request)],capture_output=True,text=True);output=D/(name+'-output-v1.json');output.write_text(run.stdout);a=json.loads(run.stdout)
 expect='CONSTRUCTED' if name=='changed_combination' else 'CHECKED-NONRELATION' if name=='nonrelation' else 'GUARD-REJECTED';assert a['status']==expect
 if name=='changed_combination':
  exps=[0]*28
  for f in a['function']['factors']:exps[f['index']]=f['exponent']
  assert [sum(exps[i]*d['function_divisors'][i][j] for i in range(28)) for j in range(36)]==r
  assert sum(x*w for x,w in zip(exps,d['homogeneous_weights']))==0
 rows.append({'case':name,'exit':run.returncode,'status':a['status'],'request':str(request),'output':str(output),'output_sha256':hashlib.sha256(output.read_bytes()).hexdigest()})
(D/'service-output-v1.json').write_text(json.dumps({'status':'PASS','rows':rows,'automatic_promotions':0},indent=2)+'\n');print('PASS five actual service invocations')
