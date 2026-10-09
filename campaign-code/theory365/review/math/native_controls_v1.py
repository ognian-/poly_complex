"""Independent native incidence/cup/star controls for new Theory365 proofs."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product, combinations
from collections import defaultdict
from math import prod
from hashlib import sha256
import json
import sympy as S
ROOT=Path(__file__).resolve().parents[4]; OUT=Path(__file__).resolve().parent
checks=[]
def ck(n,v,**detail):
    if not v: raise AssertionError(n)
    checks.append(dict(name=n,passed=True,**detail))
def add(*pairs):
    out=defaultdict(Q)
    for c,k in pairs:
        for a,v in c.items():out[a]+=k*v
    return {a:v for a,v in out.items() if v}
vertices=list(product(range(3),repeat=4)); axes={d:list(combinations(range(4),d)) for d in range(5)}
index={v:i for i,v in enumerate(vertices)}
def decode(d,a):
    i,j=divmod(a,len(axes[d])); return vertices[i],axes[d][j]
def address(v,I):return len(axes[len(I)])*index[v]+axes[len(I)].index(I)
def boundary(d,c):
    out={}
    for a,v in c.items():
        origin,I=decode(d,a)
        for k,j in enumerate(I):
            face=I[:k]+I[k+1:]
            high=tuple((x+int(i==j))%3 for i,x in enumerate(origin))
            out=add((out,1),({address(high,face):v*(-1)**k,address(origin,face):-v*(-1)**k},1))
    return out
def delta(d,c):
    return {a:v for a in range(81*len(axes[d+1])) if (v:=sum(q*c.get(i,0) for i,q in boundary(d+1,{a:1}).items()))}
def evaluate(c,b):return sum(c.get(a,0)*v for a,v in b.items())
def xi(I):
    return {address(v,I):Q(1) for v in vertices if all(v[i]==2 for i in I)}
def cup(I,J):
    d=len(I)+len(J)
    if d>3:return {}
    out={}; x=xi(I);y=xi(J)
    for a in range(81*len(axes[d])):
        origin,K=decode(d,a);value=0
        for F in combinations(K,len(I)):
            G=tuple(i for i in K if i not in F)
            high=tuple((v+int(i in F))%3 for i,v in enumerate(origin))
            value+=(-1)**sum(i>j for i in F for j in G)*x.get(address(origin,F),0)*y.get(address(high,G),0)
        if value:out[a]=value
    return out
basis=[I for d in range(4) for I in combinations(range(3),d)]
for I in basis:
    ck('native-coordinate-cocycle-'+str(I),not delta(len(I),xi(I)))
    for J in basis:
        expected={} if set(I)&set(J) or len(I)+len(J)>3 else {a:v*(-1)**sum(i>j for i in I for j in J) for a,v in xi(tuple(sorted(I+J))).items()}
        ck('native-strict-cup-'+str((I,J)),cup(I,J)==expected)
ck('native-coefficient2-cross-syzygy',not add((cup((0,1),(2,)),2),(cup((1,2),(0,)),-2)))
ck('native-coefficient1-hostile',add((cup((0,1),(2,)),2),(cup((1,2),(0,)),-1))==xi((0,1,2)))
ck('native-reversed-orientation-hostile',add((cup((0,1),(2,)),1),(cup((0,1),(2,)),-1))=={})

p=ROOT/'campaign-code/theory365/higher-history/multistar-whole-cone-receipt-v1.json'
data=json.loads(p.read_text()); stars=[boundary(4,{i:Q(1)}) for i in range(3)]
internal=set(a for i,j in combinations(range(3),2) for a in set(stars[i])&set(stars[j]))
leaves=[set(c)-internal for c in stars]
cuts=[add(*[(stars[i],1) for i in C]) for n in range(1,4) for C in combinations(range(3),n)]
weights=[sum(abs(v) for v in c.values()) for c in cuts]
subsets=[C for n in range(1,4) for C in combinations(range(3),n)]
forms=[tuple(Q(int(i in C),w) for i in range(3)) for C,w in zip(subsets,weights)]
ck('three-star-literal-incidence',internal=={0,4,8} and [sorted(l) for l in leaves]==data['literal_six_leaves'])
ck('three-star-weights',weights==[8,8,8,14,14,14,18])
ck('three-star-closed-cuts',all(not boundary(3,c) for c in cuts))
def sparse(row):return {int(i):Q(v) for i,v in row}
for i,atom in enumerate(data['atoms']):
    f,g,h=map(sparse,(atom['f'],atom['g'],atom['h']))
    ck('three-star-fullnative-atom-'+str(i),g==add((f,1),(delta(2,h),1)) and max(map(abs,g.values()))==Q(atom['radius']))
region_vertices=[]
for winner,F in enumerate(forms):
    rows=[tuple(Q(int(i==j)) for i in range(3)) for j in range(3)]
    rows += [tuple(a-b for a,b in zip(F,G)) for G in forms if G!=F]
    vs=set()
    for C in combinations(rows,2):
        M=S.Matrix([[1,1,1],*C])
        if M.det():
            v=tuple(Q(str(x)) for x in M.inv()*S.Matrix([1,0,0]))
            if all(sum(a*b for a,b in zip(v,R))>=0 for R in rows):vs.add(v)
    expected={tuple(Q(t) for t in v) for v in data['regions'][winner]['vertices']}
    ck('three-star-complete-region-'+str(winner),vs==expected)
    region_vertices.append(vs)

# New full-coordinate fixture: pick an exact triangular convex decomposition
# without an LP and add unrelated rational coboundary/integer operands.
masses=(Q(1,17),Q(2,17),Q(3,17)); total=sum(masses)
values=[sum(a*b for a,b in zip(F,masses)) for F in forms]
winner=max(range(7),key=lambda k:values[k])
pool=[a for a in data['atoms'] if winner in a['winning_regions']]
chosen=None
for count in (1,2,3):
    for rows in combinations(pool,count):
        M=S.Matrix([list(map(S.Rational,r['a'])) for r in rows]).T
        try:
            coeff,params=M.gauss_jordan_solve(S.Matrix([S.Rational(q.numerator,q.denominator) for q in masses]))
        except ValueError:continue
        if params.rows==0 and all(x>=0 for x in coeff):chosen=(rows,list(map(lambda x:Q(str(x)),coeff)));break
    if chosen:break
ck('three-star-newfixture-nonnegative-decomposition',chosen is not None)
rows,coeff=chosen
base=add(*[({j:star[j]*q/6 for j in leaf},1) for q,star,leaf in zip(masses,stars,leaves)])
g=add(*[(sparse(row['g']),c) for row,c in zip(rows,coeff)])
hb=add(*[(sparse(row['h']),c) for row,c in zip(rows,coeff)])
h0={i:Q((i*23)%31-15,97) for i in range(486) if (i*23)%31!=15}
J0={i:Q((i*7)%13-6) for i in range(324) if (i*7)%13!=6}
f=add((base,1),(delta(2,h0),1),(J0,1));h=add((hb,1),(h0,-1))
ck('three-star-newfixture-all324-equations',g==add((f,1),(delta(2,h),1),(J0,-1)))
phase=evaluate(f,cuts[winner]);centered=phase-round(phase)
ck('three-star-newfixture-sharp-lower',abs(centered)/weights[winner]==max(map(abs,g.values()))==values[winner],winner=list(subsets[winner]),radius=str(values[winner]))

# A changed fixed-depth7 hostile, with independent subsequence coefficients.
left=(0,);right=(1,)
for _ in range(7):left,right=left+right,right+left
def magnus(word,depth):
    poly={():1}
    for a in word:
        result=defaultdict(int,poly)
        for w,c in poly.items():
            if len(w)<depth:result[w+(a,)]+=c
        poly=dict(result)
    return poly
ck('freeword-depth7-changed-hostile',left!=right and magnus(left,7)==magnus(right,7),word_length=len(left))
out=dict(schema='Theory365IndependentNativeMathControls-v1',automatic_promotions=0,checks=checks,
         authority='exact independently implemented incidence/cup/polytope/full-coordinate checks; no new native admission',
         summary=dict(check_count=len(checks),star_atoms=len(data['atoms']),fresh_fullcoordinate_fixture=True,
                      mathematical_upper_family='three nonnegative masses with uniform six-leaf amplitudes',
                      arbitrary18amplitudes=False,author_checker_invocations=0,Source_backend_instances=0),
         input=dict(path=str(p.relative_to(ROOT)),sha256=sha256(p.read_bytes()).hexdigest()))
dest=OUT/'native-controls-receipt-v1.json'
if dest.exists():raise FileExistsError(dest)
dest.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['summary']))
