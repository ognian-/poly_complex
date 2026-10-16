"""Fresh public inputs; all requests and outputs confined to reviewer directory."""
from pathlib import Path
import json,subprocess,sys,hashlib,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
cases=[
 ('period','octic_pf_v1.py',dict(schema='Theory426OcticPFRequest-v1',receiver='actual-octic-selected-x2-form-two-sheet-cycle',rho='7/3',k=2)),
 ('entropy','entropy_ancilla_v1.py',dict(schema='Theory426AncillaEntropyRequest-v1',receiver='actual81-PF-head-typeI-geometric-ancilla',epsilon='3/200')),
 ('af','af_metric_v1.py',dict(schema='Theory426AFMetricRequest-v1',receiver='actual81-PF-head-UHF-declared-Haar-Lip',tail_depth=2,cut=1,terms=[dict(coefficient='2/3',head='H',word='XI'),dict(coefficient='-3/5',head='X',word='ZZ'),dict(coefficient='1/7',head='I',word='IX')])),
 ('gamma','gamma_kernel_v1.py',dict(schema='Theory426GammaSelectionRequest-v1',receiver='original-k1-r2-b3over4-Gamma-Thorin-selected',alpha='11/6',selection_shape='9/4',s='5/3',order=7)),
 ('pd','pd_derham_v1.py',dict(schema='Theory426PDDerhamRequest-v1',receiver='F3[t,d]/d27-PD-ideal-d9',c_coefficients=[1,0,0,1])),
 ('gem','gem_cost_v1.py',dict(schema='Theory426GEMCostRequest-v1',receiver='original-Gamma-GEM-external-iid',alpha='11/8',selection_shape='3/8',global_error='1/2000',last_attempt=9))]
checks=[]
for name,script,req in cases:
 path=D/(name+'-request-v1.json');path.write_text(json.dumps(req,indent=2)+'\n')
 p=subprocess.run(['bash','campaign-code/theory361/run-python.sh','campaign-code/theory426/analytic/'+script,str(path)],capture_output=True,text=True,cwd=ROOT)
 (D/(name+'-stdout-v1.json')).write_text(p.stdout);(D/(name+'-stderr-v1.txt')).write_text(p.stderr)
 assert p.returncode==0,(name,p.returncode,p.stdout,p.stderr)
 out=json.loads(p.stdout);assert out['status']=='PASS'
 checks.append(dict(name=name,returncode=p.returncode,status=out['status']))
service=ROOT/'campaign-code/theory426/root/c49_period_coordinates_v1.py'
req=dict(schema='Theory426C49PeriodCoordinatesRequest-v1',receiver='actual-C49-saturated-old-six-with-two-Prym-periods',mode='forward',coefficients=[[7,2],[-1,2],[3,2],[5,2],[9,2],[-3,2]])
for mode in ['forward','inverse']:
 path=D/('root-'+mode+'-request-v1.json');path.write_text(json.dumps(req,indent=2)+'\n')
 cp=subprocess.run([sys.executable,'-B',str(service),str(path)],capture_output=True,text=True)
 assert cp.returncode==0,(cp.stdout,cp.stderr)
 out=json.loads(cp.stdout);(D/('root-'+mode+'-output-v1.json')).write_text(cp.stdout)
 checks.append(dict(name='root-'+mode,returncode=cp.returncode,status=out['status']))
 if mode=='forward':
  cs=out['result']['coefficients'];req=dict(schema=req['schema'],receiver=req['receiver'],mode='inverse',elliptic_pushforward=out['result']['elliptic_pushforward'],period_boxes=out['result']['period_boxes'])
 else:assert out['result']['coefficients']==cs and out['result']['existence_certified']is False
# Targeted dependency mutation occurs only in the private fixture, via direct API.
spec=importlib.util.spec_from_file_location('observer',service);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
mock=D/'private-dependency-fixture';bad=mock/next(iter(m.PINS));bad.parent.mkdir(parents=True,exist_ok=True);bad.write_text('# mutated private test dependency\n')
m.ROOT=mock
try:m.run(req);raise AssertionError('Changed dependency accepted')
except ValueError as e:assert str(e)=='Changed pinned geometric dependency'
checks.append(dict(name='private-dependency-mutation',kind='direct-api',status='GUARDED-REFUSAL'))
out=dict(schema='Theory426IndependentPublicChecks-v1',status='PASS',checks=checks,actual_cli_calls=8,direct_hostile_calls=1,automatic_promotions=0)
(D/'public-checks-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
