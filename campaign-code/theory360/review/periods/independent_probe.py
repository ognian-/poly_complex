"""Fresh skeptical reconstruction; no primary constructor is imported."""
from sage.all import QQ, ZZ, CyclotomicField, matrix, vector
from itertools import product, permutations
from fractions import Fraction
from math import factorial, prod
from collections import Counter
import json
from pathlib import Path

OUT=Path('campaign-code/theory360/review/periods')
K=CyclotomicField(3); z=K.gen(); eta=-z*z
verts=list(product(range(3),repeat=4)); root=79
idx={v:i for i,v in enumerate(verts)}
labels=[i for i in range(81) if i!=root]
base={(0,0,0,0):1,(0,0,1,1):-1,(0,1,1,1):-1,(0,1,2,2):1}
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
def place(c,p,sh=(0,0,0,0)):
    old=(0,)+tuple((c[i]+sh[i]+1)%3 for i in range(4))
    new=tuple(old[p.index(i)] for i in range(5))
    return tuple((new[i]-new[0]-1)%3 for i in range(1,5))
def transform(cs,p,sh=(0,0,0,0)):
    ans={}
    for c,k in cs.items():
        v=place(c,p,sh);ans[v]=ans.get(v,0)+sign(p)*k
    return {v:k for v,k in ans.items() if k}
def coords(cs):
    r=cs.get(verts[root],0)
    return tuple(cs.get(verts[i],0)-r for i in labels)+(0,0,0,0)

# Auxiliary filling: derive the16 affine matrices directly from the map.
corners=[(0,0),(1,0),(1,1),(0,1)]
direction=[(1,0),(0,1),(-1,0),(0,-1)]
L=matrix(QQ,[[1,0,0,0,0,0],[0,1,1,0,0,0],[0,1,0,1,1,0],[0,1,0,1,0,1]])
shift=vector(QQ,[QQ(51)/100,QQ(52)/100,QQ(54)/100,QQ(58)/100])
hits=[]; recovered={}
for e,f in product(range(4),repeat=2):
    origin=vector(QQ,[0,0,*corners[e],*corners[f]])
    D=matrix(QQ,6,4)
    D[0,0]=D[1,1]=1
    for j in range(2):D[2+j,2]=direction[e][j];D[4+j,3]=direction[f][j]
    A=L*D
    assert abs(A.det())==1
    lower=[sum(min(0,A[i,j]) for j in range(4))+shift[i]+(L*origin)[i] for i in range(4)]
    upper=[sum(max(0,A[i,j]) for j in range(4))+shift[i]+(L*origin)[i] for i in range(4)]
    ranges=[range(int(x.floor())+1,int(y.ceil())) for x,y in zip(lower,upper)]
    for c in product(*ranges):
        q=A.inverse()*(vector(QQ,c)-shift-L*origin)
        if all(0<x<1 for x in q):
            v=tuple((i-1)%3 for i in c);d=int(A.det())
            hits.append(dict(edges=[e,f],center=list(c),parameters=list(map(str,q)),sign=d))
            recovered[v]=recovered.get(v,0)+d
recovered={v:c for v,c in recovered.items() if c}
assert recovered==base and len(hits)==16
primary=json.load(open(OUT/'first-snapshot/generic-phase-probe.json'))
assert sorted(hits,key=str)==sorted(primary['centers'],key=str)
assert coords(recovered)==tuple(next((e['coefficient'] for e in primary['base_native_coordinates'] if e['label']==['boundary',i]),0) for i in labels)+(0,0,0,0)

# Exact endpoints of the actual root loops, normalized by c.
endpoints=[((1,1),(z,1)),((z,1),(z,z)),((z,z),(1,z)),((1,z),(1,1))]
for i in range(4):assert endpoints[i][1]==endpoints[(i+1)%4][0]
# Cube equations on every64 parameter piece and all27 corners/midpoints.
H=CyclotomicField(6); E=H.gen(); cube_checks=0
for segs in product(range(4),repeat=3):
    for ts in product((QQ(0),QQ(1)/2,QQ(1)),repeat=3):
        pairs=[]
        for seg,t in zip(segs,ts):
            tau=t if seg<2 else 1-t
            e=E**int(6*tau)
            a=e/2 if seg in(0,2) else 1-e/2
            pairs.append((a,1-a))
            assert all(pairs[-1])
        (a,b),(c,d),(e,f)=pairs
        cubes=[1,-a,-b*c,-b*d*e,-b*d*f]
        assert sum(cubes)==0 and all(cubes);cube_checks+=1

# Construct all projective/sheet columns solely from signed actual intersections.
family={};perm_checks=0
for p in permutations(range(5)):
    inv=[p.index(i) for i in range(5)]
    A=matrix(ZZ,[[int(inv[i]==j)-int(inv[0]==j) for j in range(1,5)] for i in range(1,5)])
    assert A.det()==sign(p)
    assert len({place(c,p) for c in verts})==81
    perm_checks+=82
    for sh in product(range(3),repeat=4):
        c=coords(transform(base,p,sh))
        family.setdefault(c,{'permutation':list(p),'sheet':list(sh)})
G=matrix(ZZ,list(family)).row_module().basis_matrix()
old=json.load(open(OUT/'first-snapshot/marked-family-matrix.json'))
assert old['native_labels']==[['boundary',i] for i in labels]+[['torus',list(I)] for I in ((0,1,2),(0,1,3),(0,2,3),(1,2,3))]
oldrows=[tuple(c.get(str(i),0) for i in range(84)) for c in old['columns']]
O=matrix(ZZ,oldrows)
joint=matrix(ZZ,oldrows+list(family)).row_module().basis_matrix()
def smith(M):
    D,U,V=M.smith_form();assert U*M*V==D
    return [int(D[i,i]) for i in range(min(D.dimensions())) if D[i,i]]
gs=smith(G);js=smith(joint)
assert len(family)==2430 and G.rank()==80 and O.rank()==44 and joint.rank()==84
assert Counter(js)==Counter({1:79,3:4,9:1}) and abs(joint.det())==729
frozen=json.load(open(OUT/'first-snapshot/whole-family-saturation-probe.json'))
assert joint==matrix(ZZ,frozen['whole_family_hnf'])
assert gs==frozen['whole_commutator_lattice']['smith']

# Gamma recurrence anchored at the two positive thirds, derived independently.
def gm(n):
    q=Fraction(n,3)
    if q.denominator==1:
        return None if q<=0 else (K(factorial(q.numerator-1)),0,0)
    r=n%3;integer=(n-r)//3;c=QQ(1)
    if integer>0:c=prod(QQ(r)/3+j for j in range(integer))
    elif integer<0:c=1/prod(QQ(r)/3-j for j in range(1,-integer+1))
    return (K(c),int(r==1),int(r==2))
def mul(*args):
    c=K(1);p=q=0
    for x in args:c*=x[0];p+=x[1];q+=x[2]
    return c,p,q
def jfun(n,erase_residues=False):
    if n%3:return mul((z**n-1,0,0),gm(n))
    if n>0 or erase_residues:return K(0),0,0
    m=-n//3
    return (K((-1)**m)*(z-z**2)/factorial(m),1,1)
def beta(a,b,erase=False):
    den=gm(a+b)
    if den is None:return K(0),0,0
    return mul((-K(1)/den[0],-den[1],-den[2]),jfun(a,erase),jfun(b,erase))
def analytic(a,p,erase=False):
    b=[a[i] for i in p]
    return mul((-sign(p)*eta**sum(b[1:])/81,0,0),beta(b[1],sum(b[2:]),erase),beta(b[2],sum(b[3:]),erase),beta(b[3],b[4],erase))
def fourier(a,p):
    b=[a[i] for i in p]
    return sign(p)*z**sum(b[1:])*(1-z**(b[3]+b[4]))*(1-z**sum(b[2:]))
rows=[];checks=0;erased=0;zeros=0;intermediate=[]
for ch in product(range(3),repeat=4):
    if not any(ch):continue
    a=(3-sum(ch),)+ch;normal=None;count=0
    for p in permutations(range(5)):
        m=analytic(a,p);F=fourier(a,p);checks+=1
        assert bool(m[0])==bool(F)
        if bool(analytic(a,p,True)[0])!=bool(F):erased+=1
        if not F:zeros+=1;continue
        val=(m[0]/F,m[1],m[2]);count+=1
        if normal is None:normal=val
        else:assert normal==val
    assert normal is not None
    rows.append({'character':list(ch),'normalization':{'coefficient':str(normal[0]),'Gamma1_power':normal[1],'Gamma2_power':normal[2]},'nonzero_permutations':count})
    if not fourier(a,(0,1,2,3,4)):intermediate.append(list(ch))
assert checks==9600 and len(rows)==80 and len(intermediate)==44
orig=json.load(open(OUT/'first-snapshot/analytic-period-probe.json'))
assert rows==orig['rows'] or all(r['normalization']==s['normalization'] and r['character']==s['character'] and r['nonzero_permutations']==s['nonzero_permutations'] for r,s in zip(rows,orig['rows']))

out={'schema':'Theory360IndependentPeriodReconstruction-v1','automatic_promotions':0,'primary_constructor_imports':0,'old_constructor_replays':0,
     'actual_cube_piece_samples':cube_checks,'seams_exact':4,'oriented_intersections':hits,'recovered_attachment_coefficients':[{'origin':list(v),'coefficient':c} for v,c in recovered.items()],
     'projective_center_and_orientation_checks':perm_checks,'unique_family_columns':len(family),'inherited_rank':int(O.rank()),'whole_commutator_rank':int(G.rank()),'whole_commutator_smith':gs,'full_rank':int(joint.rank()),'full_smith':js,'whole_family_index':int(abs(joint.det())),
     'Gamma_Fourier_checks':checks,'Gamma_zero_cases':zeros,'all80_detected':True,'identity_chart_missing_characters':intermediate,'erase_residue_falsifiers':erased,'rows':rows,
     'coefficient_authority':'Exact QQ, ZZ and Q(zeta3) computations plus separate continuous geometric and analytic proof; advisory only',
     'nonclaims':['integral basis','integral MHS split','original C4','characteristic0 Hodge cycle','markedKS map']}
(OUT/'independent-exact-receipt.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('rows','oriented_intersections','identity_chart_missing_characters','full_smith','whole_commutator_smith')},indent=2))
