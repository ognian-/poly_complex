"""Full polynomial signature parity invariant; inverse boundary retained."""
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent
pts=list(product(range(2),repeat=2));zero=(0,)*4;one=(1,)*4;x=tuple(p[0]for p in pts);y=tuple(p[1]for p in pts)
functions={zero,one,x,y};stages=[]
while True:
 new=functions|{tuple(a^b for a,b in zip(f,g))for f,g in product(functions,repeat=2)}|{tuple((v**3+v+1)%2 for v in f)for f in functions};stages.append(len(new))
 if new==functions:break
 functions=new
xy=tuple(a*b for a,b in pts);assert len(functions)==8 and xy not in functions
out=dict(schema='Theory382EMLFullPolynomialCloneParity-v1',signature=['projections','constant1','binary+','unary-','f(t)=t^3+t+1'],all_arity_theorem='Every term induces an affine F2 function because f reduces to constant1, and sums/negatives preserve affine functions. Thus binary xy or tw cannot be represented by any finite division-free term in this full polynomial signature.',binary_truth_tables=[list(f)for f in sorted(functions)],closure_stages=stages,target_xy=list(xy),inverse_boundary='Original Stachowiak S=f(x)-f^-1(y) admits f^-1. This inverse is not an integer-preserving operation, e.g. f^-1(2) lies strictly between0 and1. Therefore mod2 is not a congruence for the full inverse-enriched EML signature; this proof does not settle original EML generation.',conditional_reopening='If an inverse for an actually constructed linear6x macro is admitted as a primitive, 6xy/6 would construct unscaled multiplication. The original signature does not automatically include inverses of all term functions.',register_guard='Polynomial third-jet shifted-overlap identities remain input; unscaledtw, rationalinverse1/t, full jet registers and cocycle gluing still need an admitted inverse-enriched macro or separate obstruction.',automatic_promotions=0)
(D/'eml-polynomial-clone-v1.json').write_text(json.dumps(out,indent=2));print('8 affine binary functions; xy excluded only polynomial subclone')
