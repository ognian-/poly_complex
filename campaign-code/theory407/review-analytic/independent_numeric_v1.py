"""Independent numerical reconstruction supplements, not interval proofs."""
from pathlib import Path
import json, mpmath as mp
from fractions import Fraction
from sage.all import AA, QQ, RealField, matrix, vector

D=Path(__file__).resolve().parent;ROOT=D.parents[2];LANE=ROOT/'campaign-code/theory407/analytic'
mp.mp.dps=100; RF=RealField(420)
def m(x):return mp.mpf(str(RF(x)))
def rational(s):
    q=Fraction(str(s));return mp.mpf(q.numerator)/mp.mpf(q.denominator)
def inside(v, interval):return rational(interval[0]) <= v <= rational(interval[1])

# Exact algebraic-real reconstruction uses closed h coordinates, not the lane's
# spectral projection or its quadratic-extension matrix construction.
r=AA(1609).sqrt();s=AA(10).sqrt()
g=vector(AA,[3*(53+r)/(2*r)]*40+[s*(23+r)/(2*r)]*41)
L=matrix(AA,[[QQ(x)for x in row]for row in json.loads((ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_text())['boundary_capacitance']])
seen={0};todo=[0]
while todo:
    i=todo.pop()
    for j in range(81):
        if i!=j and L[i,j]<0 and j not in seen:seen.add(j);todo.append(j)
assert len(seen)==81
w=vector(AA,[(L*g)[i]/g[i]for i in range(81)]);lam=max(w);V=vector(AA,[lam-x for x in w])
G=matrix(AA,81,lambda i,j:(L[i,j]*g[j]/g[i] if i!=j else L[i,i]+V[i]-lam))
pi=vector(AA,[x*x/sum(y*y for y in g)for x in g])
assert all(v>=0 for v in V) and G*vector(AA,[1]*81)==0 and pi*G==0
assert all(pi[i]*G[i,j]==pi[j]*G[j,i]for i in range(81)for j in range(81))
stored=json.loads((LANE/'pf-doob-output-v1.json').read_text())
# Sage's polynomial parser retains rational coefficients exactly.
from sage.all import PolynomialRing
P=PolynomialRing(QQ,['r','s'])
def parse_algebraic(value):return P(value)(r,s)
assert list(g)==[parse_algebraic(x)for x in stored['ground_state']]
assert list(V)==[parse_algebraic(x)for x in stored['killing_potential']]
assert lam==parse_algebraic(stored['decay_eigenvalue'])

# Import only the necessary pre-existing center. Logarithms and the resulting
# quotient are evaluated by independent mpmath diagonalization.
src=(ROOT/'campaign-code/theory404/analytic/npt_work2_spatial_v1.py').read_text()
ns={'__file__':str(D/'independent_numeric_v1.py')}
exec(src[:src.index('H=Hs[0];rows=[]')],ns)
blocks=ns['blocks'];q=mp.mpf(2)/5;lamb=mp.mpf(17)/10
def matrix_mp(A):return mp.matrix([[m(A[i,j])for j in range(A.ncols())]for i in range(A.nrows())])
def trace(A):return sum(A[i,i]for i in range(A.rows))
def logmatrix(A):
    if A.rows==1:return mp.matrix([[mp.log(A[0,0])]])
    vals,U=mp.eigsy(A);return U*mp.diag([mp.log(x)for x in vals])*U.T
def npt_value(ts,pop):
    As=[]
    for row in blocks:
        aa=[]
        for k,(_,A)in enumerate(row):
            B=matrix_mp(A)
            if k<3:
                t=ts[k];U=mp.matrix([[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t);B=U*B*U.T
            if k==0:B+=pop*mp.diag([1,-1])
            aa.append(B)
        As.append(aa)
    entropy=mp.mpf(0);production=mp.mpf(0);floor=min(mp.eigsy(A,eigvals_only=True)[0]for row in As for A in row)
    for corner in range(2):
        qr=q if corner==0 else 1-q
        for k,A in enumerate(As[corner]):
            logrel=logmatrix(A)+mp.log(27/qr)*mp.eye(A.rows)
            B=lamb*(A-mp.diag([A[i,i]for i in range(A.rows)]))+A-qr*(As[0][k]+As[1][k])
            entropy+=trace(A*logrel);production+=trace(B*logrel)
    return entropy,production,production/entropy,floor
npt=json.loads((LANE/'npt-joint-output-v1.json').read_text());nptchecks=[]
for row in [dict(parameters=['0']*3,population='0',**npt['baseline'])]+npt['checks']:
    vals=npt_value([rational(t)for t in row['parameters']],rational(row['population']))
    assert all(inside(v,row[key])for v,key in zip(vals,['entropy','production','quotient','positive_floor']))
    nptchecks.append({'parameters':row['parameters'],'population':row['population'],'independent_four_values_inside_certificates':True})

# Direct endpoint integrations on the original x intervals, rather than the
# candidate's sixth-power regularization and interval-jet quadrature.
period=json.loads((LANE/'period-characters-output-v2.json').read_text());periodchecks=[]
for row in period['checks']:
    alpha=rational(row['alpha'])
    for j in range(4):
        for i in range(4):
            def fun(x):
                if x==i or x==i+1:return mp.mpf(0)
                return ((x-2)/2)**j * mp.fprod(abs(x-k)**alpha for k in range(5))
            v=mp.quad(fun,[mp.mpf(i),i+mp.mpf('0.25'),i+mp.mpf('0.75'),mp.mpf(i+1)])
            interval=row['conditioned_absolute_integrals'][j][i]
            assert inside(v,interval),(row['b'],i,j,v,interval)
            periodchecks.append({'b':row['b'],'interval':i,'moment':j,'independent_integral_in_certified_enclosure':True})

thorin=json.loads((LANE/'thorin-noise-output-v1.json').read_text());thorinchecks=[]
for row in thorin['observations']:
    a,b,k,r0=row['parameters'];a=rational(a);b=rational(b);k=int(k);r0=int(r0);c=rational(row['c'])
    def integrand(v):
        y=mp.exp(v)
        return mp.exp(k*v-y)*mp.log1p(b*c*mp.exp(-r0*v))/mp.gamma(k)
    # Omitted tails at -250 and 10 are far below the recorded widths.
    exponent=a*mp.quad(integrand,[-250,-20,-5,0,2,5,10]);v=mp.exp(-exponent)
    assert inside(v,row['Laplace_interval'])
    thorinchecks.append({'parameters':row['parameters'],'c':row['c'],'independent_log_coordinate_quadrature_inside_certificate':True})

out={'schema':'Theory407IndependentAnalyticNumericalReview-v1','automatic_promotions':0,'PF_exact_algebraic_real_reconstruction':{'all81_rows':True,'all6561_balance_pairs':True,'connected_original_negative_offdiagonal_graph':True,'closed_ground_state_and_potential_equal_candidate':True},'NPT_independent_mpmath_logarithms':nptchecks,'original_endpoint_direct_integrations':periodchecks,'Thorin_independent_log_coordinate_integrations':thorinchecks,'authority':'PF equalities are exact algebraic-real checks. Mpmath comparisons independently corroborate stored certified intervals; numerical quadrature is not a new rigorous enclosure or topological marking.'}
(D/'independent-numeric-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact PF, 10 independent NPT evaluations, 32 direct endpoint integrations, 12 Thorin observations')
