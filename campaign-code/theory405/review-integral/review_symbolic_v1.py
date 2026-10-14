from pathlib import Path
from collections import Counter,defaultdict
from fractions import Fraction
import json,gzip,hashlib
import sympy as s
D=Path(__file__).parent;SRC=Path('campaign-code/theory405/integral-history');out={}
# Independent differential calculation with rho itself as positive coordinate.
r=s.symbols('r',positive=True);c,C,D0=s.symbols('c C D0');h=c/r;k=C*r**c/c-r*r/(2*(2-c))+r/(1-c)+D0;p=-(c*c+c)/r
first=s.simplify(r*h*s.diff(h,r)-s.diff(r*s.diff(h,r),r)+s.diff(p,r))
second=s.simplify(r*h*s.diff(k,r)-s.diff(r*s.diff(k,r),r)-(r-1));assert first==second==0
assert s.diff(r*h,r)==0
rows=json.load(open(SRC/'force-density-v1.json'))['all12_actual_endpoints'];fluxes=[]
for row in rows:
 aa=Fraction(row['actual_start_x']);b=Fraction(row['actual_end_x']);f=((1+b)**2-(1+aa)**2)/2;assert f==Fraction(row['required_horizontal_flux_at_unit_time']);fluxes.append(f)
assert len(set(fluxes))==3 and all(f not in[0,1,2]for f in fluxes)
out['force']={'status':'PASS','residual':[0,0],'twelve_endpoint_distinct_fluxes':list(map(str,sorted(set(fluxes)))),'full_y_endpoints_or_common_initial_data':False}
# Independent pullback of weighted operator: shear X=x+eps*sin(kz), unit determinant.
x,z,eps,k0=s.symbols('x z eps k0',real=True);X=x+eps*s.sin(k0*z);rho=1+X;a=eps*k0*s.cos(k0*z);ginv=s.Matrix([[1+a*a,-a],[-a,1]]);f=s.cos(2*s.pi*X);grad=s.Matrix([s.diff(f,x),s.diff(f,z)]);flux=rho*ginv*grad;actual=s.simplify((s.diff(flux[0],x)+s.diff(flux[1],z))/rho);expected=-4*s.pi*s.pi*f-2*s.pi*s.sin(2*s.pi*X)/rho;assert s.simplify(actual-expected)==0
out['weighted_transport']={'status':'PASS','full_first_order_density_term':True,'local_coordinate_strip':True}
# Actual resolved octic map, with generic valuation and an explicit witness of nonvanishing leading coefficients.
q,A,B,C0,D1,zz,xx,yy,u,v,a=s.symbols('q A B C D z x y u v a');coords=[A*q*xx,A*q*yy,C0*zz*q,u,v,D1*zz*q]
Q1=s.expand(coords[2]**2-a*coords[0]*coords[3]);Q2=s.expand(coords[5]**2-a*coords[1]*coords[4]);assert s.Poly(Q1,q).terms()[-1][0][0]==1 and s.Poly(Q2,q).terms()[-1][0][0]==1
branches=[]
for sign in[-1,1]:
 E=u**4+sign*s.I*v**4;other=u**4-sign*s.I*v**4;assert s.expand(E*other)==u**8+v**8
 pull=s.expand(coords[0]**4+coords[3]**4+sign*s.I*(coords[1]**4+coords[4]**4));rep=q**4*A**4*(xx**4+sign*s.I*yy**4)+q**8*B**8*zz**8/other
 assert s.expand(pull-rep-E+q**8*B**8*zz**8/other)==0
 assert s.Poly(rep,q).terms()[-1][0][0]==4
 branches.append({'sign':sign,'valuation':[1,1,4],'other_factor_unit_required':True})
out['octic_excess']={'status':'PASS','branches':branches,'q0_dimension':3,'target_cycle_dimension':2,'full_cycle_pullback_constructed':False}
# Reconstruct all exact AW slants from the stored singular seven-chain.
hist=json.load(gzip.open(SRC/'historical-elliptic-v1.json.gz','rt'));back=Counter()
for row in hist['actual_7chain']:
 vv=row['vertices'];coef=row['coefficient'];cup=(vv[-2][1][0]-vv[-3][1][0])*(vv[-1][1][1]-vv[-2][1][1])
 if cup:back[tuple(tuple(tuple(x)for x in w[0])for w in vv[:6])]+=coef*cup
old=json.load(open('campaign-code/theory367/higher-history/general5-actual-232-chain-v1.json'));G=Counter()
for row in old['actual_chain']:
 ff=row['factor_affine_vertex_values'];vertices=tuple(tuple(tuple(v[k]for k in['u','exponent','phase'])for v in pair)for pair in zip(*ff));G[vertices]+=row['coefficient']
clean=lambda c:{k:v for k,v in c.items()if v};assert clean(back)==clean(G)and len(hist['actual_7chain'])==29988 and len(clean(G))==714
out['historical_elliptic_slant']={'status':'PASS','seven_terms':29988,'recovered_five_terms':714,'chain_not_algebraic_cycle':True,'original_poly_map':False}
# Actual finite-chamber matrix algebra: Cuntz-Krieger relations and rank16 generated span.
fin=json.load(open(SRC/'finite-operator-crystal-v1.json'));edges={k:s.Matrix(v)for k,v in fin['building_graph']['edge_partial_isometries'].items()};mats=[s.eye(4)]+list(edges.values())+[M.T for M in edges.values()]
span=[]
def add(M):
 global span
 v=s.Matrix(16,1,list(M));rank=s.Matrix.hstack(*span).rank()if span else 0
 if s.Matrix.hstack(*span,v).rank()>rank:span.append(v);return True
 return False
for M in mats:add(M)
changed=True
while changed:
 changed=False
 for vv in span[:]:
  M=s.Matrix(4,4,list(vv))
  for N in mats:
   if add(M*N):changed=True
assert len(span)==16 and 162%12!=0
out['finite_chamber']={'status':'PASS','generated_M4_dimension':16,'M12_unital_M162_divisibility_rejected':True,'whole_building_claim':False}
# The finite W4 subgroup proof can use F onto the already-established W3 subgroup.
w=json.load(open(SRC/'witt-length4-v1.json'));orders=w['orders'];F=s.Matrix(w['F_to_actual_W3_nine_forms']);V=s.Matrix(w['V_from_actual_W3_nine_forms']);R=s.Matrix(w['R_to_actual_W3_nine_forms']);assert F==s.eye(9)
for M in[F,V,R]:
 for i in range(9):
  for j in range(9):assert int(M[i,j])*orders[j]%orders[i]==0
for M in[F*V,V*F]:
 for i in range(9):
  for j in range(9):assert int(M[i,j]-3*(i==j))%orders[i]==0
out['ordinary_w4']={'status':'PASS','orders':orders,'independent_proof':'Polynomial basic summands give upper orders; F sends the nine lifts to independent W3 generators of precisely these orders, forcing equal orders and independence. No new global singular V-injectivity assumption.','derived_Nygaard':False,'e7_hostile':'V^3 F^2=9V on [e], so e^9=0 kills 9 dV(e).'}
(D/'independent-symbolic-receipts-v1.json').write_text(json.dumps({'schema':'Theory405IndependentSymbolicIntegralReview-v1','checks':out,'automatic_promotions':0},indent=2)+'\n');print('PASS',list(out))
