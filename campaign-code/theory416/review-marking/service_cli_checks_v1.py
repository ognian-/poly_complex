"""Public command-line checks on fresh exact recipes and malformed requests."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
D=Path(__file__).parent;R=D.parent/'root'/'marking'
data=json.loads((R/'principal114-compilation-v1.json').read_text())
principal=R/'catalog_principal114_v1.py';pencil=R/'genus_one_pencil_v1.py'
relation=[2*a-3*b+5*c for a,b,c in zip(data['relation_basis'][9],data['relation_basis'][93],data['relation_basis'][111])]
valid=dict(schema='Theory416Principal114Request-v1',receiver='Theory416-actual-catalog192-rank114-retained-individual-places',divisor_coefficients=relation)
fiber=[0]*192
for i in [49,65]:fiber[i]+=1
for i in [54,72]:fiber[i]-=1
genus=dict(schema='Theory416GenusOnePencilRequest-v1',receiver='Theory416-actual-K3-genus-one-retained-full-NS18',relation_coefficients=fiber)
cases=[('fresh_principal',principal,json.dumps(valid),'CONSTRUCTED',0),
       ('fresh_pencil',pencil,json.dumps(genus),'CONSTRUCTED',0),
       ('duplicate_key',principal,json.dumps(valid)[:-1]+',"schema":"duplicate"}','GUARD-REJECTED',2),
       ('oversized_json',principal,' '*20001+'{}','GUARD-REJECTED',2)]
results=[]
for name,program,body,expected,code in cases:
    request=D/('cli-'+name+'-request-v1.json');request.write_text(body+'\n')
    process=subprocess.run(['./campaign-code/theory361/run-python.sh',str(program),'--input',str(request)],text=True,capture_output=True)
    output=D/('cli-'+name+'-response-v1.json');output.write_text(process.stdout)
    value=json.loads(process.stdout);assert process.returncode==code and value['status']==expected,(name,process.stderr,value)
    if name=='fresh_principal':assert value['divisor_coefficients']==relation
    if name=='fresh_pencil':assert value['index']==2 and value['frame_determinant']==576
    results.append(dict(case=name,program=str(program),request_sha256=sha256(request.read_bytes()).hexdigest(),response_sha256=sha256(output.read_bytes()).hexdigest(),status=value['status'],exit_code=code))
out=dict(schema='Theory416MarkingServiceCLIReview-v1',automatic_promotions=0,status='PASS_PUBLIC_INVOCATIONS',checks=results,
         commands='For each case: ./campaign-code/theory361/run-python.sh <program> --input <request>',
         script_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
(D/'service-cli-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS4 public CLI cases')
