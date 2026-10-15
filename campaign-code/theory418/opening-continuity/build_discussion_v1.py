import json,hashlib,gzip
from pathlib import Path
from functools import lru_cache
P=Path('campaign-code/theory418/opening-continuity')
@lru_cache(None)
def pin(p):
 b=Path(p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
bp='campaign-code/theory417/review-continuity/successor-pending-binding-handoff-v3.json.gz';bs=json.loads(gzip.decompress(Path(bp).read_bytes()))['rows'];bm={(b['commitment_id'],b['facet_id']):i for i,b in enumerate(bs)}
def bindings(facet,parents):
 out=[]
 for par in parents:
  i=bm[par,facet];out.append({'commitment_id':par,'facet_id':facet,'existing_binding':{'manifest':pin(bp),'json_pointer':f'/rows/{i}','full_record_preserved':True}})
 return out
def source(*ps):return [pin(p) for p in ps]
base=['compiler-definable-algebraization','compiler-gale-higher-target-cycle-producer','compiler-global-retained-choice']
rows=[{
'id':'t418-discussion-other-hypersurface-nonci-transfer','persistent_question_id':'hodge-transfer-other-hypersurface-nonci','question':'Can the marked-class-to-equations compiler produce a verified cycle on a hypersurface or double cover outside the present K3 catalog, and then on a non-complete-intersection receiver, with a proved receiver-specific success domain and usable degree or precision bounds?',
'consumer_test_ordinals':[19,23,76,78,83,84,85,88,89],
'success_predicate':'Produce explicit polynomial ideals and rational coefficients; verify target containment, dimensions, saturation, component multiplicities and the requested marked class on an actual new receiver. Preserve the non-complete-intersection/precision question until its own hypotheses and bounds are established.',
'guards':['A catalog conic or another complete intersection cannot close the broader non-complete-intersection target.','An annihilator/period kernel alone does not certify geometric representatives.','Integral cochain/cup/de Rham comparison and analytic normalization must be explicit; novelty requires comparison to existing reconstruction literature.'],
'source_refs':source('theory294-hodge.md','campaign-code/theory417/root/marking/mathematical-derivations-v1.md'),
'parent_bindings':bindings('t403-discussion-certified-inverse-domain',base),
'new_literal_obligation':'A verified example outside the current K3 catalog, followed by an explicit non-complete-intersection instance; existing broad inverse-domain question already covers this facet.'},
{'id':'t418-discussion-resolved-product-transfer','persistent_question_id':'hodge-transfer-products-resolved-finite-maps','question':'Can the fixed principal-function/product-cycle compiler be transferred along actual products, correspondences and resolved finite maps, retaining equations, exceptional corrections, multiplicities, denominators and the full marked target class?',
'consumer_test_ordinals':[24,29,32,76,78,79,82,83,87,88,89],
'success_predicate':'Construct one actual transferred cycle with exact source and target ideals and proper pushforward/pullback data, proving the marked class identity and exceptional contributions. Retain broader correspondence composition and relative descent after the local transfer.',
'guards':['The unresolved rational map does not satisfy an unqualified graph push-pull equals degree identity.','Principal divisors require actual line-bundle triviality, not merely vanishing rational cohomology.','Fixed support principal-function completeness does not prove general Chow completeness or new algebraicity.'],
'source_refs':source('theory295-correspondence.json','theory296-relative.md','campaign-code/theory417/root/marking/product312-proof-addendum-v1.md'),
'parent_bindings':bindings('t403-discussion-relative-chow-reconstruction',['compiler-definable-algebraization','compiler-global-retained-choice','discrete-lie-boundary-building','hodge-kuga-satake-tensor']),
'new_literal_obligation':'Demonstrate an equation-level transfer beyond the completed fixed product catalog, preserving all existing relative-Chow guards.'},
{'id':'t418-discussion-sustained-explicit-octic-cycle','persistent_question_id':'hodge-transfer-explicit-marked-octic-cycle','question':'Using the already established Theory295 full24 algebraicity and Theory296 relative signed-cycle existence as inputs, construct at least one fully explicit marked octic fourfold cycle on the specified curved branch, beginning with the native k=1 isogeny germ and continuing through the five-campaign batch until the actual target cycle or an exact live producer obstruction is obtained.',
'consumer_test_ordinals':[29,76,77,79,82,84,88],
'success_predicate':'Supply actual divisor equations on the curve-product/Fermat source, resolve the declared degree64 map, compute required exceptional corrections, form saturated proper-image ideals and rational coefficients with multiplicities, and verify the requested octic marked cohomology class. The full24 global-column and relative-family questions remain pending beyond a single completed cycle.',
'guards':['Relative existence is an established input, not new debt to reopen.','A finite-order isogeny jet, local rank-eight correction or normalization recipe alone is insufficient for an explicit octic cycle.','Keep relative versus full ambient normal cones and coordinate versus horizontal transport signs distinct.','Retain all24 original global pullback columns, Picard0/Brauer and special-fiber/ramification multiplicities; one cycle does not close full24 or general Hodge.'],
'source_refs':source('theory295-correspondence.json','theory296-relative.md','theory417-synthesis-v1.md'),
'parent_bindings':bindings('t403-discussion-octic-v1-effective-cycles',base),
'new_literal_obligation':'Sustained equation-level octic milestone across418–422 and actual marked pushforward, strengthening the already registered effective-cycle requirement without a duplicate facet.'},
{'id':'t418-discussion-abelian-picard-brauer-transfer','persistent_question_id':'hodge-transfer-abelian-jacobian-kummer-picard-descent','question':'Can the compiler transfer explicit cycles to Jacobians, abelian varieties and Kummer models while retaining the actual Picard0 line-bundle class, polarization/isogeny data, Brauer rigidification and finite-cover descent, and thereby construct an actual prescribed CM target correspondence?',
'consumer_test_ordinals':[17,18,21,22,24,29,31,43,51,57,68,69,76,82,88,89],
'success_predicate':'Construct actual projective or quotient ideals and a target correspondence, verify source/target and polarization maps, carry the Picard0 class or prove its triviality, split/rigidify any Picard gerbe when needed, and verify the requested target class with degree/multiplicity and denominator data.',
'guards':['K3 H1(O)=0 cannot be transplanted to curves/abelian varieties: cohomologically trivial need not be principal.','A relative Picard point is not automatically a line bundle; account for sections/rigidification or Brauer splitting.','A Kummer model, finite-field eigenline or rational isogeny alone does not produce the required CM exceptional Chow cycle.','Keep already glued affine charts distinct from unresolved projective embedding and target comparison.'],
'source_refs':source('theory296-relative.md','theory417-synthesis-v1.md'),
'parent_bindings':bindings('t403-discussion-relative-chow-reconstruction',['compiler-definable-algebraization','compiler-global-retained-choice','hodge-kuga-satake-tensor'])+bindings('371-geometry-factor-polarization-kernel-cycle-adapter',['compiler-cm-primitive-field-extension']),
'new_literal_obligation':'Make Picard0 and Brauer data explicit in the compiler transfer contract; current geometric parents already contain target/isogeny/gluing obligations.'},
{'id':'t418-discussion-same-nonzero-object-deformation','persistent_question_id':'hodge-transfer-same-nonzero-object-family','question':'Can the same verified nonzero geometric kernel, with its current cross-Ext and Atiyah data, be transported through a precisely specified Hodge-preserving family by computing global Ext, obstruction maps and reduced semiregularity, then realizing effective relative cycle equations?',
'consumer_test_ordinals':[15,20,21,22,24,32,33,80,81,82,86],
'success_predicate':'Compute global gluing/Cech Hom, relevant differentials and Ext/Atiyah/trace maps for the same nonzero object; prove the stated deformation directions satisfy the actual obstruction/semiregularity hypotheses and construct their algebraic relative cycles. Track reduced versus full semiregularity and distinct alternative objects.',
'guards':['The semiregular but transcendental-zero historical object cannot substitute for the nonzero object.','One known joint deformation does not prove all Hodge-preserving directions.','Picard0 twists with fixed cohomological character may change the Chow character.','Known failure of full injectivity remains; investigate restricted/reduced hypotheses without erasing that obstruction.'],
'source_refs':source('theory417-synthesis-v1.md','theory296-relative.md'),
'parent_bindings':bindings('t403-discussion-restricted-kernel-obstructions',['categorical-moment-floer-adapter','hodge-kuga-satake-tensor'])+bindings('t403-discussion-shared-normal-complex',['compiler-definable-algebraization','categorical-moment-floer-adapter','hodge-kuga-satake-tensor','prismatic-filtered-native-receiver']),
'new_literal_obligation':'Tie the same nonzero-object deformation proof to effective transferred cycle equations; existing literal obstruction/global comparison facets remain mandatory.'}
]
for r in rows:
 r.update({'status':'pending-root-adoption','sustained_until_exact_completion':True,'automatic_promotions':0,'source_execution_credit':0,'mathematical_execution_credit':0,'current_local_example_cannot_close_broader_parent':True})
out={'schema':'Theory418DiscussionSupplement-v1','authority':'advisory-proposal-only','root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,'predecessor_scope':pin('planning/after-theory417/scope-v1.json'),'commitments':rows,'added_parent_count':0,'added_literal_binding_count':0,'added_historical_context_count':0,'new_independently_tracked_discussion_questions':5,'ledger_advice':{'event':'change','schema':'ResearchCommitmentEvent-v1','under_existing_parents':True,'reason':'Accepted post417 discussion narrows explicit executable milestones without replacing complete inherited questions. Root must append change event with discussion pin and exact existing parent IDs; register no duplicate parents.','future_coverage':'Each question ID and all declared consumer ordinals must receive an actual prospective receiver-local attempt, and all still-pending question/consumer pairs must survive the successor even if role ownership changes.'},'routing_recommendation':{'root-octic':[77,79],'root-marking':[83,88,89],'shared_octic_consumers':[29,76,82,84,88],'root_octic_removes_primary_77_from_geometry_and79_from_integral':True},'no_external_corpus_access':True}
(P/'discussion-supplement-proposal-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
print(json.dumps(pin(str(P/'discussion-supplement-proposal-v1.json'))))
