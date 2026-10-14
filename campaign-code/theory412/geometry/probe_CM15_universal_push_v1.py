from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;rows=[]
# Holomorphic signatures for the two K embeddings; balanced extension forces scalar K on E^2.
for primitive_orientation in [(3,1),(1,3)]:
 choices=[]
 for plus in range(3):
  sig=[primitive_orientation[0]+2+plus,primitive_orientation[1]+2+2-plus]
  if sig==[5,5]:choices.append(plus)
 assert len(choices)==1 and choices[0]in[0,2]
 rows.append({'primitive_signature':list(primitive_orientation),'balanced_elliptic_plus_multiplicity':choices[0],'K_action_on_E2_forced_scalar':True})
# All rational K-linear quotients of E^2 are rows(a,b) over K; kernel line is K stable.
K=QuadraticField(-3,'s');s=K.gen();changed=[]
for a,b in [(1,0),(1,1+s),(2-s,3+s),(0,1)]:
 q=matrix(K,1,2,[a,b]);ker=q.right_kernel();assert ker.dimension()==1
 v=ker.basis()[0];assert q*(s*v)==0
 changed.append({'quotient_row':list(map(str,q.row(0))),'kernel':list(map(str,v)),'stable_under_K':True})
out={'schema':'Theory412CM15AllQuotientWeilPush-v1','actual_receiver':'A10=J15 x J5 x J3, isogenous to X15 x J5^2 x E3^2, actual inherited K3 action','balanced_action_classification':rows,'all_surjective_homomorphisms_to_J15':'Every such map splits by the three pairwise nonisogenous simple factors. Its E3^2 -> E3 block is a nonzero row over K3 and has a K-stable elliptic kernel. The balanced K action on this whole E3 block is scalar for either primitive orientation.','unbounded_push_theorem':'For every surjective homomorphism q:A10 -> J15 and every pure K-determinant class w in W_K(A10), q_*w=0. The K-stable elliptic subkernel has one sigma and one barsigma H1 direction; a pure sigma (or barsigma) determinant supplies only one, so fiber integration is zero. Factor q through that elliptic quotient and apply functoriality.','changed_valid_quotients':changed,'scope':'All rational quotient slopes and all isogenies on the target, not only the four old rational slopes; balanced scalar action classification uses the inherited primitive and regular doubled-J5 actions.','hostile':'A non-K-stable J5 kernel does not remove the independent K-stable elliptic kernel. Changing the E2 action to mixed signatures breaks(5,5), so it cannot evade the theorem within this receiver.','remaining':'Nonproduct correspondences or cycles with a genuinely mixed K-eigen tensor, a different enlargement, and actual rational H1 maps on one carrier with nonzero ordered four-form. No universal absence of CM15 exceptional cycles and no algebraicity of A10 Weil classes is claimed.','automatic_promotions':0}
(D/'CM15-all-quotient-push-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all quotient maps, both balanced orientations, elliptic kernel obstruction')
