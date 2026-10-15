"""Actual NS144 ribbon cells and central Prym lattice; advisory exact computation.

Run using campaign-code/theory361/run-python.sh. Source17703 supplies the
embedded-kernel polarization mechanism, not the receiver's cellular matrices.
"""
from sage.all import ZZ, QQ, GF, matrix, vector, identity_matrix
from collections import deque, Counter
from pathlib import Path
from hashlib import sha256
import json, gzip

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file())
OUT = Path(__file__).parent
def read(p): return json.loads((ROOT/p).read_text())
def pin(p):
    p=Path(p); p=p if p.is_absolute() else ROOT/p
    b=p.read_bytes(); return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p), bytes=len(b), sha256=sha256(b).hexdigest())
def rows(a): return [[int(x) for x in r] for r in a.rows()]
def cycles(p):
    todo=set(range(len(p))); out=[]
    while todo:
        i=min(todo); c=[]
        while i not in c: c.append(i); todo.remove(i); i=p[i]
        assert i==c[0]; out.append(c)
    return out

def cell_model(gs):
    n=len(gs[0]); ne=3*n
    # Dart 2*(k*n+v) is the positive end at v; the odd dart is at g_k(v).
    vertex=[]; local=[[] for _ in range(n)]
    inv=[]
    for g in gs:
        q=[0]*n
        for v,w in enumerate(g): q[w]=v
        inv.append(q)
    for v in range(n):
        local[v]=[d for k in range(3) for d in (2*(k*n+v),2*(k*n+inv[k][v])+1)]
    rot=[None]*(2*ne)
    for loc in local:
        for i,d in enumerate(loc): rot[d]=loc[(i+1)%len(loc)]
    faces=cycles([rot[d^1] for d in range(2*ne)])
    D1=matrix(ZZ,n,ne)
    D2=matrix(ZZ,ne,len(faces))
    for k,g in enumerate(gs):
        for v,w in enumerate(g): D1[v,k*n+v]-=1; D1[w,k*n+v]+=1
    for j,face in enumerate(faces):
        for d in face: D2[d//2,j]+=1 if d%2==0 else -1
    assert D1*D2==0
    # A spanning tree fixes an actual integral graph-cycle basis.
    adjacency=[[] for _ in range(n)]
    for k,g in enumerate(gs):
        for v,w in enumerate(g):
            e=k*n+v; adjacency[v].append((w,e,1)); adjacency[w].append((v,e,-1))
    paths={0:vector(ZZ,ne)}; tree=set(); todo=deque([0])
    while todo:
        v=todo.popleft()
        for w,e,sgn in adjacency[v]:
            if w not in paths:
                q=vector(ZZ,list(paths[v])); q[e]+=sgn; paths[w]=q; tree.add(e); todo.append(w)
    assert len(paths)==n
    chords=[e for e in range(ne) if e not in tree]
    G=matrix(ZZ,len(chords),ne)
    for i,e in enumerate(chords):
        k,v=divmod(e,n); q=paths[v]-paths[gs[k][v]]; q[e]+=1; G[i]=q
    assert D1*G.transpose()==0 and G.matrix_from_columns(chords)==identity_matrix(ZZ,len(chords))
    B=D2.matrix_from_rows(chords)
    assert G.transpose()*B==D2
    # Twice the oriented intersection form, from cyclic orders of outgoing darts.
    S=matrix(ZZ,ne,ne)
    for loc in local:
        for i,d in enumerate(loc):
            for e in loc[i+1:]:
                c=(1 if d%2==0 else -1)*(1 if e%2==0 else -1)
                S[d//2,e//2]+=c; S[e//2,d//2]-=c
    Jg=G*S*G.transpose()/2
    assert all(x in ZZ for x in Jg.list())
    Jg=matrix(ZZ,Jg); assert B.transpose()*Jg==0
    D,U,V=B.smith_form()
    rank=B.rank(); nonzero=[D[i,i] for i in range(rank)]
    assert all(abs(x)==1 for x in nonzero)
    Ui=U.inverse(); assert Ui.base_ring()==ZZ or all(x in ZZ for x in Ui.list())
    Ui=matrix(ZZ,Ui)
    L=Ui.matrix_from_columns(range(rank,len(chords)))
    H=L.transpose()*G
    J=L.transpose()*Jg*L
    assert J.is_skew_symmetric() and abs(J.det())==1
    return dict(n=n,gs=gs,faces=faces,D1=D1,D2=D2,chords=chords,G=G,U=U,Ui=Ui,
                rank=rank,H=H,J=J,betti=J.nrows(),face_sizes=Counter(len(f) for f in faces))

def map_h1(src,dst,emap):
    E=matrix(ZZ,3*dst['n'],3*src['n'])
    for i,j in enumerate(emap): E[j,i]=1
    C=(E*src['H'].transpose()).matrix_from_rows(dst['chords'])
    result=(dst['U']*C).matrix_from_rows(range(dst['rank'],len(dst['chords'])))
    return result

def run():
    pairp='campaign-code/theory417/root/marking/marking-cover-pair-v1.json'
    certp='campaign-code/theory416/root/marking/anti-monodromy-certificate-v7.json'
    outerp='campaign-code/theory416/root/marking/anti-monodromy-outer-certificate-v1.json'
    zp='campaign-code/theory418/root/marking/ns-kummer-tower-output-v1.json'
    pairs=[tuple(x) for x in read(pairp)['ordered_pair_orbit']]; ix={a:i for i,a in enumerate(pairs)}
    by={r['center']:r['anti_conic_permutation'] for r in read(certp)['results']}
    gs=[[ix[(by[k][a],by[k][b])] for a,b in pairs] for k in [-1,0,1]]
    outer=read(outerp)['results'][0]['anti_conic_permutation']
    assert [by[1][by[0][by[-1][i]]] for i in range(96)]==outer
    z=[i-1 for i in read(zp)['group']['central_involution']]
    assert all(z[z[i]]==i and z[i]!=i for i in range(144))
    assert all(z[g[i]]==g[z[i]] for g in gs for i in range(144))
    orbits=cycles(z); q={v:i for i,o in enumerate(orbits) for v in o}; reps=[o[0] for o in orbits]
    mgs=[[q[g[v]] for v in reps] for g in gs]
    C=cell_model(gs); print('C cells done',flush=True)
    M=cell_model(mgs); print('M cells done',flush=True)
    assert C['betti']==98 and M['betti']==50
    assert len(C['faces'])==192 and len(M['faces'])==96
    face_index={frozenset(f):i for i,f in enumerate(C['faces'])}
    zdart=lambda d: 2*((d//2//144)*144+z[(d//2)%144])+d%2
    zfaces=[face_index[frozenset(zdart(d) for d in f)] for f in C['faces']]
    assert all(i!=j for i,j in enumerate(zfaces))
    Z=map_h1(C,C,[k*144+z[v] for k in range(3) for v in range(144)])
    assert Z*Z==1 and Z.transpose()*C['J']*Z==C['J']
    L=(Z+1).right_kernel_matrix()
    P=L*C['J']*L.transpose(); pd=P.elementary_divisors()
    assert L.nrows()==48 and pd==[2]*48
    F=map_h1(C,M,[k*72+q[v] for k in range(3) for v in range(144)])
    assert F*L.transpose()==0 and F.rank()==50
    assert F.elementary_divisors()==[1]*49+[2]
    eta=vector(GF(2),[int(gs[k][reps[v]]!=reps[mgs[k][v]]) for k in range(3) for v in range(72)])
    assert eta*matrix(GF(2),M['D2'])==0
    etah=matrix(GF(2),M['H'])*eta
    assert etah!=0 and etah*matrix(GF(2),F)==0
    # Coordinates here are homology, so convert the functional eta by J^{-1}.
    J2=matrix(GF(2),M['J']); m=J2.inverse()*etah
    Kperp=matrix(GF(2),1,50,list(m*J2)).right_kernel_matrix()
    assert Kperp.nrows()==49 and m in Kperp.row_space()
    quotient_rank=Kperp.rank()-1; assert quotient_rank==48
    raw=dict(schema='Theory419NSCellularPrymMatrices-v1',loop_order=[-1,0,1],
             ordered_pairs=pairs,central_involution=z,quotient_vertex_orbits=orbits,
             cover=dict(faces=C['faces'],D1=rows(C['D1']),D2=rows(C['D2']),H1_cycles=rows(C['H']),intersection=rows(C['J'])),
             quotient=dict(faces=M['faces'],D1=rows(M['D1']),D2=rows(M['D2']),H1_cycles=rows(M['H']),intersection=rows(M['J'])),
             central_H1=rows(Z),push_H1=rows(F),anti_H1_rows=rows(L),anti_intersection=rows(P),
             eta_edges=[int(x) for x in eta],eta_H1=[int(x) for x in etah],embedded_kernel=[int(x) for x in m])
    artifact=OUT/'ns-cellular-prym-matrices-v1.json.gz'
    with gzip.GzipFile(filename=str(artifact),mode='wb',mtime=0) as f: f.write(json.dumps(raw,sort_keys=True,separators=(',',':')).encode())
    return dict(schema='Theory419NSCellularPrym-v1',status='PASS-COMPUTATIONAL-WITH-GEOMETRIC-INPUTS',automatic_promotions=0,
                inputs=[pin(p) for p in [pairp,certp,outerp,zp,__file__,ROOT.parent/'poly-assist/sources/arxiv/2609.17703v1/source/PrymTautological.tex']],
                source_mechanism='2609.17703v1: monodromy embedded kernel and K-perp/K polarization',
                cover_cells=[144,432,192],quotient_cells=[72,216,96],cover_betti1=98,quotient_betti1=50,
                cover_face_lengths={str(k):v for k,v in C['face_sizes'].items()},quotient_face_lengths={str(k):v for k,v in M['face_sizes'].items()},
                unimodular_integral_intersections=True,central_action_symplectic=True,central_action_free_on_cells=True,
                prym_integral_rank=48,restricted_pairing_elementary_divisors=[int(x) for x in pd],polarization_type=[2]*24,
                half_pairing_integral_unimodular=True,push_H1_smith=[1]*49+[2],embedded_kernel_dimension=1,
                source_polarization_kernel_dimension=quotient_rank,eta_nonzero_and_annihilates_push=True,
                artifact=pin(artifact),limitations=['Actual cellular comparison depends on the retained based-loop ribbon orientation proof.',
                  'No period matrix, original octic rank24 identification, Chow equivalence or original geometric marking follows.',
                  'The integral half-pairing supplies the classical Prym principal polarization, not a new general algebraicity theorem.'])

if __name__=='__main__':
    result=run(); (OUT/'ns-cellular-prym-output-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n'); print(json.dumps(result,indent=2,sort_keys=True))
