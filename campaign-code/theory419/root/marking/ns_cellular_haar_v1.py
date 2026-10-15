"""Extend the retained right-subgroup means to the actual compact NS144 cells."""
from sage.all import ZZ, QQ, matrix, vector, identity_matrix
from pathlib import Path
from collections import deque
from hashlib import sha256
import json, gzip

HERE=Path(__file__).parent
ROOT=next(p for p in HERE.parents if (p/'AGENTS.md').is_file())
def rd(p):return json.loads((ROOT/p).read_text())
def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def rank_average(perms):
    n=len(perms[0]); E=matrix(QQ,n,n)
    for p in perms:
        for i,j in enumerate(p):E[j,i]+=QQ(1)/len(perms)
    return E
def run():
    rawp=HERE/'ns-cellular-prym-matrices-v1.json.gz'
    raw=json.loads(gzip.decompress(rawp.read_bytes()))
    priorp='campaign-code/theory418/review-continuity-independent/cover-mean-detail-output-v1.json'
    prior=rd(priorp)
    pairs=[tuple(x) for x in raw['ordered_pairs']];ix={x:i for i,x in enumerate(pairs)}
    cp='campaign-code/theory416/root/marking/anti-monodromy-certificate-v7.json'
    by={r['center']:r['anti_conic_permutation'] for r in rd(cp)['results']}
    gs=[tuple(ix[(by[k][a],by[k][b])] for a,b in pairs) for k in [-1,0,1]]
    n=144;one=tuple(range(n));group={one};todo=deque([one])
    while todo:
        a=todo.popleft()
        for b in gs:
            c=tuple(b[a[i]] for i in range(n))
            if c not in group:group.add(c);todo.append(c)
    G=sorted(group,key=lambda g:g[0]);assert len(G)==144 and [g[0] for g in G]==list(range(144))
    Hsets=[next(b for b in p['blocks'] if 0 in b) for p in prior['partitions']]
    assert [len(h) for h in Hsets]==[16,8,4,2,1]
    faces=raw['cover']['faces']; fi={frozenset(f):i for i,f in enumerate(faces)}
    D1=matrix(ZZ,raw['cover']['D1']);D2=matrix(ZZ,raw['cover']['D2'])
    H=matrix(ZZ,raw['cover']['H1_cycles']);J=matrix(ZZ,raw['cover']['intersection'])
    # J gives exact homology coordinates by intersection against these basis cycles.
    # Build graph-local twice intersection S with the same oriented ribbon.
    S=matrix(ZZ,432,432)
    inv=[]
    for g in gs:
        a=[0]*n
        for i,j in enumerate(g):a[j]=i
        inv.append(a)
    for v in range(n):
        darts=[d for k in range(3) for d in [2*(k*n+v),2*(k*n+inv[k][v])+1]]
        for i,d in enumerate(darts):
            for e in darts[i+1:]:
                s=(-1 if d%2 else 1)*(-1 if e%2 else 1)
                S[d//2,e//2]+=s;S[e//2,d//2]-=s
    assert H*S*H.transpose()==2*J
    Rp={};Ep={};Fp={};Hp={}
    for h in Hsets[0]:
        r=[G[i][h] for i in range(n)]
        e=[k*n+r[v] for k in range(3) for v in range(n)]
        dart=lambda d:2*e[d//2]+d%2
        f=[fi[frozenset(dart(d) for d in face)] for face in faces]
        R=rank_average([r]);E=rank_average([e]);F=rank_average([f])
        assert D1*E==R*D1 and D2*F==E*D2
        A=J.inverse()*H*S*E*H.transpose()/2
        assert all(a in ZZ for a in A.list()) and A.transpose()*J*A==J
        Rp[h]=r;Ep[h]=e;Fp[h]=f;Hp[h]=A
    records=[];prev=None;details=[];mats=[]
    for hs in Hsets:
        A0=rank_average([Rp[h] for h in hs]);A1=rank_average([Ep[h] for h in hs]);A2=rank_average([Fp[h] for h in hs])
        assert all(E*E==E for E in [A0,A1,A2])
        A=sum((Hp[h] for h in hs),matrix(QQ,98,98))/len(hs)
        assert A*A==A and A.transpose()*J==J*A
        assert D1*A1==A0*D1 and D2*A2==A1*D2
        if prev is not None:
            assert A*prev==prev and prev*A==prev
            detail=A-prev;assert detail*detail==detail;details.append(int(detail.rank()))
        prev=A;mats.append(A)
        ranks=[int(x.rank()) for x in [A0,A1,A2]]
        assert 2-ranks[0]+ranks[1]-ranks[2]==A.rank()
        records.append(dict(subgroup_order=len(hs),cell_average_ranks=ranks,H1_average_rank=int(A.rank()),
                            quotient_genus=int(A.rank()/2),fixed_faces_by_deck={str(h):sum(i==j for i,j in enumerate(Fp[h])) for h in hs},
                            H1_denominator=int(A.denominator())))
    assert sum(details)+records[0]['H1_average_rank']==98
    # Hostile: treating branch faces as a free H-set gives a wrong Euler rank.
    wrong_top=2-(144-432+192)/16
    assert wrong_top!=records[0]['H1_average_rank']
    payload=dict(schema='Theory419NSCompactHaarMatrices-v1',H1_averages=[[[str(x) for x in r] for r in A.rows()] for A in mats])
    artifact=HERE/'ns-cellular-haar-matrices-v1.json.gz'
    with gzip.GzipFile(filename=str(artifact),mode='wb',mtime=0) as f:f.write(json.dumps(payload,sort_keys=True,separators=(',',':')).encode())
    out=dict(schema='Theory419NSCompactHaar-v1',status='PASS-EXACT-CELLULAR',automatic_promotions=0,
             inputs=[pin(p) for p in [rawp,priorp,cp,__file__]],retained_chain=records,H1_detail_ranks=details,
             all_boundary_commutators_zero=True,intersection_self_adjoint=True,nested_projectors=True,
             free_branch_face_hostile_rank=wrong_top,artifact=pin(artifact),
             guards=['Actual compact selected NS144 cover and retained right subgroup chain only.',
                     'Cell counts and homology ranks differ from punctured fiber local-system ranks9,18,36,72,144.',
                     'Rational subgroup averages need not preserve the integral H1 lattice.',
                     'Intersection self-adjointness is not a positive geometric metric or period-operator comparison.',
                     'No octic marking, Work2 cochain map or general RDIC attachment compatibility follows.'])
    (HERE/'ns-cellular-haar-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=='__main__':run()
