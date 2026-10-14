"""Actual F2 boundary Haar vectors give sharp finite-cutoff commutators.

All arithmetic is rational after extracting the common factor3^(-n/2)
from U_(s^n). The all-scale and heat consequences are proved separately.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent;R=D.parents[2]
alphabet=(1,-1,2,-2)
def words(n):
 result=[()]
 for _ in range(n):result=[w+(a,)for w in result for a in alphabet if not w or a!=-w[-1]]
 return result
def red(w):
 stack=[]
 for a in w:
  if stack and stack[-1]==-a:stack.pop()
  else:stack.append(a)
 return tuple(stack)
def cylinders(m):
 return ((1,)*(m-1)+(2,),(1,)*(m-1)+(-2,))
def haar(w,cyl):return int(w[:len(cyl[0])]==cyl[0])-int(w[:len(cyl[1])]==cyl[1])
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
rows=[]
for m in range(1,5):
 for n in range(1,5):
  cyl=cylinders(m);M=m+n;fine=words(M);mu=Q(1,len(fine));expect={w:Q(0)for w in words(m)};norm=Q(0)
  for x in fine:
   ell=0
   while ell<n and x[ell]==1:ell+=1
   val=3**ell*haar(red((-1,)*n+x),cyl)
   expect[x[:m]]+=mu*val
   norm+=mu*val*val/Q(3**n)
  fnorm=Q(2,4*3**(m-1))
  assert all(z==0 for z in expect.values()) and norm==fnorm
  target=((1,)*n+cyl[0],(1,)*n+cyl[1]);assert len(target[0])==M and target[0][:-1]==target[1][:-1]
  rows.append(dict(cutoff=m,power=n,source_cylinders=[list(w)for w in cyl],target_cylinders=[list(w)for w in target],
   finite_cylinders_checked=len(fine),source_norm_squared=str(fnorm),unitary_image_norm_squared=str(norm),
   E_m_f_equals_f=True,E_m_U_f_equals_zero=True,source_detail_level=m,target_detail_level=M,
   commutator_operator_norm='1'))
assert len(rows)==16
# Rational inequalities for the written all-small-time heat lower bound.
bound_low=Q(1,2)-Q(1,9)
bound_high=Q(1,3)-1/(1+Q(9)+Q(9)**2/2)
assert min(bound_low,bound_high)>Q(1,4)
out=dict(schema='Theory402RNCylinderCutoffWitness-v1',automatic_promotions=0,
 receiver='Uniform reduced-word F2 boundary, scalar canonical RN unitary U_g, E_m cylinder conditional expectation.',
 inputs=[pin('campaign-code/theory401/root/boundary-compact-obstruction-output-v1.json'),pin('campaign-code/theory400/root/boundary-heat-output-v1.json')],
 actual_finite_cases=rows,
 all_scale_theorem='For every m>=1 and n>=1, norm([E_m,U_(s^n)])=1. Choose the difference of the two sibling cylinders s^(m-1)b and s^(m-1)b^-1. Its RN image is a nonzero detail at level m+n.',
 heat_theorem='For L=sum_(m>=1)b^m D_m with b>=9, every n>=1 and0<t<=1/b satisfies norm([exp(-tL),U_(s^n)])>1/4. The same constant need not be sharp.',
 heat_witness='On the displayed Haar vector, the commutator norm ratio is exp(-t*b^m)-exp(-t*b^(m+n)); choose m>=1 with1/b<=t*b^m<=1.',
 rational_bounds=dict(left_endpoint_lower=str(bound_low),right_endpoint_lower=str(bound_high),uniform_lower='1/4'),
 hostile_guards=['m=0 is excluded: its rank-one commutator norm is sqrt(1-(1+n/2)^2*3^-n), strictly below1.',
  'A commuting relative fibre gauge is not the boundary RN unitary.',
  'Strong convergence of E_m or exp(-tL) to identity does not imply norm convergence of these commutators.',
  'The heat conclusion concerns the specified scalar boundary generator. It does not identify original AF/PF fibre dynamics or the original RDIC state/clock.',
  'No nonexistence of weak or strong approximate equivariance or changed actions/carriers is claimed.'],
 native_composable=False,whole_parent_closed=False)
p=D/'rn-cutoff-witness-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS16 actual cylinder sums and rational heat-bound controls; all-scale proof separate')
