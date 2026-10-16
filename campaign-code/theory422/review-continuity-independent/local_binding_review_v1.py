import json,gzip,hashlib,pathlib,collections
BASE=pathlib.Path('campaign-code/theory422/review-continuity-independent')
def load(p):
 return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def pin(p):
 b=pathlib.Path(p).read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
def write(n,x):(BASE/n).write_text(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
selpath='campaign-code/theory422/root/selected-records-input-v2.json'
if not pathlib.Path(selpath).exists():raise SystemExit('WAIT: final selected v2 not yet present')
precpath='campaign-code/theory422/root/current-producer-precedence-v2.json'
scope=load('campaign-code/theory422/root/execution-scope-v1.json');sel=load(selpath);records=sel['records'];prec=load(precpath)
handoff='campaign-code/theory421/review-continuity/successor-pending-binding-handoff-v1.json.gz';rows=load(handoff)['rows']
viewpath='campaign-code/theory421/root/operative-successor-view-v1.json';view=load(viewpath)
contexts=load('campaign-code/theory410/review-continuity/complete-context-inventory-v1.json')['contexts']
completed=load('campaign-code/theory421/review-continuity/local-debt-lifecycle-advisory-v1.json')['completed_bindings']
pairs={(r['commitment_id'],r['facet_id'])for r in rows};completepairs={(r['commitment_id'],r['facet_id'])for r in completed}
assert len(rows)==len(pairs)==2272
assert pairs==set(map(tuple,view['operative_pairs']))
assert len(completed)==len(completepairs)==158
assert pairs.isdisjoint(completepairs)
assert pairs|completepairs==set(map(tuple,view['all_historical_pairs']))
assert len(set(r['commitment_id']for r in rows))==63
assert len(set(r['facet_id']for r in rows))==557
assert set(scope['carried_commitment_ids'])=={r['commitment_id']for r in rows}
assert len(contexts)==5353
pendingidx={i for r in rows for i in r['all_context_indices']}
assert len(pendingidx)==5067
for r in rows:
 assert r['original_question'] and r['original_completion_test'] and r['original_parent_question'] and r['original_parent_completion_test']
 assert not r['full_literal_completion_supported'] and not r['full_parent_closed'] and not r['facet_closed']
 for i in r['all_context_indices']: assert (contexts[i]['commitment_id'],contexts[i]['facet_id'])==(r['commitment_id'],r['facet_id'])
assert len([c for i,c in enumerate(contexts)if i not in pendingidx])==286
assert all((c['commitment_id'],c['facet_id'])in completepairs for i,c in enumerate(contexts)if i not in pendingidx)
assert len(records)==89 and {r['ordinal']for r in records}==set(range(1,90))
for r in records:
 assert r['full_original_predicate_closed']is False and r['full_parent_closed']is False and r['automatic_promotions']==0
 assert r['remaining_operand'] and r['next_exact_test']
 assert 'Rootindependentadjudication ofcompactdonorgeometry;'not in r['remaining_operand']
 assert 'Rootindependentadjudication ofcompactdonorgeometry;'not in r['next_exact_test']
assert len(prec['qualifications'])==89
samples=[
 {'receiver':'Original C49 differential and marking comparison','selected_ordinals':[83,88,89], 'completed_input':'All 49 compact-regular forms and four degree-three quotient maps; rational pull/norm projectors.', 'unmet_compound_predicate':'Actual 98 oriented closed geometric cycles, continuation, integral cup and polarization comparison with original Work2/K3/octic marks. Open path integrals and formal 98 labels do not provide those maps.'},
 {'receiver':'Selected smooth octic family','selected_ordinals':[77,79,88], 'completed_input':'Relative existence remains inherited; reviewed Neron extension establishes the marked rational two-dimensional inverse on the specified smooth cover, with explicit finite recipe bounds.', 'unmet_compound_predicate':'Full original rank-24 integral/Pham comparison, saturation, descent and singular-fiber limits; the original unprojected (2,2,4) ambient correction remains a separate receiver.'},
 {'receiver':'Actual first octic boundary','selected_ordinals':[77,79,88], 'completed_input':'Two genus-three quartics, four length-four intersections, four isolated local Milnor numbers 2401.', 'unmet_compound_predicate':'Local Milnor ranks do not produce an embedding of vanishing cycles in the marked global lattice or actual limiting cycle ideals.'},
 {'receiver':'Original full 144 class action','selected_ordinals':[23,29,32,76,78,81,82,88], 'completed_input':'The correctly oriented orbit contains 324 classes.', 'unmet_compound_predicate':'132 extra actual equation producers and field/place/function descent are missing; a class orbit does not supply them.'},
 {'receiver':'Nonzero geometric kernel deformation','selected_ordinals':[24,32,33,80,81,86], 'completed_input':'A normalization-node family and a mixed-tangent obstruction are available.', 'unmet_compound_predicate':'The six actual same-W nonfree completed coordinates, overlaps, global Cech Hom/Ext, Atiyah/reduced semiregularity and all 16 directions remain.'},
 {'receiver':'Original Work2 chamber and metric comparison','selected_ordinals':[1,3,54,55], 'completed_input':'The 19-positive chamber and next 54-positive event are certified; central quotient is G times F with a transported type (1,9) form.', 'unmet_compound_predicate':'A full parameter fan, original period/cochain comparison, and divisor realization of the polarization remain. The displayed nonproduct cross block is relative to that factorization, not absolute indecomposability.'},
 {'receiver':'Signed integral and group attachments','selected_ordinals':[2,4,5,16,39,46,73], 'completed_input':'Strand-22 top H5/H6 vanish integrally; formal braid and cyclic cell checks exist.', 'unmet_compound_predicate':'Strand-22 d4/H4, uniform contraction and actual original higher attaching maps/cups remain; formal bar or cyclic labels do not supply geometric attachments.'},
 {'receiver':'Moment and categorical receiver','selected_ordinals':[20,33], 'completed_input':'The rational arity-four identity is verified; the retained lower operations have a nonzero obstruction at g=0.', 'unmet_compound_predicate':'Higher arities, integral refinements, alternative lower operations and the actual Floer/brane/Novikov adapter remain. The obstruction is tied to the supplied lower operations.'},
 {'receiver':'A5, C11 and positive Witt receivers','selected_ordinals':[15,22,26,27,31,42,43,48,51], 'completed_input':'A nonzero integral O-linear F/V transport after residue extension and an all-length logarithmic Witt kernel family are constructed.', 'unmet_compound_predicate':'Map rank/saturation, polarization/filtration/geometric realization, original 95 states and PD/Nygaard/solid bridges are absent. C11 slope parity excludes the specified action, not every changed receiver.'},
 {'receiver':'Original cable, building and physical ports','selected_ordinals':[7,12,25,28,37,55,58,59,66,67,72,74,75], 'completed_input':'Action-only minimality, 3/5-dimensional linear observable ports and a rank-one building quotient obstruction.', 'unmet_compound_predicate':'Physical state/energy/clock maps, positivity/CP, nonlocal whole-building comparison and changed nonlinear categories remain. The actual boundary is P2(Q2), so the forward-plane convention is retained.'},
 {'receiver':'Normal entropy and original analytic law','selected_ordinals':[8,9,13,14,30,34,35,41,45,49,62,65,70,71], 'completed_input':'Bounded-domination normal entropy, a fractional cubic-leading branch obstruction, and a within-k1r2 law separator.', 'unmet_compound_predicate':'Unrestricted normal states, sharp complete MLSI, the general radial/nonpolynomial flow and full original k/r family remain. These scoped theorems do not imply universal impossibility.'},
 {'receiver':'Certified periods versus rational inverse recipe','selected_ordinals':[52,77,79,84,85], 'completed_input':'24 actual odd open-path integrals and the selected smooth octic rational inverse are completed operands.', 'unmet_compound_predicate':'The registered analytic-to-exact reconstruction predicate needs actual geometric closed periods and precision/branch certification used in reconstruction. A rational inverse taking exact class coordinates is not by itself this analytic adapter.'},
 {'receiver':'Search and callable boundaries','selected_ordinals':[87], 'completed_input':'Five reviewed wrapper candidates, actual changed calls, and a documented optional-ranking regression.', 'unmet_compound_predicate':'Public registration and native composition are separate admissions; learned usefulness/generalization and arbitrary receiver maps remain. The core-field overlap metric is not semantic accuracy.'}
]
write('local-binding-structural-checks-v1.json',{'schema':'Theory422IndependentLocalBindingStructuralChecks-v1','status':'PASS','selected_records':pin(selpath),'current_producer_precedence':pin(precpath),'inherited_pending':pin(handoff),'operative_view':pin(viewpath),'counts':{'pending_bindings':len(pairs),'completed_inputs':len(completepairs),'all_historical_bindings':len(pairs|completepairs),'parents':63,'facets':557,'pending_contexts':len(pendingidx),'completed_contexts':286,'all_contexts':len(contexts),'selected_records':89},'original_predicate_digest':digest([(r['commitment_id'],r['facet_id'],r['original_question'],r['original_completion_test'],r['original_parent_question'],r['original_parent_completion_test'])for r in rows]),'all_current_original_predicates_are_preserved_by_pinned_reference':True,'no_binding_completion_detected':True,'mathematical_research_credit':0,'source_execution_credit':0})
write('local-binding-review-v1.json',{'schema':'Theory422IndependentLocalBindingReview-v1','status':'PASS-ADVISORY','selected_records':pin(selpath),'current_producer_precedence':pin(precpath),'independent_of_primary':True,'accepted_bindings':[],'literal_decision_pending':False,'final_review':True,'automatic_promotions':0,'root_adjudicated':False,'root_adoption_required':True,'whole_binding_closures':0,'whole_parent_closures':0,'structural_checks':pin(BASE/'local-binding-structural-checks-v1.json'),'mathematical_boundary_reviews':samples,'review_scope':'All pending binding identities, original predicate fields and context membership checked structurally; 13 cross-line mathematical boundary families reviewed against selected current results. This is a conservative completion decision, not an independent proof reconstruction of every theory or a claim that copied coverage is research. Full newly assembled consumer and successor artifacts will receive a separate audit.','current_completed_operand_precedence':'Completed 49-form and smooth octic constructions are inputs; original compound predicates remain pending. Historical absent-form or pending-review wording cannot reopen those completed operands.','unperformed_checks':['Final continuity assembly conservation and source/application identity merge','Final publication role adapter and successor closure validation']})
print(json.dumps(pin(BASE/'local-binding-review-v1.json')))
