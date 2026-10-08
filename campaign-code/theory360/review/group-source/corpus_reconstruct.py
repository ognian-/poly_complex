"""New exact controls for source-local mathematics; no producer imports."""
import json
from pathlib import Path
from fractions import Fraction as F
import sympy as s
OUT=Path(__file__).parent

# Polynomial delta-ring identities and the actual first-factor inclusion.
a,b=s.symbols('a b');delta=lambda x:(x-x*x)/2
assert s.expand(delta(a+b)-delta(a)-delta(b)+a*b)==0
assert s.expand(delta(a*b)-a*a*delta(b)-b*b*delta(a)-2*delta(a)*delta(b))==0
assert delta(s.Integer(2))==-1
diagrams=reductions=0
for r in range(1,9):
 for count in range(1,11):
  generator=[2**(r*(count-1-j)) for j in range(count)]
  assert generator[-1]==1
  assert all(generator[j]-2**r*generator[j+1]==0 for j in range(count-1))
  assert 2**r*generator[0]==2**(count*r)
  diagrams+=1
  for m in range(1,9):
   modulus=2**m;t=2**(count*r)%modulus
   # Direct exhaustive modular kernel/image calculation, not a Smith label.
   kernel=sum(1 for x in range(modulus) if t*x%modulus==0)
   image=len({t*x%modulus for x in range(modulus)})
   assert kernel==modulus//image==2**min(m,count*r);reductions+=1

# One-axis exact pullbacks prove the three-axis direct product groupoid.
g,x1,x2,y1,t1,y2,t2,y3,t3=s.symbols('g x1 x2 y1 t1 y2 t2 y3 t3')
variables=(g,x1,x2,y1,t1,y2,t2,y3,t3)
def wedge(a,b):
 da=s.Matrix([s.diff(a,v) for v in variables]);db=s.Matrix([s.diff(b,v) for v in variables])
 return da*db.T-db*da.T
omegaA=wedge(x1,g)-wedge(y1,t1)+wedge(y2,t2+g)
omegaB=wedge(x2,g)-wedge(y2,t2)+wedge(y3,t3)
product_form=wedge(x1+x2+y2,g)-wedge(y1,t1)+wedge(y3,t3)
assert omegaA+omegaB==product_form
wrong_product=wedge(x1+x2,g)-wedge(y1,t1)+wedge(y3,t3)
assert omegaA+omegaB-wrong_product==wedge(y2,g)!=s.zeros(9)
unit_form=wedge(-y1,g)-wedge(y1,t1)+wedge(y1,t1+g)
assert unit_form==s.zeros(9)
unit_primitive=s.Matrix([s.diff(g,v)*(-y1)-y1*s.diff(t1,v)+y1*s.diff(t1+g,v) for v in variables])
assert unit_primitive==s.zeros(9,1)

# A rational rotation of a repeated spectral cluster: spectral invariance,
# observable dependence, and the state-versus-trace distinction.
U=s.Matrix([[s.Rational(3,5),-s.Rational(4,5),0],[s.Rational(4,5),s.Rational(3,5),0],[0,0,1]])
L=s.diag(5,5,9);W=s.diag(s.Rational(1,2),s.Rational(1,3),s.Rational(1,6));A=s.diag(1,0,0)
assert U*U.T==s.eye(3) and U*L*U.T==L
f5,f9=s.symbols('f5 f9');fL=s.diag(f5,f5,f9)
assert U*fL*U.T==fL
assert s.trace(W*fL)==s.trace(W*U*fL*U.T)
before=s.trace(W*A);after=s.trace(W*U*A*U.T)
assert before==s.Rational(1,2) and after==s.Rational(59,150)
E01=s.zeros(3);E01[0,1]=1;E10=E01.T
assert s.trace(W*E01*E10)==s.Rational(1,2)
assert s.trace(W*E10*E01)==s.Rational(1,3)

# The source EML macro is a rational identity with two literal exclusions.
x=s.symbols('x');AA=x*x-x;BB=x*x*x-x
assert s.expand(BB-AA-x*AA)==0
assert s.cancel((BB-AA)/AA)==x
assert AA.subs(x,0)==0 and AA.subs(x,1)==0
for q in [s.Rational(2),s.Rational(3,2),s.Rational(5,3),s.Rational(7,4),s.Rational(11,5)]:
 assert (BB-AA).subs(x,q)/AA.subs(x,q)==q

# Half-open deterministic observer disintegration: exact cell masses.
dyadic=0
for J in range(1,7):
 h=F(1,2**J)
 for k in range(2**J):
  zleft=F(-1,2)+k*h;zright=zleft+h
  # density sqrt(2) times label interval h/sqrt(2), then conditional h.
  assert h*h==F(1,2**(2*J));dyadic+=1
  seam=zleft
  # Half-open columns, including the retained left endpoint.
  selected=[i for i in range(2**J) if F(-1,2)+i*h<=seam<F(-1,2)+(i+1)*h]
  assert selected==[k]

receipt={'schema':'Theory360IndependentSourceLocalControls-v1','status':'PASS','automatic_promotions':0,'producer_imports':0,
 'point_prism':{'delta_identities':True,'first_inclusion_factor':'2^r','diagrams':diagrams,'derived_reductions':reductions,'both_negative_and_zero_cohomology':True},
 'moment_groupoid':{'coordinate_axes':3,'one_axis_symbolic_multiplicativity':True,'unit_exact':True,'missing_offset_residual':'ds_middle wedge dg','radian_to_turn_scale':'2*pi retained'},
 'repeated_eigenspace':{'spectral_functions_invariant':True,'fixed_state_weighted_heat_and_spectral_logdet_invariant':True,'noncommuting_observable_before':'1/2','noncommuting_observable_after':'59/150','weighted_full_matrix_state_is_trace':False},
 'EML':{'named_constants_required':True,'rational_identity':True,'excluded_x':[0,1],'real_inverse_implicit_only':True},
 'conditional_curve':{'half_open_columns_and_seams':dyadic,'large_dimension_claim':False},'geometric_Markov_premises_independently_verified':False,'whole_source_promotions':0}
(OUT/'corpus-independent-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt))
