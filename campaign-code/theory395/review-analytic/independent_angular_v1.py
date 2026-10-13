"""Independent log power-series derivatives; does not execute the primary certificate."""
from sage.all import QQ, AA, RealIntervalField, matrix
from pathlib import Path
import json

D=Path(__file__).parent
R=RealIntervalField(220)
sigma=matrix.diagonal(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6])
center=[QQ(z)/10**16 for z in [209024142080186,243762201222295,304703436195960]]
H=[]
for i,j in [(0,1),(0,2),(1,2)]:
    h=matrix(QQ,3,3);h[i,j]=h[j,i]=1;H.append(h)
V=sum((x*h for x,h in zip(center,H)),matrix(QQ,3,3));A=sigma+V
eigen=A.change_ring(AA).eigenvalues()
scale=QQ(1)/8
q=max(abs(1-x/scale) for x in eigen)
assert q<QQ(4)/5
q=R(q).upper().exact_rational();N=500
Z=matrix(R,3,3);Id=matrix.identity(R,3)
T=Id-A.change_ring(R)/scale;Ti=[-h.change_ring(R)/scale for h in H]
power=Id;first=[matrix(R,Z) for _ in range(3)]
second=[[matrix(R,Z) for _ in range(3)] for _ in range(3)]
logA=R(scale).log()*Id;DL=[matrix(R,Z) for _ in range(3)]
D2L=[[matrix(R,Z) for _ in range(3)] for _ in range(3)]
for k in range(1,N+1):
    second=[[second[i][j]*T+first[i]*Ti[j]+first[j]*Ti[i] for j in range(3)] for i in range(3)]
    first=[first[i]*T+power*Ti[i] for i in range(3)]
    power=power*T
    logA-=power/k
    for i in range(3):
        DL[i]-=first[i]/k
        for j in range(3):D2L[i][j]-=second[i][j]/k
tail0=R(q)**(N+1)/((N+1)*(1-q))
tail1=R(q)**N/(scale*(1-q))
tail2=R(q)**(N-1)*(N-(N-1)*q)/(scale**2*(1-q)**2)
def inflate(M,t):
    u=t.upper();return M.apply_map(lambda z:z+R(-u,u))
logA=inflate(logA,tail0)
DL=[inflate(M,tail1) for M in DL]
D2L=[[inflate(M,tail2) for M in row] for row in D2L]
L=logA-matrix.diagonal(R,[R(z).log() for z in sigma.diagonal()])
Ar=A.change_ring(R);Vr=V.change_ring(R);Hr=[h.change_ring(R) for h in H]
entropy=(Ar*L).trace();production=(Vr*L).trace()
ed=[(h*L).trace() for h in Hr]
pd=[ed[i]+(Vr*DL[i]).trace() for i in range(3)]
edd=matrix(R,3,3,lambda i,j:(Hr[i]*DL[j]).trace())
pdd=matrix(R,3,3,lambda i,j:(Hr[i]*DL[j]+Hr[j]*DL[i]+Vr*D2L[i][j]).trace())
G=matrix(R,3,1,[pd[i]*entropy-production*ed[i] for i in range(3)])
J=matrix(R,3,3,lambda i,j:pdd[i,j]*entropy+pd[i]*ed[j]-pd[j]*ed[i]-production*edd[i,j])
C=matrix(QQ,3,3,[z.center().exact_rational() for z in J.list()]).inverse().change_ring(R)
eps=QQ(1)/10**12;r=QQ(1)/10**7;m=QQ(1)/50;v=QQ(1)/10
assert min(eigen)-3*r-eps>m
assert max(sum(abs(t) for t in row) for row in V.rows())+3*r+eps<v
bound=lambda xs:max(abs(z).upper().exact_rational() for z in xs)
d1=bound(ed)+3*(3*r+eps)/m
p1=bound(pd)+(6/m+3*v/m**2)*(3*r+eps)+6*eps/m
db=abs(entropy).upper().exact_rational()+30*(3*r+eps)
pb=abs(production).upper().exact_rational()+3*(3*r+eps)*(10+v/m)+60*eps
d2=3/m;d3=3/m**2;p2=6/m+3*v/m**2;p3=9/m**2+6*v/m**3
third=p3*db+3*p2*d1+3*p1*d2+pb*d3
errD=30*eps;errP=90*eps+3*v*eps/m
errd=3*eps/m;errp=12*eps/m+3*v*eps/m**2
errdd=3*eps/m**2;errpp=15*eps/m**2+6*v*eps/m**3
Gerr=bound(pd)*errD+errp*(abs(entropy).upper().exact_rational()+errD)+abs(production).upper().exact_rational()*errd+errP*(bound(ed)+errd)
Jerr=3*r*third+errpp*(db+errD)+p2*errD+2*(errp*(d1+errd)+p1*errd)+errP*(d2+errdd)+pb*errdd
cn=max(sum(abs(t).upper().exact_rational() for t in row) for row in C.rows())
res=bound((C*G).list())+cn*Gerr
lip=max(sum(abs(t).upper().exact_rational() for t in row) for row in (Id-C*J).rows())+3*cn*Jerr
assert res+lip*r<r
Jbox=inflate(J,R(Jerr));minors=[Jbox[:i,:i].det() for i in [1,2,3]]
assert all(z.lower()>0 for z in minors)
primary=json.loads(Path('campaign-code/theory395/analytic/angular-certificate-output-v1.json').read_text())
for i in range(3):
    assert G[i,0].overlaps(R(*map(QQ,primary['G_center'][i])))
    for j in range(3):assert J[i,j].overlaps(R(*map(QQ,primary['J_center'][i][j])))
def enc(z):
    z=R(z);return [str(z.lower().exact_rational()),str(z.upper().exact_rational())]
out={'schema':'Theory395IndependentAngularReview-v1','method':'Matrix logarithm power series with recursively differentiated matrix powers and independent geometric tails; no spectral projectors or primary constructor execution.','series_terms':N,'power_norm_bound':str(q),'log_derivative_tail_bounds':[enc(x) for x in [tail0,tail1,tail2]],'G_center':[enc(z) for z in G.list()],'J_center':[[enc(z) for z in row] for row in J.rows()],'primary_center_intervals_overlap':True,'preconditioned_residual_bound':enc(res),'contraction_bound':enc(lip),'self_mapping_bound':enc(res+lip*r),'jacobian_leading_minor_intervals':[enc(z) for z in minors],'ratio_at_unperturbed_center':enc(production/entropy),'actual_nonconstant_epsilon':str(eps),'derivative_error_review':'Resolvent formulas give k! integral (m+t)^(-k-1), and the product derivative expansion gives all six G and eight third-Jacobian terms. Both actual g and Bg are uniformly bounded; no sampled g moments are substituted.','result':'Independent inclusion and contraction pass; positive Hessian at its unique stationary point. This remains a local three-amplitude result.','automatic_promotions':0,'native_composition':False}
(D/'angular-independent-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('independent angular PASS',float(res),float(lip))
