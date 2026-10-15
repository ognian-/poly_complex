from pathlib import Path
import json,subprocess,hashlib
D=Path(__file__).parent
rows=[]
for name,program,req,valid in [('cech-a5','hyperelliptic_cech_service_v1.py',dict(genus=2,precision=4),True),('cech-j7','hyperelliptic_cech_service_v1.py',dict(genus=3,precision=2),True),('boundary-reverse','cm11_boundary_service_v1.py',dict(modulus=16,orientation=-1),True),('cech-wrong-marking','hyperelliptic_cech_service_v1.py',dict(genus=2,basis='abstract'),False),('boundary-boolean','cm11_boundary_service_v1.py',dict(modulus=8,orientation=True),False)]:
 p=D/(name+'-request-v1.json');p.write_text(json.dumps(req)+'\n');cmd=['bash','campaign-code/theory361/run-python.sh',str(D/program),str(p)];r=subprocess.run(cmd,capture_output=True,text=True);assert (r.returncode==0)==valid,(name,r.stderr)
 output=json.loads(r.stdout)if valid else None
 if valid:assert output['status']=='PASS'
 rows.append(dict(id=name,command=cmd,request=req,exit_code=r.returncode,accepted=valid,output=output,rejection_stderr=r.stderr if not valid else None,stdout_sha256=hashlib.sha256(r.stdout.encode()).hexdigest(),automatic_promotions=0))
(D/'public-invocation-validation-v1.json').write_text(json.dumps(dict(schema='Theory419GeometryPublicInvocations-v1',status='PASS-BOUNDED-STANDALONE',rows=rows,registered=False,native_composable=False,automatic_promotions=0),indent=2)+'\n');print('PASS three actual CLI accepted and two rejected')
