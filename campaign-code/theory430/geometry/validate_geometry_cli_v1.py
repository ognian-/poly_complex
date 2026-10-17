import subprocess,json,hashlib
from pathlib import Path
D=Path(__file__).parent;rows=[]
for p in sorted((D/'requests').glob('*.json')):
 r=subprocess.run(['bash','campaign-code/theory361/run-python.sh',str(D/'geometry_constructor_v1.py'),'--request',str(p)],capture_output=True,text=True)
 (D/(p.stem+'-cli-v1.json')).write_text(r.stdout);(D/(p.stem+'-cli-v1.log')).write_text(r.stderr)
 data=json.loads(r.stdout);hostile='hostile'in p.stem;assert (r.returncode==2 and data['status']=='refused')if hostile else(r.returncode==0 and data['status']=='constructed')
 rows.append(dict(request=str(p),returncode=r.returncode,status=data['status'],output_sha256=hashlib.sha256(r.stdout.encode()).hexdigest(),mode=json.load(open(p))['mode']))
(D/'public-cli-validation-v1.json').write_text(json.dumps(dict(status='PASS',rows=rows,actual_invocations=len(rows),automatic_promotions=0),indent=2)+'\n');print('PASS',len(rows),'actualCLI calls')
