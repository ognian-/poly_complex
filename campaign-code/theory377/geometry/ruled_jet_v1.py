"""Actual coordinate-change matrices for the rank-eleven E_{3,5} invariant bundle."""
import sympy as s,json,pathlib
P=pathlib.Path(__file__).resolve().parent
x,y=s.symbols('x y');v,w,a,b,c,d=s.symbols('v w a b c d');g,h,i,j=s.symbols('g h i j');vars=[v,w,a,b,c,d]
W=v*b-w*a;A=v*(v*d-w*c)-3*a*W;B=w*(v*d-w*c)-3*b*W
basis=[v**(5-r)*w**r for r in range(6)]+[W*v**(2-r)*w**r for r in range(3)]+[A,B]
mon=sorted(set().union(*(s.Poly(e,*vars).monoms()for e in basis)))
def coeff(e):return s.Matrix([s.Poly(s.expand(e),*vars).coeff_monomial(m)for m in mon])
C=s.Matrix.hstack(*[coeff(e)for e in basis]);assert C.rank()==11
D=lambda f:s.diff(f,x)*v+s.diff(f,y)*w+s.diff(f,v)*a+s.diff(f,w)*b+s.diff(f,a)*c+s.diff(f,b)*d+s.diff(f,g)*h*v+s.diff(f,h)*i*v+s.diff(f,i)*j*v
Ds=lambda f:s.diff(f,a)*v+s.diff(f,b)*w+3*s.diff(f,c)*a+3*s.diff(f,d)*b
Dr=lambda f:s.diff(f,c)*v+s.diff(f,d)*w
assert all(s.expand(Ds(f))==s.expand(Dr(f))==0 for f in basis)
# Independently compute invariant kernel in the entire weighted degree-five space.
allmon=[]
for ev in range(6):
 for ew in range(6):
  for ea in range(3):
   for eb in range(3):
    for ec in range(2):
     for ed in range(2):
      if ev+ew+2*ea+2*eb+3*ec+3*ed==5:allmon.append(v**ev*w**ew*a**ea*b**eb*c**ec*d**ed)
images=[(s.Poly(Ds(f),*vars),s.Poly(Dr(f),*vars))for f in allmon]
keys=[sorted(set().union(*(p[k].monoms()for p in images)))for k in [0,1]]
K=s.Matrix([[p[k].coeff_monomial(m)for p in images]for k in [0,1]for m in keys[k]])
assert len(allmon)-K.rank()==11

def matrix_for(Y):
 wy=D(Y);by=D(wy);dy=D(by);sub={w:wy,b:by,d:dy}
 transformed=[s.expand(f.subs(sub,simultaneous=True))for f in basis]; cols=[]
 for f in transformed:
  extra=set(s.Poly(f,*vars).monoms())-set(mon);assert not extra
  sol=C.gauss_jordan_solve(coeff(f))[0];assert s.expand(f-sum(z*e for z,e in zip(sol,basis)))==0
  cols.append(sol)
 return s.Matrix.hstack(*cols).T
M=matrix_for(g*y);I=matrix_for(1/y)
assert M[:9,9:]==s.zeros(9,2)
assert M[9:,9:]==s.Matrix([[g,0],[g*h*y,g*g]])
assert I[9:,9:]==s.diag(-1/y**2,1/y**4)
assert (I.subs(y,1/y)*I).applyfunc(s.simplify)==s.eye(11)
inv={g:1/g,h:-h/g**2,i:2*h**2/g**3-i/g**2,j:-6*h**3/g**4+6*h*i/g**3-j/g**2,y:g*y}
assert (M.subs(inv,simultaneous=True)*M).applyfunc(s.simplify)==s.eye(11)
def rows(T):return [[str(z)for z in row]for row in T.tolist()]
out=dict(schema='Theory377RuledThirdJetWeightFive-v1',rank=11,weighted_monomials=len(allmon),invariant_kernel_rank=11,lower_rank=9,top_rank=2,basis=list(map(str,basis)),base_transition='X=x,Y=g(x)y; g,h,i,j denote g,g\u2032,g\u2033,g\u2034',full_line_transition=rows(M),full_infinity_transition=rows(I),top_line_transition=rows(M[9:,9:]),top_infinity_transition=rows(I[9:,9:]),both_inverse_cocycles_exact=True,top_bundle='Omega_S tensor K_S',top_restriction_to_fibre=['O(-2)','O(-4)'],full_jet_bundle_ample=False,native_376_or_EML_adapter=False,automatic_promotions=0)
(P/'ruled-third-jet-weight-five-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if not k.startswith('full_')}))
