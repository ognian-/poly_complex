from pathlib import Path
import sys,json,copy,hashlib
O=Path(__file__).resolve().parent;R=O.parent/'root';sys.path.insert(0,str(R.resolve()));from cm11_recipe_metric_v1 import construct,SOURCE,SOURCE_SHA
rows=[[0]*25 for _ in range(4)];rows[1][0]=2;rows[1][7]=-3;rows[2][4]=-1;rows[2][20]=5;rows[3]=[a+b for a,b in zip(rows[1],rows[2])]
z=dict(schema='CM11IntegralDivisorMetricInput-v1',field='F243',basis='t387-CM11-25-integral-recipes',divisors=rows,simplices=[[0,1,2],[0,1,2,3]])
r=construct(z);assert r['profile']['affine_rank']==2 and r['profile']['simplices'][1]['degenerate'];checks=[dict(name='new-signed-divisor-parallelogram',status='checked',result=r)]
for name,change in [('wrong-field',lambda z:z.__setitem__('field','F3')),('rational-recipe',lambda z:z['divisors'][1].__setitem__(0,'1/2')),('bool-recipe',lambda z:z['divisors'][1].__setitem__(0,True)),('unbounded-recipe',lambda z:z['divisors'][1].__setitem__(0,65536)),('supplied-cup-metric',lambda z:z.__setitem__('metric',[[1]])),('descent-claim',lambda z:z.__setitem__('descended',True))]:
 q=copy.deepcopy(z);change(q)
 try:construct(q)
 except ValueError as e:checks.append(dict(name=name,status='guard-rejected-as-required',reason=str(e)))
 else:raise AssertionError(name)
paths=[R/'cm11_recipe_metric_v1.py',R/'metric_profile_service_v1.py',Path(SOURCE)];pins=[dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size)for p in paths]
assert pins[-1]['sha256']==SOURCE_SHA
(O/'cm11-service-controls-v1.json').write_text(json.dumps(dict(schema='Theory387IndependentCM11ServiceControls-v1',checks=checks,direct_dependency_pins=pins,geometric_authority='Geometric producer reviewed separately by geometry/root; this packet checks only strict recipe -> metric API and its exact producer pin.',automatic_promotions=0),indent=2)+'\n');print('PASS',len(checks))
