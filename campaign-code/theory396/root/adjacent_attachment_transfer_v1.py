"""Actual adjacent recorder squares, two integral forests and coupled words."""
from sage.all import QQ, ZZ, matrix, vector
from pathlib import Path
import gzip,json,hashlib
from math import gcd
from itertools import product

ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent


def enc(A):return [[str(x) for x in row] for row in A.rows()]


def main():
    path='campaign-code/theory392/integral-history/native-three-connector-v1.json.gz'
    raw=(ROOT/path).read_bytes();paths=json.loads(gzip.decompress(raw))['full_first_macro_paths']
    assert [len(p)-1 for p in paths]==[788,500]
    vertices=[(0,0),(1,0),(2,0),(0,1),(1,1),(2,1)]
    # a0,a1,c0,c1,b0,b1,b2; bottom/top horizontal and vertical edges.
    edges=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]
    B=matrix(ZZ,6,7)
    for j,(a,b) in enumerate(edges):B[a,j]=-1;B[b,j]=1
    cycles=matrix(ZZ,7,2)
    cycles[:,0]=vector(ZZ,[1,0,-1,0,-1,1,0]).column()
    cycles[:,1]=vector(ZZ,[0,1,0,-1,0,-1,1]).column()
    assert not B*cycles and cycles.rank()==2
    forests=[]
    for tree in ([0,1,4,5,6],[2,3,4,5,6]):
        h=matrix(ZZ,7,6);seen={0};queue=[0]
        while queue:
            v=queue.pop(0)
            for e in tree:
                a,b=edges[e]
                if v==a and b not in seen:
                    h[:,b]=h.column(a);h[e,b]+=1;seen.add(b);queue.append(b)
                elif v==b and a not in seen:
                    h[:,a]=h.column(b);h[e,a]-=1;seen.add(a);queue.append(a)
        assert len(seen)==6
        P=matrix.identity(ZZ,7)-h*B
        # Solve on the actual same oriented two-cycle basis, not a relabelled one.
        p=cycles.change_ring(QQ).solve_right(P.change_ring(QQ))
        assert p.denominator()==1;p=p.change_ring(ZZ)
        assert p*cycles==matrix.identity(ZZ,2) and cycles*p==P
        assert P*P==P and P.rank()==2 and h*B==matrix.identity(ZZ,7)-P
        assert not p*h and not B*P
        forests.append(dict(tree_edge_indices=tree,h=h,p=p,P=P))
    P,Q=[x['P'] for x in forests]
    assert P!=Q and P*Q==Q and Q*P==P
    outputs=[]
    for m,n in [(1,1),(2,2),(2,4),(4,6),(3,5),(0,2)]:
        d=matrix(ZZ,[[m,n],[0,n]])
        actual_d2=cycles*d
        for f in forests:
            assert f['p']*actual_d2==d
            assert not B*actual_d2
        diagonal=d.smith_form()[0].diagonal()
        if m and n:
            assert list(map(abs,diagonal))==[gcd(m,n),abs(m*n)//gcd(m,n)]
        cups=[]
        if m%2==n%2==0:
            words=[[0]*m,[0,1]*n]
            for x,y in product(product(range(2),repeat=2),repeat=2):
                # Full positive based words after integral forest collapse.
                actual=[sum(x[w[i]]*y[w[j]] for i in range(len(w)) for j in range(i+1,len(w)))%2 for w in words]
                expected=[((m//2)*x[0]*y[0])%2,
                          ((n//2)*(x[0]+x[1])*(y[0]+y[1]))%2]
                assert actual==expected
                if x==y:
                    bockstein=[((m//2)*x[0])%2,((n//2)*(x[0]+x[1]))%2]
                    assert actual==bockstein
                cups.append(dict(x=list(x),y=list(y),values=actual))
        outputs.append(dict(m=m,n=n,effective_d2=enc(d),smith_diagonal=[int(x) for x in diagonal],
                            exact_F2_cup_pairs=cups,original_second_word_changed=True))
    result=dict(schema='Theory396AdjacentActualAttachmentTransfer-v1',automatic_promotions=0,
        actual_paths=dict(path=path,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),
        vertices=[dict(address=list(v),complete_state_pair=[paths[0][v[0]],paths[1][v[1]]]) for v in vertices],
        edges=edges,edge_names=['a0','a1','c0','c1','b0','b1','b2'],boundary=enc(B),cycle_inclusions=enc(cycles),
        actual_original_words=['a0 b1 c0^-1 b0^-1','a0 a1 b2 c1^-1 b1^-1 a0^-1'],
        original_face_words_after_collapse=['u','v'],changed_words=['u^m','(u v)^n'],
        forests=[dict(tree_edge_indices=f['tree_edge_indices'],homotopy=enc(f['h']),projection=enc(f['p']),ambient_projection=enc(f['P'])) for f in forests],
        distinct_forests_same_cycle_image=True,projection_composition=['P Q=Q','Q P=P'],
        common_positive_orthogonalizing_metric_exists=False,
        metric_obstruction='If P,Q were selfadjoint for one positive form, adjoint(PQ=Q) gives QP=Q, contradicting QP=P and P!=Q.',
        rows=outputs,transfer='Integral tree SDR retains the two literal cycle/face bases. h delta=delta h=0 on the total graded complex, so d_eff is exact with no second-order term.',
        guards=['Only the initial pair with relatorsu,v consists of the two original concurrent faces.',
                'The coupled power words are declared changed CW attachments on the actual original graph, even at m=n=1.',
                'Different forests are retained choices; each may have its own positive split metric, but there is no common one making both projections orthogonal.',
                'F2 cup values use full word diagonals and independent integral Bockstein; differential scaling alone does not supply a diagonal.',
                'No original physical single-recorder2cell, G4normal-face or G5cyclic realization is claimed.'],
        native_composition=False,whole_parent_closed=False)
    (D/'adjacent-attachment-transfer-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print('PASS actual adjacent squares,two integral forests,six coupledwords,64cup pairs and Bockstein controls')


if __name__=='__main__':main()
