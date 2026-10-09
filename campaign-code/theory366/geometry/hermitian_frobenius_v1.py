#!/usr/bin/env python3
from pathlib import Path
import hashlib,json
import sympy as S
P=Path(__file__).resolve().parent
f=Path('campaign-code/theory359/corpus/hermitian-fourfold.json')
c=Path('campaign-code/theory359/corpus/hermitian-all-plane-coordinates.json')
x=json.loads(f.read_text());y=json.loads(c.read_text())
planes=x['literal_planes'];coords=y['coordinates'];basis=x['chosen_gram_indices'];G=S.Matrix(x['integral_intersection_gram'])
square=[0,1,3,2]
key=lambda a:tuple(tuple(row)for row in a)
lookup={key(p):i for i,p in enumerate(planes)}
perm=[lookup[key([[square[a]for a in row]for row in plane])]for plane in planes]
columns=[]
for i in basis:
    v=coords[perm[i]]
    assert all(q==1 for _,q in v)
    columns.append(S.Matrix([n for n,_ in v]))
R=S.Matrix.hstack(*columns)
assert R*R==S.eye(23)
assert R.T*G*R==G
for i in range(len(planes)):
    a=S.Matrix([S.Rational(n,d)for n,d in coords[i]])
    b=S.Matrix([S.Rational(n,d)for n,d in coords[perm[i]]])
    assert R*a==b

# The existing discriminant has Smith 1^21,2,2; exact kernel mod2 labels its halves.
A=[[int(G[i,j])%2 for j in range(23)]for i in range(23)]
row=0;piv=[]
for col in range(23):
    pivot=next((r for r in range(row,23)if A[r][col]),None)
    if pivot is None:continue
    A[row],A[pivot]=A[pivot],A[row]
    for r in range(23):
        if r!=row and A[r][col]:A[r]=[a^b for a,b in zip(A[r],A[row])]
    piv.append(col);row+=1
free=[i for i in range(23)if i not in piv];assert len(free)==2
kb=[]
for col in free:
    v=[0]*23;v[col]=1
    for r,p in enumerate(piv):v[p]=A[r][col]
    kb.append(v)
classes=[kb[0],kb[1],[a^b for a,b in zip(*kb)]]
images=[]
for v in classes:
    w=[int(a)%2 for a in R*S.Matrix(v)]
    assert w in classes
    images.append(classes.index(w))
fixed=[i for i,j in enumerate(images)if i==j]
receipt={'schema':'Theory366HermitianFrobeniusExactChecks-v1','status':'PASS','automatic_promotions':0,
 'receiver':'actual smooth Hermitian cubic fourfold over F2, generators supplied over F4; arithmetic conjugation of geometric cycles',
 'necessary_input_pins':[{'path':str(z),'sha256':hashlib.sha256(z.read_bytes()).hexdigest()}for z in [f,c]],
 'plane_count':len(planes),'conjugation_permutation':perm,'fixed_plane_count':sum(i==j for i,j in enumerate(perm)),
 'matrix':[[int(a)for a in row]for row in R.tolist()],
 'invariant_rank':23-(R-S.eye(23)).rank(),'antiinvariant_rank':23-(R+S.eye(23)).rank(),
 'discriminant_half_classes':classes,'discriminant_class_permutation':images,'fixed_nonzero_discriminant_classes':fixed,
 'checks':['all891 Frobenius coordinate identities','integral involution','integral Gram isometry','exact2-dimensional discriminant action'],
 'authority':'new finite arithmetic and written literal cycle-conjugation identification; no all-cycle saturation theorem',
 'guards':['Conjugation of cycles is not untwisted l-adic Frobenius scalar; Tate twist and variance retained',
           'Galois-invariant class need not have an effective or primitive F2-defined cycle representative',
           'An index2 overlattice stable under descent must use an invariant order2 subgroup; no full geometric saturation claim',
           'Characteristic2 Hermitian receiver is distinct from singular literal329 mod2 reduction'],
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(P/'hermitian-frobenius-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:receipt[k]for k in ['status','fixed_plane_count','invariant_rank','antiinvariant_rank','discriminant_class_permutation','fixed_nonzero_discriminant_classes']}))
