"""Root's explicit new questions, completed operands and source applications."""
from pathlib import Path
from hashlib import sha256
import json
D=Path('campaign-code/theory424');P=D/'root'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,x):
 p=P/n;b=(json.dumps(x,indent=2,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
questions=[]
def add(key,cs,q,done,completion,guards,files):
 questions.append(dict(id='t424-'+key,consumer_test_ordinals=cs,question=q,next_exact_test=q,completed_scoped_input=done,completion_test=completion,guards=guards,evidence=[pin(D/p)for p in files],question_status='pending',reopening_conditions=['A new exact producer, geometric map, branch, coefficient field, or comparison changes the missing operand.'],full_parent_closed=False,automatic_promotions=0))
ns=['root/ns-ribbon-derivation-v1.md','root/ns-ribbon-homology-output-v2.json','root/ns-invariant-lattices-output-v1.json','root/orientation-qualification-v1.md']
oct=['root/octic-unit-derivation-v1.md','root/octic-specialization-addendum-v1.md','root/octic-unit-monodromy-output-v1.json']
add('C49-old-lifts-in-new-geometric-basis',[2,3,4,16,38,39,46,53,60,61,73,83,84,85,88,89],
 'Express the old six elliptic closed lifts, with their actual tethers and orientation, in the new integral 98-cycle basis; determine their actual relations and saturation rather than reading relations from their Gram matrix.',
 'A full geometric integral basis, independent cup form, actual order-18 matrices, invariant polarizations and coinvariants are now supplied.',
 'Give explicit integral coordinates of each old loop and verified chain homotopies; compute the kernel and saturated image, and reconcile all intersections and periods.',
 ['The six-loop pairing rank two is not its homology-image rank.','No original18/84/134 or Work2 comparison follows from a C49 basis alone.'],ns)
add('C49-Prym-periods-and-integral-gluing',[4,17,18,23,24,29,35,43,62,68,70,76,78,80,82,83,84,85,88,89],
 'Compute certified periods of the 49 actual forms on the new integral cycles, construct Prym inclusion/projection maps and compare the remaining geometric actions with the original K3, poly, object and Work2 receivers.',
 'The full lattice is now available; its order-18 coinvariants contain (Z/3)^6 and its invariant polarizations retain nontrivial integral gluing.',
 'Supply at least one non-base character period on a certified cycle with its cup/polarization comparison, then extend to an exact marked comparison or a bounded obstruction.',
 ['Rational character projectors do not preserve the integral lattice automatically.','The E0 nonisogeny guard and original receiver maps remain.','A period matrix approximation is not an exact rational Hodge marking.'],ns)
add('octic-integral-vanishing-and-original-marking',[19,23,24,29,52,76,77,78,79,82,84,85,88,89],
 'Construct integral fourfold vanishing/Pham matrices and their actual original rank24 limiting comparison using the rank-900 rational monodromy constraint. Locate the selected V1 equation classes in the fixed space.',
 'Actual affine Picard–Lefschetz, parameter-natural Thom–Sebastiani and rational projective transfer give rank(T^8-I)=900 and full T^8-fixed dimension 13808.',
 'Provide integral matrices with the required geometric comparison, or a precise index/marking obstruction; distinguish native T from its eighth power.',
 ['Graph Smith (2,2,8) is not the fourfold Smith form.','Rational transfer divides by8.','Original296 relative existence is an input, not reopened.'],oct)
add('octic-horizontal-signed-boundary-Chow',[19,23,24,29,52,76,77,78,79,82,84,85,88],
 'Determine minimal horizontal supports and signed coincidences after actual tail-cone cancellation, and compare them with original294 unprojected complete intersections and strict/total transforms.',
 'Every multiplicity-12 cone cancels as an actual rational cycle before the diagonal projector. The remaining horizontal degree/support bound is explicit.',
 'Produce exact horizontal ideals with multiplicities and a marked Chow/cohomology push-pull comparison retaining the old quartic ambiguity.',
 ['Signed cancellation does not prove positivity or irreducibility.','Do not identify original degree16 cycles with the ruled degree896 construction.'],oct+['root/octic-projector-cancellation-output-v1.json'])
add('actual-octic-Prym-Haar-period-transport',[35,52,62,70,77,79,83,84,85,89],
 'Extend the actual three smooth-octic Beta/Gamma period rows to transported integral cycles and the original rank24 comparison; test Haar detail under a genuinely varying geometric period operator.',
 'Closed original-family cycles retain the fourth-root branch; k=0,2 are anti-invariant tail forms and k=1 is elliptic. Equal-cost retained detail has a certified positive L2 gain.',
 'Give a nonconstant transport comparison with certified endpoint/branch bounds and original cycle marking, keeping approximation gain distinct from total-integral accuracy.',
 ['The current scaled tail integrand is constant in rho; it does not measure a transport commutator.','No K3 or Gamma-Haar-generator identity is inferred.'],['analytic/derivations-v1.md','analytic/octic-period-output-v1.json']+oct)
add('conic-uncubed-phase-and-new-supports',[20,21,22,23,24,29,31,32,33,43,47,50,51,57,68,69,76,78,80,81,82,86,88],
 'Restore the principal cube-root phases on the exact degree-three conic candidate locus, then compute original intersections/multiplicities and new supports for the 132 classes outside the old positive cone.',
 'The degree-192 coefficient algebra gives exact divisibility of the cubed difference by the sheet cubic for both i embeddings.',
 'Certify the actual complex place and uncubed equality at each candidate, including multiplicities; extend to the other named pairs and the 174-functions/312-relations comparison.',
 ['Cubing loses phase.','The 132 degree-two square-minus-two targets were already in a proved census domain; that is not new equation production.'],['geometry/conic-subresultant-output-v2.json','geometry/geometry-derivations-v1.md'])
add('approximate-covariance-normal-return',[10,25,28,34,37,56,58,62,64,66,67,71,72,74,75],
 'Use the sharp finite-support shift defect to determine what extra tightness, state or changed action is required for a normal return between the suspended building and original operator-algebra receivers.',
 'Every N-atom law on the actual Z slice has shift defect at least 2/N; uniform consecutive laws attain equality. Near-invariant uniforms escape finite sets, and the retained geometric law has defect 2/3.',
 'Construct a compatible tight normal-state transport or prove a precise obstruction under stated carrier and action hypotheses; compare the AF boundary inclusion without conflating its invariant-state obstruction.',
 ['Z can admit singular invariant states but no invariant normal probability.','The free-group boundary obstruction excludes any invariant state.','Neither changed carrier supplies the original unsuspended action.'],['review-lanes/review-v1.md','review-lanes/source-surprise-output-v1.json'])
save('new-discovery-questions-v1.json',dict(schema='Theory424RootNewDiscoveries-v1',questions=questions,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,original_broad_predicates_unchanged=True))
sources=[]
for sid,cs,mechanism,done,nxt,ev in [
 ('frauendiener-klein-1510.09063',[4,16,35,62,70,73,83,84,85,88,89],'Geometric branch continuation and ribbon/cycle intersection construction.','Actual degree36 C49 continuation and full integral98 marking.','Old-loop coordinates and non-base period rows.',ns+['root/sources/frauendiener-klein-1510.09063.pdf']),
 ('neurohr-thesis-2018',[4,16,35,62,70,73,83,84,85,88,89],'Integral ribbon intersection and symplectic marking with retained geometric branch order.','Primitive face quotient, integral cup and actual deck actions.','Prym inclusions, integral gluing and original markings.',ns+['root/sources/neurohr-thesis.pdf']),
 ('massey-9908101',[19,23,24,29,52,76,77,78,79,82,84,85,88,89],'Natural Thom–Sebastiani comparison; receiver proof adds parameter naturality and rational projective transfer.','Actual octic rational monodromy rank900.','Integral Pham comparison and original rank24 placement.',oct+['root/sources/massey-sebastiani-9908101.pdf']),
 ('2609.23093v1',[19,23,24,29,52,76,77,78,79,82,84,85,88,89],'Node thickness and graph monodromy pairing, with thickness independently computed on the actual geometric family.','Eight actual thickness-one nodes and graph pairing Smith(2,2,8).','Integral fourfold comparison without importing the arithmetic source thickness.',oct+['root/sources/primary-read-v1.json']),
 ('2610.01460',[10,25,28,34,37,56,58,62,64,66,67,71,72,74,75],'Boundary-prefix approximate covariance adapted to exact finite slice-state defects.','Sharp2/N defect, changed shift controls and escaping near-invariant laws.','Normal-state tightness or a precise original-receiver obstruction.',['review-lanes/review-v1.md','review-lanes/source-surprise-output-v1.json'])]:
 sources.append(dict(id=sid,source_id=sid,consumer_test_ordinals=cs,producer_implementation_ordinals=[n for n in cs if n in [77,79,83,88,89]],source_mechanism=mechanism,completed_scoped_input=done,next_source_application=nxt,guards=['Exact source hypotheses and receiver-local proof required.','Reading and duplicate propagation earn no implementation credit.','Source applications do not automatically promote benchmark or original-receiver claims.'],actual_execution=[pin(D/p)for p in ev],automatic_promotions=0,source_first_appearance_credit=0,canonical_identity_note='Resolve canonical identity against inherited sources; multiple implementations can consume one paper.'))
save('new-source-followups-v1.json',dict(schema='Theory424RootSourceFollowups-v1',questions=sources,additional_source_followups=sources,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
print('Seven persistent root questions and five source-application families frozen.')
