"""Independent review controls; author executors are treated as tested subjects."""
from pathlib import Path
from itertools import product
from collections import Counter
from fractions import Fraction as Q
import copy, hashlib, importlib.util, json, time

D=Path(__file__).resolve().parent
ROOT=D.parents[2]
def read(p): return json.loads((ROOT/p).read_text())
def load(p,name):
    spec=importlib.util.spec_from_file_location(name,ROOT/p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
def pin(p):
    b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
start=time.time()
seal=read('campaign-code/theory432/root/research-seal-v1.json')
assert pin('campaign-code/theory432/root/research-seal-v1.json')['sha256']=='1fd13f0ac9bb4df463657d823e08e87742fc4cce03f589b23479e244c32af67d'
assert all(pin(r['path'])==r for r in seal['files'])
pham=load('campaign-code/theory432/root/pham_cycle_constructor_v1.py','review_pham')
aa=list(product(range(7),repeat=5))
def source_sign(j):return {0:1,7:-1}.get(j%8,0)
def marks(w):
    return [sum((c*source_sign(b[0]-a[0])*source_sign(b[1]+a[1]-a[2])*source_sign(b[2]+a[3]-a[4]) for b,c in w.items()),Q(0)) for a in aa]
def req(w,mode):
    return dict(schema='Theory432PhamCycleInput-v1',receiver=pham.RECEIVER,mark=pham.MARK,mode=mode,degree=str(sum(w.values())),signature=list(map(str,marks(w))))
cases=[({(7,7,7):Q(2),(0,5,2):Q(-3),(6,4,1):Q(7)},'integral'),({(7,0,6):Q(5,11),(3,2,7):Q(-4,9)},'rational')]
positives=[]
requests=[]
for n,(weights,mode) in enumerate(cases):
    r=req(weights,mode);requests.append(r);o=pham.execute(r)
    actual={tuple(t['root_labels']):Q(t['coefficient']) for t in o['cycle_terms']}
    assert marks(actual)==marks(weights) and sum(actual.values())==sum(weights.values())
    assert all(Q(t['coefficient']).denominator==1 for t in o['cycle_terms']) if mode=='integral' else True
    positives.append(dict(mode=mode,input_terms={str(k):str(v)for k,v in weights.items()},output_terms=len(actual),direct_marks_verified=16807))
bad=[]
for label,mut in [
 ('unsampled-entry',lambda r:r['signature'].__setitem__(aa.index((1,2,3,4,5)),'13')),
 ('degree-congruence',lambda r:r.update(degree='7')),
 ('external-original24-mark',lambda r:r.update(mark='original24')),
 ('boolean-degree',lambda r:r.update(degree=True)),
 ('noncanonical-rational',lambda r:r.update(degree='12/2')),
 ('extra-field',lambda r:r.update(unchecked=True))]:
    r=copy.deepcopy(requests[0]);mut(r)
    try: pham.execute(r)
    except (ValueError,TypeError) as e:bad.append(dict(case=label,reason=str(e)))
    else:raise AssertionError(label)

# Independent census uses complementary multiplicities, not author perfect-matching enumeration.
def pairable(a):
    c=Counter(a)
    return c[1]==c[7] and c[2]==c[6] and c[3]==c[5] and c[4]%2==0
hodge=set();plane=set()
for a in product(range(1,8),repeat=6):
    if sum(a)%8:continue
    if all(sum((u*x)%8 for x in a)==24 for u in (1,3,5,7)):hodge.add(a)
    if pairable(a):plane.add(a)
missing=hodge-plane
orbit_reps={min(tuple(u*x%8 for x in a)for u in (1,3,5,7))for a in missing}
assert (len(plane),len(hodge),len(missing),len(orbit_reps))==(3301,5881,2580,645)
old=read('campaign-code/theory431/geometry/octic-central-output-v1.json')['Hodge22_characters_allowed_by_subgroup']
assert len(old)==14
supported=[a for a in old if pairable(a)]
forced=[a for a in old if a[0]==a[1] or a[3]==a[4]]
assert supported==forced and len(supported)==6
assert all(tuple(a)in missing for a in old if a not in forced)

pipeline=load('campaign-code/theory432/trajectory/pham_pipeline_v1.py','review_pipeline')
pr=dict(schema='Theory432PhamPipelineInput-v1',receiver=pham.RECEIVER,pham_input=requests[0],checker_budget=2,coefficient_requirement='signed')
po=pipeline.execute(pr)
assert po['status']=='PASS' and po['checker_calls']==2
assert po['output']==po['children'][0]['result']==pham.execute(requests[0])
pr['checker_budget']=1;partial=pipeline.execute(pr);assert partial['status']=='REFINE' and partial['checker_calls']==1
pr['checker_budget']=2;pr['coefficient_requirement']='effective';effective=pipeline.execute(pr);assert effective['status']=='REFINE'
pr['checker_budget']=True
try:pipeline.execute(pr)
except ValueError:pass
else:raise AssertionError('bool budget accepted')
out=dict(schema='Theory432IndependentRootGeometryChecks-v1',status='PASS',root_seal=pin('campaign-code/theory432/root/research-seal-v1.json'),root_sealed_files_verified=len(seal['files']),pham_changed_positives=positives,pham_hostiles=bad,census=dict(independent_method='complementary multiplicity criterion, exhaustive6tuples and Galois orbits',plane_primitive=3301,rational_hodge_primitive=5881,nonplane=2580,nonplane_orbits=645,surface_support14=14,forced_zero=6,remaining_only_upper_bound=8),pipeline=dict(changed_signed_pass=True,coefficient_retention=True,budget_partial=True,effectivity_partial=True,boolean_rejected=True),automatic_promotions=0,protected_paper_execution_effort=0,review_seconds=time.time()-start)
(D/'independent-python-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','seconds':out['review_seconds'],'positives':len(positives),'hostiles':len(bad),'census':[3301,5881,2580,645]}))
