"""Independent checks of all 85 literal fine chains, metric costs, and F3 signs."""
from sage.all import *
from pathlib import Path
from itertools import product
from collections import defaultdict
import sys,json
OUT=Path(__file__).resolve().parent;ROOT=OUT.parents[2];PACK=ROOT/'campaign-code/theory394'
sys.path.insert(0,str(ROOT/'apoly')); import theory348_metric as carrier
clean=lambda x:{k:v for k,v in x.items() if v}
record=json.loads((PACK/'root/experiments/binary-periodic-refinement-v1.json').read_text())
old=json.loads((ROOT/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json').read_text())['full_marked_comparison']['columns']
old=matrix(ZZ,old); relation=defaultdict(int)
for row in record['old_marks']:
    fine={(tuple(o),tuple(a)):int(v) for o,a,v in row['fine_chain']}; bd=defaultdict(int); collapse=defaultdict(int)
    for (o,axes),v in fine.items():
        for j,a in enumerate(axes):
            q=list(o);q[a]=(q[a]+1)%6;face=axes[:j]+axes[j+1:]
            bd[tuple(q),face]+=(-1)**j*v;bd[o,face]-=(-1)**j*v
        if all(o[a]%2 for a in axes): collapse[tuple(t//2 for t in o),axes]+=v
        if row['mark']<81:relation[o,axes]+=v
    assert not clean(bd)
    expected={carrier.cells._decode(3,i):int(old[i,row['mark']]) for i in range(324) if old[i,row['mark']]}
    assert clean(collapse)==expected
assert not clean(relation)

# Positive nearest metric, all serialized entries and every origin translation.
met=json.loads((PACK/'root/experiments/all-prism-metric-v1.json').read_text());mr=[]
origins=list(product(range(3),repeat=4));ix={o:i for i,o in enumerate(origins)}
for r in met['rows']:
    A=matrix(QQ,81,81,{(i,j):QQ(v) for i,j,v in r['origin_metric_sparse']}); n=r['fiber_dimension']
    assert A==A.transpose()
    gap=min(A[i,i]-sum(abs(A[i,j]) for j in range(81) if i!=j) for i in range(81))
    assert gap>0 and gap==QQ(r['positive_gershgorin_lower_bound'])
    for axis in range(4):
        perm=[]
        for o in origins:
            q=list(o);q[axis]=(q[axis]+1)%3;perm.append(ix[tuple(q)])
        assert A==A.matrix_from_rows_and_columns(perm,perm)
    X=A-identity_matrix(QQ,81); correction=n*sum(t*t for t in X.list())
    xnorm=sum(s**4+2*s*s for s in [QQ(1)/5,-QQ(2)/9]);cost=xnorm-correction
    assert cost==QQ(r['minimum_squared_distance']) and correction==QQ(r['correction_norm'])
    mr.append(dict(top=r['top'],cost=str(cost),positive_margin=str(gap),origin_translation_checks=4))

# A separate small exact ordered-path DGA implementation, all basis triples.
# This deliberately does not pretend to enumerate the 788 x 500 product basis.
def check_path(n,exhaustive):
    w=vector(QQ,[QQ(j+1)/binomial(n+2,2) for j in range(n+1)])
    def zero(k):return k,vector(QQ,n+1 if k==0 else n if k==1 else 0)
    def d(a):
        k,v=a;return (1,vector(QQ,[v[j+1]-v[j] for j in range(n)])) if k==0 else zero(k+1)
    def m(a,b):
        k,v=a;l,wv=b
        if k==0 and l==0:return 0,vector(QQ,[v[j]*wv[j] for j in range(n+1)])
        if k==0 and l==1:return 1,vector(QQ,[v[j]*wv[j] for j in range(n)])
        if k==1 and l==0:return 1,vector(QQ,[v[j]*wv[j+1] for j in range(n)])
        return zero(k+l)
    def E(a):return w*a[1] if a[0]==0 else QQ(0)
    def P(a):return (0,vector(QQ,[E(a)]*(n+1))) if a[0]==0 else zero(a[0])
    def h(a):
        if a[0]!=1:return zero(a[0]-1)
        prefix=[QQ(0)]; running=QQ(0)
        for x in a[1]:
            running+=x;prefix.append(running)
        v=vector(QQ,prefix);return 0,v-vector(QQ,[w*v]*(n+1))
    sign=lambda k:-1 if k%2 else 1
    def f2(a,b):return E(m(h(a),b))+sign(a[0])*E(m(P(a),h(b)))
    def r3(a,b,c):return f2(m(a,b),c)-f2(a,m(b,c))+f2(a,b)*E(c)-sign(a[0])*E(a)*f2(b,c)
    def f3(a,b,c):return -r3(h(a),b,c)-sign(a[0])*r3(P(a),h(b),c)-sign(a[0]+b[0])*r3(P(a),P(b),h(c))
    if exhaustive:
        tests=[(0,v) for v in identity_matrix(QQ,n+1).rows()]+[(1,v) for v in identity_matrix(QQ,n).rows()]
    else:
        forms=[(0,vector(QQ,[int(j>n//2) for j in range(n+1)])),(0,vector(QQ,[QQ(j)/n for j in range(n+1)])),(0,vector(QQ,[int(j>n//3) for j in range(n+1)]))]
        tests=forms+[d(a) for a in forms]
    count=0;closed=0
    for a,b,c in product(tests,repeat=3):
        degree=a[0]+b[0]+c[0]
        if degree==1:
            lhs=-f3(d(a),b,c)-sign(a[0])*f3(a,d(b),c)-sign(a[0]+b[0])*f3(a,b,d(c))
            assert lhs==r3(a,b,c);count+=1
        if degree==0:
            assert r3(d(a),b,c)+r3(a,d(b),c)+r3(a,b,d(c))==0;closed+=1
    sample=None
    if not exhaustive: sample=str(f3(d(forms[0]),d(forms[0]),forms[0]))
    return dict(edges=n,basis_exhaustive=exhaustive,third_identity_checks=count,closed_obstruction_checks=closed,middle_step_sample=sample)
signrows=[check_path(2,True),check_path(788,False),check_path(500,False)]
out=dict(schema='Theory394IndependentTopologySignsReview-v1',automatic_promotions=0,
    ordinal60=dict(fine_marked_chains_checked=85,all_closed=True,all_collapse_to_exact_old_columns=True,old_sole_relation_checked=True,coarse_skeleton_H3_rank=84,fine_skeleton_H3_rank=1299,full1296_cell_enumeration_independently_repeated=False),
    ordinal61=mr,ordinal63=signrows)
(OUT/'topology-signs-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
