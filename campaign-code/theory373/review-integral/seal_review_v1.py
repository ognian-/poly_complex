"""Seal this advisory review; never updates campaign authority."""
from pathlib import Path
import json,gzip,hashlib,re,datetime,subprocess
O=Path(__file__).resolve().parent;R=O.parents[2]
def can(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(path):
 p=R/path;b=p.read_bytes();return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,obj):
 (O/name).write_text(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
def ref(path,pointer,obj):return dict(manifest=pin(path),json_pointer=pointer,canonical_sha256=hashlib.sha256(can(obj)).hexdigest(),full_record_preserved=True)
src_path='campaign-code/theory373/review-integral/corrective-literal-source-reads-v1.json.gz'
source=json.loads(gzip.decompress((R/src_path).read_bytes()))
assert len(source['actions'])==22 and len(source['anchors'])==42 and not source['failures']
text=(O/'corrective-investigations-v1.md').read_text()
pieces=dict((int(n),body.strip())for n,body in re.findall(r'(?ms)^(\d+)\. (.*?)(?=^\d+\. |^## Corrected receiver classes)',text))
assert set(pieces)==set(range(22))
actions=[]
for i,a in enumerate(source['actions']):
 actions.append(dict(global_action_ordinal=i,commitment_id=a['commitment_id'],
  literal_action_and_every_source_guard_ref=ref(src_path,f'/actions/{i}',a),
  actual_bound_source_anchor_ids=a['source_anchor_ids'],
  manual_receiver_local_mathematics=pieces[i],
  source_premise_test=True,full_original_question_preserved=True,
  imported_global_source_proof_certified=False,automatic_promotions=0,
  broader_parent_closed=False,literal_action_closed=False,
  disposition='bounded source-premise/operand compatibility test; scoped successes retain all missing original endpoints'))
write('corrective-literal-actions-v1.json',dict(schema='Theory373IntegralLiteralSourceCorrectives-v1',
 automatic_promotions=0,action_count=22,source_anchor_count=42,actions=actions,
 grouping='each literal action has its own source-premise test, never a keyword/parent classifier'))

inv_path='campaign-code/theory373/integral-history/operative-inventory-v1.json.gz'
inventory=json.loads(gzip.decompress((R/inv_path).read_bytes()))
extra={1:'Actual compiler/address projection and every swept seam remain required; collision says a product-only history projection cannot supply them.',
 19:'Values/Jacobian/Hessian on the original affine branch with prefix guards remain required; native digit distinction is not an affine jet adapter.',
 47:'Full-tail row inverse can remain injective on its admitted domain; product-only coarse decoding fails and normal blank-tail initialization is separate.',
 70:'Distinct old position/digit state must be retained with arity/status; no claim that every finer state observer is impossible.',
 88:'Actual whole-box diagonal map, every oriented face and integral chain square remain required; same product is no face/cofibration map.',
 115:'Higher filler endpoint/seam/attaching maps and coefficient guards remain required; the collision constrains only a product-only history projection.',
 170:'Literal rho/state code, prefix branches and both floor seam sides remain required; real smooth shear cannot stand for stopped compiler conjugacy.',
 310:'The source graph/clique/group presentation and legal transformation class remain required; Heisenberg class-two agreement is no faithful free-word equivalence.',
 485:'Original all-box singular-chain/forcing/observer maps and actual conditional laws remain required; no initialized reachability or prescribed-force detector is supplied.',
 509:'One measurable family of all checkpoint encoders/decoders, neighborhoods and full histories remains required; coarse representative choice fails for the fine observer.',
 609:'The true tagged source transition and whole-box routing remain required; admitted collision traces do not assert reachability from the fixed initialization.',
 445:'Based-free polynomial resolution, endpoint lifting and quantitative integral correction remain required; the contradiction concerns only an injective integral degree-preserving Frobenius square.',
 580:'The actual integral filtered complex, incoming image/quotient and transition/derived-limit comparisons remain required; a Frobenius obstruction does not supply that filtration.',
 600:'Actual characteristic-two field/equations and prime-to-p observer map remain required; arithmetic Frobenius, Cartier and crystalline actions remain distinct.'}
classes=[]
for facet,indices,common in [
 ('t368-characteristic-two-Milnor-Frobenius-nonnaturality',[445,580,600],
  'Can the same injective degree-preserving integral Milnor map intertwine actual f2^* with arithmetic characteristic-two Frobenius? No: beta1/B0 gives1 versus0.'),
 ('t364-recorder-heisenberg-history-collision',[1,19,47,70,88,115,170,310,485,509,609],
  'Can an observer factoring only through the untruncated Heisenberg history product recover the admitted fine digit histories? No: same(2,2,2), distinct actual right codes.')]:
 rows=[]
 for i in indices:
  b=inventory['incidences'][i];row=b['original_operative_row'];assert row['facet_id']==facet
  original=json.JSONDecoder().raw_decode(row['guards'])[0]
  question=original.get('exact_prepared_remaining_mathematics',{}).get('full_original_question')
  rows.append(dict(binding_ordinal=i,commitment_id=row['commitment_id'],facet_id=facet,
   exact_full_binding_ref=ref(inv_path,f'/incidences/{i}',b),
   full_original_guard_ref=ref(inv_path,f'/incidences/{i}/original_operative_row/guards',row['guards']),
   full_current_context_and_guards_ref=ref(inv_path,f'/incidences/{i}/current_context',b['current_context']),
   all_history_occurrences_ref=ref(inv_path,f'/incidences/{i}/complete_context_occurrences',b['complete_context_occurrences']),
   full_original_question=question,assessment_of_differing_mathematical_hypotheses=extra[i],
   current_common_question_checked=common,broader_parent_closed=False))
 classes.append(dict(facet_id=facet,common_mathematical_question=common,bindings=rows,
  grouping_guard='Only the common current question is grouped; every different original parent question, coefficient, domain and current guard remains separately pinned and assessed.'))
write('corrective-affected-binding-classes-v1.json',dict(schema='Theory373IntegralAffectedReceiverCorrectives-v1',
 automatic_promotions=0,classes=classes,affected_bindings=14,
 nonclaim='These14 facet-specific corrections and22 literal source tests do not certify the remaining628 bindings as individually investigated.'))

# Exhaustive role index preserves all questions without falsely assigning a
# repeated parent/source premise test to a different facet-local question.
class_rows={r['binding_ordinal']:(ci,ri,r)for ci,c in enumerate(classes)for ri,r in enumerate(c['bindings'])}
action_by_parent={a['commitment_id']:i for i,a in enumerate(actions)}
routes=[]
for i,b in enumerate(inventory['incidences']):
 row=b['original_operative_row'];c=b['current_context'];a=action_by_parent.get(row['commitment_id'])
 route=dict(binding_ordinal=i,commitment_id=row['commitment_id'],facet_id=row['facet_id'],
  full_original_current_and_history_binding_ref=ref(inv_path,f'/incidences/{i}',b),
  current_question_and_exact_operand_ref=ref(inv_path,f'/incidences/{i}/current_context/current_remaining_operand',c.get('current_remaining_operand')),
  current_full_guards_ref=ref(inv_path,f'/incidences/{i}/current_context/current_receiver_guards',c.get('current_receiver_guards')),
  inherited_substantive_pass_claim='not established by the30 repeated parent probes or oneC5 family',
  automatic_promotions=0,broader_parent_closed=False)
 if a is not None:
  route['literal_source_premise_corrective_ref']=dict(path='campaign-code/theory373/review-integral/corrective-literal-actions-v1.json',json_pointer=f'/actions/{a}')
  route['source_corrective_scope']='Exact literal parent/source premise tested. Applicability to this distinct facet-local current question requires the separate current guards; this reference alone supplies no facet proof.'
 if i in class_rows:
  ci,ri,r=class_rows[i]
  route['receiver_local_corrective_ref']=dict(path='campaign-code/theory373/review-integral/corrective-affected-binding-classes-v1.json',json_pointer=f'/classes/{ci}/bindings/{ri}')
  route['role_status']='common current receiver question tested; differing parent hypotheses assessed; remaining endpoints pending'
 else:
  route['role_status']='full question/guards preserved; individual current receiver investigation not certified by this bounded reviewer'
 routes.append(route)
assert len(routes)==642
write('all642-binding-role-index-v1.json',dict(schema='Theory373IntegralExhaustiveBindingRoleIndex-v1',
 automatic_promotions=0,bindings=routes,binding_count=642,facet_specific_correctives=14,
 authority='Exhaustive honest role/index routing; not642 substantive independent mathematical probes',
 reopening='Root may bind other reviewed role packets to pending rows; only actual receiver-local tests respecting every guard can discharge them.'))

math=json.loads((O/'independent-math-v1.json').read_text());coverage=json.loads((O/'independent-coverage-v1.json').read_text())
assert math['status']=='PASS_WITH_WRITTEN_QUALIFICATIONS' and coverage['input_seal_verified']
inputs=[pin('campaign-code/theory373/integral-history/advisory-seal-v1.json'),pin(inv_path)]
for name in ['native-averaging-derivation-v1.md','native81-translation-projector-v1.json',
 'native-hspace-obstruction-v1.md','hspace-deck-action-witness-v1.json',
 'receiver-local-deck-derivation-v1.md','foundation-address-qualification-v1.json',
 'source-pins-v1.json','hatcher-chapter4.pdf']:
 inputs.append(pin('campaign-code/theory373/root/primary-sources/'+name))
review=dict(schema='Theory373IndependentIntegralFinalReview-v1',
 status='SCOPED_MATHEMATICS_RECONSTRUCTED_WITH_SUBSTANTIVE_COVERAGE_BLOCKER_AND_BOUNDED_CORRECTIVES',
 role='fresh skeptical integral/history and ROOT extra-math reviewer',authority='advisory; root adjudication required',
 automatic_promotions=0,authoritative_mutations=0,commits_by_reviewer=0,native_ports=0,formal_proofs=0,
 inputs=inputs,mathematical_verdict=math,
 foundation_qualification={'official_source':'https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf',
  'addresses':'4.1 higher covering;4.2 products;4.8 CW approximation;4.12 connectivity; original4.32 is group isomorphism, canonical naturality4.37;4.38 optional relative characteristic basis',
  'pointed_guard':'Deck transformations move basepoint. Identify via a whisker; simply connected universal cover makes the path identification unambiguous. Use pointed multiplication and pointed unit homotopies.',
  'alternate_derivation':'4.38 for(T4,X): free Z[Z4] relative pi4 on81ambient characteristic4cubes; pi4(T4)=pi3(T4)=0; pair LES gives pi3(X). Four-cells remain ambient, not attached to X.',
  'authority':'written source-grounded proof plus independent boundary/module computations; no formal kernel proof'},
 averaging_guard='Stored column-major E acts on homology H3; dual cohomology uses E^T. E[0,80]=-1/3 versus E[80,0]=0. Least denominator3 and invariant compact image3Z4 forbid an integral equivariant quotient section.',
 original_carrier_guard='Original affine Fermat carrier/coefficients and original recorder endpoints remain distinct from actual C5/J(C5) punctured target; rank84 equality supplies no adapter.',
 hspace_guard='Two pointed homotopy units force trivial pi1 action on pi3; (t0-1)e0 is nonzero. No associativity assumption is needed. Changed Moore-loop carrier is positive and separate.',
 coverage_verdict=coverage,
 blockers=[{'id':'substantive-facet-coverage','severity':'claim-boundary',
  'statement':'642 intact records and exact701 exposure hashes do not establish642 receiver-local mathematical tests: first pass has30parent probes and one source-guard sentence; C5 addendum has one repeated mathematical family.',
  'corrective_scope':'All22 literal source actions received exact-source premise tests; two concrete mismatched receiver classes received14 full-guard corrections. Other binding families require root/other-lane mathematical assessment or honest pending successor status.',
  'falsifier':'For each claimed covered current question, identify a actual named operand/premise/counterexample or exact construction respecting every original/current guard, with different hypotheses explicitly assessed.'},
 {'id':'post-feedback-anchor-read','severity':'qualification',
  'statement':str(coverage['post_feedback_source_read_qualification']['new_selected_request_source_pairs_with_undelivered_anchor'])+' newly selected request-source pairs have an anchor absent from the first-pass delivery. Exact lexical exposure is verified; fresh reading of all later selected premises is not established.',
  'falsifier':'Supply pinned bounded reads of the later selected source premises before claiming source applicability.'}],
 semantic_mismatch_corrections=['Binding1 history-collision is not a periodic-prism test; actual equal-Heisenberg/different-digit witness supplied.',
  'Binding600 characteristic-two naturality is not a complex[3] cover or characteristic-three warning; actual integral f2/beta1 square supplied.',
  'Use homology-zero but nonnull/higher-module-nonzero; a pi3 class is spherical by definition.'],
 scoped_extra_scalar_radial={'proof':'corrective-investigations-v1.md#radial-observer-proof-and-limits',
  'receipt':'corrective-witnesses-v1.json/scalar_radial_disintegration',
  'formula':'E(f)(y)=1/2 sum_adjacent_c integral_0^1 4t^3 f(c+t(y-c))dt',
  'measure':'Haar/Lebesgue period coordinates on Uc; density1/12 relative to period-coordinate face area; physical induced area needs its face Jacobian',
  'guards':'scalar L∞ probability algebras modulo null seams and centers; positive/unital/normal; translations permute rays. No map on H3 is asserted.',
  'remaining_debt':['B tensor/native coefficient realization','original81 observer/core','actual heat/Gamma naturality square','physical forcing and initialized state'],
  'falsifiers':['Change volume weight: conditional branch and t law must change','Use physical face area without its Jacobian','Claim domain equality from measure disintegration']},
 successor_policy='All30 broader parents and22 literal actions remain pending; preserve every original/current guard and inherited source debt. No benchmark or force realization is closed here.')
write('review-v1.json',review)
summary='''# Independent integral/history review

Advisory review: the scoped integral mathematics passes independent reconstruction.
The native punctured carrier, Laurent pi3=Z[Z4]^81, finite translation average,
periodic metric/cotangent/prism and fresh Work2 certificates are consistent.
The least denominator is3 and no integral equivariant section exists. The
projector is a homology matrix; cohomology uses its transpose. The pointed
deck action rules out a multiplication with two pointed homotopy units.
Whole blank-tail initialization is singular for the diffuse24-symbol law.

The substantive coverage flag needs qualification.642 physically intact bindings
contain30 repeated parent probes, and the C5 addendum contains one repeated
probe.701 exact source-first and postfeedback score lists/hashes are verified;
2919 later selected request-source pairs lack an anchor in the first delivery.
This is exposure evidence, not all642 receiver-local mathematical investigations.

Corrective investigations address all22 literal source actions through their
actual pinned source premises. Two mismatched classes additionally receive14
full-guard binding assessments: the actual characteristic-two integral square
gives beta1(f2(B0))=1 versus8beta1(B0)=0; the recorder words i0i1i1i0 and
i1i0i0i1 have equal untruncated Heisenberg product(2,2,2) but different literal
right digit codes. No original parent is closed.

An extra positive scalar Haar conditional operator is derived for the actual
radial retraction. Its density1/12 uses period-coordinate face area; physical
metric area needs a Jacobian. The B-coefficient/native model, original81 core,
actual heat/Gamma square, forcing and initialized-state comparison remain pending.
The operator makes no claim about H3 periods or analytic domains.

See review-v1.json for exact witnesses, guards, blockers and falsifiers;
corrective-investigations-v1.md retains the22 source-specific derivations.
No authoritative mutation, commit, native port or formal kernel proof occurred.
'''
(O/'review-v1.md').write_text(summary)
artifacts=[pin(str(p.relative_to(R)))for p in sorted(O.iterdir())if p.is_file()and p.name!='review-seal-v1.json']
seal=dict(schema='Theory373IndependentIntegralReviewSeal-v1',
 sealed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
 current_workspace_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),
 inherited_integral_seal_sha256='40a2d4b7955e58c9912361862a2f8231da2d91e72036a20bbb508a3792dc2e85',
 authority='advisory; no automatic promotion',automatic_promotions=0,artifacts=artifacts,inputs=inputs)
write('review-seal-v1.json',seal)
print(json.dumps(dict(artifacts=len(artifacts),seal=pin(str((O/'review-seal-v1.json').relative_to(R))),source_actions=22,affected_binding_correctives=14)))
