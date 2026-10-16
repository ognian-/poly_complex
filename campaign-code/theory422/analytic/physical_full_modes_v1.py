"""All fractional-leading radial modes, exact generalized monomial algebra."""
import sympy as S,json
from pathlib import Path
D=Path(__file__).parent;r,t=S.symbols('r t',positive=True);m=S.symbols('m');d=S.Function('d')(t)
# Coefficients are symbolic time functions. Exponents belong to Q(sqrt17,sqrt89).
def norm(e):return S.expand(e)
class GP:
 def __init__(self,z=0):self.z=z if isinstance(z,dict)else({S.Integer(0):S.sympify(z)}if z!=0 else{})
 def __add__(self,o):
  o=o if isinstance(o,GP)else GP(o);z=self.z.copy()
  for e,c in o.z.items():z[e]=z.get(e,0)+c
  return GP(z)
 __radd__=__add__
 def __neg__(self):return GP({e:-c for e,c in self.z.items()})
 def __sub__(self,o):return self+-o if isinstance(o,GP)else self+(-S.sympify(o))
 def __mul__(self,o):
  o=o if isinstance(o,GP)else GP(o);z={}
  for e,c in self.z.items():
   for f,b in o.z.items():k=norm(e+f);z[k]=z.get(k,0)+c*b
  return GP(z)
 __rmul__=__mul__
 def __pow__(self,n):
  if n==0:return GP(1)
  if n==1:return self
  assert n.is_Integer and n>0
  return self*(self**(n-1))
 def diff(self,v):
  if v==r:return GP({norm(e-1):e*c for e,c in self.z.items()if e!=0})
  return GP({e:S.diff(c,v)for e,c in self.z.items()})
 def clean(self):return GP({e:c for e,v in self.z.items()if(c:=S.simplify(v))!=0})
 def serial(self):return [{'power':str(e),'coefficient':str(c)}for e,c in sorted(self.z.items(),key=lambda x:float(x[0]))]
def ev(x,env):
 if x==r:return GP({S.Integer(1):S.Integer(1)})
 if x in env:return env[x]
 if not x.has(r):return GP(x)
 if x.func==S.Derivative:
  v=ev(x.expr,env)
  for var,n in x.variable_count:
   for _ in range(n):v=v.diff(var)
  return v
 if x.func==S.Add:return sum((ev(v,env)for v in x.args),GP())
 if x.func==S.Mul:
  v=GP(1)
  for a in x.args:v=v*ev(a,env)
  return v
 if x.func==S.Pow:
  if x.base==r:return GP({norm(x.exp):S.Integer(1)})
  return ev(x.base,env)**x.exp
 raise ValueError(str(x))
old=json.load(open('campaign-code/theory421/integral-history/physical-fractional-equations-v1.json'));co=[S.sympify(x,locals={'r':r,'t':t,'A':S.Function('A'),'B':S.Function('B'),'C':S.Function('C'),'d':S.Function('d')})for x in old['coefficients']]
AA=S.Function('A')(r,t);BB=S.Function('B')(r,t);CC=S.Function('C')(r,t)
a,ap,am=[S.Function(n)(t)for n in ['a','ap','am']];A=GP({S.Rational(3,2):a,(9+S.sqrt(89))/4:ap,(9-S.sqrt(89))/4:am});env={AA:A,BB:GP(),CC:GP()}
# q3 coefficient on r^m B: -(3*d/8)*(2m-3)*(4m²-16m-1), shift m-5/2.
IB=-S.Rational(3,8)*d*(2*m-3)*(4*m*m-16*m-1)
force=ev(co[3],env).clean();B=GP();reson=[]
for e,c in force.z.items():
 k=norm(e+S.Rational(5,2));den=S.simplify(IB.subs(m,k))
 if den==0:reson.append((str(e),str(c)));continue
 B+=GP({k:S.cancel(-c/den)})
assert not reson,reson
for e,n in [(S.Rational(3,2),'b1'),(2+S.sqrt(17)/2,'bp'),(2-S.sqrt(17)/2,'bm')]:B+=GP({e:S.Function(n)(t)})
B=B.clean();env[BB]=B
assert not ev(co[3],env).clean().z
print('B terms',len(B.z),flush=True)
IC=-S.Rational(3,4)*d*m*(2*m-3)*(2*m-7)
force=ev(co[2],env).clean();C=GP();reson=[]
for e,c in force.z.items():
 k=norm(e+S.Rational(5,2));den=S.simplify(IC.subs(m,k))
 if den==0:reson.append((str(e),str(c)));continue
 C+=GP({k:S.cancel(-c/den)})
assert not reson,reson
for e,n in [(S.Integer(0),'c0'),(S.Rational(3,2),'c1'),(S.Rational(7,2),'c2')]:C+=GP({e:S.Function(n)(t)})
C=C.clean();env[CC]=C
assert not ev(co[2],env).clean().z
print('C terms',len(C.z),flush=True)
Q1=ev(co[1],env);coef=S.simplify(Q1.z.get(S.Integer(3),0));print('R3',coef,flush=True);assert S.simplify(coef-27*d*d)==0
# Distinct real powers on any open radial interval are linearly independent.
# r^3 cannot be canceled by another exponent; exact canonical field equality is used.
out=dict(schema='Theory422PhysicalFullFractionalModes-v1',status='PASS-EXACT-OBSTRUCTION',receiver=old['actual_receiver'],A=A.serial(),B=B.serial(),C=C.serial(),q3_exactly_zero=True,q2_exactly_zero=True,q1_power3_coefficient=str(coef),q1_distinct_power_count=len(Q1.z),new_result='No smooth time-dependent cubic-y stream with nonzero fractional leading d(t)r^(3/2) solves the original curl equation on an open radial interval, including all three A modes, all three B homogeneous modes and all three C homogeneous modes.',proof='q4 fixes the full three-mode A. q3 and q2 are radial Euler equations; exact integration produces every B and C solution with all homogeneous modes and no resonance. After substitution q1 has isolated coefficient27d(t)^2 at r^3. Distinct generalized powers are linearly independent on any positive open interval, forcing d=0. On any time interval where d!=0 this is contradictory. Hence no such nonzero fractional-leading branch exists, even time dependently.',guard='Cubic leading coefficient restricted to d(t)r^(3/2); no obstruction for general D(r,t), higher/nonpolynomial y, or unrestricted flows. Original12 initialized endpoint and physical clock conditions are not constructed.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'physical-full-modes-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
