from pathlib import Path
import json,subprocess,concurrent.futures,copy,hashlib
D=Path(__file__).parent;A=Path('campaign-code/theory430/analytic');rows=[]
specs=[('gamma','gamma_density_v1.py',dict(alpha='3/4',x='3/2',cutoff='64'),dict(alpha='5/4')),('cm','cm_period_v1.py',dict(degree=7,scale='5/3'),dict(differential='dx/y')),('entropy','entropy_boundary_v1.py',dict(head_pair=[3,79],tail_level=6,time='1/64',regularization='1/3'),dict(head_pair=[3,4])),('af','cable_core_v1.py',dict(level=2,laplace_parameter='7/4',retained_vertex=37),dict(retained_vertex=81)),('npt','npt_product_v1.py',dict(delta='1/100',corner_weight='9/20'),dict(delta='0')),('bits','gamma_bits_v1.py',dict(shape='7/3',x='5/2',precision=43),dict(fresh_independent_uniform=False)),('pd','witt_transport_v1.py',dict(thickness=30,length=7,h_coefficients=[2,1,1],specialize=1),dict(h_coefficients=[0,1],specialize=0)),('period','period_continuation_v1.py',dict(sector=2,start='3/4',end='7/4',level=2,time_cells=6,observation=['97/100','971/1000']),dict(observation=['1','1'])),('physical','physical_stationary_guard_v1.py',dict(pair=[1,3]),dict(pair=[0,0]))]
for name,code,changed,bad in specs:
 orig=json.load(open(A/(name+'-original-request-v1.json')))
 for kind,over,expected in [('changed',changed,0),('hostile',bad,2)]:
  r=orig|over;p=D/(name+'-'+kind+'-request-v1.json');p.write_text(json.dumps(r,indent=2)+'\n');rows.append((name,code,kind,p,expected))
# Changed actual theta degree18 and octic mixed signs; invalid bool and zero also exercise public strict guards.
for name,r,expected in [('theta-changed',dict(schema='Theory430GeometryConstructorRequest-v1',mode='theta-factor-products',receiver='actual-Gprime-degree9-quotient430',degree=18),0),('theta-hostile',dict(schema='Theory430GeometryConstructorRequest-v1',mode='theta-factor-products',receiver='actual-Gprime-degree9-quotient430',degree=True),2),('octic-changed',dict(schema='Theory430GeometryConstructorRequest-v1',mode='octic-CM-surface',receiver='native-octic430',k='3/2',l='4/3',e=-1,f=1),0),('octic-hostile',dict(schema='Theory430GeometryConstructorRequest-v1',mode='octic-CM-surface',receiver='native-octic430',k='0',l='4/3',e=-1,f=1),2)]:
 p=D/(name+'-request-v1.json');p.write_text(json.dumps(r,indent=2)+'\n');rows.append((name,'../geometry/geometry_constructor_v1.py','geometry',p,expected))
def task(row):
 name,code,kind,p,expected=row;cmd=['bash','campaign-code/theory361/run-python.sh',str(A/code)]+(['--request'] if kind=='geometry' else [])+[str(p)]
 rr=subprocess.run(cmd,text=True,capture_output=True,timeout=180);out=D/(name+'-'+kind+'-output-v1.json');err=D/(name+'-'+kind+'-stderr-v1.txt');out.write_text(rr.stdout);err.write_text(rr.stderr)
 return dict(name=name,kind=kind,command=cmd,request=str(p),output=str(out),stderr=str(err),exit_code=rr.returncode,expected_exit=expected,passed=rr.returncode==expected)
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:ans=list(ex.map(task,rows))
(D/'changed-cli-results-v1.json').write_text(json.dumps(dict(status='PASS' if all(r['passed'] for r in ans) else 'FAIL',cases=ans),indent=2)+'\n')
print([(r['name'],r['kind'],r['exit_code'],r['passed']) for r in ans])
