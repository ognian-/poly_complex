from pathlib import Path
import importlib.util,json,hashlib,copy
D=Path(__file__).parent
p=Path('campaign-code/theory437/root/curved/marking_checker_v1.py')
spec=importlib.util.spec_from_file_location('reviewed_curved',p);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
base=dict(schema='Theory437CurveCorrespondenceMarkingRequest-v1',receiver='Theory418-central-graph-through-Theory293-literal-CI-marking',m=5,n=-3,c_sheet=0,marking_branch='a_squared=omega;zeta8=exp(pi*i/4)')
rows=[]
expected=[[24,-24,0,-40],[24,24,40,0],[-24,24,0,40],[-24,-24,-40,0]]
for j in range(4):
 req=dict(base,c_sheet=j);out=mod.calculate(req)
 assert list(map(int,out['coordinates_in_original_A_B_C_D']))==expected[j]
 assert int(out['projected_square'])==88064
 assert out['moving_target'] is None and out['automatic_promotions']==0
 assert not out['geometric_hypotheses_proved_by_finite_service']
 rows.append(dict(sheet=j,coordinates=expected[j],square=88064))
mutations=[('boolean',{'m':True}),('floating',{'n':1.0}),('negative-sheet',{'c_sheet':-1}),('extra-sheet',{'c_sheet':4}),('wrong-branch',{'marking_branch':'any a^4=-2'}),('authority',{'authority':'proved'}),('zero-map',{'m':0,'n':0}),('unbounded',{'m':17})]
rejected=[]
for name,delta in mutations:
 req=dict(base,**delta)
 try:mod.calculate(req)
 except (ValueError,TypeError,KeyError) as ex:rejected.append(dict(name=name,message=str(ex)))
 else:raise AssertionError(name)
b=p.read_bytes();out=dict(schema='Theory437IndependentCurvedCompanionReview-v1',status='PASS',automatic_promotions=0,checker=dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()),changed_exact_cases=rows,hostile_cases=rejected,authority='Finite adapter compared to independent geometric-marking reconstruction; written geometry remains separate.')
(D/'curved-companion-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','changed':len(rows),'hostile':len(rejected)}))
