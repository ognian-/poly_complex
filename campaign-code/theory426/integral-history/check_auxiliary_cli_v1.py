from pathlib import Path
import json,subprocess,copy
D=Path(__file__).resolve().parent;R=D.parents[2];O=D/'requests';O.mkdir(exist_ok=True);rows=[]
def go(name,script,req,status='PASS',sage=True):
 p=O/(name+'.json');p.write_text(json.dumps(req)+'\n');cmd=['bash','campaign-code/theory361/run-python.sh',str(script.relative_to(R)),str(p)]if sage else ['python3','-B',str(script),str(p)];q=subprocess.run(cmd,cwd=R,capture_output=True,text=True);out=json.loads(q.stdout);assert out['status']==status,(name,q.stdout,q.stderr);op=O/(name+'-result.json');op.write_text(q.stdout);rows.append(dict(name=name,request=str(p.relative_to(R)),response=str(op.relative_to(R)),status=status))
base=dict(schema='Theory426Q8MetricTransportRequest-v1',receiver='original-rank8-Q8-associated-lattice-torus',metric='retained-Q8-average',from_choice=-3,to_choice=5,vertices=[[0]*8,[1,0,0,0,0,0,0,0],[0,2,0,0,0,0,0,0]])
go('q8-changed',D/'q8_metric_transport_v1.py',base)
bad=dict(base,metric='original-Euclidean');go('q8-wrongmetric',D/'q8_metric_transport_v1.py',bad,'REFUSED');go('q8-wrongreceiver',D/'q8_metric_transport_v1.py',dict(base,receiver='original-arithmetic-N4cell'),'REFUSED');go('q8-degenerate',D/'q8_metric_transport_v1.py',dict(base,vertices=[[0]*8,[0]*8]),'REFUSED')
for e,p in [(17,4),(83,5),(201,6)]:go(f'cable-{e}-{p}',D/'cable_moment_checker_v1.py',dict(schema='Theory426CableMomentRequest-v1',receiver='original-degree1-Hplus',edge=e,power=p,potential_scale=1))
cb=dict(schema='Theory426CableMomentRequest-v1',receiver='original-degree1-Hplus',edge=17,power=4,potential_scale=1)
for name,bad in [('omitted-potential',dict(cb,potential_scale=0)),('changed-potential',dict(cb,potential_scale=2)),('wrongdegree',dict(cb,receiver='scalar-continuity-cable')),('bool',dict(cb,edge=True))]:go('cable-'+name,D/'cable_moment_checker_v1.py',bad,'REFUSED')
for n in [4,11]:go('density-'+str(n),D/'building_density_v1.py',dict(schema='Theory426ProjectiveDensityRequest-v1',receiver='P2-Q2-Haar-diag22-1',n=n),sage=False)
go('density-wrongaction',D/'building_density_v1.py',dict(schema='Theory426ProjectiveDensityRequest-v1',receiver='suspended-373-building',n=4),'REFUSED',False)
(D/'auxiliary-cli-checks-v1.json').write_text(json.dumps(dict(schema='Theory426IntegralAuxiliaryChecks-v1',status='PASS',actual_cli_calls=rows,automatic_promotions=0),indent=2)+'\n');print('PASS',len(rows),'actual CLI calls')
