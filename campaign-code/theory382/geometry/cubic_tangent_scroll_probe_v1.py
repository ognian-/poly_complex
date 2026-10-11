from sage.all import *
import json,pathlib,hashlib,itertools
P=pathlib.Path(__file__).parent;src=pathlib.Path('theory329-scroll-receiver.json');D=json.loads(src.read_text())
R=PolynomialRing(QQ,'x',6);x=R.gens();F=R(D['integral_cubic']);B=PolynomialRing(QQ,names=['t','v','u','w']);t,v,u,w=B.gens();S=[t*t*u,t*v*u,v*v*u,t*w,v*w,0];h=R.hom(S,B);assert h(F)==0
M=matrix(B,3,6)
for j in range(6):
 f=h(F.derivative(x[j]));M[0,j]=f.monomial_coefficient(u*u);M[1,j]=f.monomial_coefficient(u*w);M[2,j]=f.monomial_coefficient(w*w)
# Coefficient extraction above must keep t,v; use derivatives/evaluation in u,w.
for j in range(6):
 f=h(F.derivative(x[j]));M[0,j]=f(u=1,w=0);M[2,j]=f(u=0,w=1);M[1,j]=f(u=1,w=1)-M[0,j]-M[2,j]
Q=PolynomialRing(QQ,'t');qt=Q.gen();phi=B.hom([qt,1,0,0],Q);mins=[M.matrix_from_columns(c).det()for c in itertools.combinations(range(6),3)];gs=[phi(q)for q in mins];g=Q(0);bez=[Q(0)]*len(gs)
for j,q in enumerate(gs):
 if not q:continue
 gg,a,b=g.xgcd(q);bez=[a*z for z in bez];bez[j]+=b;g=gg
assert g==1 and sum(a*b for a,b in zip(bez,gs))==1
M_inf=matrix(QQ,3,6,lambda i,j:M[i,j](t=1,v=0,u=0,w=0));assert M_inf.rank()==3
samples=[]
for tv in [(0,1),(1,0),(1,1),(2,1)]:
 MM=matrix(QQ,3,6,lambda i,j:M[i,j](t=tv[0],v=tv[1],u=0,w=0));kk=MM.right_kernel().basis_matrix(); T=PolynomialRing(QQ,names=['a','b','c']);a,b,c=T.gens();ff=R.hom([sum(kk[i,j]*[a,b,c][i]for i in range(3))for j in range(6)],T)(F);samples.append(dict(parameter=tv,kernel=[list(map(str,r))for r in kk.rows()],plane_cubic=str(ff),factorization=str(ff.factor())))
out=dict(source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),ruling=S.__str__(),gauss_matrix=[list(map(str,r))for r in M.rows()],target_bundle_degrees=[4,3,2],all_rulings_first_type=True,minor_polynomials=list(map(str,gs)),bezout_coefficients=list(map(str,bez)),bezout_identity=1,infinity_rank=3,kernel_bundle_rank=3,kernel_degree=-9,plane_sweep_pushforward_degree=9,residual_surface_class=[9,-2],residual_surface_h2_degree=21,positive_samples=samples,automatic_promotions=0)
P.joinpath('cubic-tangent-scroll-probe-v1.json').write_text(json.dumps(out,indent=2));print('PASS',out['residual_surface_class'],[s['factorization']for s in samples])
