"""Actual DGR degree-three map cross traces, transfer periods and restricted polarization."""
from sage.all import *
from service_common_v1 import run,pin
R=RealBallField(224);C=ComplexBallField(224)
PROFILES={'one-one':(1,1),'two-five':(2,5),'exceptional':(1,-2),'zero-one':(0,1)}
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','profile','map_pair','differential','sixth_root_branch'}or z['schema']!='Theory431CMTraceRequest-v1'or z['receiver']!='actual-DGR-xi6-f3-degree3-Ek-cross-trace':raise ValueError('exact actual DGR cross-trace receiver required')
 profile=z['profile'];pair=z['map_pair']
 if type(profile)is not str or profile not in PROFILES or type(pair)is not list or len(pair)!=2 or any(type(i)is not int or not 0<=i<4 for i in pair)or pair[0]>=pair[1]or z['differential']!='dX/(2Y)'or z['sixth_root_branch']!='principal-algebraic':raise ValueError('literal frozenprofile,orderedmappair,differential andprincipal sixth-root required')
 h,g=map(QQ,PROFILES[profile]);Q=PolynomialRing(QQ,'r');r=Q.gen();poly=4*g*g*r**4+16*h*g*r**3-12*g*r*r-3;roots=poly.roots(QQbar,multiplicities=False);maps=[]
 for idx in pair:
  rr=roots[idx];b=4*rr/3;d=(4*(rr+h/g)).sqrt();e=(3*b*b+8/(3*g))/(2*d)if d else(b**3).sqrt();a=(QQ(9)*g/4)*(2*d*b-3*e)/6;c=-(QQ(9)*g/4)*d/6;maps.append((rr,b,d,e,a,c))
 A=PolynomialRing(QQbar,'X');X=A.gen();K=A.fraction_field();P=PolynomialRing(K,'l');l=P.gen();f=QQ(9)*g/4*l**3-9*h*l**2-6*l;M=matrix(QQbar,2);root3=QQbar(-3).sqrt();Z=QuadraticField(-3,'s',embedding=CC(0,3**.5));T=matrix(Z,2)
 for i,(ri,bi,di,ei,ai,ci)in enumerate(maps):
  assert (l+bi)**3-(di*l+ei)**2==QQ(4)/(9*g)*f
  pol=(l+bi)**3-X**3*f
  for j,(rj,bj,dj,ej,aj,cj)in enumerate(maps):
   if ci:
    v=-ai/ci;tr=3*cj/ci-(aj-cj*ai/ci)/ci*pol.derivative()(v)/pol(v)
   else:tr=(3*aj-cj*pol[2]/pol[3])/ai
   assert tr.numerator().degree()<=0 and tr.denominator().degree()<=0;val=QQbar(tr);M[i,j]=val
   if i==j:assert val==3;T[i,j]=3
   else:
    sign=val/root3;assert sign in[1,-1];T[i,j]=ZZ(sign)*Z.gen()
 assert T.conjugate_transpose()==T and T.det()==6
 # H_ij=pi_i* pi_j^! has derivative T_ji: explicit variance retained.
 H=T.transpose();S=matrix(ZZ,[[1,-2],[2,-1]]);J=matrix(ZZ,[[0,1],[-1,0]]);B=matrix(ZZ,4)
 for i in range(2):
  for j in range(2):
   a,b=list(H[i,j])+[0]*(2-len(list(H[i,j])));block=J*(ZZ(a)*identity_matrix(ZZ,2)+ZZ(b)*S)
   B[2*i:2*i+2,2*j:2*j+2]=block
 assert B.transpose()==-B and B.det()==36;snf=B.smith_form()[0];assert sorted(abs(snf[i,i])for i in range(4))==[1,1,6,6]
 kap=QQ(4)/(9*g);root=QQbar(abs(kap))**(QQ(1)/6)
 if kap<0:root*=QQbar(3).sqrt()/2+QQbar(-1).sqrt()/2
 assert root**6==kap
 Omega=R(QQ(1)/6).gamma()*R(QQ(1)/2).gamma()/(3*R(QQ(2)/3).gamma());period=C(Omega)/C(root);zeta=(C.pi()*C.gen(0)/3).exp();cycles=[period*zeta,-period]
 encoded=[]
 for idx,mp in zip(pair,maps):
  rr,b,d,e,a,c=mp;encoded.append(dict(root_index=idx,root_minpoly=str(rr.minpoly()),root_ball=str(C(rr)),b_ball=str(C(b)),d_ball=str(C(d)),e_ball=str(C(e)),differential_coefficients=[str(C(a)),str(C(c))],root_reconstruction='ExactQQbarroot ofthepinnedquartic atroot_index inSage canonicalrootslist; decimalballsarevalidation,notcoefficientreplacement.'))
 return dict(schema='Theory431CMTraceOutput-v1',status='PASS',request=z,h=str(h),g=str(g),target_k=str(kap),quartic=str(poly),maps=encoded,trace_matrix=[[str(v)for v in row]for row in T.rows()],trace_definition='Tij=Tr_pi_i(pi_j^*omega)/omega,computedbyexactrationaltraceinthedegree3functionfield. OnJacobianhomology,pi_i* pi_j^! hasderivativeTji.',trace_field='Q(s),s²=-3,positiveimaginaryembedding',actual_transfer_cycle_periods=[[[str(C(M[i,j])*cycle)for cycle in cycles]for j in range(2)]for i in range(2)],transfer_cycle_definition='C_i,a=pi_i^!(delta_a),theintegralhomologicaltransferofthetargetdelta0,delta1 basis. Integralperiods arecomputedbytrace; theseareactualcyclesdefinedbytransfer,notcoordinatesintheoldsourcebasis.',target_real_scale=str(period),target_delta_periods=list(map(str,cycles)),branch='kappa^(1/6) principalalgebraic:positiverealforg>0,argumentpi/6forg<0. CoordinateisomorphismE1->Ek is(X,Y)=(root²*x,root³*y); omegaEk=root^-1omegaE1.',transfer_intersection_matrix=[list(map(int,row))for row in B.rows()],intersection_Smith_factors=[1,1,6,6],pullback_polarization_type=[1,6],Prym_isomorphism_argument='Olddegree3toE2anddegree2toE3 pullbacksinjectivebecauseprime-degreecoversarebranched. Theirdeckcharactersorder2and3 implyzerointersection:(1+zeta3)isaunit. Theyareorthogonal;embeddedproducthaspolarization(3,2),type(1,6). TheprincipalJacobianorthogonalcomplementP thereforehastype(1,6). NewmapslieinP byprimitiveorder6differentials. The displayednewE_k²->P haspullbackpolarizationdegree36=degree(lambdaP),henceisogenydegree1.',proof_authority='Writtenreceiverproofplus exactalgebraictraceandintersections; rootmustadjudicatethepolarizationargument. ThisdoesnotidentifytheDGRsurfaceO(D)polarizationwithoutanexplicitcomparison.',remaining='Original-to-Prym integralmarking andDGRsurfacecoordinate map, comparisonofO(D)withrestrictedJacobianpolarization, originaldeleteddivisor/clock/RDIC andCMminus15 tensor/cycle directionremain. TheCM3resultdoesnotproduceprimitiveCM15.',sources=[pin('campaign-code/theory430/analytic/sources/5.12.E1.txt'),pin('campaign-code/theory431/root/dgr-flex-universal-output-v1.json')],automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
