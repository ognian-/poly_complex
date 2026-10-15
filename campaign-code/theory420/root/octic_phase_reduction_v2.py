"""Actual diagonal automorphism reduces the eight Gram candidates to four."""
from sage.all import QQ,matrix
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
raw=json.loads((D/'octic-gram-marking-output-v1.json').read_text())
# Pullback rho_q:x2 -> zeta8*x2 takes A->B, B->-A,
# C->D, D->-C. Columns express images in ordered A,B,C,D.
R=matrix(QQ,[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
V=matrix(QQ,[[1,0],[0,1],[1,1],[-1,1]])
J=matrix(QQ,[[0,-1],[1,0]])
assert R*V==V*J
def coeff(j,a,b):return [1,0,-1,0][(a+b-j)%4]
for j in [0,1]:
 for a in range(8):
  for b in range(8):
   assert coeff(j,(a-1)%8,b)==(coeff(1,a,b) if j==0 else -coeff(0,a,b))
kept=[]
for row in raw['finite_marking_candidates']:
 M=matrix(QQ,row['comparison'])
 if J*M==M*J:
  epsilon=M[0,0]/8;eta=M[1,0]/8
  assert M.inverse()==matrix(QQ,[[epsilon,eta],[-eta,epsilon]])/16
  kept.append(row)
assert len(kept)==4
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(D.parents[2])),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory420OcticMarkedPhaseReduction-v2',status='EXACT-ACTUAL-AUTOMORPHISM-PHASE-REDUCTION',automatic_promotions=0,
 inputs=[pin(Path(__file__)),pin(D/'octic-gram-marking-output-v1.json'),pin(D/'octic-phase-reduction-output-v1.json')],
 actual_action='rho_q:x2->zeta8*x2 lifts to C->zeta8*C on T; pullback sends D0->D1,D1->-D0 and v0->v1,v1->-v0.',
 comparison_form='M=8[[epsilon,-eta],[eta,epsilon]], epsilon,eta in{+1,-1}',
 finite_marking_candidates=kept,candidate_count=4,
 remaining_pairings='(C0,A)=256 epsilon and (C0,B)=256 eta; two exact signs select the retained marking.',
 target_formula='v0=(epsilon*C0-eta*C1)/16; v1=(eta*C0+epsilon*C1)/16',
 guard='No choice of epsilon or eta is inferred from dimension, positivity of a Hodge norm, or an unrelated branch. Original cycles and pullback conventions are retained.')
(D/'octic-phase-reduction-output-v2.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=out['status'],candidates=4)))
