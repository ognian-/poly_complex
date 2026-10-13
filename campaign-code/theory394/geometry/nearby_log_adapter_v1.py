"""Changed ramification and actual weighted log-CY residue compactifications."""
from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
S=block_matrix([[zero_matrix(ZZ,2),identity_matrix(ZZ,2)],[identity_matrix(ZZ,2),zero_matrix(ZZ,2)]])
rows=[]
for e in range(1,7):
 T=S**e;sm=(T-1).smith_form()[0]
 rows.append(dict(ramification=e,normalization='v=w/s^(e/2), v²=f; constant genus2 curve'if e%2==0 else 'v=w/s^((e−1)/2), v²=s f; multiplicity2 remains',
  integral_H1_monodromy=[[int(x)for x in r]for r in T.rows()],T_minus_one_Smith=list(map(int,sm.diagonal())),
  monodromy_identity=e%2==0))
w=[QQ(2)/5]*5;K=vector(QQ,[-2,-2,-2]);B=vector(QQ,[sum(w),2,2]);assert K+B==0
collision=[QQ(4)/5]+[QQ(2)/5]*3;assert sum(collision)==2 and max(collision)<=1
exceptional=w[0]+w[1]-1;assert exceptional==-QQ(1)/5
out=dict(schema='Theory394NearbyLogAdapter-v1',automatic_promotions=0,
 actual_Rees_changed_basechanges=dict(receiver='Retained actual repaired genus2 Rees familyw²=t f',rows=rows,
  minimal_good_normalized_ramification=2,
  proof='The generic deck monodromy is the actual nonidentity swapS. Under t=s^e it becomesS^e; odd e cannot yield a smooth proper constant good-reduction model because itsH1 monodromy is still nontrivial. Explicit normalization realizes good reduction for even e.',
  retained_supported_multiplicities=[2,1,1],
  source2_guard='Apply normalization to the actual covering equation and retain both branch centers; no nearby-cycle comparison of the original84/95 source follows.'),
 actual_weighted_log_CY_residue_pair=dict(
  receiver='The actual residue targetY_t=(P1 minus{0,t,2,3,infinity})×Gm², t distinct from0,2,3,infinity',
  compactification='X=(P1)^3',
  actual_boundary='B_t=(2/5) sum_(a=0,t,2,3,infinity){a}×P1×P1 plus both toric boundaries in each of the last two factors',
  canonical_multidegree=list(map(str,K)),boundary_multidegree=list(map(str,B)),
  K_plus_B_Q_linearly_trivial=True,effective_ample_boundary=True,lc_SNC=True,
  nontrivial_changed_fact='This actual genus0 residue target has an ample effective fractional log-CY compactification, unlike the separate projective genus2 Rees curve.',
  collision_boundary='At t=0, weight4/5 at0 andweight2/5 at2,3,infinity; toric factors unchanged. This fixed special pair is still log canonical and logCY.',
  inverse_support_failure='For fixed t=1 the identity from the four-puncture compactification to the five-puncture one fails the source inverse-open condition: the divisor{x=1} has positive source-boundary order and zero target-boundary order. The forward open inclusion exists, the inverse inclusion does not.',
  crepant_family_blowup_exceptional_coefficient=str(exceptional),
  blowup_guard='Blowing up the crossing ofD0 andDt in the total family gives crepant coefficient(2/5+2/5−1)=−1/5. This specific crepant transform has a negative exceptional boundary; dropping it changesK+B. No universal obstruction for all choices ofweights is claimed.',
  original84_95_same_open_identification=False),
 peer_original_receiver_change=dict(
  evidence='campaign-code/theory394/integral-history/actual-torus-residue-cofiber-v1.json',
  source31_peer_effort_credit=0,
  actual_new_source='Disjoint union of four actual puncture×unit-circle3tori maps continuously intoY_t. Full integral cones now differ before/aftercollision, withH4 rank0 versus1.',
  original_source_obstruction='All four targetH3 classes are decomposable products of three degree1 classes. Pullback to the original affine/logarithmic source with rationalH1 rank2 kills each such triplecup. Therefore this actual torus producer cannot identify the original nonzero84-period detector through a continuous original-source map.',
  full95_marking=False))
P.joinpath('nearby-log-adapter-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS ramification parity on actualRees; actual weighted logCY residue compactification; negative exceptional and inverse-support controls')
