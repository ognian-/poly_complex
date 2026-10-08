"""Independent reconstruction from literal incidence and packet operands.

No Theory360 producer is imported. Sage is used for exact integer lattices.
"""
import json
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product
from collections import deque
from sage.all import ZZ, QQ, matrix, vector, FreeModule

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).parent
PK=ROOT/'campaign-code/theory360/group-higher'
def load(p):return json.loads(p.read_text())
def sparse(rows):return {i:F(c) for i,c in rows}
V=list(product(range(3),repeat=4)); VI={v:i for i,v in enumerate(V)}
AX={d:list(combinations(range(4),d)) for d in range(5)}
def address(v,a):return VI[v]*len(AX[len(a)])+AX[len(a)].index(a)
def bd(v,a):
    out={}
    for k,i in enumerate(a):
        q=tuple((x+(j==i))%3 for j,x in enumerate(v)); aa=a[:k]+a[k+1:]
        for p,c in [(q,(-1)**k),(v,-(-1)**k)]:
            z=address(p,aa);out[z]=out.get(z,0)+c
    return {z:c for z,c in out.items() if c}
stars=[bd(v,(0,1,2,3)) for v in V]
bound3=[bd(v,a) for v in V for a in AX[3]]
torus=[{address(tuple(p.get(j,0) for j in range(4)),a):1
        for values in product(range(3),repeat=3) for p in [dict(zip(a,values))]}
       for a in AX[3]]
cycles=stars+torus
def dot(f,c):return sum((f.get(i,0)*v for i,v in c.items()),F(0))
def cob(h):return {i:dot(h,b) for i,b in enumerate(bound3) if dot(h,b)}
def diff(a,b):return {i:a.get(i,0)-b.get(i,0) for i in set(a)|set(b) if a.get(i,0)!=b.get(i,0)}
cut={i:stars[0].get(i,0)+stars[1].get(i,0) for i in set(stars[0])|set(stars[1]) if stars[0].get(i,0)+stars[1].get(i,0)}
cut_boundary={}
for i,c in cut.items():
    for a,d in bound3[i].items():cut_boundary[a]=cut_boundary.get(a,0)+c*d
assert not any(cut_boundary.values()) and len(cut)==14
certs=load(PK/'two-star-unit-certificates.json')
assert len(certs)==49 and len({tuple(p['edges']) for p in certs})==49
for row in certs:
    a,b=row['edges'];f,g,h=map(sparse,(row['f'],row['g'],row['h']))
    assert f=={a:F(stars[0][a]),b:F(stars[1][b])}
    assert cob(h)==diff(g,f)
    assert [dot(f,c) for c in cycles]==[dot(g,c) for c in cycles]
    assert max(map(abs,g.values()))==F(1,4) if (a,b)==(0,8) else max(map(abs,g.values()))==F(1,7)
    if (a,b)!=(0,8):assert all(g.get(i,0)==F(c,7) for i,c in cut.items())
bad=next(p for p in certs if p['edges']==[0,8]); assert abs(dot(sparse(bad['f']),stars[2]))==2
outer0=sorted(set(stars[0])-{4});outer1=sorted(set(stars[1])-{4})
# 13 variables: seven a and first six b; b_last=sum(a)-sum(b_first6).
family=[]
for k in range(13):
    f={}
    if k<7:f[outer0[k]]=stars[0][outer0[k]]; f[outer1[-1]]=stars[1][outer1[-1]]
    else:f[outer1[k-7]]=stars[1][outer1[k-7]]; f[outer1[-1]]=-stars[1][outer1[-1]]
    family.append([dot(f,c) for c in cycles])
assert matrix(QQ,family).rank()==13
# An independently chosen boundary Hall transport input, not the producer fixture.
aa={i:F(1,48) for i in outer0};bb={i:F(1,48) for i in outer1}
aa[0]=F(1,8);bb[8]=F(1,8)
assert sum(aa.values())==F(1,4) and aa[0]+bb[8]<=F(1,4)
rows=dict(aa);cols=dict(bb);flow=[]
for i in [0]+list(reversed([x for x in outer0 if x!=0])):
    for j in reversed(outer1):
        if (i,j)==(0,8):continue
        t=min(rows[i],cols[j])
        if t:flow.append((i,j,t));rows[i]-=t;cols[j]-=t
assert not any(rows.values()) and not any(cols.values())

# D8 multiplication independently uses signed permutations of four corners.
G=list(product(range(2),range(4))) # (reflection,rotation), different address order
def mul(x,y):return ((x[0]+y[0])%2,(x[1]+(-1)**x[0]*y[1])%4)
GI={g:i for i,g in enumerate(G)};E=(0,0);R=(0,1);S=(1,0)
def unit(g):return vector(ZZ,[int(h==g) for h in G])
def rp(x,y):
    out=[0]*8
    for i,a in enumerate(x):
        for j,b in enumerate(y):out[GI[mul(G[i],G[j])]]+=a*b
    return vector(ZZ,out)
aug=[unit(g)-unit(E) for g in reversed(G) if g!=E]; ambient=FreeModule(ZZ,8)
lattice=ambient.submodule(aug);grades=[]
for d in range(1,9):
    nxt=ambient.submodule([rp(a,b) for a in aug for b in lattice.basis()])
    quotient=matrix(ZZ,[lattice.coordinate_vector(v) for v in nxt.basis()])
    sf=[int(x) for x in quotient.smith_form(transformation=False).diagonal() if x!=1]
    members=[g for g in G if unit(g)-unit(E) in lattice]
    expected=[E]+([g for g in G if g!=E] if d==1 else ([(0,2)] if d==2 else []))
    assert set(members)==set(expected)
    assert sf==[2]*([2,4][d-1] if d<3 else 5)
    if d==2:assert unit((0,2))-unit(E) not in nxt
    grades.append({'degree':d,'nonunit_smith':sf,'dimension_group_order':len(members)})
    lattice=nxt

# Actual original graph and all literal kernel walks, using independent labels.
inc=load(ROOT/'evidence/Work2-native-prism-incidence-v1.json')['incidence']
edges=[tuple(x) for x in inc['face_endpoints']]
out=load(PK/'work2-d8-cover-construction.json'); chords=out['source_chords']
def from_packet(g):return (g[1],g[0])
def inverse(g):return next(h for h in G if mul(g,h)==E and mul(h,g)==E)
labels={e:(R if i==0 else S if i==1 else E) for i,e in enumerate(chords)}
labels.update({e:E for e in out['source_tree']})
input_packet=load(PK/'work2-d8-cover-input.json')
for j,word in enumerate(input_packet['actual_based_native_loops']):
    at=29;value=E;chord_letters=[]
    for letter in word:
        e=abs(letter)-1;u,v=edges[e]
        start,end=(u,v) if letter>0 else(v,u)
        assert at==start;at=end
        value=mul(value,labels[e] if letter>0 else inverse(labels[e]))
        if e in chords:chord_letters.append((chords.index(e)+1)*(1 if letter>0 else-1))
    assert at==29 and chord_letters==[j+1]
    assert value==(R if j==0 else S if j==1 else E)
oldG=[(b,a) for b in range(2) for a in range(4)]; oldGI={g:i for i,g in enumerate(oldG)}
lift=[((h,u),(mul(h,labels[e]),v)) for h in oldG for e,(u,v) in enumerate(edges)]
B1=matrix(ZZ,328,432); vv=[(h,v) for h in oldG for v in sorted({z for e in edges for z in e})];vvI={v:i for i,v in enumerate(vv)}
for k,(u,v) in enumerate(lift):B1[vvI[u],k]-=1;B1[vvI[v],k]+=1
bases=[]
for gen in out['kernel_basis']:
    current=(E,29);chain=[0]*432
    for letter in gen['cover_based_word']:
        a,b=lift[abs(letter)-1];start,end=(a,b) if letter>0 else(b,a)
        assert current==start;current=end;chain[abs(letter)-1]+=1 if letter>0 else-1
    assert current==(E,29)
    assert sparse(gen['cover_cycle'])=={i:F(c) for i,c in enumerate(chain) if c}
    bases.append(chain)
C=matrix(ZZ,bases).transpose(); assert B1*C==0 and C.rank()==105 and B1.rank()==327
bc=[p['cover_chord'] for p in out['kernel_basis']]; assert C.matrix_from_rows(bc)==matrix.identity(ZZ,105)
actions=[]
for g,key in [(R,'deck_action_r'),(S,'deck_action_s')]:
    P=matrix(ZZ,432,432)
    for k in range(432):h,e=divmod(k,54);P[oldGI[mul(g,oldG[h])]*54+e,k]=1
    A=matrix(ZZ,out[key]); assert P*C==C*A;actions.append(A)
Ar,As=actions;I=matrix.identity(ZZ,105)
assert Ar**4==I and As**2==I and As*Ar*As==Ar**3 and Ar*As!=As*Ar
pres=out['separate_D8_presentation'];D1=matrix(ZZ,pres['boundary1']);D2=matrix(ZZ,pres['boundary2'])
for word in pres['actual_original_native_attaching_words']:
    at=29;value=E
    for letter in word:
        e=abs(letter)-1;u,v=edges[e];start,end=(u,v) if letter>0 else(v,u)
        assert at==start;at=end
        value=mul(value,labels[e] if letter>0 else inverse(labels[e]))
    assert at==29 and value==E
bad_native=out['failed_commutator_disk']['actual_native_based_word'];value=E
for letter in bad_native:
    e=abs(letter)-1;value=mul(value,labels[e] if letter>0 else inverse(labels[e]))
assert value==(0,2)
assert D1*D2==0 and D1.rank()==7 and D2.rank()==9
assert FreeModule(ZZ,16).submodule(D1.right_kernel_matrix().rows())==FreeModule(ZZ,16).submodule(D2.columns())
assert D2.right_kernel_matrix().nrows()==15
K=matrix(ZZ,pres['actual_pi2_integral_basis']);assert D2*K.transpose()==0
assert FreeModule(ZZ,24).submodule(K.rows())==FreeModule(ZZ,24).submodule(D2.right_kernel_matrix().rows())

# Exterior kernel solved directly from the four coefficient equations.
ext=load(PK/'integral-exterior-segment.json');d=matrix(ZZ,ext['actual_differential']);sy=matrix(ZZ,ext['complete_integral_syzygy_columns'])
assert d*sy==0 and sy.rank()==5
assert FreeModule(ZZ,8).submodule(sy.columns())==FreeModule(ZZ,8).submodule(d.right_kernel_matrix().rows())
assert d*vector(ZZ,[0,0,1,0,0,1,0,0])==vector(ZZ,[0,0,0,-1])

receipt={'schema':'Theory360IndependentGroupReconstruction-v1','automatic_promotions':0,'producer_imports':0,'status':'PASS',
 'two_star':{'closed_cut_faces':14,'literal_unit_certificates':49,'sharp_good_pairs':48,'all85periods':True,'all324coboundary_rows':True,'balanced_phase_rank':13,'independent_Hall_transport':True,'bad_pair_optimum':'1/4'},
 'D8_integral':grades,'actual_cover':{'vertices':328,'edges':432,'kernel_rank':105,'all_based_walks':105,'whole_chain_deck_reconstruction':True,'noncommuting':True,'presentation_integral_H1':0,'presentation_pi2_rank':15},
 'integral_exterior':{'full_kernel_rank':5,'coefficient_two_required':True},'broad_parent_closures':0}
(OUT/'group-independent-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt))
