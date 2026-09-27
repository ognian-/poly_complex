"""Independent finite reconstruction for the Theory291 solid/Work2 review."""
from itertools import product
import json
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
sys.path.insert(0,str(Path(__file__).resolve().parent))
from theory158_work2_chow import oriented_tower


def review():
    ideal_rows=[]
    for n in range(1,7):
        dim=2*n+1
        ambient={(i,i) for i in range(dim)}|{(i,j) for j in range(2,dim,2) for i in range(j)}
        ideal={(i,j) for j in range(2,dim,2) for i in range(j-1)}
        for i,j in ambient:
            for k,l in ideal:
                if j==k: assert (i,l) in ideal
                if l==i: assert (k,j) in ideal
        powers=ideal
        for exponent in range(2,n+2):
            powers={(i,l) for i,j in powers for k,l in ideal if j==k}
            if exponent==n: assert (0,2*n) in powers
        assert not powers
        ideal_rows.append({'order':n,'whole_ideal_two_sided_support_closed':True,
                           'nilpotence_bound':n+1})

    stable=[]
    for bits in product((0,1),repeat=6):
        arrows=[(source,j+2) for source in range(2) for j in range(3) if bits[3*source+j]]
        okay=True
        for mask in range(1,31):
            included=[bool(mask&(1<<i)) for i in range(5)]
            if any(included[i] and not included[j] for i,j in arrows): continue
            if 3*(included[0]+included[1])-2*sum(included[2:])>=0:
                okay=False;break
        if okay:
            A,B=bits[:3],bits[3:]
            coords=[A[j]*s.prod(B[k] for k in range(3) if k!=j) for j in range(3)]
            assert any(coords)
            stable.append(bits)
    assert len(stable)==13

    words,cells,boundaries=oriented_tower(3)
    t=s.Symbol('t')
    rows=[]
    for edge,coefficient in sorted(boundaries[2][0].items()):
        start,end=sorted(cells[1][edge])
        w,v=words[start],words[end]
        j,k=w.index(0),v.index(0)
        A=[0 if sign==1 else 1 for sign in w]
        B=[0 if sign==-1 else 1 for sign in w]
        if w[k]==1: A[j],A[k]=t,1;B[j]=B[k]=1
        else: B[j],B[k]=t,1;A[j]=A[k]=1
        image=[s.expand(A[l]*s.prod(B[h] for h in range(3) if h!=l)) for l in range(3)]
        rows.append({'edge':edge,'vertices':[start,end],'sign':coefficient,'image':list(map(str,image))})
    assert [(r['vertices'],r['sign'],r['image']) for r in rows if 't' in r['image']]==[
        ([0,5],-1,['1','0','t']),([1,3],1,['1','t','0']),([2,4],1,['0','1','t'])]
    a,b,c=s.symbols('a b c',nonzero=True)
    output=s.cancel((-b/c)*(-a/b)/(-a/c))
    assert output==-1
    # A separate tame-symbol rectangle with four distinct support points.
    p,q,r,u=s.symbols('p q r u')
    f=lambda z:(z-p)/(z-q)
    g=lambda z:(z-r)/(z-u)
    reciprocity=s.factor(g(p)/g(q)/(f(r)/f(u)))
    assert reciprocity==1
    return {'schema':'Theory291IndependentSolidWork2Review-v1','automatic_promotions':0,
            'reviewer':'t291_period_cycles, independent of solid/work2 authors',
            'whole_ideal_support_checks':ideal_rows,'stable_supports':len(stable),
            'stable_basepoints':0,'independently_reconstructed_edge_maps':rows,
            'generic_line_detector':str(output),'reciprocity_rectangle_check':str(reciprocity),
            'written_proofs_reviewed':['theory291-solid.md','theory291-work2.md'],
            'all_order_native_and_boundary_invariance_authority':'written mathematical review; finite tests do not replace these proofs',
            'material_findings':[],'recommendation':'admit stated ordinary native all-order separation and scoped integral no-filler theorem after main adjudication',
            'unchanged_nonclaims':['no continuous/solid representation','no ideal-adic separatedness','no exact order of Work2 class','no rational filler or rational vanishing','no higher-q claim']}


if __name__=='__main__': print(json.dumps(review(),indent=2,sort_keys=True))
