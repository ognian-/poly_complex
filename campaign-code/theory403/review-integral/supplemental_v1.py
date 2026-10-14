from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json,hashlib,importlib.util,sys
import sympy as s
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent
z=json.load(open('campaign-code/theory399/integral-history/geometric-sphere-aw-v1.json'))
def parse(rows):return {tuple(tuple(v) for v in r['simplex_pair']):r['coefficient'] for r in rows}
def bd(c):
 out=Counter()
 for term,a in c.items():
  deg=0
  for i,sp in enumerate(term):
   assert len(set(sp))<=4 and set(sp)<=set(range(5))
   if len(sp)>1:
    for j in range(len(sp)):out[term[:i]+(sp[:j]+sp[j+1:],)+term[i+1:]]+=a*(-1)**(deg+j)
   deg+=len(sp)-1
 return {k:v for k,v in out.items() if v}
assert bd(parse(z['integral_diagonal_homotopy_K']))==parse(z['nonzero_diagonal_defect'])
assert bd(parse(z['integral_degree5_associator_filler']))==parse(z['associator_defect'])
# The highest-risk support guard is that no factor fills the punctured affine four-simplex.
spec=importlib.util.spec_from_file_location('finite403','campaign-code/theory403/integral-history/finite_machine_arithmetic_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
enc=[m.encode(n) for n in [66,67,127,128]];arith=[m.unary(op,a,b) for op,a,b in [('add',12,13),('mul',12,13),('mul',0,13),('mul',13,0)]]
x,a=s.symbols('x a',positive=True);V=-(x*x-a*a)/4+(x-a)/2+(a*a-1)/2*s.log((1+x)/(1+a));assert s.simplify(-s.diff((1+x)*s.diff(V,x),x)-x)==0 and s.simplify(V.subs(x,a))==0 and s.simplify(s.diff(V,x).subs(x,a))==0
old=json.load(open('campaign-code/theory402/integral-history/all-history-tubes-v1.json'));assert len(old['paths'])==12 and all(F(p[0][0])!=F(p[-1][0]) for p in old['paths'])
x0,x2,eps=s.symbols('x0 x2 eps',real=True);f=s.cos(2*s.pi*(x0+eps*s.sin(6*s.pi*x2)));assert s.simplify((s.diff(f,x0,2)+s.diff(f,x2,2)+4*s.pi**2*f).subs({x0:0,x2:0}))==-144*s.pi**4*eps**2
out={'automatic_promotions':0,'local_K_L_boundaries_reconstructed':True,'all_factor_simplices_proper_faces_so_avoid_puncture':True,'fresh_machine_cases':{'encoder':enc,'arithmetic':arith},'source_machine_admission':'Finite states and product alphabet can be numbered in source Fin types; each transition matches source one-symbol read/write and integer-head motion. No Lean implementation or physical flow theorem claimed.','force_ODE_and_all12_endpoint_obstructions':True,'flat_laplacian_defect_reconstructed':'-144*pi^4*eps^2','witt_alternate_proof_weights':['1/3','2/3','1','4/3','5/3','2','7/3','8/3','3'],'witt_guard':'All nine actual fixed lifts are individual protected polynomial summands after invertible F3 coefficient normalization; proof remains written/source-scoped, not supplied by finite arithmetic enumeration.'}
(D/'supplemental-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS: local sphere supports, new machine inputs, force endpoints and Fourier defect')
