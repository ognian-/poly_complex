"""Independent bounded mathematical audit; reads producers and writes only here."""
from sage.all import *
from pathlib import Path
from itertools import product, combinations
from collections import defaultdict
import hashlib, json, gzip, time, os

D=Path(__file__).resolve().parent
ROOT=D.parents[2]; os.chdir(ROOT)
out={"schema":"Theory411IndependentBreadthChecks-v1","automatic_promotions":0}
pins={}
def read(path):
    p=ROOT/path; raw=p.read_bytes(); pins[path]=hashlib.sha256(raw).hexdigest()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
def done(name,value):
    out[name]=value
    (D/'independent-exact-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(name,'PASS',flush=True)

for lane in ['analytic','integral-history']:
    seal=read(f'campaign-code/theory411/{lane}/seal-v1.json')
    files=seal.get('files',seal.get('artifacts',[])); checks=[]
    for row in files:
        p=Path(row['path']); raw=p.read_bytes()
        assert hashlib.sha256(raw).hexdigest()==row['sha256'],str(p)
        assert len(raw)==row['bytes'],str(p)
        checks.append(str(p))
    done(lane+'_seal',{'files':len(checks)})

p=read('campaign-code/theory411/analytic/elliptic-betti-output-v1.json')
B=matrix(ZZ,p['combined_Betti_matrix']); A=matrix(QQ,p['original_P_in_four_map_rows'])
P=matrix(ZZ,read('campaign-code/theory409/integral-history/curve-work2-v1.json')['new_nontrivial_compact_adapter']['cycle_map'])
I=matrix(ZZ,read('campaign-code/theory410/analytic/curve-ribbon-output-v1.json')['intersection_matrix'])
T=matrix(ZZ,read('campaign-code/theory409/analytic/period-transport-output-v1.json')['deck_matrix'])
J=matrix(ZZ,[[0,1],[-1,0]]); M2=matrix(ZZ,[[0,-1],[1,1]])
M=block_diagonal_matrix([M2]*4); H=matrix(GF(3),[[1,2,0,0,1,2,1,2],[0,0,1,2,2,1,1,2]])
assert B*T==M*B and B.rank()==8 and A*B==P
assert list(B.smith_form()[0].diagonal())==[1]*6+[3]*2
assert H.rank()==2 and H*B.change_ring(GF(3))==0
assert H*M.change_ring(GF(3))==-H
assert -B*I.inverse()*B.T==block_diagonal_matrix([6*J]*4)
assert matrix(ZZ,3*A).change_ring(GF(3)).row_space()==H.row_space()
R=RealBallField(240); ncert=0
for row in p['maps']:
    b=matrix(ZZ,row['Betti_matrix']); assert b.smith_form()[0].diagonal()==[1,1]
    for k,c in enumerate(row['period_certificates']):
        vals=[R(c['m_ball']),R(c['n_ball'])]
        for v,z in zip(vals,c['integer_pair']):
            assert v.contains_exact(z) and v.lower()>z-1 and v.upper()<z+1
        assert list(b.column(k))==c['integer_pair'];ncert+=1
L=B.column_module().basis_matrix().T
assert abs(L.det())==9
BB=matrix(ZZ,L.inverse()*B); AL=matrix(ZZ,A*L)
assert BB.smith_form()[0].diagonal()==[1]*8
assert AL.smith_form()[0].diagonal()==[1]*4
assert all(v in ZZ for v in (L.inverse()*M*L).list())
assert (L.T*block_diagonal_matrix([J]*4)*L).smith_form()[0].diagonal()==[1]*4+[3]*4
tors=read('campaign-code/theory411/root/marking/conic-torsion-relations-output-v1.json')
coords=matrix(GF(3),tors['coordinates_in_basis_24_27']).T
HH=matrix(GF(3),2,8,lambda i,j:coords[i,j//2]*(1 if j%2==0 else -1))
assert HH==H and H.matrix_from_columns([0,2])==identity_matrix(GF(3),2)
wrong=matrix(GF(3),2,8,lambda i,j:coords[i,j//2]*(j%2==0))
assert wrong*B.change_ring(GF(3))!=0
done('elliptic',{'period_certificates_reisolated':ncert,'Smith':[1]*6+[3,3],
    'connected_cover_degree':9,'polarization_type':[1,1,3,3],
    'marked_torsion_isomorphism':True,'wrong_functional_rejected':True,
    'depth':'Independent exact matrix and saved outward-ball checks; primitive target basis reviewed topologically; consumes established algebraic maps and root divisor coordinates.'})

q=read('campaign-code/theory411/integral-history/q8-periodicity-v1.json.gz')
g=read('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz')
G=q['actual_elements']; e=q['identity']; mul=g['quotient_multiplication'];N=[x for x in G if x!=e]
b3=list(product(N,repeat=3)); b4=list(product(N,repeat=4)); ix3={x:i for i,x in enumerate(b3)}
u={tuple(r[:4]):ZZ(r[4]) for r in q['normalized_bar_degree4_sparse']}
prim={tuple(r[:3]):QQ(r[3]) for r in q['normalized_rational_degree3_primitive']}
sep={tuple(r[:4]):ZZ(r[4]) for r in q['order8_separator_on_degree4_cochains']}
def faces(t):
    yield 1,t[1:]
    for j in range(len(t)-1):yield (-1)**(j+1),t[:j]+(mul[t[j]][t[j+1]],)+t[j+2:]
    yield (-1)**len(t),t[:-1]
def delta(c,t):return sum(a*c.get(v,0) for a,v in faces(t))
assert all(delta(prim,t)==u.get(t,0) for t in b4)
assert all(8*a in ZZ for a in prim.values())
assert all(delta(u,t)==0 for t in product(N,repeat=5))
ann=defaultdict(int)
for t,v in sep.items():
    for a,z in faces(t):
        if e not in z:ann[z]+=a*v
assert all(x%8==0 for x in ann.values())
assert sum(v*u.get(t,0) for t,v in sep.items())%8==1
entry={}
for i,t in enumerate(b4):
    for a,z in faces(t):
        if e not in z:entry[i,ix3[z]]=entry.get((i,ix3[z]),0)+a
d3=matrix(ZZ,len(b4),len(b3),entry)
# The transformed rational primitive plus separator already proves order8;
# fresh SNF is needed only for the new Bockstein cup-class comparisons.
S,U,V=d3.smith_form(); assert [abs(x) for x in S.diagonal() if abs(x)>1]==[8]
chars=read('campaign-code/theory410/integral-history/q8-cup-lifts-v1.json')['degree2_rows']
ch=[dict(zip(G,row['character'])) for row in chars]
beta=lambda j,a,b:(ch[j][a]+ch[j][b]-ch[j][mul[a][b]])//2
cup_checks=[]
for a,b in product(range(2),repeat=2):
    expected=0 if a==b else 4
    w=vector(ZZ,[beta(a,t[0],t[1])*beta(b,t[2],t[3])-expected*u.get(t,0) for t in b4]); z=U*w
    assert all(z[i]%S[i,i]==0 for i in range(S.rank()))
    assert all(z[i]==0 for i in range(S.rank(),len(b4)))
    cup_checks.append([a,b,expected])
for j in range(2):
    def f(t):return ch[j][t[0]]*u.get(t[1:],0)
    for t in product(N,repeat=6):
        assert sum(a*f(z) for a,z in faces(t))==2*beta(j,t[0],t[1])*u.get(t[2:],0)
bad=dict(u);bad[next(iter(bad))]+=1
assert any(delta(bad,t) for t in product(N,repeat=5))
restr=[]
for row in q['cyclic_order4_restrictions']:
    hn=[x for x in row['elements'] if x!=e];h3=list(product(hn,repeat=3));h4=list(product(hn,repeat=4));hi={x:i for i,x in enumerate(h3)}
    A0=matrix(ZZ,len(h4),len(h3))
    for i,t in enumerate(h4):
        for a,z in faces(t):
            if e not in z:A0[i,hi[z]]+=a
    SS,UU,VV=A0.smith_form(); z=UU*vector(ZZ,[u.get(t,0) for t in h4])
    order=lcm([abs(SS[i,i])//gcd(SS[i,i],z[i]) for i in range(SS.rank())]);assert order==4
    restr.append(int(order))
done('q8',{'cocycle_equations':7**5,'exact_order':8,'restrictions':restr,
    'cup_coefficients':cup_checks,'degree6_double_identities':2*7**6,'mutated_cocycle_rejected':True})

# Reconstruct tensor boundaries from simplex vertex deletion, independent of
# producer boundary code and solve conventions.
c=read('campaign-code/theory411/integral-history/cap-minimal-release-v1.json')
sph=read('campaign-code/theory407/integral-history/whisker-sphere-v1.json')
disk=read('campaign-code/theory406/integral-history/heisenberg-fan-aw-v1.json')
simp={int(k):[tuple(t) for t in v] for k,v in sph['simplices'].items()}
si={k:{t:i for i,t in enumerate(v)} for k,v in simp.items()}
def bd(chain):
    o=defaultdict(int)
    for (a,i,b,j),v in chain.items():
        if a:
            for n in range(a+1):o[a-1,si[a-1][simp[a][i][:n]+simp[a][i][n+1:]],b,j]+=(-1)**n*v
        if b:
            for n in range(b+1):o[a,i,b-1,si[b-1][simp[b][j][:n]+simp[b][j][n+1:]]]+=(-1)**(a+n)*v
    return {t:v for t,v in o.items() if v}
def decode(rows):return {tuple(r[:4]):ZZ(r[4]) for r in rows}
old=decode(sph['tensor_homotopy_H3']); caps=defaultdict(int)
for vm,sgn in [([0,1,2,12],1),([9,10,11,13],-1)]:
    for term,v in zip(disk['tensor_basis']['3'],disk['homotopy_disk_h2']):
        a,i,b,j=term
        aa=tuple(vm[t] for t in disk['simplicial_basis'][str(a)][i]);bb=tuple(vm[t] for t in disk['simplicial_basis'][str(b)][j])
        caps[a,si[a][aa],b,si[b][bb]]+=sgn*v
caps={t:v for t,v in caps.items() if v};h4=decode(c['H4']);w=decode(c['weak_H3_correction'])
rhs=defaultdict(int,caps)
for z,v in w.items():rhs[z]+=v
for z,v in old.items():rhs[z]-=v
assert bd(h4)=={z:v for z,v in rhs.items() if v}
capsets=[{0,1,2,12},{9,10,11,13}]
def forbidden(z):return any(set(simp[z[0]][z[1]])<=c and set(simp[z[2]][z[3]])<=c for c in capsets)
assert all(not forbidden(z) for z in w)
def basis(k):return [(a,i,b,j) for a in range(3) for b in range(3) if a+b==k for i in range(len(simp[a])) for j in range(len(simp[b]))]
f3=[z for z in basis(3) if forbidden(z)];allowed=[z for z in basis(4) if not forbidden(z)];forbid=[z for z in basis(4) if forbidden(z)]
def col(z):
    v=bd({z:1});return vector(ZZ,[v.get(t,0) for t in f3])
AA=matrix(ZZ,[col(z) for z in allowed]).T;rr=vector(ZZ,[caps.get(z,0)-old.get(z,0) for z in f3]);ann=AA.left_kernel_matrix();res=ann*rr
assert res!=0
for z in forbid:
    cc=ann*col(z);mat=matrix(ZZ,cc).T
    assert mat.rank()<mat.augment(res).rank()
assert sum(forbidden(z) for z in h4)==2
done('cap',{'independent_boundary_identity':True,'zero_release_rejected':1,'one_release_rejected':len(forbid),'minimal_support':2,'H4_terms':len(h4),'H3_terms':len(w)})

p=read('campaign-code/theory411/integral-history/signed-third-repair-v1.json.gz'); rows=[]
for row in p['rows']:
    mats=[matrix(ZZ,m['shape'][0],m['shape'][1],{(i,j):v for i,j,v in m['entries']}) for m in row['maps']]
    mats.append(matrix(ZZ,mats[-1].ncols(),0))
    for k in range(3):
        assert mats[k]*mats[k+1]==0
        K=mats[k].right_kernel_matrix().T;C=matrix(ZZ,K.solve_right(mats[k+1]));sf=C.smith_form()[0]
        h=row['homology'][k]; tors=[int(abs(x)) for x in sf.diagonal() if abs(x)>1]
        assert tors==h['torsion'] and K.ncols()-C.rank()==h['free_rank']
        for z in h['witnesses']:
            assert mats[k]*vector(ZZ,z['cycle'])==0
            assert mats[k+1]*vector(ZZ,z['filler'])==z['signed_order']*vector(ZZ,z['cycle'])
        rows.append([row['internal_degree'],k+3,h['free_rank'],tors])
done('signed',{'strands':rows,'scope':'Independent stored integer-matrix homology; constructor action/sign reviewed in producer, no global acyclicity.'})

(D/'input-pins-v1.json').write_text(json.dumps({'schema':'Theory411BreadthInputPins-v1','files':[{'path':p,'sha256':s} for p,s in pins.items()]},indent=2)+'\n')
print('ALL CHECKS PASS',flush=True)
