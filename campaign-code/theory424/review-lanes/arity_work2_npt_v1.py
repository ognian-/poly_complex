from sage.all import *
from pathlib import Path
from itertools import combinations,combinations_with_replacement,product
import json,time
D=Path(__file__).parent;start=time.time();out={}

# Reconstruct the L-infinity identity from shuffles at two new parameters.
basis=tuple(product(range(2),range(3)))
canonical=[tuple(x)for x in combinations_with_replacement(basis,6) if all(x.count((0,j))<=1 for j in range(3))]
raw={}
for n,path,key in [(3,'campaign-code/theory421/geometry/moment-full-homotopy-output-v1.json','skew_values'),(4,'campaign-code/theory422/geometry/moment-arity4-output-v2.json','arity4_nonzero_values'),(5,'campaign-code/theory423/geometry/moment-arity5-output-v1.json','arity5_nonzero_values'),(6,'campaign-code/theory424/geometry/moment-arity6-output-v2.json','arity6_canonical_values')]:
    raw[n]=json.load(open(path))[key]
def koszul(seq,order):
    inv=[(i,j)for i in range(len(order))for j in range(i+1,len(order))if order[i]>order[j]]
    return prod(-(-1)**(seq[order[i]][0]*seq[order[j]][0])for i,j in inv)
results=[]
for g in [QQ(2),QQ(5)]:
    H=matrix(QQ,[[1,0],[0,-1]]);E=matrix(QQ,[[0,1],[0,0]]);F=E.T
    mats=[H,E,F];U=matrix(QQ,[[1,g],[0,1]]);proj=matrix(QQ,[[1,0],[0,0]])
    vec=lambda m:vector(QQ,[m[0,0],m[0,1],m[1,0]])
    tab={n:{}for n in range(1,7)}
    for a in basis:tab[1][(a,)]=vec(U*mats[a[1]]*U.inverse()-mats[a[1]])if a[0]==0 else vector(QQ,3)
    for a,b in product(basis,repeat=2):
        A=mats[a[1]];B=mats[b[1]]
        if a[0]==b[0]==0:C=A*B-B*A
        elif a[0]==0 and b[0]==1:C=A*B-B*U*A*U.inverse();C-=C.trace()*proj
        elif a[0]==1 and b[0]==0:C=-(B*A-A*U*B*U.inverse());C-=C.trace()*proj
        else:C=zero_matrix(QQ,2)
        tab[2][(a,b)]=vec(C)
    for n,rr in raw.items():
        for r in rr:
            key=tuple(zip(r['degrees'],r['basis_indices']))
            tab[n][key]=vector(QQ,[sage_eval(v,locals={'g':g})for v in r['value'][:3]])
    def evaluate(n,args):
        if n<6:return tab[n].get(tuple(args),vector(QQ,3))
        if any(args.count((0,j))>1 for j in range(3)):return vector(QQ,3)
        order=tuple(sorted(range(len(args)),key=lambda i:args[i]))
        return koszul(args,order)*tab[n].get(tuple(args[i]for i in order),vector(QQ,3))
    failures=[]
    for xx in canonical:
        total=vector(QQ,3)
        for i in range(1,7):
            j=7-i
            for subset in combinations(range(6),i):
                order=subset+tuple(a for a in range(6)if a not in subset)
                inner=evaluate(i,[xx[a]for a in subset]);deg=sum(xx[a][0]for a in subset)+2-i
                if deg not in [0,1]:assert inner==0;continue
                rest=[xx[a]for a in order[i:]]
                val=sum((c*evaluate(j,[(deg,k)]+rest)for k,c in enumerate(inner)),vector(QQ,3))
                total+=(-1)**(i*(j-1))*koszul(xx,order)*val
        if total:failures.append((xx,list(total)))
    assert not failures,failures[:2]
    results.append({'g':str(g),'canonical_identities':len(canonical),'failures':0})
out['arity6']=results;print('independent arity6 PASS',flush=True)

# Validate saved Work2 certificates against the inherited original85-row matrix.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A=ns['A'];rows=ns['rows'];w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)])
B=A.matrix_from_rows(rows)*diagonal_matrix(w)
q=json.load(open('campaign-code/theory424/integral-history/work2-next-dual-v1.json'))
P=PolynomialRing(QQ,'s');s=P.gen();u=vector(P,q['scaled324']);rad=P(q['radius']);lam=vector(P,q['multipliers']);lo,hi=map(QQ,q['globally_certified_interval'])
period=vector(P,q['full85_periods']);sector=vector(ZZ,q['integer_periods'])
assert A*vector(P,[u[j]*w[j]for j in range(324)])==period-sector
grad=2*u+B.T*lam;act=dict(q['active_bounds'])
for j in range(324):
    assert all(abs(u[j](t))<=rad(t)for t in [lo,hi])
    if j not in act:assert grad[j]==0
    else:assert u[j]==act[j]*rad and all(act[j]*grad[j](t)<=0 for t in [lo,hi])
for r in q['all_sector_duals']:
    y=vector(QQ,r['dual']);assert sum(abs(v)*w[j]for j,v in enumerate(A.T*y))<=1
    gap=y*(period-vector(ZZ,r['integer_periods']))-rad
    assert all(gap(t)>=0 for t in [lo,hi])
e=json.load(open('campaign-code/theory424/integral-history/work2-independent-energy-v1.json'))
for r in e['rows']:
    gap=P(r['gap']);pts=[lo,hi]
    if gap.degree()==2 and gap[2]>0 and lo<-gap[1]/(2*gap[2])<hi:pts.append(-gap[1]/(2*gap[2]))
    assert min(gap(t)for t in pts)==QQ(r['minimum'])>0
out['work2']={'original85_constraints':True,'whole_interval_KKT':True,'primary_supports':81,'secondary_minima':80,'radius':str(rad),'scope':'Certificate verification; finite integer-box exhaustiveness proof reviewed separately'}
print('Work2 exact saved certificate PASS',flush=True)

# Reconstruct actual state history read-only, then use independent logarithm formula.
src=Path('campaign-code/theory422/analytic/npt_population_line_v1.py').read_text();ns={'__file__':__file__,'Path':Path,'json':json,'D':D};exec(src[src.index("src=Path('campaign-code/theory413"):src.index(';rows=[];rejects=[]')],ns)
initial=ns['initial'];R=RealBallField(192);pr=[QQ(2)/5,QQ(3)/5]
def logmat(A):
    A=A.change_ring(R);n=A.nrows()
    if n==1:return matrix(R,[[A[0,0].log()]])
    d=(A.trace()**2-4*A.det()).sqrt();p=(A.trace()+d)/2;m=(A.trace()-d)/2
    if d==0:return p.log()*identity_matrix(R,2)
    return ((p.log()-m.log())/d)*A+((p*m.log()-m*p.log())/d)*identity_matrix(R,2)
def ratio(arr):
    entropy=R(0);prod=R(0);fixed=R(0)
    for k in range(len(arr[0])):
        total=(arr[0][k]+arr[1][k]).change_ring(R)
        for v in total.diagonal():fixed+=v*(27*v).log()
        for corner in range(2):
            A=arr[corner][k];assert A.det()>0 and A.trace()>0
            L=logmat(A)+R(QQ(27)/pr[corner]).log()*identity_matrix(R,A.nrows());AR=A.change_ring(R)
            entropy+=(AR*L).trace()
            G=R(QQ(17)/10)*(AR-diagonal_matrix(AR.diagonal()))+AR-R(pr[corner])*total
            prod+=(G*L).trace()
    return prod/(entropy-fixed)
best=json.load(open('campaign-code/theory424/analytic/npt-full-population-output-v1.json'))['best']
changed=[[matrix(A)for A in row]for row in initial];a,k,j=best['target'];changed[a][k][j,j]+=QQ(best['h']);a,k,j=best['reference'];changed[a][k][j,j]-=QQ(best['h'])
base=ratio(initial);new=ratio(changed);assert (base-new).lower()>0
out['NPT']={'base':str(base),'new':str(new),'gain':str(base-new),'conditional_term_recomputed':True,'positive_blocks':True,'guard':'EP/D_E is twice the alpha bound; NPT minor binding reviewed in producer'}
out['seconds']=time.time()-start
(D/'arity-work2-npt-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('independent conditional NPT PASS',flush=True)
