"""Independent intermediate face/cup and Prym checks; no producer imports."""
from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;R=D.parents[2]
read=lambda p:json.loads((R/p).read_text())
raw=json.loads(gzip.decompress((R/'campaign-code/theory419/root/marking/ns-cellular-prym-matrices-v1.json.gz').read_bytes()))
tower=json.loads(gzip.decompress((R/'campaign-code/theory419/root/marking/ns-prym-tower-matrices-v1.json.gz').read_bytes()))
part=read('campaign-code/theory418/review-continuity-independent/cover-mean-detail-output-v1.json')['partitions']
by={r['center']:r['anti_conic_permutation'] for r in read('campaign-code/theory416/root/marking/anti-monodromy-certificate-v7.json')['results']}; pairs=list(map(tuple,raw['ordered_pairs']));ix={p:i for i,p in enumerate(pairs)}
gs=[[ix[by[c][a],by[c][b]] for a,b in pairs] for c in [-1,0,1]]
models=[];records=[]
for j,P in enumerate(part):
 labels=P['block_by_label']; reps=[min(b) for b in P['blocks']]; n=len(reps); g=[[labels[f[v]] for v in reps] for f in gs]
 inv=[[p.index(v) for v in range(n)] for p in g]
 # Derive boundary successor directly from the alternating local cyclic order.
 def succ(d):
  e,sgn=divmod(d,2); k,v=divmod(e,n)
  return 2*(((k+1)%3)*n+g[k][v]) if sgn==0 else 2*(k*n+inv[k][v])+1
 todo=set(range(6*n)); faces=[]
 while todo:
  first=min(todo); f=[];v=first
  while v not in f:f.append(v);todo.remove(v);v=succ(v)
  assert v==first;faces.append(f)
 # Positive darts reverse at g_k(v), then turn to the next positive generator.
 # Negative darts reverse at v, then turn to the inverse-k negative dart.
 B=matrix(QQ,3*n,len(faces))
 for i,f in enumerate(faces):
  for d in f:B[d//2,i]+=1 if d%2==0 else -1
 # Stored basis is reused only as named requested basis, not as a pairing oracle.
 art=tower[0]; H=matrix(QQ,art['target_H1_cycles']) if j==0 else matrix(QQ,tower[j-1]['source_H1_cycles']); J=matrix(QQ,art['target_intersection']) if j==0 else matrix(QQ,tower[j-1]['source_intersection'])
 b=H.nrows();A=H.stack(B.transpose());inds=A.transpose().pivots();Ai=A.matrix_from_rows(inds);rhs=identity_matrix(QQ,b).stack(matrix(QQ,len(faces),b)).matrix_from_rows(inds);piv=Ai.pivots();T=Ai.matrix_from_columns(piv).solve_right(rhs);C=matrix(QQ,3*n,b)
 for i,k in enumerate(piv):C[k]=T[i]
 assert H*C==1 and B.transpose()*C==0
 cup=matrix(QQ,b,b)
 for f in faces:
  es=matrix(QQ,[(1 if d%2==0 else -1)*C[d//2] for d in f]);pot=[];q=vector(QQ,b)
  for a in es.rows():pot.append(q+a/2);q+=a
  assert q==0;cup-=es.transpose()*matrix(QQ,pot)
 assert cup==J.inverse() and abs(J.det())==1
 models.append(dict(n=n,g=g,B=B,H=H,J=J,labels=labels,reps=reps,genus=b//2))
 records.append(dict(subgroup_order=144//n,cells=[n,3*n,len(faces)],genus=b//2,face_cone_pairing_verified=True))
 print('verified quotient',j,records[-1],flush=True)
edges=[]
for k,art in enumerate(tower):
 B=models[k];C=models[k+1];q=[B['labels'][v] for v in C['reps']];fib=[[v for v,w in enumerate(q) if w==j] for j in range(B['n'])];lifts=[min(f) for f in fib]
 eta=vector(GF(2),[int(C['g'][j][lifts[v]]!=lifts[B['g'][j][v]]) for j in range(3) for v in range(B['n'])]);bad=sum(bool(v) for v in eta*matrix(GF(2),B['B']))
 F=matrix(ZZ,art['push']);K=F.right_kernel_matrix();P=K*matrix(ZZ,art['source_intersection'])*K.transpose();type_=[int(v) for v in P.elementary_divisors()[::2]]
 br=2*C['genus']-4*B['genus']+2;expected=([1]*(br//2-1)+[2]*B['genus']) if br else [2]*(B['genus']-1)
 assert type_==expected and bad==br
 edges.append(dict(genera=[C['genus'],B['genus']],branch_degree=br,ramified_edge_cochain_obstruction_count=bad,induced_type=type_))
(D/'independent-tower-output-v1.json').write_text(json.dumps(dict(schema='Theory419IndependentNSPrymTower-v1',status='PASS',automatic_promotions=0,quotients=records,maps=edges,method='Independent quotient faces and face-cone cup products, integral push-kernel Smith forms, and ramification versus compact-cochain comparison.'),indent=2)+'\n')
