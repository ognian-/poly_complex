"""Invariant PF state rules out source amenability even phasewise; exact free-tree controls."""
from fractions import Fraction as Q
from pathlib import Path
import json
D=Path(__file__).parent
S=(1,-1,2,-2)
def mul(s,w):return w[1:]if w and w[0]==-s else(s,)+w
rows=[]
for radius in range(5):
 ball={()};level={()}
 for k in range(radius):level={mul(s,w)for w in level for s in S};ball|=level
 mu={w:Q(1,len(ball))for w in ball};norm=[]
 for s in S:
  sm={mul(s,w):v for w,v in mu.items()};norm.append(sum(abs(sm.get(w,0)-mu.get(w,0))for w in set(mu)|set(sm)))
 assert sum(norm)>=4 and max(norm)>=1
 rows.append(dict(radius=radius,vertices=len(ball),generator_defects=[str(x)for x in norm],sum_defects=str(sum(norm))))
out=dict(schema='Theory421AFInvariantStateObstruction-v1',status='PASS',receiver='Original unital tagged AF algebra or any original phase corner equipped with its normalized invariant PF state',source='2610.01460, Amenable_AF.tex lines180..230',new_result='No F2 action that preserves the specified PF state can be amenable in the source C*-dynamical sense, even if each central phase is fixed. This strengthens the prior central-transitivity obstruction.',proof=['An invariant state phi:A->C is an equivariant ucp map. Its reduced-crossed-product map E(sum a_g u_g)=sum phi(a_g) lambda_g is ucp and fixes the copy of C*_r(F2), hence is a conditional expectation.','A is nuclear (AF). Amenability of the action implies A crossed_r F2 is nuclear. Nuclearity passes through a conditional expectation onto C*_r(F2), which would make F2 amenable.','Equivalently integrated approximate amenability witnesses with the invariant state would give Reiter probabilities on F2. The free4regular tree forbids those: for each nonempty finite vertex set A, boundary_edges(A)>=2|A|+2; layer cake gives sum_s ||s mu-mu||1>=4 for every finitely supported probability mu.'],exact_changed_controls=rows,scope_guard='Amenability has its source AD/nuclear crossed-product meaning. This does not exclude arbitrary group actions, non-state-preserving amenable actions, nonunital changed receivers, or weaker unrelated notions. An action on an original invariant phase corner retains a normalized invariant PF state and meets the same obstruction.',remaining='Construct a declared changed-state/noninvariant receiver with explicit original comparison, or a different source-action target; original graph embedding, full source action, cable and physical clock maps remain.',automatic_promotions=0,native_composable=False)
(D/'af-invariant-state-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS phasewise invariant-state F2 amenability obstruction')
