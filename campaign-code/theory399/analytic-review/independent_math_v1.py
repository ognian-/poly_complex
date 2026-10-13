"""Independent changed checks; reads sealed inputs and writes only review outputs."""
from sage.all import QQ, AA, RealIntervalField, RealBallField, matrix, vector
from pathlib import Path
import json, itertools, math

D=Path('campaign-code/theory399/analytic')
O=Path(__file__).parent
R=RealIntervalField(300)
B=RealBallField(340)
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
cert=json.loads((D/'six-scale-certificate-v1.json').read_text())
mom=list(map(QQ,json.load(open('campaign-code/theory398/analytic/moment-probe-output-v1.json'))['moments']))
q=list(map(QQ,range(7)))+list(map(QQ,['-5/2','-2','-3/2','-1/2']))
T=R(2*(5*(B.euler_constant()+B(QQ(3)/4).log()/2)).exp()/B.pi().sqrt())
out={'automatic_promotions':0,'independently_reconstructed':True}
cells=[]
for cell in cert['cells']:
    c=list(map(QQ,cell['center'])); h=list(map(QQ,cell['radii']))
    zc=c[:5]+[QQ(30)]; ac=c[5:]
    Z=[R(z)+R(-r,r) for z,r in zip(zc[:5],h[:5])]+[R(30)]
    A=[R(a)+R(-r,r) for a,r in zip(ac,h[5:])]
    J=matrix(R,11,11,lambda i,j:ac[j]*q[i]*R(zc[j])**(q[i]-1) if j<5 else R(zc[j-5])**q[i])
    C=matrix(QQ,11,11,[v.center().exact_rational() for v in J.list()]).inverse()
    par=[R(*map(QQ,v)) for v in cell['parameters']]
    target=vector(R,mom[:7]+[T,3*R.pi()*T*par[0]/4,3*T*par[1],T*par[2]])
    f=vector(R,[sum(R(a)*R(z)**p for a,z in zip(ac,zc))-t for p,t in zip(q,target)])
    displacement=max((abs(v).upper()/r for v,r in zip(C*f,h)))
    # Quartic Taylor enclosure, independently changed order and precision.
    def column(i,j):
        idx=j if j<5 else j-5; shift=1 if j<5 else 0
        dz=Z[idx]-zc[idx]; val=R(0)
        for k in range(5):
            coeff=R(0)
            for row,p in enumerate(q):
                falling=(p if shift else QQ(1))
                for a in range(k): falling*=p-shift-a
                at=R(zc[idx]) if k<4 else Z[idx]
                coeff+=C[i,row]*falling*at**(p-shift-k)
            val+=coeff*dz**k/math.factorial(k)
        return val*A[idx] if j<5 else val
    err=matrix.identity(R,11)-matrix(R,11,11,column)
    contraction=max(sum(abs(err[i,j]).upper()*h[j]/h[i] for j in range(11)) for i in range(11))
    assert displacement<QQ(1)/2 and contraction<QQ(1)/2
    assert displacement+contraction<1
    assert all(Z[j].upper()<Z[j+1].lower() for j in range(5))
    assert all(a.lower()>0 for a in A)
    eighth=sum(a*z**7 for a,z in zip(A,Z))
    assert not eighth.overlaps(R(mom[7]))
    cells.append({'center_displacement_over_radius':str(displacement),'quartic_contraction':str(contraction),'eighth':enc(eighth),'exact_target':str(mom[7]),'full_rectangle_same_as_cell':cell['parameters']==cert['parameter_rectangle']})
out['six_scale']=cells

# Exact Doob law, changed sufficient and failed slopes, and finite PB eigenspaces.
r=AA(1609).sqrt(); lp=(67+r)/150; lm=(67-r)/150; kap=lm/lp
Q=matrix(AA,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
a=(Q-lm*matrix.identity(AA,2))*vector(AA,[1,1])/(lp-lm)
P=matrix(AA,2,2,lambda i,j:Q[i,j]*a[j]/(lp*a[i]))
pi=vector(AA,[P[1,0]/(P[1,0]+P[0,1]),P[0,1]/(P[1,0]+P[0,1])])
M=matrix(AA,2,2,lambda i,j:P[i,j]**(-3))
rho=(M.trace()+(M.trace()**2-4*M.det()).sqrt())/2
slopes=[]
for s in [QQ(1201)/1000,QQ(1203)/1000,QQ(121)/100]:
    test=rho**s.denominator()*kap**(2*s.numerator())
    slopes.append({'slope':str(s),'test':enc(test),'sufficient':bool(test<1)})
def mass(w):
    return AA(1) if not w else pi[w[0]]*math.prod(P[w[i],w[i+1]] for i in range(len(w)-1))
pb=[]
for depth in [3,5]:
    leaves=list(itertools.product(range(2),repeat=depth)); weights=vector(AA,[mass(w) for w in leaves])
    L=matrix(AA,len(leaves))
    for k in range(depth):
        for v in itertools.product(range(2),repeat=k):
            left=[j for j,w in enumerate(leaves) if w[:k+1]==v+(0,)]
            right=[j for j,w in enumerate(leaves) if w[:k+1]==v+(1,)]
            coeff=mass(v)**(-3)/(mass(v+(0,))*mass(v+(1,)))
            for i,j in itertools.product(left,right):
                L[i,i]+=coeff*weights[j]; L[j,j]+=coeff*weights[i]
                L[i,j]-=coeff*weights[j]; L[j,i]-=coeff*weights[i]
    residuals=[]
    for v in itertools.product(range(2),repeat=depth-1):
        f=vector(AA,[1/mass(v+(0,)) if w[:depth]==v+(0,) else -1/mass(v+(1,)) if w[:depth]==v+(1,) else 0 for w in leaves])
        i=next(i for i,x in enumerate(f) if x); ev=(L*f)[i]/f[i]
        assert L*f==ev*f
        local=mass(v)**(-2)/(mass(v+(0,))*mass(v+(1,)))
        assert ev>=local and local>=4*mass(v)**(-4)
        residuals.append(float(ev))
    pb.append({'depth':depth,'checked_deepest_wavelets':len(residuals),'minimum_eigenvalue':min(residuals),'own_node_bound':'lambda_v >= mu(v)^(-2)/(mu(v0)mu(v1)) >= 4 mu(v)^(-4)'})
out['PB']={'changed_slopes':slopes,'wavelets':pb,'maxP':enc(max(P.list()))}

# Resolvent integral reconstruction of phase coefficients at changed cube points.
# Spectral divided differences below are evaluated independently from polynomial projectors.
sig=matrix.diagonal(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6]); base=list(map(QQ,['209024142080186/10000000000000000','243762201222295/10000000000000000','304703436195960/10000000000000000']))
Hs=[]
for i,j in [(0,1),(0,2),(1,2)]:
    H=matrix(QQ,3);H[i,j]=H[j,i]=1;Hs.append(H)
K=matrix(QQ,[[0,1,0],[-1,0,0],[0,0,0]])
def coefficients(xs):
    V=sum((x*H for x,H in zip(xs,Hs)),matrix(QQ,3)); A=sig+V
    eigs=A.change_ring(AA).eigenvalues(); Id=matrix.identity(AA,3)
    projections=[]
    for e in eigs:
        pp=Id
        for f in eigs:
            if e!=f:pp=pp*(A-f*Id)/(e-f)
        projections.append(pp.change_ring(R))
    logs=[R(e).log() for e in eigs]
    LL=sum((z*p for z,p in zip(logs,projections)),matrix(R,3))-matrix.diagonal(R,[R(x).log() for x in sig.diagonal()])
    D0=(A*LL).trace(); I0=(V*LL).trace()
    def dd1(i,j): return 1/R(eigs[i]) if i==j else (logs[i]-logs[j])/(R(eigs[i])-R(eigs[j]))
    def dd2(i,j,k):
        ids=[i,j,k]
        if i==j==k:return -1/(2*R(eigs[i])**2)
        if len(set(ids))==2:
            a=next(t for t in ids if ids.count(t)==2);b=next(t for t in ids if t!=a); delta=R(eigs[b])-R(eigs[a])
            return ((logs[b]-logs[a])/delta-1/R(eigs[a]))/delta
        return sum(logs[t]/math.prod(R(eigs[t])-R(eigs[u]) for u in ids if u!=t) for t in ids)
    def dlog(H):return sum((dd1(i,j)*projections[i]*H*projections[j] for i,j in itertools.product(range(3),repeat=2)),matrix(R,3))
    def d2log(H):return 2*sum((dd2(i,j,k)*projections[i]*H*projections[j]*H*projections[k] for i,j,k in itertools.product(range(3),repeat=3)),matrix(R,3))
    diff=-(K*dlog(K)).trace()-(Hs[0]*dlog(Hs[0])).trace()
    vdiff=-(V*d2log(K)).trace()-(V*d2log(Hs[0])).trace()
    Cm=((2-I0/D0)*diff+vdiff)/D0; Cb=2*diff/D0
    assert Cm.upper()<0 and Cb.upper()<0
    return {'Cm':enc(Cm),'Cb':enc(Cb),'floor':enc(min(eigs))}
out['phase_changed_cube_vertices']=[dict(signs=list(signs),**coefficients([x+QQ(s)/10**7 for x,s in zip(base,signs)])) for signs in itertools.product([-1,1],repeat=3)]
out['phase_remainder_repair']={'I_change':'|I(eps)-I(0)| <= epsilon^2*(9/m+3v/(2m^2)); no factor M asserted','D_change':'|D(eps)-D(0)| <= epsilon^2*M*3/(2m)','why_saved_numerator_bound_survives':'Dsecond leading and remainder have M, while |Isecond leading|/epsilon² <= 6|qK-qH|+|vK-vH| uses M<=1 and integral|eta*g|<=3. Each cross product still has epsilon^4*M. Cubic remainders use |g|^3<=g² and |eta|g²<=3g².'}
(O/'independent-math-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Independent interval, changed PB, eight changed phase vertices passed')
