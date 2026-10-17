from pathlib import Path
from hashlib import sha256
import json,subprocess,sys,copy,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2];(D/'requests-v2').mkdir(exist_ok=True)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
deps=[ROOT/'campaign-code/theory429/geometry/octic_plane_service_v1.py',ROOT/'campaign-code/theory429/geometry/plane-service-dependencies-v1.json',ROOT/'campaign-code/theory429/root/octic_actions_service_v1.py',ROOT/'campaign-code/theory429/root/octic-actions-service-pins-v1.json']
(D/'implementation-pins-v2.json').write_text(json.dumps(dict(dependencies=list(map(pin,deps)),automatic_promotions=0),indent=2)+'\n')
row=json.load(open(ROOT/'campaign-code/theory429/geometry/octic-moving-planes-output-v1.json'))['basis'][0]
base=dict(schema='Theory429PlanePipeline-v1',receiver='native-octic-primitive-original64',marked64_coefficients=row['original64_weights'],s='0',t='0',action_kind='fiber-automorphism',word=['r-i'],checker_budget=2,claim='construct-and-transport-declared-plane-class')
cases=[]
def call(name,q,status):
 p=D/'requests-v2'/(name+'.json');p.write_text(json.dumps(q,indent=2)+'\n');r=subprocess.run([sys.executable,'-B',str(D/'plane_pipeline_v2.py'),str(p)],capture_output=True,text=True,check=True)
 out=D/'requests-v2'/(name+'-output.json');out.write_text(r.stdout);err=D/'requests-v2'/(name+'-stderr.txt');err.write_text(r.stderr);z=json.loads(r.stdout);assert z['status']==status,(name,z)
 cases.append(dict(name=name,expected=status,actual=z['status'],input=pin(p),output=pin(out),stderr=pin(err),independent_family=False));return z
first=call('construct-fiber',base,'PASS');q=copy.deepcopy(base);q.update(action_kind='root-field-monodromy',word=['r-invert','q-i']);call('construct-root-monodromy',q,'PASS')
q=copy.deepcopy(base);q.update(s='1/3',t='-1/2',word=['q-invert','r-i','r-invert']);q['marked64_coefficients']=[str(2*__import__('fractions').Fraction(x))for x in q['marked64_coefficients']];call('changed-class-and-parameters',q,'PASS')
q=copy.deepcopy(base);q['word']=[];call('partial-equation-output',q,'PASS')
attacks=[('wrong-original24',lambda q:q.update(receiver='original24-Pham')),('uncorrected',lambda q:q.update(receiver='native-octic-uncorrected-original64')),('existence-overclaim',lambda q:q.update(claim='all-Hodge-cycles')),('one-checker',lambda q:q.update(checker_budget=1)),('bool-budget',lambda q:q.update(checker_budget=True)),('unknown-action',lambda q:q.update(action_kind='all-monodromy')),('unbounded-word',lambda q:q.update(word=['r-i']*9)),('boolean-word',lambda q:q.update(word=[True])),('outside-parameter-box',lambda q:q.update(s='2')),('noncanonical',lambda q:q.update(t='2/2')),('extra-native',lambda q:q.update(native=True)),('wrong-coordinate-count',lambda q:q.update(marked64_coefficients=['0']*63)),('coordinate-boolean',lambda q:q['marked64_coefficients'].__setitem__(0,True))]
for name,change in attacks:
 q=copy.deepcopy(base);change(q);call(name,q,'REFUSED')
q=copy.deepcopy(base);q['marked64_coefficients']=['1']+['0']*63;call('outside-six-sector',q,'REFUSED')
call('temporal-428-C49',json.load(open(ROOT/'campaign-code/theory428/trajectory/requests/project-push.json')),'REFUSED')
call('whole-lineage-Q8',json.load(open(ROOT/'campaign-code/theory428/integral-history/requests/affine-valid.json')),'REFUSED')
call('whole-lineage-Gamma',json.load(open(ROOT/'campaign-code/theory428/analytic/selected-fractional-request-v1.json')),'REFUSED')
# Direct symbolic baseline independently connects the same two child contracts.
def load(name,p):
 s=importlib.util.spec_from_file_location(name,ROOT/p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
a=load('direct_inverse','campaign-code/theory429/geometry/octic_plane_service_v1.py');b=load('direct_action','campaign-code/theory429/root/octic_actions_service_v1.py')
one=a.run(dict(schema='Theory429OcticPlaneRequest-v1',receiver=base['receiver'],marked64_coefficients=base['marked64_coefficients'],s='0',t='0'));v=['0']*512
for c in one['cycle']:
 i,j,k=c['root_exponents'];v[64*i+8*j+k]=c['coefficient']
two=b.execute(dict(schema='Theory429OcticActionsRequest-v1',receiver=b.RECEIVER,weights=v,kind='fiber-automorphism',word=['r-i'],claim='evaluate-plane-class-action-and-cup'));assert two==first['output']
baseline=dict(checker_calls=2,same_children_and_input=True,exact_output_agreement=True,learned_ranking=False,output=two)
(D/'symbolic-baseline-v2.json').write_text(json.dumps(baseline,indent=2)+'\n')
out=dict(schema='Theory429PlaneTrajectoryEvaluation-v1',status='PASS',proposal=pin(ROOT/'campaign-code/theory429/root/trajectory-proposal-v1.json'),implementation=pin(D/'plane_pipeline_v2.py'),dependencies=pin(D/'implementation-pins-v2.json'),cases=cases,positive_cases=4,hostile_abstentions=len(cases)-4,symbolic_equal_checker_baseline=pin(D/'symbolic-baseline-v2.json'),mathematical_families=1,effective_training_sample_size=0,training=False,readiness_gate=False,learned_gain_claim=False,temporal='Frozen428C49 contract is rejected; temporal type boundary, not learned generalization.',whole_lineage='ActualQ8 andGamma contracts rejected; no positive unseen-lineage construction claim.',useful_partial='Constructed equations and primitive correction remain available before choosing a nonempty transport word.',leakage='No model fitted. Four positives share one octic construction. Child outputs and generated receipts are not independent samples.',automatic_promotions=0,atlas_mutations=0,root_adjudicated=False)
(D/'evaluation-v2.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',cases=len(cases),positive=4,refused=len(cases)-4)))
