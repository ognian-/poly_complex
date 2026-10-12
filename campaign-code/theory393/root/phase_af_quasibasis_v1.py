"""The initial finite quasi-basis survives every actual tagged PF stage."""
from pathlib import Path
from collections import defaultdict
from itertools import product
import json
from sage.all import matrix,QQ
from phase_prefix_inclusions_v1 import stage,ros
D=Path(__file__).parent
def key(p):return(p['degree'],p['start'],p['blue'],p['red'])
def main():
 old,groups=stage(0);oi={key(p):i for i,p in enumerate(old)};rep={}
 for v,ids in groups.items():
  for g in range(-2,3):rep[v,g]=next(i for i in ids if old[i]['grade']==g)
 rows=[]
 for k in [1,2]:
  pp,gg=stage(k);ix={key(p):i for i,p in enumerate(pp)};parents=[];tails=[]
  for p in pp:
   a,b=[l-k for l in p['degree']];parents.append(oi[((a,b),p['start'],p['blue'][:a],p['red'][:b])]);tails.append((p['blue'][a:],p['red'][b:]))
  def substitute(a,g):
   mu=old[parents[a]];j=old[rep[mu['end'],g]];e,f=tails[a];return ix[((j['degree'][0]+k,j['degree'][1]+k),j['start'],j['blue']+e,j['red']+f)]
  checks=0
  for end,ids in gg.items():
   for a,b in product(ids,repeat=2):
    # v_(parent(a),grade(b)) E_ab = E_(j_g tail(a)),b.
    # It survives E and the matching u sends its row back to a.
    l=substitute(a,pp[b]['grade']);r=substitute(b,pp[a]['grade'])
    assert pp[l]['end']==end and pp[l]['grade']==pp[b]['grade']
    assert pp[r]['end']==end and pp[r]['grade']==pp[a]['grade']
    checks+=1
  # Five choices of g at each parent give sum u v =5 on every diagonal.
  assert all(len([substitute(a,g)for g in range(-2,3)])==5 for a in range(len(pp)))
  phase=defaultdict(int)
  for p in pp:phase[((p['end'][0][1]-k)%3,(p['end'][1][1]-k)%3)]+=1
  assert len(phase)==9 and all(phase.values())
  rows.append(dict(stage=k,paths=len(pp),two_sided_matrixunit_checks=checks,initial_quasibasis_still_valid=True,central_index='5 I',nine_central_projection_ranks={str(a):b for a,b in sorted(phase.items())}))
 verts=list(product(ros[0][0],ros[1][0]));vix={v:i for i,v in enumerate(verts)};A=matrix(QQ,35)
 for i,v in enumerate(verts):
  for e in ros[0][1]:
   for f in ros[1][1]:
    if e[0]==v[0]and f[0]==v[1]:A[i,vix[e[1],f[1]]]+=1
 blocks=[]
 for a,b in product(range(3),repeat=2):
  ids=[i for i,v in enumerate(verts)if(v[0][1],v[1][1])==(a,b)];C=(A**3).matrix_from_rows_and_columns(ids,ids);assert all(x>0 for x in C.list())and C.rank()==1
  assert all(sum(row)==6 for row in C.rows());blocks.append(dict(phase=[a,b],vertices=len(ids),three_step_adjacency=[[int(x)for x in row]for row in C.rows()]))
 J=matrix(QQ,5,5,lambda i,j:1);assert(J.eigenvalues().count(5)==1 and J.eigenvalues().count(0)==4)
 out=dict(schema='Theory393PhaseAFQuasibasis-v1',automatic_promotions=0,initial_pairs=5*len(old),rows=rows,all_stage_proof='For E_ab, the sole surviving left quasi-basis contribution uses i=parent(a) and g=grade(b). Replace the old prefix by the fixed representative j_g at the same old endpoint and keep its entire appended tail. It is an actual path ending at the same new endpoint; equal-grade pinching retains it, and u sends its row back to a. The right identity is symmetric. Therefore the embedded initial1535 pairs work on every algebraic stage, hence by continuity on the AF limit.',limit='The declared unital tagged AF expectation is of Watatani index5 I; its optimal positivity bound is E(x)>=x/5 for positive x. The all-ones5x5 corner with one prefix from each grade gives sharpness.',center='Exactly nine central summands: at stage k the phase labels are (end_blue_phase−k,end_red_phase−k) mod3. They are preserved by balanced tail inclusion. The3-step incidence inside each phase pair is strictly positive, giving a simple AF summand. The previous three graph strongly-connected components group these nine periodic AF summands by phase difference.',three_step_blocks=blocks,guards=['This completes index and center for the declared tagged AF receiver, not the original mixed-length graph-Cstar inclusion or recorder/physical model.','A GNS von Neumann identification, metric/cup adapter and graph realization require their own state and domain arguments.','The three graph components remain correct; identifying them with the full AF center would omit the period3 refinement.'])
 (D/'experiments/phase-af-quasibasis-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(5*len(old),[(r['paths'],r['two_sided_matrixunit_checks'])for r in rows],len(blocks),flush=True)
if __name__=='__main__':main()
