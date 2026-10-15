"""Exactfailcase fornaively usingthecontractiblehomogeneousbarcone oninvariantcochains."""
from itertools import product
from random import Random
from pathlib import Path
import json
D=Path(__file__).parent;e=(0,0,0)
def mul(g,h):x,y,z=g;u,v,w=h;return(x+u,y+v,z+w+x*v)
def inv(g):x,y,z=g;return(-x,-y,-z+x*y)
def dif(g,h):return mul(inv(g),h)
def alpha(g,h):x,y,z=g;u,v,w=h;return x*w+x*(x-1)//2*v
def T(v):g,h,k=[dif(v[i],v[i+1])for i in range(3)];return-alpha(g,h)*k[1]
def O(v):return T(v[:4])*T(v[3:])
def hO(v):return O([e]+v)
def delta(f,v):return sum((-1)**i*f(v[:i]+v[i+1:])for i in range(len(v)))
rng=Random(4202);witness=None;checks=0
for _ in range(150):
 v=[tuple(rng.randrange(-3,4)for j in range(3))for i in range(7)];assert delta(hO,v)==O(v);checks+=1
 g=tuple(rng.randrange(-3,4)for j in range(3));u=v[:6];a=hO(u);b=hO([mul(g,x)for x in u])
 if a!=b and witness is None:witness=dict(left_translate=g,vertices=u,primitive_before=a,primitive_after=b,obstruction=O(v))
assert witness is not None
# The normalizedinhomogeneous evaluation ofthisfixedidentityconeisidenticallyzero.
assert all(hO([e]+[tuple(rng.randrange(-3,4)for j in range(3))for i in range(5)])==0 for _ in range(30))
out=dict(schema='Theory420HeisenbergSourceEquivarianceProbe-v1',status='EXACT-HOSTILE-NAIVE-CONTRACTION-REJECTED',automatic_promotions=0,source='2609.19560v1 weakselfhomotopy/comparison499-527 requirescoefficientlinearextensiononbasis. Fixedvertexbarcone isnotan invariantcochainhomotopy.',actual_receiver='OriginalintegerHeisenbergwithalpha(g,h)=x_gz_h+binom(x_g,2)y_h andT1=-alpha cupy.',checks=checks,witness=witness,proof='OnhomogeneousEGcochains,coneheatsfirstvertexe anddelta h+hdelta=I. O=T1cupT1isclosed, sodeltahO=O. Butlefttranslationmovese; hOisnotG-invariant anddoesnotdescendtoBG. Itsnormalizedinhomogeneousrestrictioniszero, confirmingthetypefailure. ThuscontractibilityofEGisnotanexplicitprimitiveproduceronG.',remaining='ConstructactualG-equivariantcomparisonwiththe3dimensionalnilmanifoldresolutionorproveallarityCatalanfinite-differenceidentity. Writtenallarityexistencealreadycompleted remainsinput; currentfailureonlyrejectsfixedidentitycone, notallalgorithms or originalV/K/Lmaps.')
(D/'heisenberg-equivariance-probe-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exactnaivecone guard and',checks,'homogeneousidentities')
