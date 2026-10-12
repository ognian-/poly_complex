from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import ceil,floor
import sys,json,runpy
from sage.all import matrix,QQ,vector
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory383/integral-history/degree2_cellular_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[]')],ns);reflection=ns['reflection'];enc=ns['enc']
def shift(k,z,axis):
 out={}
 for a,c in z.items():
  v,I=C.decode_cell(k,a);w=list(v);w[axis]=(w[axis]+1)%3;b=C.cell_address(tuple(w),I);out[b]=out.get(b,0)+c
 return{x:c for x,c in out.items()if c}
def tau(k,z):return shift(k,z,2)
def rho(k,z):return shift(k,z,3)
a,b=C.delta(1,{0:1}),C.delta(1,{36:1});base=C.add((a,Q(1,2)),(b,Q(-1,2)));pieces=[]
for i in range(3):
 for j in range(3):
  z=base
  for _ in range(i):z=tau(2,z)
  for _ in range(j):z=rho(2,z)
  pieces.append((z,1))
f0=C.add(*pieces);h={C.cell_address(v,(2,3)):1 for v in C.VERTICES};f=C.add((f0,1),(h,1));assert reflection(2,f)==f and tau(2,f)==f and rho(2,f)==f and not C.delta(2,f)
fixed={a:int(v)for a,v in f.items()if Q(v).denominator==1};var=[a for a,v in sorted(f.items())if Q(v).denominator!=1];choices={a:[floor(f[a]),ceil(f[a])]for a in var};rhs=C.add((C.delta(2,f),1),(C.delta(2,fixed),-1));M=matrix(QQ,324,len(var),{(i,j):c for j,a in enumerate(var)for i,c in C.delta(2,{a:1}).items()});aug=M.augment(vector(QQ,[rhs.get(i,0)for i in range(324)]));rr=aug.echelon_form();piv=list(M.pivots());free=[i for i in range(len(var))if i not in piv];assert len(free)<=22
js=[]
for vs in product(*(choices[var[j]]for j in free)):
 x={j:QQ(v)for j,v in zip(free,vs)}
 for row,j in reversed(list(enumerate(piv))):x[j]=rr[row,len(var)]-sum(rr[row,k]*x[k]for k in range(j+1,len(var)))
 if all(x[j]in choices[var[j]]for j in piv):
  J=C.add((fixed,1),({var[j]:int(v)for j,v in x.items()if v},1));assert not C.delta(2,J);js.append(J)
assert all(tau(2,J)in js and rho(2,J)in js and reflection(2,J)in js for J in js)
fixedmin=[J for J in js if tau(2,J)==J and rho(2,J)==J and reflection(2,J)==J]
# h is fixed at radius1. For all R<1 coordinate integer sets are unchanged.
assert max(abs(v)for v in f0.values())==1
out=dict(schema='Theory386LargerStabilizer-v1',group='C3^2 independenttranslationsaxes2and3 timesC2reflectionaxes0,1',order=18,cochain=enc(f),integer_shift=enc(h),variable_coordinates=len(var),free_binary_coordinates=len(free),minimizers=[enc(j)for j in js],minimizer_count=len(js),fixed_minimizers=[enc(j)for j in fixedmin],least_radius='1/2',least_fixed_radius='1'if not fixedmin else'1/2',periods=[str(C.evaluate(f,C.coordinate_inclusion(2,{I:1})))for I in C.AXIS_SETS[2]],next_differential_zero=True,whole_interval_fibre_unchanged='For the displayed integer-shift input, coordinatechoicesareunchangedon[1/2,1). The rationalperiodfamilyisassertedonlyatR=1/2.',retained_normalization='The groupaverage cancelsmixed-orientationedgesandhas twofixedminimumcorrections; the oldloss2 doesnotpersist for thischangedorder18family.',automatic_promotions=0)
assert all(C.decode_cell(2,i)[1] != (2,3) for i in f0)
for q in (Q(1,3),Q(2,5),Q(2,3)):
 target=C.add((f0,1),(h,q))
 for J in js:
  K=C.add((J,1),(h,int(q>Q(1,2))-1))
  assert not C.delta(2,K) and max(abs(v) for v in C.add((target,1),(K,-1)).values())==Q(1,2)
out['rational_period_family']=[dict(q=str(q),actual_period=str(9*q),least_radius='1/2',least_fixed_radius='1/2',integral_axis23_shift=int(q>Q(1,2)))for q in(Q(1,3),Q(2,5),Q(2,3))]
(D/'larger-stabilizer-v1.json').write_text(json.dumps(out,indent=2));print('group18 minimizers',len(js),'fixed',len(fixedmin),'free',len(free))
