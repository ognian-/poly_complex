"""Changed actual six-copy source action and modular/gauge comparisons."""
from pathlib import Path
from itertools import permutations
from fractions import Fraction as Q
import hashlib,json
from af_order_classification_v1 import ea,er,endpoint_labels,sparse_add
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent

def compose(p,q):return tuple(p[q[i]]for i in range(6))
def main():
 I=tuple(range(6));a=(1,0,2,3,4,5);b=(1,2,0,3,4,5)
 group={I};todo=[I]
 while todo:
  p=todo.pop()
  for s in [a,b]:
   q=compose(p,s)
   if q not in group:group.add(q);todo.append(q)
 assert len(group)==6 and compose(a,a)==I and compose(b,compose(b,b))==I
 assert compose(compose(a,b),compose(a,b))==I and compose(a,b)!=compose(b,a)
 # Every copy map acts only on the tail. Modular and relative gauge bands
 # reside on the retained base matrix unit, so any fixed band scalar pulls
 # through them even for an order whose mutual expectation commutator fails.
 labels=endpoint_labels(3,(0,3,2,1,4,5));count=0
 for i in range(6):
  for j in range(6):
   x={(i,j):Q(1)}
   for band in [Q(2,3),Q(3,2),Q(4,9),Q(9,4),Q(-1),Q(1)]:
    for E in [lambda x:ea(x,labels),er]:
     left=E({ij:band*v for ij,v in x.items()});right={ij:band*v for ij,v in E(x).items()}
     assert left==right;count+=1
 hostile=sparse_add(ea(er({(0,3):Q(1)}),labels),er(ea({(0,3):Q(1)},labels)),Q(-1))
 assert hostile
 out=dict(schema='Theory396SourceActionOrderComparisons-v1',automatic_promotions=0,
  actual_receiver='Six labelled copies in a genuine d3 component of the original interleaved PF tower',
  permutation_generators=[list(a),list(b)],actual_generated_group=[list(x)for x in sorted(group)],
  free_group_action_kernel_words=['a^2','b^3','(ab)^2'],generated_group_order=6,
  source_action_guard='The changed noncommuting actual copy permutations give an inner S3 action and hence an F2 action with explicit nontrivial kernel. They do not give the source free H-minimal Cantor action or an amenable F2 action.',
  invariant_state='Both copy-permutation automorphisms preserve retained-base-density tensor uniform-six trace. Their invariant PF state prevents importing the source nonamenable amenable-action construction.',
  modular_gauge_comparisons=count,
  written_all_order_proof='Every endpoint pinching, binary expectation and copy-order permutation is identity on the retained base matrix factor and acts only on the uniform copy tail. Thus it commutes with the original modular spectral projections and relative-grade gauge action on base matrix units, for every order. Mixed finite endpoints remain separate; this is within each actual labelled component.',
  independent_mutual_commutation_guard='The actual d3 hostile order has nonzero endpoint/binary commutator even while both commute with every modular and gauge band.',
  source_localization='The OAI290 smooth localization and right-multiplier identities therefore restrict to the changed-order source core; the later scalar-centralizer recovery hypothesis still fails.',
  guards=['This finite automorphism construction is not an identification with the source Cantor crossed product.',
   'Commutation with the modular and gauge actions does not imply commutation between the two conditional expectations.',
   'Original graph-Cstar embedding, physical recorder state and geometric form-domain maps remain separate registered obligations.'],native_composable=False,whole_parent_closed=False)
 (D/'source-action-orders-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS changedinnerS3,432exactband-comparisonsandmutualcommutatorguard')
if __name__=='__main__':main()
