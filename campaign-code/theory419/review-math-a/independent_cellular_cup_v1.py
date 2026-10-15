"""Independent face-cone simplicial cup check, not the producer vertex formula."""
from sage.all import *
from pathlib import Path
import json,gzip,time,hashlib
D=Path(__file__).parent; R=D.parents[2]; start=time.time()
p=R/'campaign-code/theory419/root/marking/ns-cellular-prym-matrices-v1.json.gz'
r=json.loads(gzip.decompress(p.read_bytes())); out={}
for name in ['cover','quotient']:
 a=r[name]; H=matrix(QQ,a['H1_cycles']); B=matrix(QQ,a['D2']); J=matrix(QQ,a['intersection']); n=H.ncols(); b=H.nrows()
 # Choose cochains dual to the saved cycles and vanishing on all face relations.
 A=H.stack(B.transpose()); inds=A.transpose().pivots(); Ai=A.matrix_from_rows(inds)
 rhs=identity_matrix(QQ,b).stack(matrix(QQ,B.ncols(),b)).matrix_from_rows(inds)
 piv=Ai.pivots(); T=Ai.matrix_from_columns(piv).solve_right(rhs)
 C=matrix(QQ,n,b)
 for i,j in enumerate(piv): C[j]=T[i]
 assert H*C==1 and B.transpose()*C==0
 # Cone each oriented face to a center after midpoint subdivision. A sorted
 # simplicial triangle contributes c(v,mid)*d(mid,center); opposite endpoint
 # has opposite orientation. Their sum is -c(edge)*(potential_before+d(edge)/2).
 cup=matrix(QQ,b,b)
 for f in a['faces']:
  es=matrix(QQ,[(1 if d%2==0 else -1)*C[d//2] for d in f]); potentials=[]; q=vector(QQ,b)
  for row in es.rows(): potentials.append(q+row/2); q+=row
  assert q==0
  cup-=es.transpose()*matrix(QQ,potentials)
 assert cup.is_skew_symmetric()
 # PD convention for oriented homology cycles has dual cohomology cup -J^-1.
 sign=1 if cup==J.inverse() else -1 if cup==-J.inverse() else 0
 assert sign
 assert all(c in ZZ for c in cup.list()) and abs(cup.det())==1
 out[name]=dict(H1_rank=b,graph_chain_rank=n,closed_cochain_constraint_rank=A.rank(),independent_cup_equals_saved_inverse_sign=sign,integral=True,unimodular=True,face_cone_triangles=2*sum(map(len,a['faces'])))
 print(name,out[name],flush=True)
# Independently reconstruct the double-cover cocycle from actual vertex orbits,
# D1 endpoints and central action, and compare its stored homology functional.
Q=r['quotient']; C0=r['cover']; zs=r['central_involution']; orbs=r['quotient_vertex_orbits']; reps=[min(x) for x in orbs]
q={v:i for i,o in enumerate(orbs) for v in o}; d1=matrix(ZZ,C0['D1']); md1=matrix(ZZ,Q['D1']); eta=[]
for k in range(3):
 for i,v in enumerate(reps):
  col=d1.column(k*144+v); dest=next(j for j,x in enumerate(col) if x==1)
  target=q[dest]; eta.append(int(dest!=reps[target]))
e=vector(GF(2),eta); assert e==vector(GF(2),r['eta_edges']); assert e*matrix(GF(2),Q['D2'])==0
h=matrix(GF(2),Q['H1_cycles'])*e; assert h==vector(GF(2),r['eta_H1']) and h!=0
Z=matrix(ZZ,r['central_H1']); F=matrix(ZZ,r['push_H1']); L=(Z+identity_matrix(ZZ,98)).right_kernel_matrix(); J=matrix(ZZ,C0['intersection']); P=L*J*L.transpose()
assert P.elementary_divisors()==[2]*48 and F*L.transpose()==0
assert F.elementary_divisors()==[1]*49+[2] and h*matrix(GF(2),F)==0
out['Prym']=dict(anti_rank=48,induced_type=[2]*24,push_index=2,embedded_character_reconstructed=True)
out.update(schema='Theory419IndependentFaceConeCup-v1',status='PASS-INDEPENDENT-COMPUTATION',automatic_promotions=0,input_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),seconds=time.time()-start,authority='Actual combinatorial surface and source-pinned geometric cover identification remain written mathematical inputs; no period marking is inferred.')
(D/'independent-cellular-cup-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
