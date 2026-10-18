"""Actual DGR normalization divisor in the dual Prym, with its marked polarization."""
from sage.all import *
from pathlib import Path
import importlib.util
from service_common_v1 import run,pin
D=Path(__file__).parent
sp=importlib.util.spec_from_file_location('cm431','campaign-code/theory431/analytic/cm_trace_v1.py');old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
C=ComplexBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','profile','map_pair','polarization'}or z['schema']!='Theory432DGRDivisorRequest-v1'or z['receiver']!='actual-DGR-normalization-to-dual-Prym-divisor':raise ValueError('exact DGR divisor receiver required')
 if z['profile']not in ['one-one','exceptional']or z['map_pair']!=[0,1]or any(type(i)is not int for i in z['map_pair'])or z['polarization']!='divisor-adjugate-of-transfer':raise ValueError('two pinned profiles, distinct chosen maps and dual polarization required')
 oldout=old.evaluate(dict(schema='Theory431CMTraceRequest-v1',receiver='actual-DGR-xi6-f3-degree3-Ek-cross-trace',profile=z['profile'],map_pair=[0,1],differential='dX/(2Y)',sixth_root_branch='principal-algebraic'))
 h,g=map(QQ,old.PROFILES[z['profile']]);rr=polygen(QQ,'r');roots=(4*g*g*rr**4+16*g*h*rr**3-12*g*rr**2-3).roots(QQbar,multiplicities=False)
 mp=[]
 for r in roots[:2]:
  b=4*r/3;d=(4*(r+h/g)).sqrt();e=(3*b*b+8/(3*g))/(2*d)if d else(b**3).sqrt();mp.append((b,d,e))
 L=PolynomialRing(QQbar,'l');l=L.gen();P=PolynomialRing(L.fraction_field(),'xi');xi=P.gen();K=P.fraction_field();f=QQ(9)*g*l**3/4-9*h*l*l-6*l;modulus=xi**6-f
 def zero(v):return K(v).numerator().quo_rem(modulus)[1]==0
 XX=[K((l+b)/xi**2)for b,d,e in mp];YY=[K((d*l+e)/xi**3)for b,d,e in mp]
 assert all(zero(Y*Y-X**3+QQ(4)/(9*g))for X,Y in zip(XX,YY))
 b0,d0,e0=mp[0];b1,d1,e1=mp[1];assert b0!=b1
 s=(b0-b1)/(XX[0]-XX[1]);ll=(b0*XX[1]-b1*XX[0])/(XX[0]-XX[1]);xx=(d0*ll+e0)/(YY[0]*s)
 assert zero(s-xi*xi)and zero(ll-l)and zero(xx-xi)
 # Independent primary Painleve coordinates, not a lattice-only identification.
 x=K(1/xi);y=K(xi*xi/l+1/xi**4);curve=y**3+3*x**4*y*y-9*x**8*y+5*x**12+9*h*x*x*y-9*h*x**6-QQ(9)*g/4
 assert zero(curve)
 # The only common pole values are the three finite total ramification points.
 F=PolynomialRing(QQbar,'a');a=F.gen();f1=QQ(9)*g*a**3/4-9*h*a*a-6*a;slopes=[];tangents=[]
 for a in f1.roots(multiplicities=False):
  coeff=[-(a+b)/(d*a+e)for b,d,e in mp];assert all(v!=0 for v in coeff);slopes.append(coeff[1]/coeff[0]);tangents.append([str(C(v))for v in coeff])
 assert len(slopes)==3 and len(set(slopes))==3
 Z=QuadraticField(-3,'s',embedding=CC(0,sqrt(3)));T=matrix(Z,[[Z(s.replace('s','s'))for s in row]for row in oldout['trace_matrix']]);H=T.transpose();Hd=H.adjugate();assert H.det()==6 and Hd.det()==6
 J=matrix(ZZ,[[0,1],[-1,0]]);S=matrix(ZZ,[[1,-2],[2,-1]])
 def alternating(A):
  B=matrix(ZZ,4)
  for i in range(2):
   for j in range(2):
    v=list(A[i,j]);v=v+[0]*(2-len(v));B[2*i:2*i+2,2*j:2*j+2]=J*(ZZ(v[0])*identity_matrix(ZZ,2)+ZZ(v[1])*S)
  return B
 Bp=alternating(H);Bd=alternating(Hd);G=diagonal_matrix(ZZ,[1,1,-1,-1]);assert G.transpose()*Bd*G==Bp
 J0=block_diagonal_matrix(J,J);Kcup=matrix(ZZ,4)
 for ii in range(4):
  for jj in range(ii+1,4):
   kk,ll=[v for v in range(4)if v not in[ii,jj]];perm=[ii,jj,kk,ll];sgn=(-1)**sum(perm[a]>perm[b]for a in range(4)for b in range(a+1,4));Kcup[ii,jj]=sgn*Bd[kk,ll];Kcup[jj,ii]=-Kcup[ii,jj]
 assert Kcup==-J0*Bp*J0 and Bd.pfaffian()==6
 U=matrix(ZZ,[[0,1,1,3],[-1,-1,1,1],[0,1,1,4],[0,1,2,6]]);UA=G*U;assert abs(UA.det())==1 and UA.transpose()*Bd*UA==U.transpose()*Bp*U
 return dict(schema='Theory432DGRDivisorOutput-v1',status='PASS',request=z,source_normalization_equation='xi^6=(9g/4)lambda^3-9h lambda^2-6lambda',product_map='X_i=(lambda+b_i)/xi^2, Y_i=(d_i lambda+e_i)/xi^3',inverse_on_dense_open=dict(xi_squared='(b0-b1)/(X0-X1)',lambda_coordinate='(b0*X1-b1*X0)/(X0-X1)',xi_coordinate='(d0*lambda+e0)/(Y0*xi_squared)'),all_inverse_identities_exact=True,source_Painleve_coordinates=dict(x='1/xi',y='xi^2/lambda+xi^-4',primary_equation_identity_exact=True),triple_point=dict(target='(O_E,O_E)',preimages='xi=0 at all three finite roots of f',tangent_local_parameters='z_i=-X_i/Y_i=-(a+b_i)/(d_i*a+e_i)*xi+O(xi^7)',tangent_coefficients=tangents,three_distinct_tangent_slopes=[str(C(v))for v in slopes],delta=3),dual_divisor_Hermitian=[[str(v)for v in row]for row in Hd.rows()],divisor_intersection_form=[list(map(int,row))for row in Bd.rows()],independent_cup_pairing_identity=True,self_intersection=12,arithmetic_genus=7,normalization_genus=4,polarization_type=[1,6],class_proof='Birational normalization plus degree3 maps and exact cross traces determine the divisor class as adj(H), where H is the transfer Hermitian form; determinant6 gives selfintersection12. Arithmetic genus7 minus genus4 is3, exhausted by the ordinary triple point, so there are no other singularities.',source_surface_comparison='Source normalization C→D⊂A_DGR induces u:JacC→A. Deck characters kill the old embedded elliptic product B. Because F:E²→P is primitive, its dual quotient q:JacC→E² has connected kernel B. Thus u=phi*q for an isogeny phi. Both restrictions C→D and C→Dprime are birational. If m=deg(phi), phi*D is the sum of m translates of Dprime. Hence12m=12m² and m=1. Choosing both triple points as zero identifies the actual divisor, so phi*O(D)=O(Dprime), not merely numerical polarization type.',source_authority='Uses the pinned source theorem that the DGR compactification is an abelian surface, its literal boundary normalization and deck action. Root adjudication required. Explicit projective coordinate functions of phi on the whole surface are not produced.',original_to_source_dual_cycle_matrix=[list(map(int,row))for row in UA.rows()],original_marking_proof='Completed431 U maps the chosen original compact lattice into F transfer coordinates. Sign change G=diag(I2,-I2) converts adj(H) to H; GU is unimodular and preserves the chosen original polarization. The target basis is the two actual elliptic quotient coordinate homologies on A_DGR via phi. This is a new dual-basis marking, not old full JacC coordinates.',hostile_restricted_form_equals_divisor_form=bool(Bp==Bd),remaining='Rational projective-coordinate expressions for phi on A; explicit original deleted-divisor coordinates and physical dynamics/clock; old fullJacC marking and CM15 primitive tensor maps. The compact polarized comparison does not supply these.',necessary_input=pin('campaign-code/theory431/analytic/original-prym-derivation-v1.md'),trace_input=oldout,source=pin('campaign-code/theory430/root/dgr-source/semmel-van-straten-1211.6200v2.pdf'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
