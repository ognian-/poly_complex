"""Exact de Rham comparison for the actual moving degree6 elliptic map."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
U=FractionField(PolynomialRing(QQ,'u'));u=U.gen();P=PolynomialRing(U,'x');x=P.gen();f=x**3+8*x**2+8*(1+u)*x
# Reduce N dx/y^3 modulo exact d(g/y), retaining the explicit certificate.
cols=[]
for g in [P(0),P(0),P(1),x,x*x]:
 if len(cols)==0:z=f
 elif len(cols)==1:z=x*f
 else:z=g.derivative()*f-g*f.derivative()/2
 cols.append(vector(U,[z[i]for i in range(5)]))
A=matrix(U,cols).transpose();assert A.det()!=0
rows=[];cert=[]
for N in [-4*x,-4*x*x]:
 v=A.solve_right(vector(U,[N[i]for i in range(5)]));g=v[2]+v[3]*x+v[4]*x*x
 assert N==(v[0]+v[1]*x)*f+g.derivative()*f-g*f.derivative()/2
 rows.append([v[0],v[1]]);cert.append(dict(N=str(N),A=str(v[0]),B=str(v[1]),exact_g=str(g)))
C=matrix(U,rows)
L=FractionField(PolynomialRing(QQ,'ell'));ell=L.gen();old=json.load(open('campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json'))
pars={k:L(sage_eval(v,locals={'ell':ell}))for k,v in old['parameters'].items()};us=pars['u'];ut=pars['target_u'];lam2=pars['lambda2'];k=lam2.derivative()/(2*lam2)
def at(q,z):return q.numerator()(z)/q.denominator()(z)
Cs=matrix(L,[[at(a,us)*us.derivative()for a in row]for row in C.rows()]);Ct=matrix(L,[[at(a,ut)*ut.derivative()for a in row]for row in C.rows()])
N=matrix(L,[[1,0],[(k+Cs[0,0]-Ct[0,0])/Ct[0,1],Cs[0,1]/Ct[0,1]]])
res=N.apply_map(lambda z:z.derivative())+k*N+N*Cs-Ct*N
assert res==0
assert lam2*N.det()==6
# Wrong multiplier (forgetting its parameter derivative) fails horizontality.
wrong=N.apply_map(lambda z:z.derivative())+N*Cs-Ct*N;assert wrong!=0
# The induced Hodge line transport is genuine, but is not an integral marking.
K=QuadraticField(-2,'om');om=K.gen();ell0=-1-om
spec=lambda z:z.numerator()(ell0)/z.denominator()(ell0)
M0=(om-2)*matrix(K,[[spec(z)for z in row]for row in N.rows()]);assert M0.det()==6 and M0[0,0]==om-2
# A meromorphic second-kind basis is used on proper smooth elliptic fibers.
# For relative chains, d(g/y) contributes endpoint values and cannot be dropped.
q=cert[0];g=P(sage_eval(q['exact_g'],locals={'x':x,'u':u}));assert g!=0
out=dict(schema='Theory419ActualOcticEllipticGaussManin-v1',status='PASS',receiver='E_u:y^2=x^3+8x^2+8(1+u)x with ordered de Rham basis(dx/y,x dx/y), actual Theory418 degree6 map and retained lambda branch',connection=[[str(z)for z in row]for row in C.rows()],reduction_certificates=cert,pullback_matrix='M=lambda*N',N=[[str(z)for z in row]for row in N.rows()],lambda_squared=str(lam2),horizontal_residual=[[str(z)for z in row]for row in res.rows()],determinant='6',origin_matrix=[[str(z)for z in row]for row in M0.rows()],source_mechanism='2609.30730v1 lines786-856 form-level Griffiths exactness and coefficient derivative guard, reconstructed for the actual different elliptic receiver',hostiles=['Dropping lambda derivative gives nonzero horizontality residual','Replacing closed cycles by relative chains requires the nonzero g/y endpoint term','An exact de Rham matrix does not supply a marked integral Betti basis'],open_guards=['u and target_u not plus or minus1','ell^2-3 and lambda nonzero','generic field computation first; removable chart denominators require separate extension','same chosen lambda0=om-2'],remaining=['Actual original24 octic Betti/de Rham comparison and period normalization','original Work2 and NS18/84/134 cochain/cup markings','explicit relative endpoint divisors and branch constants if relative periods are used','global integral transport through bad fibers'],automatic_promotions=0,native_composable=False)
(D/'octic-gauss-manin-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exact de Rham matrix, horizontal connection and determinant6',M0,flush=True)
