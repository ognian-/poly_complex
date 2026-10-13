"""Fresh cubical incidence, quantum blocks and exact scalar clock identities."""
from sage.all import QQ, ZZ, matrix, vector, PolynomialRing
from itertools import product, combinations
from pathlib import Path
import json

D=Path(__file__).parent
verts=list(product(range(3),repeat=4))
cells={k:[(v,a) for v in verts for a in combinations(range(4),k)] for k in range(5)}
index={k:{c:i for i,c in enumerate(cells[k])} for k in cells}
def boundary(k):
    M=matrix(QQ,len(cells[k-1]),len(cells[k]),sparse=True)
    for j,(v,axes) in enumerate(cells[k]):
        for t,a in enumerate(axes):
            shifted=list(v);shifted[a]=(shifted[a]+1)%3
            face=axes[:t]+axes[t+1:]
            M[index[k-1][tuple(shifted),face],j]+=(-1)**t
            M[index[k-1][v,face],j]-=(-1)**t
    return M
b3=boundary(3);b4=boundary(4)
assert not b3*b4
r3=b3.rank();r4=b4.rank();assert (r3,r4)==(240,80)
assert b4.matrix_from_columns([j for j in range(81) if j!=79]).rank()==80

omega=vector(QQ,[1 if i//3==i%3 else 0 for i in range(9)])
P=omega.column()*omega.row()/3;R0=matrix.identity(QQ,9)/18+P/2
H=matrix.diagonal(QQ,[1]*3+[0]*3+[-1]*3)
U=matrix.diagonal(QQ,[-1]*3+[1]*3+[-1]*3)
Ps=U*P*U;S0=U*R0*U
assert (H*R0-R0*H)[0,8]==QQ(1)/3
assert (R0*(P-Ps)).trace()==QQ(4)/9
assert ((2*R0-3*S0)*(P-Ps)).trace()==QQ(20)/9
transpose=matrix(QQ,9,9,lambda i,j:R0[(i//3)*3+j%3,(j//3)*3+i%3])
assert min(transpose.eigenvalues())<0
couplings=[QQ(3)/5,QQ(7)/10,QQ(4)/5]
assert 3-2*sum(couplings)==-QQ(6)/5
T=PolynomialRing(QQ,'z');z=T.gen();clock=[]
for n in [1,2,3,4,5]:
    f=(z/3)**n;q=n*(n+1)
    assert z*z*f.derivative(2)+2*z*f.derivative()-q*f==0
    clock.append({'power':n,'q':q})
out={'schema':'Theory395IndependentStructuralAnalyticReview-v1','cubical':{'cell_counts':[len(cells[k]) for k in range(5)],'d3_rank':r3,'d4_rank':r4,'retained_H3':324-r3,'completed_H3':324-r3-r4,'nonroot_top_boundaries_rank':80,'grading':'H0+H1+H2+retained H3 = 1+4+6+84 =95; original C4 absent.'},'quantum':{'commutator_0_8':'1/3','phase_pi_relative_log10_coefficient':'4/9','weighted_Jeffreys_log10_coefficient':'20/9','partial_transpose_negative':True,'unequal_NPT_quadratic_numerator':'-6/5'},'clock_ODE':clock,'all_checks_passed':True,'automatic_promotions':0}
(D/'structural-independent-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('structural PASS: original cubical ranks, quantum identities and five clock polynomials')
