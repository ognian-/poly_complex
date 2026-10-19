"""Original4 periods via finite Fourier projection of actual integral orbit periods.
This avoids the old residue/Gamma coefficient evaluator under review.
"""
from pathlib import Path
from sage.all import QQ,ZZ,CyclotomicField,matrix,vector
import json
P=Path(__file__).resolve().parent;R=P.parents[2]
f=json.loads((P/'full-pham-output-v2.json').read_text());g=json.loads((P/'galois-marking-output-v1.json').read_text());m=json.loads((P/'marked-preimages-v1.json').read_text());moving=json.loads((R/'campaign-code/theory438/moving/plane-period-output-v1.json').read_text())
K=CyclotomicField(8,'z');z=K.gen();chars=f['characters'];phases=f['Pham_phases'];keep=g['retained_source_character_indices'];B=matrix(QQ,f['integral_basis_Pham_period_matrix']);Pre=matrix(ZZ,m['Aoki_coordinate_rows']);PB=Pre*B
key=lambda a:tuple(sum(u*v for u,v in zip(alpha[1:],a))%8 for alpha in chars)
keys=[key(a)for a in phases];index={k:j for j,k in enumerate(keys)}
weights=[sum(z**(-k[t])for t in keep)/128 for k in keys]
assert sum(weights)==0
for j in range(36):assert sum(weight*z**k[j]for weight,k in zip(weights,keys))==int(j in keep)
columns=[]
for phase in moving['Pham_phases']:
 a=list(phase);a[0],a[2]=a[2],a[0] # sigma_* Phi_a = -Phi_swap(a)
 ka=key(a);col=[]
 for row in range(4):
  total=-sum(weight*PB[row,index[tuple((u+v)%8 for u,v in zip(ka,k))]]for weight,k in zip(weights,keys))
  col.append(QQ(total))
 columns.append(col)
Actual=matrix(QQ,columns).transpose().augment(matrix(QQ,4,1))
Expected=matrix(QQ,moving['old_ABCD_periods']);assert Actual==Expected
# The opposite orientation negates nonzero periods but preserves Gram squares.
assert Actual!=-Actual and Actual*Actual.transpose()==(-Actual)*(-Actual).transpose()
V=matrix(QQ,[[1,0,1,-1],[0,1,1,1]])
assert V*Actual==matrix(QQ,moving['V1_periods'])
rows=lambda A:[[str(q)for q in row]for row in A.rows()]
out={'schema':'Theory438IndependentMarkedPeriodComparison-v1','status':'PASS','automatic_promotions':0,'method':'Rational Fourier idempotent on128 actual integral orbit periods and signed permutation of actual Pham chains; no old Gamma/coefficient evaluator imported.','projection_group_order':128,'Pham_permutation_sign':-1,'original4_periods':rows(Actual),'V1_periods':rows(V*Actual),'matches_moving_adapter':True,'wrong_orientation_negates_nonzero_marking':True,'independence_boundary':'Shares the source-adapted full36 period theorem; independently reconstructs the old4 projector normalization and sign from integral periods.'}
(P/'marked-period-independent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent original4/V1 finite-Fourier period normalization and sign')
