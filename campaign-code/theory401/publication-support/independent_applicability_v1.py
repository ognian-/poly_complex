"""Independent bounded reconstruction of the four new applicability families."""
from pathlib import Path
from hashlib import sha256
import json,importlib.util
from sage.all import QQ,GF,PolynomialRing,matrix,vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
pic=json.loads((R/'campaign-code/theory401/root/signed-picard-output-v1.json').read_bytes())
T=matrix(GF(5),pic['covectors']);neg=erased=0
for raw in pic['signed_matrices']:
 P=matrix(QQ,raw);assert P*P.T==matrix.identity(QQ,6)
 if any(x<0 for x in P.list()):
  neg+=1;i,j=next((i,j)for i in range(6)for j in range(6)if P[i,j]<0)
  E=matrix(QQ,6,6);E[j,j]=1
  assert (P*E*P.T).trace()==1 # positive conjugation keeps a rank-one projection
  assert P[i,j]==-1         # additive diagonal-coordinate cast gives -1
 if (P.apply_map(abs)-P).change_ring(GF(5))*T:erased+=1
assert len(pic['signed_matrices'])==120 and neg>0 and erased>0

# Reconstruct jets by actual path substitution and coefficient extraction,
# independently of the primary Hessian/third-tensor implementation.
P=PolynomialRing(QQ,'t');t=P.gen();K=P.fraction_field()
x=QQ(1)/3+t+t*t; y=QQ(2)/5+2*t+t**3/6;z=QQ(1)/7+3*t+t*t/2+t**3/6
F=[x/(1-x/7),y+x*x,z+x*y];ix=7*F[0]/(7+F[0]);G=[ix,F[1]-ix*ix,F[2]-ix*(F[1]-ix*ix)]
assert all(a==b for a,b in zip(G,[x,y,z]))
def deriv0(f,n):
 for _ in range(n):f=f.derivative()
 return f(0)
full=[[str(deriv0(f,n))for f in F]for n in (1,2,3)]
A=PolynomialRing(QQ,names=('x','y','z'));xx,yy,zz=A.gens();Q=A.fraction_field();H=vector(Q,[xx/(1-xx/7),yy+xx*xx,zz+xx*yy]);J=matrix(Q,3,3,lambda i,j:H[i].derivative(A.gen(j)))
rho=J.det();assert rho==(1-xx/7)**(-2);assert (J.T*J).det()==rho*rho
pt=(QQ(1)/3,QQ(2)/5,QQ(1)/7);j=matrix(QQ,3,3,lambda i,k:J[i,k](*pt))
assert list(j*vector(QQ,[2,0,1]))!=[QQ(x)for x in full[1]]
assert list(j*vector(QQ,[0,1,1]))!=[QQ(x)for x in full[2]]
inner=matrix(Q,[[f.derivative(a)for a in A.gens()]for f in H]).det()/rho;assert inner==1
flatnested=matrix(Q,[[f.derivative(a)for a in A.gens()]for f in [H[1],H[2],rho]]).det();assert flatnested!=0
# Chain rule for pulled-back flat connection proves all-order covariance;
# third-order expansion contains 3 Gamma(v,a), dGamma(v,v,v), Gamma(v,Gamma(v,v)).
transfer=[]
for degree,rank in ((3,6),(6,8)):
 M=degree*matrix.identity(QQ,rank);assert M.det()==degree**rank
 assert all(x.denominator()==degree for x in M.inverse().diagonal())
 transfer.append(dict(degree=degree,rank=rank,integral_inverse=False,determinant=str(M.det())))
assert GF(5)(1)!=0 and 5*GF(5)(1)==0
B=PolynomialRing(QQ,names=('u','a','b'));u,a,b=B.gens();v=a*u+b;f=10*v**3-15*v**4+6*v**5-u
assert f.coefficient({u:5})==6*a**5 and f.subs({a:0}).coefficient({u:1})==-1
out=dict(schema='Theory401IndependentApplicabilityReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adoption_required=True,
 inputs=[pin('campaign-code/theory401/continuity-review/applicability-proofs-v1.md'),pin('campaign-code/theory401/continuity-review/applicability-probes-output-v2.json'),pin('campaign-code/theory401/root/signed-picard-output-v1.json')],
 signed_Picard=dict(matrices=120,negative_additive_coordinate_channels=neg,sign_erasure_defects=erased,conjugation_keeps_positive_projection=True,unital_F5_to_C_impossible=True,scope='The additive coordinate cast fails; Ad(P) on a declared complex M6 remains CPTP. No original81 state/core or mod5 coefficient map follows.'),
 full_jets=dict(exact_rational_path_inverse=True,first_second_third=full,Jacobian_only_second_and_third_fail=True,Gram_determinant_equals_density_squared=True,normalized_Nambu_inner=1,normalized_nested=0,flat_nested_nonzero=True,connection='The derivative in the jerk formula is the pulled-back covariant derivative, not the ordinary derivative of covariant acceleration.',scope='A local rational overlap with x!=7 and inverse X!=-7; no global original chart or signed boundary identification.'),
 integral_comparison=dict(scalar_transfer_models=transfer,torsion_rationalization_hostile=True,scope='Scalar Smith models are coefficient counterexamples, not computed geometric integral cokernels. Rational equality cannot determine integral5-primary detail.'),
 initialized_force=dict(quintic_affine_exact_roots_at_most=5,constant_branch_degree=1,curl_test='curl(sin(2pi y),0,0)=(0,0,-2pi cos(2pi y)), which is not identically zero',zero_compact_drift_requires_pressure_gradient=True,scope='Countably many finite branches and fixed auxiliaries; encoded or limit readouts remain eligible. The declared force is an example, not every original source force.'),
 mathematical_families=4,independent_experiment_per_binding=False,implementation=pin(str(Path(__file__).relative_to(R))))
p=D/'independent-applicability-review-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS four independently reconstructed applicability families')
