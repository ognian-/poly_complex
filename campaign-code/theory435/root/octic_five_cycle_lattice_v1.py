from sage.all import ZZ, matrix, vector
from pathlib import Path
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[3]
G=matrix(ZZ,[[8,16,16,16,16],[16,320,64,0,0],[16,64,320,0,0],[16,0,0,320,64],[16,0,0,64,320]])
D,U,V=G.smith_form();assert U*G*V==D and abs(U.det())==abs(V.det())==1
s=vector(ZZ,[24,-1,-1,-1,-1]);primitive=s-vector(ZZ,[16,0,0,0,0])
assert s*G*s==3072 and primitive*G*primitive==1024 and primitive*G*vector(ZZ,[1,0,0,0,0])==0
assert G.det()==3*2**34 and G.rank()==5
out={'schema':'Theory435ActualFiveCycleLattice-v1','status':'PASS','ordered_actual_cycles':['h^2','Z_c','Z_-c','Z_ic','Z_-ic'],'Gram':[[int(x)for x in row]for row in G.rows()],'rank':5,'determinant':int(G.det()),'smith_diagonal':[int(x)for x in D.diagonal()],'smith_left':[[int(x)for x in row]for row in U.rows()],'smith_right':[[int(x)for x in row]for row in V.rows()],'S_coordinates':list(map(int,s)),'S_primitive_coordinates':list(map(int,primitive)),'S_square':3072,'S_primitive_square':1024,'authority':'Exact integral form of these five actual independent cycle classes; geometry supplied by reviewed Chow/Gram proof.','nonclaims':['Primitive saturation in H4(X,Z) unknown','All diagonal-phase translates not enumerated','No original24 basis comparison','Galois descent of individual cycles not inferred from invariant sum'],'automatic_promotions':0}
p='campaign-code/theory435/octic/geometric-gram-proof-v1.md';b=(ROOT/p).read_bytes();out['input']={'path':p,'bytes':len(b),'sha256':sha256(b).hexdigest()}
print(json.dumps(out,indent=2))
