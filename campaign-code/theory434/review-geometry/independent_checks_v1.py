from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2]
p=R/'campaign-code/theory433/root/branch_nielsen_v1.py';s=p.read_text();n={'__file__':str(p)};exec(s[:s.index('assert len(G)')],n)
G,mul,inv,one,conj,cl,generate=[n[k] for k in ['G','mul','inv','one','conj','cl','generate']]
classes=[cl(n[k]) for k in ['a0','b0','c0','d0']]
from itertools import product
valid=[]
for a,b,c in product(*classes[:3]):
 d=inv[mul(mul(a,b),c)]
 if d in classes[3] and len(generate((a,b,c)))==144:valid.append((a,b,c,d))
def canon(t):return min(tuple(conj(g,a) for a in t) for g in G)
reps=sorted(set(map(canon,valid)));idx={t:i for i,t in enumerate(reps)}
def square(t,i):
 a,b=t[i:i+2];ab=mul(a,b)
 # square acts by simultaneous conjugation by a*b on this pair
 return t[:i]+(conj(ab,a),conj(ab,b))+t[i+2:]
perms=[[idx[canon(square(t,i))] for t in reps] for i in range(3)]
seen={0};pending=[0]
while pending:
 j=pending.pop()
 for perm in perms:
  k=perm[j]
  if k not in seen:seen.add(k);pending.append(k)
assert len(valid)==72 and len(reps)==6 and len(seen)==6
T=PolynomialRing(QQ,'u,v,w');u,v,w=T.gens();M=T.ideal(u,v*w,v**4,w**4);Q=T.ideal(u,v*w,v**4+w**4)
assert M.vector_space_dimension()==7 and Q.vector_space_dimension()==8
assert (v**4)**2-(v**4+w**4)*v**4+(v*w)**4==0
# Torus calibration of the exact prefix-cup recipe on boundary a b a^-1 b^-1.
vectors=[vector(ZZ,[1,0]),vector(ZZ,[0,1]),vector(ZZ,[-1,0]),vector(ZZ,[0,-1])]
C=zero_matrix(ZZ,2);pref=zero_vector(ZZ,2)
for z in vectors:C+=pref.column()*z.row();pref+=z
C+=identity_matrix(ZZ,2) # reversed-edge AW correction on a^-1,b^-1
assert C==matrix(ZZ,[[0,1],[-1,0]])
assert -C.inverse()==C
# independently check retained large matrices and variance without changing their artifact
p=R/'campaign-code/theory434/integral-history/conditional-intersection-output-v1.json';j=json.loads(p.read_text());cup=matrix(ZZ,j['cup_form']);J=matrix(ZZ,j['homology_intersection_form'])
assert cup.T==-cup and cup.det()==1 and J==cup.inverse()
out={'authority':'independent exact checks and mathematical review; advisory only','automatic_promotions':0,'nielsen':{'literal_tuples':len(valid),'inner_classes':len(reps),'independent_square_permutations':perms,'orbit_size':len(seen)},'octic':{'normal_colength':7,'parameter_reduction_length':8,'integral_equation_verified':True},'orientation':{'torus_prefix_cup':list(map(list,C)),'standard_homology_intersection':list(map(list,C)),'retained_J_equals_Q_inverse':True,'correction_required':'Under standard oriented crossing convention J=-Q^-1. Current J has opposite sign. Calibrate fundamental sphere face orientation separately to complex orientation.'},'pins':{str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest()}}
(D/'independent-checks-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('PASS independent Nielsen72/6/transitive, normal lengths7/8; orientation correction confirmed')
