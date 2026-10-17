from pathlib import Path
import json,subprocess,sys,copy
D=Path(__file__).resolve().parent
S=json.loads((D.parent.parent/'theory427/root/expanded-prym-lattice-output-v1.json').read_text())['saturated_basis']
T=json.loads((D.parent.parent/'theory427/root/polarized-closure-output-v1.json').read_text())
service=D/'c49_geometric_maps_service_v1.py';outdir=D/'service-requests';outdir.mkdir(exist_ok=True)
rows=[]
def call(name,q,expected):
 p=outdir/(name+'-request-v1.json');p.write_text(json.dumps(q,indent=2)+'\n')
 c=subprocess.run([sys.executable,'-B',str(service),str(p)],capture_output=True,text=True,check=True)
 (outdir/(name+'-output-v1.json')).write_text(c.stdout)
 a=json.loads(c.stdout);assert a['status']==expected,(name,a)
 rows.append(dict(case=name,status=a['status'],request=str(p.relative_to(D.parents[2])),output=str((outdir/(name+'-output-v1.json')).relative_to(D.parents[2]))));return a
q=dict(schema='Theory428C49GeometricMapRequest-v1',receiver='actual-C49-positive-complex-integral98-Theory424',operation='algebraic-envelope-projector',vector=[str(x) for x in S[0]],claim='evaluate-declared-geometric-map')
a=call('envelope-observed-positive',q,'PASS');assert a['vector']==q['vector']
changed=copy.deepcopy(q);changed['vector']=['1']+['0']*97
b=call('envelope-geometric-changed',changed,'PASS')
c=call('envelope-idempotence',dict(changed,vector=b['vector']),'PASS');assert c['vector']==b['vector']
p=call('elliptic-push-positive',dict(q,operation='elliptic-push'),'PASS')
t=call('elliptic-transfer-positive',dict(q,operation='elliptic-transfer',vector=['1','0']),'PASS')
pback=call('elliptic-transfer-push-degree',dict(q,operation='elliptic-push',vector=t['vector']),'PASS');assert pback['vector']==['18','0']
p2=call('elliptic-push-changed',dict(changed,operation='elliptic-push'),'PASS')
p3=call('elliptic-projected-push',dict(changed,operation='elliptic-push',vector=b['vector']),'PASS');assert p2['vector']==p3['vector']
for name,key,val in [('receiver','receiver','original-object84'),('claim','claim','all-Hodge-cycles'),('operation','operation','inverse-existence'),('dimension','vector',['0']*84),('boolean','vector',[True]+['0']*97),('float','vector',[1.0]+['0']*97),('noncanonical','vector',['2/2']+['0']*97),('overflow','vector',['10000000000000']+['0']*97),('zero-denominator','vector',['1/0']+['0']*97)]:
 z=copy.deepcopy(q);z[key]=val;call('hostile-'+name,z,'REFUSED')
z=dict(q,unrecognized_claim=True);call('hostile-extra-key',z,'REFUSED')
for name,raw in [('duplicate','{"schema":"x","schema":"y"}'),('nonfinite','{"x":NaN}')]:
 p=outdir/('hostile-'+name+'-request-v1.json');p.write_text(raw)
 c=subprocess.run([sys.executable,'-B',str(service),str(p)],capture_output=True,text=True,check=True)
 (outdir/('hostile-'+name+'-output-v1.json')).write_text(c.stdout);assert json.loads(c.stdout)['status']=='REFUSED';rows.append(dict(case=name,status='REFUSED'))
result=dict(schema='Theory428RootGeometricServiceChecks-v1',status='PASS',checks=rows,count=len(rows),root_adjudicated=False,automatic_promotions=0,authority='Literal arithmetic map checks; written geometric proof and independent review remain separate.')
(D/'geometric-service-checks-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(status='PASS',checks=len(rows))))
