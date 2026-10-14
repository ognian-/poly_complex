from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent
p=json.load(open('campaign-code/theory402/root/positive-retained-work2-output-v1.json'))
z=json.load(gzip.open('campaign-code/theory404/integral-history/graded-work2-v1.json.gz','rt'))
def mat(v):return matrix(QQ,*v['shape'],{(i,j):QQ(a)for i,j,a in v['entries']})
B=mat(z['d0']);d1=mat(z['d1']);d2=mat(z['d2']);W=mat(z['degree1_metric']);L=B.T*W*B;J=matrix(QQ,81,81,lambda i,j:QQ(1)/81);Li=(L+J).inverse()-J;H=Li*B.T*W;P=B*H;assert H*B==identity_matrix(QQ,81)-J and P*P==P
ones=matrix(QQ,z['primitives']).T;perm=mat(z['dual_edge_signed_permutation']);ones=perm*ones;assert d1*ones==0
rows=[]
for q,r in enumerate(p['changed_metrics']):
 E=matrix.zero(QQ,81)
 for g in r['partition']:
  for i in g:
   for j in g:E[i,j]=QQ(1)/len(g)
 A=B*E*H+identity_matrix(QQ,324)-P
 assert A*A==A and A*B==B*E and d1*A==d1
 F=(E-identity_matrix(QQ,81))*H*ones;assert A*ones-ones==B*F
 defect=W*A-A.T*W;assert defect!=0
 # Positive metric by an explicit injective sum-of-squares factorization.
 R=identity_matrix(QQ,324)-A;Wnew=A.T*W*A+R.T*W*R;assert Wnew*A==A.T*Wnew
 den=lcm(a.denominator()for a in A.list());assert den>1
 rows.append({'partition':r['partition'],'E0':[[str(a)for a in row]for row in E.rows()], 'E1_denominator':str(den),'E1_is_idempotent':True,'d1_E1_equals_d1':True,'cup_cohomology_identity':'E1 on four integral cut classes differs by the displayed rational coboundaries; all six cup classes fixed in H2(Q).','four_exact_primitive_corrections':[[str(a)for a in row]for row in F.rows()],'original_metric_skew_defect_HS2':str(sum(a*a for a in defect.list())),'changed_metric_nontrivial':Wnew!=W,'integral_guard':'This rational projector has nonunit denominators; no integral lattice endomorphism or positive cochain action is inferred.'})
enc=lambda A:{'shape':list(A.dimensions()),'entries':[[int(i),int(j),str(v)]for(i,j),v in sorted(A.dict().items())]}
out={'schema':'Theory405ActualNonorthogonalGradedDPPProjection-v1','formula':{'H':'L81^+ d0^t W','E1':'d0 E0 H + I - d0 H','E2':'I486','E3':'I324','metric':'Wprime=E1^t W E1+(I-E1)^t W(I-E1)'},'shared_H':enc(H),'four_rows':rows,'proof':'H d0=I-J and E0 preserves constants. Thus E1 d0=d0 E0, E1²=E1, d1E1=d1. It is chain homotopic to identity through (E0-I)H on the exact component, hence induces identity on positive-degree cohomology and preserves the six cup classes there. Positivity of Wprime follows since E1v and(I-E1)v cannot both vanish.','guard':'Cohomology cup equality over Q is not pointwise multiplicativity, original-W selfadjointness, integral/natural/physical or native realization. E0 does not act identically on H0 cochains, only on H0 cohomology.','automatic_promotions':0}
(D/'chain-projection-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('PASS four rational nonorthogonal chain projectors, six rational cups, changed positive metrics')
