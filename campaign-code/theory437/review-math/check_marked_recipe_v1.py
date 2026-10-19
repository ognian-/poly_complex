from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import importlib.util,json,sys
ROOT=Path.cwd();D=Path(__file__).parent
p=ROOT/'campaign-code/theory437/root/curved/marked_cycle_checker_v2.py'
sys.path.insert(0,str(p.parent));spec=importlib.util.spec_from_file_location('recipe_review',p);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
assert mod.ROOT==ROOT
base=dict(schema='Theory437MarkedCycleRecipeRequest-v2',receiver='Theory418-central-graph-through-Theory293-literal-CI-marking',m=-2,n=1,c_sheet=0,marking_branch='a_squared=omega;zeta8=exp(pi*i/4)')
rows=[]
for p0,q0,count in [('2/3','-5/7',2048),('1','1',1024),('1','-1',1024),('0','0',0),('1','0',2048)]:
 req=dict(base,target=dict(p=p0,q=q0));out=mod.calculate(req);recipe=out['cycle_recipe']
 pp,qq=Fraction(p0),Fraction(q0);rr=(qq-pp)/16;ss=-(pp+qq)/16
 assert recipe['target_old_coordinates']==list(map(str,[pp,qq,pp+qq,qq-pp]))
 assert len(recipe['terms'])==count
 seen=set();cosets={}
 for term in recipe['terms']:
  phase=term['coordinate_pullback'];assert len(phase)==6 and phase[:2]==[0,0]
  assert all(type(x) is int and 0<=x<8 for x in phase)
  assert tuple(phase) not in seen;seen.add(tuple(phase))
  _,_,Q,B,Dd,H=phase;res=(2*(Q+H)-B-Dd)%8
  assert res%2==0 and (B+Dd)%2==0
  shift=res//2;expected=[rr,ss,-rr,-ss][shift]/1024
  assert Fraction(term['coefficient'])==expected
  cosets[shift]=cosets.get(shift,0)+1
 assert all(v==512 for v in cosets.values())
 seed=recipe['seed_ideal_specification'];raw=(ROOT/seed['path']).read_bytes()
 assert seed['sha256']==sha256(raw).hexdigest() and seed['bytes']==len(raw)
 nested=json.loads(raw)['exact_parameter_data'];b=Path(nested['path']).read_bytes()
 assert nested['sha256']==sha256(b).hexdigest() and nested['bytes']==len(b)
 assert recipe['ideal_operation'].startswith('Substitute x_j by zeta8^phase_j*x_j')
 assert not recipe['native_atlas_constructor'] and not recipe['minimal_denominator_claimed']
 rows.append(dict(target=[p0,q0],terms=count,cosets=cosets,old_coordinates=recipe['target_old_coordinates']))
hostiles=[]
for name,patch in [('wrong-moving-map',dict(m=-3)),('wrong-sheet',dict(c_sheet=1)),('float-target',dict(target=dict(p=0.5,q='0'))),('large-numerator',dict(target=dict(p='1025',q='0'))),('large-denominator',dict(target=dict(p='1/1025',q='0'))),('authority-target',dict(target=dict(p='1',q='0',authority='proved'))),('wrong-schema',dict(schema='anything'))]:
 req=dict(base,target=dict(p='1',q='0'));req.update(patch)
 try:mod.calculate(req)
 except (ValueError,TypeError,KeyError) as ex:hostiles.append(dict(name=name,reason=str(ex)))
 else:raise AssertionError(name)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory437IndependentMarkedRecipeReview-v1',status='PASS-WITH-PUBLIC-DEPENDENCY-BINDING',automatic_promotions=0,inputs=[pin(p),pin(p.parent/'marking_checker_v1.py'),pin(p.parent/'marked-cycle-derivation-v1.md'),pin(ROOT/mod.SEED),pin(Path(nested['path']))],positive_cases=rows,hostiles=hostiles,interpretation='Positive-coordinate substitution gives scheme inverse image and cohomological pullback g*, not image g(S). Output consists of exact ideal recipes over the retained cover, not expanded Groebner bases.',required_public_binding='The public service wrapper must verify both Theory418 seed JSON and its exact_parameter_data dependency plus marking_checker_v1.py before/after execution. Merely emitting the current digest is not such a binding.',proof='Four pairings determine the entire class by the inherited rank24 rational-Hodge exhaustion, explicitly retained in the final derivation. Relative continuation and boundary localization remain written geometry.')
(D/'marked-recipe-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'positive':len(rows),'hostile':len(hostiles)}))
