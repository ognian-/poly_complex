"""Prepare explicit root advisory records; no authoritative atlas writes."""
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
TP=D/'execution-test-portfolio-v1.json'
tests={t['ordinal']:t for t in json.loads(TP.read_text())['tests']}
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def put(p,x):
 assert not p.exists(),p
 p.write_text(json.dumps(x,indent=2)+'\n')
S={
77:(
 'The actual Theory295-296 octic branch now has an exact degree-six elliptic isogeny over a finite algebraic parameter cover. Both rational coordinate maps specialize to the original alpha=phi-[2]; the native source quotient has degree16. The explicit reduced divisor D in Cs x Ct has projection degrees16 and96. Its product with each actual Fermat line pushes through the resolved degree64 map with multiplicity one, producing saturated target ideal specifications. The resulting ruled surface has degree896 and is not a complete intersection. Signed line combinations cancel the source factor classes at cycle level.',
 'Compute the original24 marked class columns and the inverse pullback exceptional corrections for these actual surfaces; compare the signed output to the prescribed marked delta. Expand target ideals/component data where needed and normalize bad fibers. Exact source equations and direct pushforward do not identify the original marked class or prove it nonzero.',
 ['octic/exact-moving-isogeny-output-v1.json','octic/native-source-graph-output-v1.json'],
 'octic/exact-moving-cycle-derivation-v1.md'),
79:(
 'The new source graph gives actual codimension-two octic cycles with direct pushforward multiplicity one. A degree calculation separates the unsigned ruled surface, degree896, from the old unprojected (2,2,4) complete intersection, degree16. The signed Tate combination has degree zero by its exact row/column cancellation. Thus none can silently replace the other in the original24-column comparison. The previously retained local multiplicity-eight and unrestricted ambient transition obligations remain distinct from the degree-six isogeny and degree64 rational map.',
 'Glue the original marked correction through unrestricted ambient transitions and compute all24 original global pullback columns, including resolution and exceptional terms. Compare the actual signed surface to the prescribed delta; retain all coefficient, orientation, multiplicity and special-fiber guards.',
 ['octic/exact-moving-isogeny-output-v1.json','octic/native-source-graph-output-v1.json'],
 'octic/exact-moving-cycle-derivation-v1.md'),
83:(
 'For the actual restricted Q8 preimage G and original chosen E8(-2) module M, the central -I acts by -I8. The central-order-two spectral sequence identifies H2(G,M) with H1(G/<-I>,M/2M). The actual lifted presentation gives 224 variables, relation rank216 and coboundary rank4, so the full restricted-preimage H2 is (Z/2)^4. This completes the previous injected-subgroup computation. Current geometry separately supplies an actual P15 embedding and positive polarized dual for the mixed quotient; current Work2 gives a discriminant obstruction to treating its nonuniform Gram metric as a scalar compatible Hodge metric.',
 'Extend the chosen module to the full120 quotient using actual representation data, construct coefficient-one nonsplitting detectors and higher geometric cellular/bar/cup/deRham comparisons. Preserve original134, signedF3/F3d, inverse subdivisions and specified metric/phase predicates. The full restricted H2 result is an input, not a geometric H1 map.',
 ['marking/q8-preimage-h2-output-v1.json','../geometry/mixed-projective-output-v1.json'],
 'marking/mathematical-derivations-v1.md'),
88:(
 'The fixed full174 principal functions and original312 product witnesses remain completed inputs. The new moving octic construction supplies an actual non-complete-intersection degree896 target with saturated ideal specification and direct multiplicity-one pushforward. This is a forward construction beyond the previous conic domain; it does not invert arbitrary marked periods. The selected NS144 cover now has actual degree16 quotient functions to the genus-one tau cover, providing a concrete base for testing catalog-function descent. A separate exact scheme-intersection computation investigates the remaining three candidate reducible fibers of the original index2 K3 pencil.',
 'Construct the inverse marked-class-to-equations comparison, certified analytic precision/height bounds, family scalar transitions and general Chow/correspondence composition. Determine remaining pencil fibers, exact fiber parameters and generic Jacobian/torsor equations. Do not infer the octic target class from containment or the NS marking from a tau period curve.',
 ['octic/native-source-graph-output-v1.json','marking/cover-tau-functions-output-v1.json'],
 'octic/exact-moving-cycle-derivation-v1.md'),
89:(
 'On the actual selected coefficient-pair NS144 cover through(0,12), explicit rational functions satisfy s_minus^3=a-1 and s_plus^3=a+1. All144 original pair labels map to nine certified phase pairs with16 preimages each, compatible with actual original loop permutations. Valuations prove degree16; relative ramification is96, agreeing with genus49 to genus1. These are functions of the original conic coefficients, with no auxiliary root substituted for the cover.',
 'Compute the selected component prime ideal and normalized boundary charts, principal-function scalar transitions and Chow descent. Construct the actual transcendental rank4 system at0/infinity and the original relative18/special84/integral134 geometric cochain/cup/deRham and ordered-place comparisons. The NS-cover quotient does not supply the fullH2 period system.',
 ['marking/cover-tau-functions-output-v1.json'],
 'marking/mathematical-derivations-v1.md')}
guards=[
 'Actual original receivers, coefficient fields, marked places and variance are retained; changed receivers are explicitly named.',
 'Exact computation, written proof, separately callable checkers, native composition and formal verification remain distinct.',
 'Original broad predicates and discussion commitments remain pending except explicitly completed subclauses.',
 'No general Hodge conjecture, arbitrary cycle reconstruction, ambient rationality or literature novelty claim follows.'
]
for role,ordinals,sub in [('root-octic',[77,79],'octic'),('root-marking',[83,88,89],'marking')]:
 records=[]
 for n in ordinals:
  statement,debt,files,proof=S[n];t=tests[n]
  records.append(dict(id=f't418-{role}-{n}',ordinal=n,lane=role,record_kind='scoped-result',actual_receiver=t['actual_receiver'],statement=statement,construction=statement,evidence=[pin(D/p) for p in files],proof=pin(D/proof),guards=guards,remaining_operand=debt,next_exact_test=debt,source_ids=t['source_action_ordinals'],parent_commitment_ids=t['missing_registered_producer']['registered_commitment_ids'],full_current_test=ref(TP,f'/tests/{n-1}'),inherited_qualified_guards=ref(TP,f'/tests/{n-1}/current_qualified_guards'),authority='written-proof-exact-and-interval-computation-pending-final-root-admission',authority_class='written-proof-exact-and-interval-computation',full_parent_closed=False,broader_parent_closed=False,full_original_predicate_closed=False,completed_results_are_inputs=True,native_ports=0,native_composable=False,semantic_executable=False,root_adjudicated=False,automatic_promotions=0))
 out=D/sub/'proposed-records-v1.json'
 put(out,dict(schema='Theory418RootProposedRecords-v1',records=records,automatic_promotions=0))
 put(D/sub/'successor-tests-v1.json',dict(schema='Theory418RootSuccessorTests-v1',unopened=True,tests=[dict(ordinal=r['ordinal'],id=f"t419-{role}-{r['ordinal']}",actual_receiver=r['actual_receiver'],next_exact_test=r['next_exact_test'],missing_registered_producer=dict(exact_required_input=r['remaining_operand'],registered_commitment_ids=r['parent_commitment_ids']),current_result=ref(out,f'/records/{i}'),all_original_completion_predicates_preserved=True,all_original_source_and_discovery_consumers_retained=True,automatic_promotions=0)for i,r in enumerate(records)],automatic_promotions=0))
print('Prepared five root advisory records; no atlas mutation')
