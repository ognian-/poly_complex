"""Receiver-local A5 degeneration and rational character operands."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
R=PolynomialRing(QQ,['x','a']);x,a=R.gens(); P=x*(x*x-1)*(x*x-a*a)
local=[]
for a0 in [1,-1]:
 for x0 in [1,-1]:
    ev=lambda f:QQ(f(x=x0,a=a0))
    assert ev(P)==ev(P.derivative(x))==ev(P.derivative(a))==0
    pxx=ev(P.derivative(x,2));pxa=ev(P.derivative(x).derivative(a));paa=ev(P.derivative(a,2))
    assert pxx!=0
    slope=-pxa/pxx;quadratic=(paa-pxa*pxa/pxx)/2
    assert quadratic!=0
    local.append(dict(a=a0,x=x0,Pxx=str(pxx),critical_point_slope=str(slope),
        critical_value_quadratic_coefficient=str(quadratic),critical_value_order=2,
        singularity='A5',normal_form='XY=u^6-h(delta), ord_delta(h)=2'))
# Root lattice basis e_i-e_5. Six-cycle acts by rotating coordinates.
B=matrix(ZZ,5,6,lambda i,j:1 if j==i else (-1 if j==5 else 0))
perm=matrix(ZZ,6,6,lambda i,j:1 if i==(j+1)%6 else 0)
C=B.solve_left(B*perm.T)
assert C in MatrixSpace(ZZ,5)
C=matrix(ZZ,C)
G=-B*B.T
assert C*G*C.T==G and C**6==1
M=block_diagonal_matrix([C**2,C**2])
# sigma swaps the two singularities. Its square is u -> zeta6*u,
# V -> -V. The latter swaps X,Y and reverses each Milnor sphere.
S=block_matrix(ZZ,[[zero_matrix(ZZ,5),-C],[identity_matrix(ZZ,5),zero_matrix(ZZ,5)]])
assert S**12==1 and M**3==1 and M!=1 and S*M==M*S
phi3=S*S+S+identity_matrix(ZZ,10)
T=phi3.right_kernel().basis_matrix().T
assert T.ncols()==2
MT=T.solve_right(M*T)
NS=phi3.column_space().basis_matrix().T
# image(phi3) is the complementary rational representation because S is semisimple.
assert NS.ncols()==8
MN=NS.solve_right(M*NS)
q=PolynomialRing(QQ,'q').gen()
assert M.charpoly()(q)==(q-1)**2*(q*q+q+1)**4
assert MT.charpoly()(q)==q*q+q+1
assert MN.charpoly()(q)==(q-1)**2*(q*q+q+1)**3
assert (T.augment(NS)).rank()==10
def mat(A):return [[str(x)for x in r]for r in A.rows()]
src='../poly-assist/sources/arxiv/2609.37268v1/source/Chen_Lee_Fano_v1.tex';b=Path(src).read_bytes()
out=dict(schema='Theory413OriginalALocalMonodromy-v1',status='PASS',automatic_promotions=0,
    source_pin=dict(path=src,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),
        anchors='lines621-744, nearby cycles and A_(r-1) sum-zero root representation'),
    receiver='S_a:V^2+u^6=tz(t^2-z^2)(t^2-a^2z^2), smooth a not0,+1,-1',
    local_critical_points=local,root_lattice_Gram=mat(G),six_cycle=mat(C),
    paired_local_monodromy=mat(M),paired_sigma=mat(S),
    vanishing_rank=10,vanishing_character='(q-1)^2*(q^2+q+1)^4',
    Phi3_vanishing_rank=2,Phi3_vanishing_monodromy=mat(MT),
    NS_vanishing_rank=8,NS_vanishing_character='(q-1)^2*(q^2+q+1)^3',
    full_H2_character='(q-1)^14*(q^2+q+1)^4',
    transcendental4_character='(q-1)^2*(q^2+q+1)',
    NS18_character='(q-1)^12*(q^2+q+1)^3',local_NS_monodromy_order=3,
    cover_constraint='Any finite cover trivializing NS18 must have local ramification index divisible by3 above a=+1 and a=-1.',
    hostile_a0='At a=0 the local singularity is (2,3,6), not A5; this ADE computation does not apply.',
    authority='Exact local derivatives and representation checks plus written Milnor-fiber proof, pending independent review.',
    limits=['Characters and local rational conjugacy classes are not integral marked18x18monodromy matrices.',
        'No global monodromy group, minimal cover or single-valued global conic equations.',
        'No application of the source Fano threefold Picard rank conclusion to K3 surfaces.'],native_composable=False)
(D/'original-a-local-monodromy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS local A5^2 and nontrivial order3 NS18 monodromy')
