#!/usr/bin/env python3
import json,hashlib,copy
from pathlib import Path
from functools import lru_cache
D=Path('campaign-code/theory425/review-continuity-semantic')
@lru_cache(None)
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def ref(p,j=''):return {'manifest':pin(str(p)),'json_pointer':j}
def save(n,x):
 p=D/n;p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n');return pin(str(p))
source='campaign-code/theory425/root/original46-source-action-applicability-v1.json'
selector='campaign-code/theory425/review-native-selector/advisory-v1.json'
sel='campaign-code/theory425/root/selected-records-input-v2.json'
qual='campaign-code/theory425/root/receiver-qualifications-v2.json'
sourcerows=json.load(open(source))['rows']
assert len(sourcerows)==46
for r in sourcerows:
 assert r['new_receiver_local_hypothesis_comparison'] and r['exact_missing_input_and_next_test'] and r['original_source_action']
x=json.load(open(D/'all2272-literal-applicability-overlay-v2.json'))
x['schema']='Theory425LiteralApplicabilityOverlay-v3'
x['extends']=pin(str(D/'all2272-literal-applicability-overlay-v2.json'))
x['warning']='All2272 literal occurrences received a changed-donor source-hypothesis applicability investigation, shared across38 interface families and the46 original source actions. These are not2272 independent constructions or successful executions of original full predicates; exact missing inputs remain pending.'
for r in x['rows']:
 if r['interface_family']=='source46-exact-hypothesis-scope':
  r['classification']='specific-changed-donor-hypothesis-screen'
  r['exact46_source_action_addendum']=ref(source)
  r['root_exact46_required']=False
 if r['facet_id'] in ['t373-native81-average-least3-no-integral-equivariant-split-residual','t373-generic-bounded-full84-native-Work2-certified-solver-pending-native-comparison']:
  r['actual425_vs374_native_input_comparison']=ref(selector)
  r['current_hypothesis_result']='The actual425 Work2 input has a nonzero literal puncture period and so is not the invariant f of374; it neither supplies nor contradicts the old deterministic-equivariance obstruction. Consume374/375 completed inputs; retain state/core/reference-law and full84 covariance obligations.'
x['all2272_substantive_applicability_investigations_recommended']=True
x['substantive_acceptance_definition']='A receiver-local changed-producer/source-hypothesis investigation, with the precise registered original producer obligation and missing source input, plus actual hostile comparisons where relevant; shared proof families counted once.'
x['all2272_original_full_predicates_successfully_executed']=False
assert len(x['rows'])==2272 and all(r['classification']=='specific-changed-donor-hypothesis-screen' for r in x['rows'])
overlay=save('all2272-literal-applicability-overlay-v3.json',x)
a=json.load(open(D/'all89-scope-comparison-v1.json'))
s=json.load(open(sel))['records']
assert len(s)==len(a['records'])==89
for i,(r,v) in enumerate(zip(a['records'],s)):
 r['current_record']=ref(sel,f'/records/{i}')
 r['current_receiver']=v.get('receiver',v.get('actual_receiver',r['current_receiver']))
 r['current_statement']=v['statement']
 r['current_remaining']=v.get('remaining_operand')
 r['current_next_exact_test']=v.get('next_exact_test')
 r['operative_scope_qualifications']=ref(qual)
 r['completed_operand_precedence']=ref(D/'completed-scoped-operands-v2.json')
a['schema']='Theory425All89ScopeComparison-v2'
a['source_selection']=pin(sel)
a['extends']=pin(str(D/'all89-scope-comparison-v1.json'))
a['all2272_substantive_attempts_certified']=False
a['all2272_applicability_investigations_separately_reviewed']=overlay
a['all2272_original_predicates_executed']=False
all89=save('all89-scope-comparison-v2.json',a)
review={
 'schema':'Theory425SemanticContinuityReview-v3',
 'status':'PASS-QUALIFIED-SUBSTANTIVE-APPLICABILITY',
 'authority':'Fresh bounded advisory semantic review; root adoption is the only publication authority.',
 'extends_historical_initial_review':pin(str(D/'advisory-review-v1.json')),
 'scope':{'current_selected_records':89,'inherited_literal_occurrences':2272,'facet_ids':557,'distinct_facet_question_completion_triples':596,'manual_interface_families':38,'variant_facets_read':16,'exact_source_actions_reviewed':46,'completed_scoped_operands_explicit':11},
 'recommendation':{
  'all_2272_receiver_passes_substantive':True,
  'meaning':'Each carried literal commitment has a fresh substantive changed-donor/source-hypothesis applicability investigation identifying its registered producer and exact missing input. This is the protocol blocked/prospective-probe sense, not a construction or full-predicate-success sense.',
  'all_2272_original_predicates_executed':False,
  'new_2272_independent_constructions':False,
  'generic_peer_propagation_accepted_as_substantive':False,
  'shared_family_independent_credit':0,
  'all_full_parent_questions_closed':False,
  'root_adjudication_required':True},
 'evidence':[overlay,all89,pin(str(D/'full-facet-interface-families-v1.json')),pin(str(D/'literal-variant-qualifications-v2.json')),pin(str(D/'family-next-test-qualifications-v2.json')),pin(str(D/'completed-scoped-operands-v2.json')),pin(str(D/'exact-guard-controls-v1.json')),pin(str(D/'independent-marking-shear-review-v1.json')),pin(source),pin(selector),pin('campaign-code/theory425/root/gram-quotient-adapter-output-v1.json')],
 'selected':pin(sel),'root_semantic_qualification':pin(qual),
 'publication_base':pin('campaign-code/theory425/publication-engineering/assembled-v4/assembly-report.json'),
 'mandatory_operative_qualifications':[
  'Original full chains, cochains, periods, metrics, state/core and coefficient/variance interfaces remain pending where absent; completed scoped data do not close a broader parent.',
  'Consume174/312 fixed catalogue,132 unique irreducible supports,232 bounded CM19 census,9 analytic theta sections/chosen matrices, A5/J7 target F,V and six C49 loop coordinates as completed scoped inputs. Remaining equations, source comparisons and geometric markings are explicit.',
  'Correct Gaussian stationary branch is A=0,D=exp(r^2/2). Original unsuspended P2 normal-state obstruction is distinct from its historical suspension. Current octic x2-form carrier is distinct from historical Eplus/Ciani.',
  'The new corrected80-gap Work2 chamber is one parameter. The actual425 input is not374 invariant f. Consume old374 exact deterministic selector obstruction and375 law/rigidity results; no new credit or arbitrary bounded-selector impossibility.',
  'Consume374 native Laurent4 chain extension; written first-Postnikov identification and original cross-receiver/twisted descent remain separate.',
  'The C49 marking shear proves pairing+pushforward+saturation do not uniquely determine original marking. It is no ambient98/Hodge/algebraic automorphism theorem. Missing cellular2-chain homotopies remain missing.',
  'The fresh Gram quotient adapter is a separately checked portable linear-algebra ingredient. Its source algebraic generator-cycle premise is not imported; the full degenerate6Gram is refused and four radical coordinates retained.',
  'Source aliases are canonical identities; the three new watch identities receive zero first-intake credit, and companions/shared consumers receive zero independent source-execution credit.'
 ],
 'bounded_depth':[
  'Read all89 selected receiver/statement/residual scopes and all557 original facet questions; read all596 distinct literal question/completion variants, including16 IDs with differing variants.',
  'Manually compared current producers with38 named original interface families; read all46 root source-specific applicability comparisons and exact missing tests.',
  'Independently reconstructed the new all-integer C49 marking-shear guard using K^2=0 and index2 lattice plus halfsum; no replay of the entire98-dimensional geometric proof.',
  'Did not replay all source papers, all387k references, every discovery consumer, or independent mathematical producer proofs already reviewed. No trained model or full native search realization inferred.'
 ],
 'effort':{'substantive_minutes_estimate_cumulative':40,'administrative_packaging_minutes_excluded':True,'estimate_not_clock_measurement':True,'source_execution_minutes':0,'new_source_execution_credit':0,'new_independent_original_construction_credit':0,'explanation':'Receiver-local applicability research, literal-variant comparison, exact guard controls and the independent marking ambiguity proof. Source46 and native-selector effort belongs to their own authors and is not double-counted.'},
 'automatic_promotions':0,'root_adjudicated':False}
report=save('advisory-review-v3.json',review)
text='''Theory425 semantic continuity review: PASS with operative qualifications.\n\nAll89 scoped records and all596 distinct literal question/completion variants were checked. The2272 pending occurrences receive38 shared changed-producer interface investigations, supplemented by46 original source-action comparisons and the explicit native-selector and C49 marking guards. This supports a substantive-pass decision in the protocol sense of a precise blocked or prospective applicability probe. It does not certify2272 independent constructions or successful execution of their full original predicates.\n\nThe final overlay preserves exact original questions, completion tests, coefficient/variance guards and registered missing producers. Six umbrella occurrences now point to the full46 source-specific root investigations. No generic peer-result propagation is accepted as a substantive test. Shared families receive zero duplicate execution credit.\n\nEleven completed scoped operands have explicit lifecycle metadata. In particular, consume174/312, the132 uniquely irreducible supports, the232 bounded CM19 census,9 analytic theta sections and chosen clock/shift, A5/J7 target F/V, six C49 loop coordinates, and the old374 selector/chain-extension results. Their broader equations, source comparisons, original markings, state/core interfaces, all84 phase directions, cellular homotopies and higher descent remain pending. The source46 and selector addenda resolve the last two finite semantic gaps found during this audit.\n\nThe fresh C49 ambiguity proof supplies a useful guard: infinitely many integral identifications preserve its restricted pairing, pushforward and saturated lattice. Those invariants therefore cannot choose the missing original Work2/poly/object marking. The quotient-Gram adapter retains the radical and explicitly does not inherit the source theorem's algebraic-cycle premise.\n\nThis extends the historical initial review, which covered17 interfaces and86 occurrences; it does not retroactively alter that bounded report. Root adoption is required. Source-execution credit for this review is0. Cumulative substantive effort is estimated at40minutes, excluding administration and other agents' work.\n'''
(D/'advisory-review-v3.md').write_text(text)
# The seal includes all own files except itself; references to external packets remain pinned above.
manifest={'schema':'Theory425SemanticReviewSeal-v3','files':[pin(str(p)) for p in sorted(D.iterdir()) if p.is_file() and p.name!='review-seal-v3.json'],'automatic_promotions':0,'root_adjudicated':False}
seal=save('review-seal-v3.json',manifest)
print(json.dumps({'review':report,'seal':seal,'overlay':overlay,'all89':all89},indent=2))
