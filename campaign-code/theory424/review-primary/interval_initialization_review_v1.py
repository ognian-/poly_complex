"""Independent enclosure and untrusted-state controls at the C49 initial fiber."""
from sage.all import *
import pathlib,json,hashlib,itertools
D=pathlib.Path(__file__).resolve().parent;src=D.parent/'root/ns_sphere_monodromy_v4.py'
ns={'__file__':str(src)}
exec(compile(src.read_text().split('STEPS=[]')[0],str(src),'exec'),ns)
C=ns['C'];A=QQbar;refs=ns['refs'];zeta=C(A.zeta(3));points=[]
for wi,h,s,p in itertools.product(range(2),range(2),range(3),range(3)):
    w,hh,ss,pp=refs[wi];point=[w,(-1)**h*hh,zeta**s*ss,zeta**p*pp]
    assert all(ns['finite'](x) and ns['nozero'](x) for x in point)
    w,hh,ss,pp=point;rad=ns['rad'](ns['V'],w)
    assert ns['overlap'](w*w,ns['f'](ns['V']))
    for root,n,value in zip(point[1:],[2,3,3],rad):assert ns['overlap'](root**n,value)
    points.append(point)
assert all(any(not ns['overlap'](a,b) for a,b in zip(points[i],points[j])) for i in range(36) for j in range(i))
badstates=[]
for bad in [C(0)/C(0),C(infinity),C(-infinity)]:
    try:ns['rootstep'](bad,C(1),C(1),C(1),2)
    except (ArithmeticError,AssertionError,ValueError):badstates.append('rejected')
    else:badstates.append('accepted')
assert badstates==['rejected']*3
out=dict(schema='Theory424InitialFiberIndependentReview-v1',status='PASS',automatic_promotions=0,source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),finite_nonzero_initial_points=36,pairwise_disjoint_point_boxes=True,all_four_defining_radical_equations_enclosed=True,nonfinite_initial_state_rejections=3,scope='Initial labels and primitive hostile probes; the full continuation was code-reviewed, not replayed')
(D/'interval-initialization-review-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
