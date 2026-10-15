from pathlib import Path
import json,subprocess
D=Path(__file__).parent
base=dict(schema='Theory414NormalizationPluricanonicalRequest-v1',receiver='same-W-actual-smooth-normalization-a2',m=2,basis_budget=10000)
requests=[('positive',base),('changed-m3',dict(base,m=3)),('changed-m5',dict(base,m=5)),('pg-boundary',dict(base,m=1)),('wrong-ambient',dict(base,receiver='ambient-Ext-same-W')),('bool',dict(base,m=True)),('budget',dict(base,basis_budget=1)),('missing',dict(m=2)),('duplicate','{"schema":"x","schema":"y"}')]
rows=[]
for n,r in requests:
 p=subprocess.run(['python3',str(D/'normalization_pluricanonical_service_v1.py')],input=r if isinstance(r,str)else json.dumps(r),text=True,capture_output=True);o=json.loads(p.stdout);assert p.returncode==0
 assert o['status']==('checked'if n in['positive','changed-m3','changed-m5','pg-boundary']else'guard-rejected')
 rows.append(dict(case=n,request=r,command=['python3',str(D/'normalization_pluricanonical_service_v1.py')],exit_code=p.returncode,output=o))
(D/'normalization-pluricanonical-service-probes-v1.json').write_text(json.dumps(dict(schema='Theory414NormalizationCanonicalServiceProbes-v1',rows=rows,automatic_promotions=0),indent=2)+'\n');print('PASS public service positive,changed,pg andfivehostile inputs')
