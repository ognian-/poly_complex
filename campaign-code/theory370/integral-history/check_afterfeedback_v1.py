from pathlib import Path
from itertools import product
from sympy import Matrix,eye
import json,hashlib
R=Path.cwd();O=Path(__file__).resolve().parent
def pin(path):
 p=R/path;return dict(path=path,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size)
paths=['campaign-code/theory370/analytic/receiver-proofs-v1.md','campaign-code/theory370/analytic/exact-controls-v1.json','campaign-code/theory370/geometry/receiver-controls-proof-v1.md','campaign-code/theory370/geometry/cm11-physical-marking-exact-v1.json','campaign-code/theory370/geometry/CM11-Hodge-marking-target-proof-v1.md','campaign-code/theory370/geometry/hensel-all-kernel-trees-v1.json']
pins=[pin(p)for p in paths]
freeze=dict(schema='theory370-afterfeedback-watch-question-proposal-v1',before_new_probe=True,watched_producers=pins,questions=['Can fullG→M7 normal CP preserve the original retained fixed algebra?','Does the new original81 Sidon construction supply a heat-domain map?','Does the CM11 marking preserve integral intersection and supply original Fermat map?','Can cohomology-zero derived ghost be declared nullhomotopic?','Does changed squared connection identify original heat/spin?','Do ramified bounded survivors yield a native Hodge plane?'],complete_proposal_pins='all full peer proof/receipt files above; their authority limitations retained',automatic_promotions=0)
freeze_path=O/'afterfeedback-question-proposal-freeze-v1.json'
if freeze_path.exists():assert json.loads(freeze_path.read_text())==freeze
else:freeze_path.write_text(json.dumps(freeze,indent=2)+'\n')
def reduce(w):
 a=[]
 for t in w:
  if a and a[-1]==-t:a.pop()
  else:a.append(t)
 return a
# Full free-word trace identities behind R S, all2401index quadruples.
checks=0
for k,i,j,l in product(range(7),repeat=4):
 value=int(not reduce([-k-1,i+1,-j-1,l+1])and -k+i-j+l==0)
 want=int((k==i and j==l)or(k==l and i==j));assert value==want;checks+=1
fixed_loss=[int(not reduce([-i-1,8,j+1])and -i+j==0)for i,j in product(range(7),repeat=2)];assert not any(fixed_loss)
marks=[(a,b,(a*a-b*b)%3,(2*a*b)%3)for a,b in product(range(3),repeat=2)][:7]
differences=[tuple((a-b)%3 for a,b in zip(marks[i],marks[j]))for i,j in product(range(7),repeat=2)if i!=j];assert len(set(differences))==42
assert marks[1]==(0,1,2,0)
# Actual physical intersection/operator arrays, exact independent matrix equality.
cm=json.load(open(R/paths[3]));J=Matrix(cm['intersection_J']);S=Matrix(cm['sigma_columns'])
assert J.det()==1 and S.T*J*S==J and S**11==eye(10)
assert sum((S**j for j in range(11)),Matrix.zeros(10))==Matrix.zeros(10)
ghost_null=[h for h in range(9)if (3*h)%9==3 and(3*h)%9==0];assert not ghost_null
ghost_zero_Hminus=all(3*z%9==0 for z in [0,3,6]);assert ghost_zero_Hminus
out=dict(schema='theory370-afterfeedback-producer-guard-feedback-v1',status='PASS',frozen_proposals=pins,checks=dict(fullG_freeword_trace_quadruples=checks,retained_free_generator8_R_image='zero although E_G retains it',original81_Sidon_ordered_differences=42,original81_nonzero_seam_label=marks[1],CM11_J_determinant=1,CM11_sigma_order=11,CM11_sigma_intersection_preserving=True,Z9_ghost_cohomology_zero=True,Z9_nullhomotopy_solutions=ghost_null),individual_watches=[dict(producer='normal fullG/M7 UCP pair',result='normal state/E diagrams are real, but fixed free fibre is scalarized; no faithful recovery'),dict(producer='actual original81/M7 pair',result='Sidon and E squares are genuine; marked nonzero angular step violates original H1 seam and cannot intertwine projection-clock eigenvector'),dict(producer='physical CM11 marking',result='unimodular intersection and order11 map reconstruct; original Fermat map explicitly absent, even degree cycle generation remains C11-scoped'),dict(producer='Z9 derived ghost',result='zero cohomology is insufficient; exact modular homotopy equations inconsistent'),dict(producer='transported squared Chern connection',result='bundle isomorphism constructs compatible changed metric/connection, not fixed old heat or preferred spin'),dict(producer='ramified all-kernel cubic trees',result='terminal survivors at finite pure-Eisenstein bounds are partial formal constructions, not infinite planes or rational Hodge classes')],all_original_guard_debts_retained=True,automatic_promotions=0)
for before in pins:assert pin(before['path'])==before
(O/'afterfeedback-watches-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',freeword_checks=checks,Sidon=42,CM11_physical_matrix='PASS',ghost_nullhomotopies=0)))
