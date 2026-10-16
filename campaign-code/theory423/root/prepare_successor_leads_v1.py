"""Explicit root discoveries and source applications; no automatic promotion."""
from pathlib import Path
import hashlib,json
P=Path('campaign-code/theory423/root')
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,x):
 p=P/name;assert not p.exists();p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
questions=[]
def add(suffix,cs,q,done,completion,guards,files):
 questions.append(dict(id='t423-'+suffix,consumer_test_ordinals=cs,question=q,next_exact_test=q,completed_scoped_input=done,completion_test=completion,guards=guards,evidence=[pin(p) for p in files],question_status='pending',reopening_conditions=['A new exact map, coefficient field, branch, geometric cycle or comparison changes the stated missing operand.'],full_parent_closed=False,automatic_promotions=0))
ns=[P/'ns-closed-cycle-derivation-v1.md',P/'ns-intersection-output-v1.json']
oct=[P/'octic-boundary-derivation-v1.md',P/'octic-expanded-boundary-ideals-v3.json',P/'octic-monodromy-output-v1.json']
add('C49-elliptic-cut-polygon-full-integral-marking',[4,16,17,18,23,24,29,35,43,62,68,70,73,76,78,80,82,83,84,85,88,89],
 'Build the full C49 integral98 basis from an actual elliptic a,b cut polygon with its eight ramification punctures and retained oriented joining arcs; compute the49 period rows, cup form, saturation and original marking adapters.',
 'Two actual elliptic loops have independent certified periods, order6 lifts and exact pairwise intersection-2. Their deck increments generate C2 x C3^2; full transfers pair-18. Forty-two first-loop pairings vanish by character selection.',
 'Supply actual closed cycles/tethers and a primitive integral symplectic marking with verified original comparison. A six-cycle Gram rank2 does not supply the missing96 generators.',
 ['Eight branch-puncture arcs must be geometric, not formal labels.','Original18/84/134 and K3 nonisogeny guards remain.','Retain integral gluing rather than divide by deck order.'],ns)
add('actual-period-Haar-to-Prym-comparison',[35,62,70,83,84,85,89],
 'Extend certified Haar cell means and retained detail from the two actual elliptic differential periods to the remaining C49 Prym-character forms and branch-continuation paths; test controlled precision and cup compatibility.',
 'Independent Haar quadrature agrees with both actual closed-loop period series and keeps orientation/branch guards.',
 'Certify a non-base Prym differential on a geometrically closed cycle, including its branch error and exact cohomology comparison.',
 ['This does not identify the Gamma-Haar generator with the geometric period operator.','No general49x98 matrix or physical clock is supplied.'],ns+['campaign-code/theory423/analytic/period-haar-output-v1.json','campaign-code/theory423/analytic/period-second-haar-output-v1.json'])
add('octic-boundary-equations-unit-extension-and-projector',[19,23,24,29,52,76,77,78,79,82,84,85,88,89],
 'Compute the actual integral local-to-global vanishing maps and unit monodromy extension at the selected (2,14) boundary; specialize signed projectors and compare original24/Pham marking with the explicit multiplicity12 cones.',
 'Two quartic horizontal supports plus four multiplicity12 cones specialize the degree896 cycle. Exact native ideals, stable-tail maps and global nonunit H4 dimension8404 are established; generalized unit dimension6304 and rank(T^8-I)<=1200 remain bounds.',
 'Produce marked integral vanishing matrices and their relations, exact unit rank, and a verified selected-projector/cycle comparison on this same family.',
 ['The selected cover has T^8 monodromy; cover invariance does not imply native T invariance.','Global nonunit calculation does not determine the unit extension.','No general Hodge or Chow inverse claim.'],oct)
add('octic-ambient-multiplicity-original-Chow',[23,24,29,52,76,77,78,79,82,84,85,88],
 'Compare the actual degree896 ruled cycle with original294 unprojected (2,2,4) cycles, tracking ambient corrections112 versus2, proper push multiplicities and strict/total transforms.',
 'The specialized degree-zero expression is S+ + S- -64H^2 +12 sum(T_eta-H^2), with explicit cone ideals. Original296 relative existence remains an input.',
 'Supply the actual marked cohomology and Chow comparison or an exact obstruction; settle the old quartic ambiguity only with geometric evidence.',
 ['Degree matching is insufficient.','Do not impose smooth primitive splitting on singular cohomology.'],oct)
add('conic-relative192-field-new-supports',[20,21,22,23,24,29,31,32,33,43,47,50,51,57,68,69,76,78,80,81,82,86,88],
 'Use the retained degree192 relative field with compatible cubic and cyclotomic embeddings to finish actual conic intersections; seek new irreducible supports for132 orbit classes separated from the old174-curve cone.',
 'The original two conic roots generate degree192. Exact separators exclude nonnegative rational unions of the174 old supports for each132 class. QQbar absolute gcd timed out after360 seconds after six equations were constructed.',
 'Compute original-field saturation/intersection certificates and new support equations; compare174 functions with312 products without confusing the support obstruction with noneffectivity.',
 ['A bounded gcd failure is not an impossibility theorem.','The cone is only generated by the declared174 supports.'],['campaign-code/theory423/geometry/conic-intersection-bounded-attempt-v1.json','campaign-code/theory423/geometry/orbit-cone-separator-output-v2.json'])
save('new-discovery-questions-v1.json',dict(schema='Theory423RootNewDiscoveries-v1',questions=questions,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,original_broad_predicates_unchanged=True))
sources=[]
for sid,cs,mechanism,done,nxt,ev in [
 ('molin-neurohr-1707.07249',[4,16,35,62,70,73,83,84,85,88,89],'Analytic radical continuation, closed lifts and branch-comparison intersection signs, adapted to an elliptic base rather than importing the superelliptic P1 homology theorem.','Actual C49 closed cycles, certified periods and integral transfer intersection.','Construct full98 geometric marking and non-base Prym periods.',ns+[P/'sources/molin-neurohr-periods.pdf']),
 ('spectrum-2609.12849',[19,23,24,29,52,76,77,78,79,82,84,85,88,89],'Weighted homogeneous spectrum and equivariant vanishing exact sequence.','Actual nonunit H4 comparison8404, Hodge multiplicities, unit bound and selected-cover T^8.','Compute integral vanishing maps and actual unit extension.',oct+[P/'sources/spectrum-2609.12849.pdf']),
 ('casalaina-martin-laza-1007.0265',[19,23,24,29,52,76,77,78,79,82,84,85,88,89],'Odd-A stable tails and explicit local charts; actual good-elliptic map extension and proper push.','Four actual genus3 A7 tails supply missing degree and multiplicity12 vertical components.','Compare projector specialization, integral marking and retained Chow multiplicities.',oct+[P/'sources/casalaina-martin-laza-ade.pdf'])]:
  sources.append(dict(id=sid,source_id=sid,consumer_test_ordinals=cs,producer_implementation_ordinals=[n for n in cs if n in [77,79,83,88,89]],source_mechanism=mechanism,completed_scoped_input=done,next_source_application=nxt,guards=['Exact source hypotheses and receiver-local proof required.','Reading and duplicate propagation have zero implementation credit.','No CY or full superelliptic homology theorem imported.'],actual_execution=[pin(p) for p in ev],automatic_promotions=0,source_first_appearance_credit=0,canonical_identity_note='Resolve against inherited source IDs before adding; a new application is not necessarily a new paper.'))
save('new-source-followups-v1.json',dict(schema='Theory423RootSourceFollowups-v1',questions=sources,additional_source_followups=sources,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
print('Five persistent discoveries; three source-to-execution families.')
