"""New finite receivers: addressed spheres, minimal ancilla, genuine period Haar.

Only writes this campaign's owned directory. Exact arithmetic throughout.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import isqrt
import json, hashlib

D = Path(__file__).resolve().parent
def pin(p):
    b=Path(p).read_bytes()
    return dict(path=str(p),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def put(name,x):
    x.update(automatic_promotions=0,root_adjudicated=False)
    (D/name).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def det(a):
    a=[list(map(F,r)) for r in a]; z=F(1)
    for i in range(len(a)):
        j=next(k for k in range(i,len(a)) if a[k][i])
        if i!=j:a[i],a[j]=a[j],a[i];z=-z
        q=a[i][i];z*=q
        for k in range(i+1,len(a)):
            c=a[k][i]/q
            a[k]=[x-c*y for x,y in zip(a[k],a[i])]
    return z
def on_segment(p,a,b):
    ts=[]
    for x,y,z in zip(p,a,b):
        if y==z:
            if x!=y:return False
        else:ts.append((x-y)/(z-y))
    return not ts or (all(t==ts[0] for t in ts) and 0<=ts[0]<=1)

def spheres():
    src='campaign-code/theory398/root/integral-linking-retract-v1.json'
    aw='campaign-code/theory399/integral-history/geometric-sphere-aw-v1.json'
    labels=json.load(open(src))['geometric_labels']; local=json.load(open(aw))
    pset=list(product([F(1,4),F(1,2),F(3,2),F(5,2)],repeat=4))
    old=set(product([F(1,2),F(3,2),F(5,2)],repeat=4)); fine=set(pset)
    extra=fine-old; assert len(extra)==len(labels)==175
    addresses=[]; r=F(1,1000)
    for n,row in enumerate(labels):
        p=list(map(F,row['new_puncture'])); assert tuple(p) in extra
        vs=[[p[j]+r*(int(i==j) if i<4 else -1) for j in range(4)] for i in range(5)]
        assert vs==[list(map(F,v)) for v in local['actual_affine_spheres'][n]['vertices']]
        volume=det([[vs[i][j]-vs[0][j] for i in range(1,5)] for j in range(4)])
        assert volume>0
        assert all(sum(v[j] for v in vs)/5==p[j] for j in range(4))
        assert min(max(abs(q[j]-p[j]) for j in range(4)) for q in fine if q!=tuple(p))>=F(1,4)
        # Move coordinates 1,2,3 while x0=0, keep x1 off every puncture,
        # then x0, then finish x1. End at sphere vertex0.
        v=vs[0]; path=[[F(0)]*4]
        for j in [1,2,3,0]:
            a=path[-1].copy();a[j]=v[j]+(r if j==1 else 0);path.append(a)
        a=path[-1].copy();a[1]=v[1];path.append(a)
        assert all(not on_segment(q,a,b) for a,b in zip(path,path[1:]) for q in fine)
        addresses.append(dict(label=row['word'],puncture=list(map(str,p)),vertices=[[str(x) for x in v] for v in vs],signed_volume_determinant=str(volume),tether=[[str(x) for x in v] for v in path],local_chain_index=n,linking_degree=1,forgetting_to_U_degree=0))
    put('actual175-v-addresses-v1.json',dict(schema='Theory403ActualVLinkingAddresses-v1',sources=[pin(src),pin(aw)],receiver='V=(R/3Z)^4 minus {1/4,1/2,3/2,5/2}^4',forgetful_receiver='U=(R/3Z)^4 minus {1/2,3/2,5/2}^4',addresses=addresses,local_K_L_transport='Push each399 ordered simplex tensor chain along its displayed affine singular map; naturality of AW and boundary retains dK and dL exactly.',relative_wedge='With retained tethers, (V,X) is homotopy equivalent to (X wedge 175 S3,X), X the old cubical3-skeleton. The actual maps send each wedge sphere through its tether and affine boundary.',homology_ranks=dict(H3_X=84,H3_U=84,H3_V=259,new_sphere_rank=175),forgetting_hostile='Each new sphere bounds its displayed affine4-simplex in U; all175 extra classes map to zero. K approximately U alone cannot produce their nonzero V classes.',guards=['Retained tether choices are essential for local coefficients.','This constructs singular/Moore addresses; it does not identify a global fine Serre DGA or original168/166 attachment maps.','Homotopy comparison supplies neither Hodge/de Rham comparison nor periods.']))

def ancilla():
    # H162 basis a=27*i+k=2*j+b. The same integer address gives the shuffle.
    def phi(i,j):return {(27*i+k,27*j+k):F(1) for k in range(27)}
    def forget(x):
        out=Counter()
        for (a,b),c in x.items():
            if a%2==b%2:out[a//2,b//2]+=c/2
        return {p:c for p,c in out.items() if c}
    def insert(x):return {(2*a+k,2*b+k):c for (a,b),c in x.items() for k in range(2)}
    def recover(x):
        out=Counter()
        for (a,b),c in x.items():
            if a%27==b%27:out[a//27,b//27]+=c/27
        return {p:c for p,c in out.items() if c}
    def multiply(x,y):
        o=Counter()
        for (a,b),c in x.items():
            for (q,d),e in y.items():
                if b==q:o[a,d]+=c*e
        return {p:c for p,c in o.items() if c}
    defects=[]
    for i,j in product(range(6),repeat=2):
        x=phi(i,j); assert recover(x)=={(i,j):F(1)}
        tau162=sum(c for (a,b),c in x.items() if a==b)/162
        assert tau162==(F(1,6) if i==j else 0)
        y=recover(insert(forget(x)))
        if y!={(i,j):F(1)}:
            defects.append(dict(matrix_unit=[i,j],recovered=[dict(position=list(p),coefficient=str(c)) for p,c in sorted(y.items())]))
        for k,l in product(range(6),repeat=2):
            assert multiply(x,phi(k,l))==(phi(i,l) if j==k else {})
    assert defects
    put('minimal-state-preserving-ancilla-v1.json',dict(schema='Theory403MinimalMatrixAncilla-v1',receiver='M81 tensor M2 = M162, with normalized trace and explicit basis27i+k=2j+b',embedding='Phi(Eij)=sum_{k=0}^{26} E_(27i+k,27j+k)',recovery='R(A)ij=(1/27)sum_k A_(27i+k,27j+k)',embedding_is_unital_star_homomorphism=True,recovery_is_UCP_and_normalized_trace_preserving=True,all36_matrix_units_recover=True,all1296_matrix_unit_products_verified=True,minimal_ancilla_dimension=2,minimality='A trace-preserving UCP retraction R Phi=id forces Phi multiplicative by Schwarz, faithfulness and trace preservation. A unital M6 inclusion in M_(81d) requires6 dividing81d; d=2 works and d=1 fails.',forgetting_ancilla_defects=defects,guards=['This is the declared finite matrix receiver.','There is no identification of this ancilla with original PF, H/E81, Work2 dynamics, smooth core or physical clock.','Normalized matrix trace is distinct from a Hilbert-space heat trace.']))

def sqrt_interval(q,bits=48):
    n,d=q.numerator,q.denominator;s=1<<bits
    k=isqrt((n*s*s)//d)
    lo=F(k,s);hi=F(k+1,s)
    assert lo*lo<=q<=hi*hi
    return lo,hi
def g_interval(u):
    q=sum((1-u*u)**k for k in range(6))
    a,b=sqrt_interval(q);lo,hi=2/b,2/a;s=1<<40
    return F((lo*s).__floor__(),s),F((hi*s).__ceil__(),s)
def haar(values):
    v=values[:];layers=[]
    while len(v)>1:
        layers.append([(v[i]-v[i+1])/2 for i in range(0,len(v),2)])
        v=[(v[i]+v[i+1])/2 for i in range(0,len(v),2)]
    return v[0],layers
def period():
    brackets=[]
    for level in [4,6,8,10]:
        n=2**level;v=[g_interval(F(j,n)) for j in range(n+1)]
        lo=sum(a for a,b in v[:-1])/n;hi=sum(b for a,b in v[1:])/n
        assert hi>lo
        brackets.append(dict(level=level,lower=str(lo),upper=str(hi),width=str(hi-lo),decimal_interval=[float(lo),float(hi)]))
    n=64;mid=[sum(g_interval(F(2*j+1,2*n)))/2 for j in range(n)]
    mean,layers=haar(mid);assert mean==sum(mid)/n
    v=[mean]
    for ds in reversed(layers):v=[a+d for a,d in zip(v,ds) for a,d in [(a,d),(a,-d)]]
    assert v==mid
    # Actual period density weight on this64point discretization: multiplication
    # by g, observed by adjacent cylinder averaging. Act on a retained detail.
    f=[F(0)]*n;f[0]=1;f[1]=-1
    def avg(x):return [sum(x[j:j+2])/2 for j in range(0,n,2) for _ in range(2)]
    Egf=avg([a*b for a,b in zip(mid,f)]);gEf=[a*b for a,b in zip(mid,avg(f))]
    comm=[a-b for a,b in zip(Egf,gEf)];assert any(comm)
    put('genuine-period-haar-adapter-v1.json',dict(schema='Theory403GenuinePeriodHaar-v1',geometric_receiver='D: v^2=1-r^6, real period J=int_0^1 dr/sqrt(1-r^6)',identity='r=1-u^2 gives J=int_0^1 2/sqrt(sum_{k=0}^5(1-u^2)^k)du=B(1/6,1/2)/6',closed_marked_cycle='The previously fixed four-segment D cycle has period4J; orientation and fourth-root branch remain part of the mark.',rational_certificates=brackets,finite_density=[str(x) for x in mid],haar_mean=str(mean),haar_detail_layers=[[str(x) for x in ds] for ds in layers],haar_inverse_exact=True,weighted_period_observation_commutator=[str(x) for x in comm],finite_weighted_functional='Lambda_g(f)=mean(g_j f_j); losing detail in f changes this genuine-period quadrature by the displayed nonzero commutator.',integration_hostile='For the unweighted mean itself, exact cylinder averaging preserves the mean. Haar details cannot improve that fixed exact mean and these quadrature intervals are not an exact geometric cohomology comparison.',guards=['Dyadic sampling is in the regularized real parameter u; it is not an identification of the original Cantor metric and geometric curve.','Finite midpoint densities have outward bounds from rational square roots; use full interval arithmetic for a supplied f.','No global Hodge algebraicity or de Rham comparison follows from a certified one-dimensional period.']))

if __name__=='__main__':
    spheres();ancilla();period();print('actual175 addressed V spheres; minimal M162 ancilla; certified geometric period/Haar adapter')
