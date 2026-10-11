"""Changed valid and hostile inputs for the two new public services."""
from pathlib import Path
from itertools import combinations
import runpy,json,subprocess,hashlib
D=Path(__file__).resolve().parent
m=runpy.run_path(str(D/'cubical_ternary_v1.py'));rows=[]
for power in range(1,4):
 for degree in range(3):
  for I in combinations(range(4),degree):
   z=m['execute'](dict(schema='CubicalTernaryInput-v1',power=power,axes=list(I)))
   rows.append(dict(power=power,axes=list(I),T_terms=len(z['T']),Q_terms=len(z['Q'])))
cases=[('ternary-positive','cubical_ternary_v1.py',['python'],dict(schema='CubicalTernaryInput-v1',power=3,axes=[0])),('ternary-changed','cubical_ternary_v1.py',['python'],dict(schema='CubicalTernaryInput-v1',power=2,axes=[1,3]))]
base=cases[0][3]
for name,patch in [('Boolean',{'power':True}),('float',{'power':2.0}),('axes',{'axes':[1,1]}),('degree',{'axes':[0,1,2]}),('bound',{'power':4})]:cases.append(('ternary-hostile-'+name,'cubical_ternary_v1.py',['python'],dict(base,**patch)))
e=dict(schema='ExteriorPrincipalInput-v1',linear_form=[1,2],content=1,through_degree=4,power=2)
for name,x in [('positive',e),('changed',dict(e,linear_form=[2,-1,3],content=3,power=-2)),('hostile-primitive',dict(e,linear_form=[2,4])),('hostile-Boolean',dict(e,content=True)),('hostile-float',dict(e,power=1.0)),('hostile-degree',dict(e,through_degree=7))]:cases.append(('exterior-'+name,'exterior_principal_v1.py',['./campaign-code/theory361/run-python.sh'],x))
receipts=[]
for name,script,cmd,x in cases:
 p=D/(name+'-cli-input-v1.json');p.write_text(json.dumps(x));r=subprocess.run(cmd+[str(D/script),'--input',str(p)],capture_output=True,text=True);z=json.loads(r.stdout);hostile='hostile' in name
 assert r.returncode==(2 if hostile else 0),(name,r.returncode,r.stderr)
 assert z['status']==('guard-rejected'if hostile else'checked')
 (D/(name+'-cli-output-v1.json')).write_text(r.stdout);receipts.append(dict(name=name,returncode=r.returncode,status=z['status'],output_bytes=len(r.stdout.encode()),command=cmd+[str(D/script),'--input',str(p)]))
(D/'public-service-tests-v1.json').write_text(json.dumps(dict(schema='Theory381IntegralServicesTests-v1',all_33_chain_patterns=rows,public_CLI_cases=receipts,all_passed=True,limits='Ternary power1..3, at most2 distinct original axes, input10kB; principal module n2..3, primitive coefficients abs<=20, content1..20, throughdegree1..6, powerabs<=5, input10kB. Output has bounded finite chain/matrix arrays.',native_composable=False,automatic_promotions=0),indent=2))
print('checked',len(rows),'chain patterns',len(receipts),'CLI cases')
