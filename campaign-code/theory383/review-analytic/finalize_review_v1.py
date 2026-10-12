from pathlib import Path
import json,gzip,hashlib,copy
P=Path(__file__).resolve().parent;ROOT=P.parents[2];A=P.parent/'analytic'
def read(p):return json.loads(p.read_text())
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,d):(P/n).write_text(json.dumps(d,indent=2)+'\n')
seal=read(A/'primary-seal-v1.json');verified=[]
for p in seal['files']:
 f=ROOT/p['path'];b=f.read_bytes();assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256'],p
 verified.append(p)
# Verify actual read-only source contents against pinned literal excerpts.
spans=[]
new=read(A/'new-source-exposure-v1.json')
for r in new['selected_primary_source_spans']:
 q=r['pin'];f=ROOT/q['path'];b=f.read_bytes();assert len(b)==q['bytes'] and hashlib.sha256(b).hexdigest()==q['sha256']
 lines=b.decode().splitlines(); excerpt='\n'.join(lines[r['start_line']-1:r['end_line']]);assert excerpt.rstrip()==r['literal_excerpt'].rstrip()
 spans.append(dict(pin=q,start_line=r['start_line'],end_line=r['end_line'],literal_verified=True))
source_exposure=read(A/'literal-source-exposure-v1.json')
for r in source_exposure:
 for q in r['fresh_literal_source_spans']:
  f=ROOT/q['path'];b=f.read_bytes();assert len(b)==q['bytes'] and hashlib.sha256(b).hexdigest()==q['sha256']
  excerpt='\n'.join(b.decode().splitlines()[q['start_line']-1:q['end_line']]);assert excerpt.rstrip()==q['literal_excerpt'].rstrip()
  spans.append(dict(pin={k:q[k] for k in ['path','bytes','sha256']},start_line=q['start_line'],end_line=q['end_line'],literal_verified=True,inventory_ordinal=r['inventory_ordinal']))
write('integrity-and-source-checks-v1.json',dict(primary_pins_verified=len(verified),primary_seal=pin(A/'primary-seal-v1.json'),source_spans=spans,source_files_verified=len({q['pin']['path'] for q in spans}),mirror_read_only=True,automatic_promotions=0))
records=read(A/'candidate-records-v1.json')
qual=[
('ADMIT','An actual finite map on a declared product-bit law; physical source provenance remains external. Integer shapes only. The observer is the unshifted partition Hessian, and failures are included unconditionally.'),
('ADMIT','An explicit original full-metric finite-amplitude upper witness at the stated q and epsilon. It neither proves a global optimum nor all-q or unrestricted ancillary stabilization.'),
('QUALIFY','C1-type relative quotient CP estimates with leading constant one; finite coefficient size and a declared uniformly integrable normal domain. The finite quotient has not been realized by a Dirac commutator, so the source spectral-triple theorem is not imported.'),
('ADMIT','A stationary two-time fraction conditional kernel and coordinate-derived post-zero restart; no autonomous fraction semigroup, continuous boundary angle, or iid succession of excursions.'),
('ADMIT','Joint h->infinity, delta->0 asymptotic on the fixed lattice with full 2n multiplicity. Connection period and killed H1 class remain distinct; generator intertwining is for the pulled metric only.'),
('ADMIT','Original continuous-Thorin u=2 inversion, with trusted Arb range arithmetic and explicit continuous tails. No finite Fox-H list or all-u extension; independent floating diagnostics are not rigorous quadrature certificates.'),
('ADMIT','Original u=2 law on two disjoint product-coordinate families, with all finite stops and exact-law premise retained. Countably many interior-accumulating damping equations identify a probability law; a finite list does not.')]
reviews=[]
for i,(r,(v,g)) in enumerate(zip(records,qual)):
 reviews.append(dict(record_id=r['record_id'],recommendation=v,reviewed_statement=r['statement'],mandatory_qualification=g,guards=r['guards'],retained_residual=r['residual'],independent_reconstruction=dict(path=str((P/'fullreview-v1.md').relative_to(ROOT)),section=i+1),source_authority='receiver-local independently reconstructed mathematics; directed computations retain library trust',root_adjudicated=False,native_composable=False,automatic_promotions=0))
write('review-v1.json',dict(schema='Theory383AnalyticIndependentReview-v1',status='COMPLETE-ADVISORY',records=reviews,mathematical_rejections=0,mandatory_record_qualifications=1,independent_checks=pin(P/'independent-checks-v1.json'),public_service_checks=pin(P/'service-checks-v1.json'),full_review=pin(P/'fullreview-v1.md'),automatic_promotions=0,native_composable=False))
# Every comment was independently assessed against the named primary application.
comments=[
'Integration by parts gives exactly the weighted boundary flux. The shear changes the metric in that term despite preserving the volume; normalizing states does not give the force.',
'Gamma disintegration and stationary posterior sampling are genuine probability laws. Neither is a deterministic decoder of an initialized tape; a separately reviewed new register must receive a later pass.',
'Exact pullback of theta and the full quadratic tensor gives the mode-energy factor five. The metric comparison is for a nonfaithful quotient, not original81.',
'Finite amplitude and dimension-independent CP norm bounds are established, but BKM weights depend on ancillary eigenvalue ratios. A scalar deck eigenvalue does not eliminate that dependence.',
'Dunford–Pettis with weak closure proves compactness on capped normal densities. Concentrating densities show why the full normal state family is excluded.',
'The negative finite defect uses the correct lower-mass and upper-entropy bounds. A certified upper witness does not establish the infimum or all parameter values.',
'Jump logarithmic divided differences and local square-root energy are different expressions. A density cap controls entropy but leaves time-zero production integrability open.',
'Stieltjes rate mixing and disjoint product coordinates give the exact u=2 law and independent finite maps. The physical randomness and unrestricted jump envelope remain external.',
'Gamma-to-Dirichlet disintegration and rejection yield the integer conditional producer. The variance infimum formula proves the 4g^2(d+beta) bound including failed stops.',
'The branch cut has the essential 1/r factor for the rate law. The positive inversion and contour certificate evaluate the entire original random-mean factor at u=2.',
'All five services have independently checked boundary and changed cases. Admission remains root-local and gives checked instances only; no native composition follows.',
'The logarithmic rate derivative is bounded by one, yielding the mesh bound. The omitted near-zero integral and exponential tail are controlled; this is only Laplace-observer approximation.',
'Posterior resampling supplies a law of forgotten coordinates, not an inverse to forgetting. The stationary kernel is not a fraction Markov semigroup.',
'Higher-degree posterior correlations and conditional covariance distinguish retained laws having the same numerical total. They do not construct the original metric/operator attachment.',
'Common rate shift is an exact null direction; changing relative rates or shapes changes the conditional law. Algorithmic rejection counts and geometric multiplicities have different types.',
'Finite samplers expose independent source coordinates and fallback but do not decode a tape. Root must incorporate separately reviewed extra-register or projective EML producers before freezing the residual.',
'The Fisher common-shift degeneracy and determinant-preserving metric shear are explicit distinct tests. Applying either to Work2 requires its actual marked primal/dual objective.',
'Contact pullback and radial memory have no disk moduli or brane map in their outputs. Their concrete changed generator is a valid guard test on a proposed categorical adapter.',
'Duhamel, Clifford norm control and quotient infimization prove the return estimate. Mixing fixes the seminorm constant, while finite spectral realization remains absent.',
'The vector strong Markov restart at zero gives the whole future coordinate law; X/S is defined on positive excursions only. The zero set does not enumerate iid excursions.',
'The uniform j-integral comparison retains 2n and yields the zeta residue. Delta sqrt(h) is the actual fixed-lattice crossover, and delta log n measures escaping spectral labels.',
'The symmetric metric gains the displayed off-diagonal term. Equality of an alternating form or determinant cannot supply a positive Kähler metric or the marked state map.',
'Differentiating the actual quadratic shear three times yields the 6va term. Killing it requires the specified filtration quotient; the unscaled operation is not inferred native.',
'Independent bit-indexed maps have a declared stochastic forcing source. They do not give an original initialized decoder; separately reviewed new register constructions must change this residual only by explicit later application.',
'An entire random-mean Mellin factor is computed from the original measure. A finite third jet does not determine that factor without an actual source-to-law map.',
'The identity theorem applies at the interior accumulation point 1. Finite feature annihilators preserve positivity after a small perturbation, so finite feature equality remains insufficient.',
'Normalized central spectral probability has a different limit from both raw central mass and geometric Haar state. The original marked trace/core map is still a separate operand.',
'Physical branch derivatives and local curvature coefficients are independently computed and differ in character. Higher heat coefficients and source hypotheses remain explicit.',
'The repaired CP pair gives state estimates, while the volume-preserving shear changes forces through the full metric. Dynamics and seam gluing require their actual equations.',
'The coordinate boundary carries no continuous angle, while the central connection period is nonclosed-form data and has zero H1 class. Those two boundary notions cannot be conflated.',
'Finite-rank normal compactness and real contact transport do not provide a complex Kähler carrier. Source curvature and no-mass-loss assumptions remain unfulfilled.',
'Shape sum, number of simplex coordinates, Fisher rank and trial count enter different verified formulas. No native geometric dimension follows from identifying those integers.',
'The contact shear, Clifford seminorm and Fisher covariance act on different typed tensors. An alternating-form identity is insufficient for their symmetric metric and state maps.',
'A convex mixture of CP maps need not be multiplicative. The return repair proves a seminorm contraction, not an algebra return or higher coherent multiplication.',
'The displayed integral prismatic source candidates have different coefficients and variance from the analytic limits. Their own independent review and root admission are required before any new cross-line clause.',
'Contact periods, physical Ricci lengths and critical spectral scaling can be evaluated together but have distinct normalizations. Original H1 loss and metric change remain mandatory guards.',
'An analytic smooth core and a positive CP map do not supply integral Frobenius or filtration data. Prismatic statements here are advisory cross-line inputs only.',
'A trace-preserving CP adjoint preserves a density cap. Group augmentation provides no such density or full metric-dependent Fourier generator.',
'The lowest two active branches have zero separation at the explicit crossing and opposite derivative signs. Restrict a smooth source application away from that crossing.',
'The central 2n multiplicity and Fourier shear are actual label data. Neither total mass nor a matching dimension provides the original81 expectation decomposition.',
'Physical differentiation uses hprime=4/h^2. Composition with Psi includes its second derivative as well as the branch acceleration; the minimum is not C1 at the crossing.',
'The real scalar multiplier maximum proves an L2 bound only. Weak-star L-infinity analyticity needs a uniform complex-sector kernel or an equivalent correct norm estimate.',
'A stationary coupled coordinate history and two independent sampler histories have different joint laws. Neither shared marginals nor equal literal words changes the declared dependence semantics.',
'The quotient CP correction has constant one after Egeo mixing and C_D tends to one. Source finite Fourier commutator realization and original kernel guards remain separate.'
]
assert len(comments)==44
groups=read(A/'actual-guard-probe-groups-v1.json');facets=read(A/'actual-facet-probes-v1.json');bindings=json.loads(gzip.decompress((A/'actual-binding-probes-v1.json.gz').read_bytes()));payload=json.loads(gzip.decompress((A/'assigned-payload-v1.json.gz').read_bytes()))
key=lambda b:(b['commitment_id'],b['facet_id'])
assert len(bindings)==953 and {key(b) for b in bindings}=={key(b) for b in payload['incidences']}
assert len({key(b) for b in bindings})==953 and len(facets)==258 and len(groups)==44
assert len({b['commitment_id'] for b in bindings})==17
common=[
 'Every literal historical receiver guard remains in force; the reviewed current clause refines only its named operand. No original parent is closed.',
 'These rows are applications of shared mathematical families, not independent experimental or training examples.',
 'Original metric, coefficient, state, marking, domain and dependence conventions are retained. Changed receivers require explicit comparison maps.',
 'Written and separately callable authority is distinct from native composition; automatic_promotions=0.',
 'Cross-line claims require the producing lane independent review and root admission. Analytic proximity cannot promote integral, geometric or prismatic claims.'
]
frows=[]
for i,g in enumerate(groups):
 assert g['family_index']==i
 overrides=[]
 if i in [1,15,23]:overrides.append('Do not freeze a blanket missing-extra-register statement after a separately admitted integral-history producer changes that input. Require its later receiver-local pass while retaining the full original decoder obligation.')
 if i in [18,43]:overrides.append('C1 means a relative CP pair for the quotient seminorm here, not admission under the finite spectral-triple source theorem.')
 if i in [20,26]:overrides.append('K(3)/A3 is the joint delta->0 asymptotic. For fixed positive delta retain K(u)/A(u); the zero central-fraction conclusion still holds.')
 if i in [34,36]:overrides.append('Root prismatic statements are pending their own independent mathematical review; they supply no accepted analytic coefficient bridge.')
 frows.append(dict(family_id=g['probe_id'],primary_probe_id=g['probe_id'],family_index=i,facet_indices=g['facet_indices'],verdict='bounded-application-accepted-with-retained-residual',reviewed_receiver_application=comments[i],primary_application_ref=dict(manifest=pin(A/'actual-guard-probe-groups-v1.json'),json_pointer='/'+str(i)),retained_residual=g['exact_remaining_operand'],theorem_application_guards=common,explicit_advisory_overrides=overrides,independent_result=False,automatic_promotions=0))
brows=[]
for b in bindings:
 gi=int(b['new_receiver_probe_id'].rsplit('-',1)[-1]);assert b['new_receiver_probe_id']==frows[gi]['primary_probe_id']
 brows.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],family_id=b['new_receiver_probe_id'],family_index=gi,mandatory_guards_ref='/families/'+str(gi)+'/theorem_application_guards',reviewed_application_ref='/families/'+str(gi)+'/reviewed_receiver_application',retained_residual_ref='/families/'+str(gi)+'/retained_residual',explicit_overrides_ref='/families/'+str(gi)+'/explicit_advisory_overrides',broader_parent_closed=False,automatic_promotions=0))
write('coverage-family-qualifications-v1.json',dict(schema='Theory383AnalyticCoverageReview-v1',families=frows,binding_qualifications=brows,parents=17,facets=258,bindings=953,source_actions=12,primary_binding_packet=pin(A/'actual-binding-probes-v1.json.gz'),primary_facet_packet=pin(A/'actual-facet-probes-v1.json'),automatic_promotions=0))
# Literal source mechanisms: mathematical hypotheses reviewed separately from file integrity.
source_comments={
3:('The exact third-jet shear has b_tprime=b_t+6v_w a_w+2w b_w; the highest-b symbol uses the full triangular Jacobian only after the declared quotient.', 'Global nonlinear transition, constant-rank lower-jet submodule and actual quotient/cotangent convention; no ampleness theorem is imported from a local symbol.'),
4:('The actual angular finite defect is a new upper witness outside the bare graph sector.', 'The source real PSD coefficient matrix, modularly paired edges and full original angular/ancillary minimization remain; a graph estimate is not the optimum.'),
5:('BKM divided differences in an accessible M3 tensor M3 corner depend on ancillary eigenvalue ratios even when the deck eigenvalue is constant.', 'All original invariant corners and endpoint-kernel comparisons, including ancillary references; no complete MLSI follows from the scalar witness.'),
6:('Real spectral multiplier bounds control the orthogonal L2 slice, not L-infinity or a complex sector.', 'An actual uniform complex-sector kernel/operator bound with the weak-star generator domain.'),
7:('The explicit physical-time gap switches at h_c and has opposite one-sided derivative signs.', 'A separated compact branch interval away from h_c, or a nonsmooth replacement; the source positive-gap antecedent fails at the crossing.'),
14:('Weighted integration by parts preserves volume cancellation but the contact shear changes the pressure quadratic form and normal flux.', 'Actual pulled forcing, pressure, weighted divergence and all seam boundary terms on the prescribed dynamics.'),
28:('The original u=2 positive rate mixture supplies independent finite legs and bounded damped cross features.', 'The source finite first Thorin moment fails for theta(y)=3/(4y^2); unrestricted Fourier/RKHS and Fubini envelopes still need proof.'),
29:('The log-rate Lipschitz bound and explicit lower/upper discarded mass bounds give controlled original-Laplace approximation.', 'Ordered/fused parameter history, Mellin Hessian comparison and injective original representation are not recovered from the law.'),
38:('Actual Heisenberg curvature gives a1/Vol=-1/(3h^3), a2/Vol=7/(30h^6), plus a collapsing central geodesic.', 'Source higher a3/a4 and geometric assumptions; these two invariants do not import the dichotomy.'),
39:('The faithful finite example controls the original logarithmic jump production. Density caps give entropy uniform integrability.', 'Uniform integrability of original nonlocal production near time zero; source local 4E(sqrt rho) is not that production.'),
40:('Uniform central multiplicity summation gives the delta sqrt(h) scale and delta log n escape.', 'Actual Kähler approximation, volume/state identification and no-mass-loss hypotheses are absent for this real contact receiver.'),
45:('A weighted Dirac heat estimate and explicit Egeo return mixing produce a relative quotient CP contraction.', 'An actual finite Dirac realizing the quotient or a different spectral CP pair; source finite Fourier/Clifford compatibility cannot be inferred.')}
srows=[]
for r in read(A/'actual-source-action-probes-v1.json'):
 j=r['inventory_ordinal'];app,res=source_comments[j]
 srows.append(dict(inventory_ordinal=j,commitment_id=r['commitment_id'],recommendation='ADMIT-BOUNDED-PASS-KEEP-LITERAL-ACTION-PENDING',reviewed_application=app,retained_residual=res,source_exposure_ref=dict(manifest=pin(A/'literal-source-exposure-v1.json'),json_pointer='/'+str(next(i for i,e in enumerate(source_exposure) if e['inventory_ordinal']==j))),source_theorem_imported=False,broader_parent_closed=False,automatic_promotions=0))
write('source-action-review-v1.json',dict(schema='Theory383AnalyticLiteralSourceReview-v1',actions=srows,source_integrity=pin(P/'integrity-and-source-checks-v1.json'),automatic_promotions=0))
completed=[]
for r in payload['completed_local_inputs']:
 b=r['binding'];completed.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],disposition='retained-completed-input-not-rerun',guards_preserved=True,completion_does_not_close_parent=True))
clauses=[]
for r in payload['new_completed_scoped_clause_inputs']:clauses.append(dict(record_id=r['record_id'],disposition='necessary-input-to-new-derivation-not-new-discovery',guards_preserved=True))
write('completed-input-review-v1.json',dict(schema='Theory383AnalyticCompletedInputReview-v1',whole_completed_inputs=completed,latest_scoped_clauses=clauses,primary_audit=pin(A/'completed-input-audit-v1.json'),assigned_payload=pin(A/'assigned-payload-v1.json.gz'),counts=dict(whole_completed=17,latest_scoped=6),automatic_promotions=0))
services=read(A/'callable-contracts-v1.json')['services']
for s in services:
 s.update(review_recommendation='ADMIT-CHECKED-INSTANCE',reviewed=True,native_composable=False,root_adjudicated=False,review=pin(P/'review-v1.json'),reviewed_boundary_tests=pin(P/'service-checks-v1.json'))
 s['mandatory_runtime_qualification']='Direct CLI rejects duplicate keys and exact-type violations. Any outer transport that canonicalizes input first has its own weaker duplicate-key authority. Literal prefixes do not certify physical randomness.'
write('reviewed-service-contracts-v1.json',dict(schema='Theory383AnalyticReviewedServices-v1',services=services,service_count=5,automatic_promotions=0,native_composable=False))
write('successor-qualifications-v1.json',dict(schema='Theory383AnalyticSuccessorReview-v1',primary_handoff=pin(A/'residual-handoff-v1.json'),retain_complete_original_scope=True,required_qualifications=[r['mandatory_qualification'] for r in reviews],mandatory_later_cross_line_passes=['A separately admitted initialized extra-register or projective EML producer must update the affected analytic history applications without closing the full original map question.','Prismatic source constructions require their own root-adjudicated coefficient/variance map before any analytic import.'],prior_ordinary_limits_not_replaced_by_derived_claims=True,automatic_promotions=0))
write('effort-and-lanes-v1.json',dict(schema='Theory383AnalyticReviewEffort-v1',effort_unit='estimated substantive bounded reviewer unit, counted separately from primary author',estimated_effort='6',breakdown=[dict(lane='independent mathematical reconstruction and source hypotheses',units='3.5'),dict(lane='independent calculations and adversarial public execution',units='1.5'),dict(lane='complete application/source/completed-input review and freeze',units='1')],paper_to_execution_credit='0',note='Reviewer effort is not a new paper conversion or independent family count; root may account source-informed validation only once in the campaign denominator.',automatic_promotions=0))
# Freeze every owned file after all child artifacts, excluding this seal itself and caches.
files=[pin(f) for f in sorted(P.iterdir()) if f.is_file() and f.name!='seal-v1.json']
write('seal-v1.json',dict(schema='Theory383AnalyticIndependentReviewSeal-v1',status='COMPLETE-ADVISORY',baseline='520e1d881b154f6eb9346ecc8641a5f84261555d',primary_seal=pin(A/'primary-seal-v1.json'),files=files,summary=dict(records_reviewed=7,admit=6,qualify=1,reject=0,services_recommended=5,fresh_direct_cli_calls=15,independent_check_families=12,shared_application_families=44,bindings=953,facets=258,parents=17,source_actions=12,completed_whole_inputs=17,latest_scoped_inputs=6),estimated_substantive_effort='6',root_adjudicated=False,native_composable=False,automatic_promotions=0))
print(json.dumps(dict(status='COMPLETE-ADVISORY',files=len(files),source_spans=len(spans),seal=pin(P/'seal-v1.json'))))
