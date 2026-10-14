"""Changed labelled AF segment orders, exact balance and coarse gauge square."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
p=ROOT/'campaign-code/theory403/root-cantor/af-intertwining-v1.json';af=json.loads(p.read_text())
orders=[]
for eps in product([1,-1],repeat=3):
 sigma=[[s,(s+eps[s])%3,(s+2*eps[s])%3] for s in range(3)]
 counts=[[sum(sigma[s][c]==j for s in range(3)) for j in range(3)] for c in range(3)]
 orders.append({'orientation_signs':list(eps),'row_permutations':sigma,'segment_target_counts':counts,'balanced':all(v==1 for row in counts for v in row)})
assert sum(o['balanced'] for o in orders)==2
checks=[]
for depth in [1,2,3]:
 old,new=af['stages'][depth-1:depth+1];d=old['cylinders'];dn=new['cylinders'];M=new['connecting_multiplicities']
 rn=[[b-a for a,b in row] for row in new['diagonal_projection_intervals']]
 for eps in [-1,1]:
  rank=0
  for q in range(d):
   for parent in range(d):
    sizes=rn[3*q][3*parent:3*parent+3]
    # Reflection exchanges the two equal low-rank segments; the high
    # segment0 still lands at child s in target block3q+s.
    for s in range(3):
     for c in range(3):
      assert rn[3*q+s][3*parent+(s+eps*c)%3]==sizes[c];rank+=1
  coeffs=[]
  for i in range(d):
   coeff=Q(d*old['matrix_size']*sum(M[3*q][i] for q in range(d)),dn*new['matrix_size'])
   assert coeff==Q(1,3);coeffs.append(str(coeff))
  checks.append({'transition':depth,'orientation':eps,'rank_checks':rank,'all_old_block_conditional_coefficients':coeffs,'unchanged_scalar_square':'E_old(p_(3parent+c))=p_parent/3','coarse_gauge':'iota(U_old)=sum_(parent,c) exp(i theta_parent)p_(3parent+c); conjugations intertwine exactly'})
out={'schema':'Theory409ActualAFChangedOrderClassification-v1','automatic_promotions':0,'input':{'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()},'normalized_segment_order_classification':orders,'actual_changed_stage_checks':checks,'new_result':'Within the rank-preserving normalized three-segment ansatz sigma_s(0)=s, exactly the two common orientations(+,+,+) and(-,-,-) give the balanced full-matrix conditional square. Mixed orientations preserve target ranks but fail column balance; an individual source position then has target count0 or2 instead of1. The reverse orientation is a changed valid embedding on the actual stored stages.','all_stage_argument':'At every symbolic stage rows3q+s of the multiplicity matrix agree and the two low ranks coincide. Both Latin orientations therefore work stagewise on the actual407 recurrence. They give compatible full AF conditional expectations and the same declared spectral hierarchy; source/geometric time is not recalibrated.','coarse_gauge_extension':'For any phases on old parent cylinders, the exact cylinder-sum identity intertwines their inner conjugations. Iterating a fixed base-four phase vector gives a compatible trace-preserving torus action on the AF limit. It is an inner coarse gauge action; the full source graph-relative gauge action has not been identified.','hostile':'The signs(1,1,-1) satisfy each row permutation and high-rank destination but yield source-segment counts[1,2,0] in one column. Rank/dimension checks alone cannot certify an expectation square.','guards':['This classifies the normalized segment ansatz, not every possible permutation or unitary embedding.','The original403 canonical embedding failure remains historical input; the new reverse family does not repair it retrospectively.','Original binary quarter metric, Psi(16^n) full-trace divergence, physical clock, original sourceF2 action and full875-start/four-colour graph maps remain distinct.','The inner coarse gauge is not Chambers graph/Cuntz relations or free/minimal amenability.'],'native_composable':False}
(D/'af-order-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS eight normalized orders classified and reverse actual embeddings at3 stages')
