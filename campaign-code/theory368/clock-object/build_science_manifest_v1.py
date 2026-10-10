#!/usr/bin/env python3
"""Append-only scoped science manifest; root owns all authoritative admissions."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
def pin(n):
 p=Path(n);p=p if p.is_absolute() else HERE/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(n,v):
 with (HERE/n).open('x') as f:json.dump(v,f,sort_keys=True,indent=2,ensure_ascii=False);f.write('\n')
 return pin(n)
coverage=json.loads((HERE/'coverage-v1.json').read_text())
# Each tuple supplies a literal statement, native guards, original bindings,
# evidence and all remaining discovery questions. Dependent components remain
# one mathematical family in trajectory/evaluation accounting.
def component(slug,title,statement,proofs,guards,debt,parents,facets,family,authority='independently-reconstructed'):
 return dict(slug=slug,title=title,proof=[pin(p) for p in proofs],guards=guards,debt=debt,
  metadata=dict(statement=statement,authority=authority+' written receiver-local mathematics; separately bounded exact/outward/source receipts; advisory pending root adjudication',
   authority_class=authority,automatic_promotions=0,mathematical_family=family,
   affected_parent_ids=parents,affected_facet_ids=facets,coefficient_and_domain_guards=guards,
   parent_closed=False,proposed_atlas_disposition='guarded-candidate',
   root_receiver_local_adjudication_required=True,reopening_conditions=debt))
C=[]
C.append(component('sharp-original-clock-positive-rate-endpoint','Sharp original-clock positive exponential-rate range',
 'For the unchanged original law lambda_u, a positive exponential-rate probability representation exists exactly for0<u<=2. The actual cut is strictly positive at u2; for u>2 the asymptotic sL_u(s)->0 contradicts every positive rate probability. The original law and additive convolution remain positive for allu>0.',
 ['rate-endpoint-Mellin-cancellation-proof-v1.md','supplied-interval-receipt-v1.json','skeptical-reconstruction-proof-v1.md'],
 ['u>0; unchanged Psi and positive-real Ei/E1/keyhole branch','Probability rate is kappa_u(r)dr/r on r>0, not an atom at rate0','Signed rate inversion and positive time-law convolution are distinct'],
 ['Bind a certified stochastic primitive/native law interface; extend finite evaluators without changing branch or law.','Broader/infinite FoxH representation and noninteger continuation remain open.'],
 ['foxh-positive-heat-producer','gamma-stein-jump','gamma-stein-charts','object-variety-law-adapter'],
 ['t367-all-u-original-signed-cut','t366-practical-positive-mixture-density','t364-positive-cut-FoxH-clock-mixture'],'clock-endpoint-Mellin'))
C.append(component('even-clock-smooth-nonanalytic-Mellin-cancellations','Even-time endpoint jets and exact left Mellin poles',
 'The original u2 density is smooth at0 with positive signed derivatives, Gevrey2 bound and zero Taylor radius. For u=2m every left Mellin pole is exactly simple atw=-m-j with explicit nonzero convolution-jet residue; w=-1,...,-(m-1) are regular. Signed cut moments throughm-2 vanish and the next equals(-1)^(m-1)c^m.',
 ['rate-endpoint-Mellin-cancellation-proof-v1.md','skeptical-reconstruction-proof-v1.md'],
 ['m>=1 integer; M(w)=E[T^w] convention','Finite-order jets, not a convergent formal endpoint series','Original right strip and growing positive pole-order mechanism retained'],
 ['Supply a certified endpoint-moment/continued-Mellin evaluator and noninteger further-left remainder bounds.','Right logarithmic subtraction, arbitrary selected-a poles and broader FoxH contour/native realization remain pending.'],
 ['foxh-positive-heat-producer','gamma-stein-charts','object-variety-law-adapter'],
 ['t367-first-left-Mellin-continuation','t365-finite-FoxH-pole-multiplicity-question','t365-log-analytic-Mellin-effective-evaluator-question'],'clock-endpoint-Mellin'))
C.append(component('infinite-mean-original-positive-domain-jump','Characterizing jump receiver without a finite first scale moment',
 'For beta=u/2,nu=betaLaw(3/(4Z^2)),Z~Exp1, the locally finite measures x*lambda_u and lambda_u*(kda) agree for k(a)=beta integral exp(-z-4az^2/3)dz. This gives an actual compact positive-domain Stein expectation identity and all damped exponential tests characterize the original law. Selected compact precomposition and2K times TV error retain actual endpoint/normalizer guards.',
 ['compact-jump-Stein-proof-v1.md','supplied-interval-receipt-v1.json','skeptical-receipt-v1.json'],
 ['Finite total Thorin mass, infinite first scale moment handled by positive Laplace tilting','Compact tests or exponential damping t>0; inverse selected weight only away from0','Source finite-first-moment Fourier theorem not imported','A_a event mass never a pointwise selected weight floor'],
 ['Construct quantitative Stein solution/RKHS bounds, larger inverse-weight/endpoint domains and native full-test dispatch.','Generic chart/atomic identifiability and stochastic semantics remain separate.'],
 ['gamma-stein-jump','gamma-stein-charts','foxh-positive-heat-producer','object-variety-law-adapter'],
 ['t367-selected-TV-compact-Stein','t364-original-selected-measure-Stein-characterization','t361-source-stein-flat-test'],'clock-positive-domain-Stein'))
C.append(component('rank-two-original-fullmetric-lower-gap','Stronger full-metric lower and enlarged branch regime',
 'For original H=I+aa^T+bb^T,mu=sqrt(detH),C^2=3r^2/(1-3r)^2,D=1+C^2/2, the pointwise tensor lower is muH^-1>=I/sqrt(1+C^2). On the same weighted domain this gives lambda_inv>=9/[D sqrt(1+C^2)] and exact branch gap3q wheneverq^2D^2(1+C^2)<=9. The rational r1/8,q13/5 control satisfies the new sufficient guard and fails the old one.',
 ['fullmetric-lower-enriched-state-proof-v1.md','exact-receiver-receipt-v1.json','skeptical-receipt-v1.json'],
 ['0<r<1/3,q>0; same original weighted mass and H1 form domain','Original (2pi)^-2 normalization and angular character sectors','Rayleigh interval/gap is not an optimal relative entropy constant'],
 ['Compute an invariant eigenpair outside the controlled branch regime and the full-state entropy optimum.','Supply original native metric/trace, Ricci-flow/integral-period and spectral normalization maps.'],
 ['gamma-relative-optimal-entropy','ricci-spectral-rdic-bridge','ricci-normalized-spectral-trace-choice','metric-attachment-response','gamma-diffuse-torus-subordination'],
 ['t367-weighted-invariant-trial-ceiling','t366-actual-invariant-spectrum','t366-actual-branch-controlled-spectral-gap'],'original-fullmetric-form'))
C.append(component('enriched-angular-and-compressed-form-receiver','Enriched actual torus and a genuine restricted Markov form',
 'All three sine/cosine pairs, branch and deck marks smoothly identify the actual torus with its algebraic circle locus and conjugate its full tensor/form/generator. Restriction to theta1-functions gives the positive periodic closed Markov form withW(t)=intmu,A(t)=intmu(H^-1)11 andL_eff=-(2pi)^-2W^-1(Afprime)prime. It is a new restricted-form receiver; compression of full heat generally fails the semigroup law.',
 ['fullmetric-lower-enriched-state-proof-v1.md','skeptical-reconstruction-proof-v1.md','skeptical-receipt-v1.json'],
 ['Actual weighted conditional expectation and full metric; no global angle lift asserted','Restricted form and compressed heat distinguished','Existing cosine generator collision and common-clock dependence retained'],
 ['Bind original native EML/poly/RDIC operations and global metric/state comparison.','Construct any autonomous scalar heat map with its actual invariant-subspace/domain proof; supply independent clock copy for independent subordination.'],
 ['cosine-metric-gamma-native-adapter','gamma-diffuse-torus-subordination','metric-attachment-response','object-jacobian-metric-gamma-rdic'],
 ['t367-cosine-nonlumpability-shared-clock','t365-full-metric-variational-question'],'original-fullmetric-form'))
C.append(component('faithful-selected-original-normal-state-form','Actual selected faithful normal state and form approximation',
 'For original u1 eventw=1-exp(-Pi), the actual event massA=1-exp(-Psi1) is certified1/2<A<3/5 and the anchored original selected density obeysE(h_w)=1,h_w<=M_anch/A<2M_anch. The declared mixturedelta+(1-delta)h_w is faithful and the original Markov resolvent preserves its order/E bounds, lies inDomB and converges with explicit bounded-interval xlogx entropy control.',
 ['selected-event-and-period-metric-proof-v1.md','selected-event-receipt-v1.json','fullmetric-lower-enriched-state-proof-v1.md'],
 ['Original nonscalar E and all81 coefficient slots retained','Actual geometric event denominatorE[Jw]>=A; A is not a pointwise weight floor','0<delta<=1 changed producer; normal ancillary input explicitly supplied','Statewise regularization, not a complete channel-norm theorem'],
 ['Supply effective original native state/domain bindings and full cb/entropy-topology channel approximation.','Extend to arbitrary finite-entropy, entangled or nonnormal producers with separate order/domain guards.'],
 ['gamma-native-finite-ancilla','rdic-normalized-diffuse-gamma','object-jacobian-metric-gamma-rdic','gamma-relative-optimal-entropy'],
 ['t367-Gamma-event-mass-order','t367-anchored-phase-order-UCP-reference','t366-order-bounded-normal-entropy-approximation','t367-native-angular-receiver-composition'],'original-normal-state'))
C.append(component('literal-crossed-M3-entangled-complete-order','Actual nonproduct entangled complete-order operand',
 'Actual theta1-strip projections and order3 displacementU generate a unital M3 in the original crossed algebra, with originalE(eij)=U^(i-j)/3. A literal M3 ancilla andrho_delta=deltaI9+(1-delta)9B yield complete pinching orderrho<=3(E tensor id)rho. For0<delta<3/4 it is faithful and entangled; atdelta1/2 its partial transpose has eigenvalue-1.',
 ['fullmetric-lower-enriched-state-proof-v1.md','exact-receiver-receipt-v1.json','skeptical-reconstruction-proof-v1.md'],
 ['Metric-periodic actual strips, original nonscalar E,normalized trace and actual M3 ancilla','0<delta<3/4 for entangled faithful example','No arbitrary entangled/nonnormal or global channel claim'],
 ['Bind original angular generator/domain actions on the native block and complete approximation channel.','Extend normal-state class/optimal entropy only with actual new inputs.'],
 ['gamma-native-finite-ancilla','gamma-relative-optimal-entropy','rdic-normalized-diffuse-gamma'],
 ['t366-order-bound-native-entropy-interface','t364-araki-normal-ancillary-clock-decay','t361-actual-deck-crossed-carrier-seams'],'original-normal-state'))
C.append(component('actual-entangled-noncommuting-BKM-modes','Literal noncommuting BKM two-mode Gram',
 'On the same actual entangled crossed-M3 tensor M3 densityrho with eigenvalues1/2,5, the Hermitian modesX=T+T*,Y=-iT+iT* forT=|psi><chi| have commutator2i(Ppsi-Pchi) and exact BKM Gram=(4log10/81)I2 for normalizedtr/9. The state metric bounds are(1/5)tauK*K<=BKM_rho(K,K)<=2tauK*K.',
 ['actual-entangled-BKM-two-mode-proof-v1.md','actual-BKM-receipt-v1.json'],
 ['Actual original native block and expectation retained','State-specific density-tangent BKM resolvent integral withrho>=1/2','No full-generator action, global surface, eigenpair or optimum from finite Gram'],
 ['Supply actual angular/deck generator and form-domain action on these modes.','Construct a global state-specific BKM variational comparison and optimal relative rate, retaining fixed algebra.'],
 ['gamma-relative-optimal-entropy','gamma-native-finite-ancilla','object-variety-law-adapter','rdic-normalized-diffuse-gamma'],
 ['t363-noncommuting-two-mode-bkm-surface','t363-nambu-second-jet-algebraic-eml','t364-ordered-nambu-matrix-hostiles'],'original-normal-state'))
C.append(component('rank-six-Fermat-law-tensor-with-fibres','Six-rank Fermat law/tensor map with retained fibres',
 'On the actual open Fermat cubeT(Phi0(t,y))=(F_u^-1(4t+1/2),y) is a real rank6 smooth diffeomorphism. Its inverse differentialD=diag(f_u/4,1,...,1) transports the full tensorD^T G_Q D and volumeJ*f_u/4. Uniform prior pushes to originallambda_u times uniform5, while geometric volume retains actualJ likelihood and common-selection envelope.',
 ['higher-rank-Fermat-law-metric-proof-v1.md','selected-event-and-period-metric-proof-v1.md'],
 ['Actual open local Fermat graph chart and positive smooth original density','All five fibres and offdiagonal tensor entries retained','Endpoint/global derivative degeneration and shared randomness remain','No original cubical marking or global variety-to-poly equivalence'],
 ['Supply global chart/gluing and effective full conditional event-kernel integration.','Construct original marked cellular/EML/Fold/RDIC comparisons and actual stochastic execution with independent time/state copies where required.'],
 ['object-variety-law-adapter','object-jacobian-metric-gamma-rdic','t356-source-cube-prior','poly-affine-metric-distortion'],
 ['t367-Fermat-rank1-quantile-common-selection','t366-actual-Fermat-cube-volume-selection','t362-nested-poisson-higher-density-tensor'],'Fermat-full-rank-law-metric'))
C.append(component('weighted-recorder-adjoint-correction','Weighted recorder transport and historical dissipation boundary',
 'On an actual smooth weighted coreB=v dot grad has adjoint-B-mu^-1div(mu*v). Conservation requiresdiv(mu*v)=0, not flatdivv=0. For flat recorderu=curlA, the declared corrected velocityv=mu^-1u meets this guard with weighted energy bounds; force work remains visible. Historical t145 separated dissipation is an A2 complex/superconnection interface and supplies no kinetic prescribed-force map.',
 ['weighted-recorder-adjoint-proof-v1.md','weighted-adjoint-receipt-v1.json','skeptical-receipt-v1.json'],
 ['Positive smooth mu/G; compact support or periodic boundaries and declared ellipticity/core','Density correction changes velocity,clock and forcing','Prescribed force distinct from force computed from a chosen field','Source stationary reference andmin(mu,1) coercivity retained'],
 ['Supply initialized machine/detector conjugacy on the changed weighted velocity, original native chain/prism map and externally prescribed forcing.','Construct the actual categorical-to-kinetic dissipation comparison with pressure/domain data.'],
 ['376-rdic-smooth-core','object-jacobian-metric-gamma-rdic','poly-affine-metric-distortion'],
 ['t367-weighted-PDE-adjoint-source-hostile','t367-constructed-force-work-coercivity','t365-full-field-energy-metric-question'],'weighted-recorder-adjoint'))
C.append(component('actual-fixed-projection-HC-hostile','Actual fixed-projection hypercontractivity obstruction',
 'In the actual order3 fixed group algebraP=(I+U+U^2)/3 hastrace1/3 andE(P)=P. Any ordinary defect-freep-to-q contraction withp<q fails onP since(1/3)^(1/q)>(1/3)^(1/p); the2-to-4 ratio has fourth power3. Faithful state mixing does not make the actual diffuse/fixed-algebra semigroup primitive.',
 ['skeptical-reconstruction-proof-v1.md','skeptical-receipt-v1.json'],
 ['Original actual fixed projection and prescribed trace','Ordinary Lp norms; relative/amalgamated formulations have separate guards','Finite primitive KMS source theorem not imported globally'],
 ['Evaluate relative fixed-expectation mechanisms with actual domains and state metrics.','Optimal complete/relative rates and arbitrary nonprimitive amalgamated HC behavior remain separate questions.'],
 ['gamma-relative-optimal-entropy','gamma-native-finite-ancilla','rdic-normalized-diffuse-gamma'],
 ['t361-source-poisson-channel-primitivity','t362-commuting-expectation-relative-factorization'],'original-normal-state'))
C.append(component('actual-V-period-radius-energy-separator','Unit affine log periods do not normalize heat energy',
 'On an actual small root meridian of the newly supplied affineV, the normalized log form has period1 at every permitted radiusrho. For the declared Euclidean circle restriction its normalized energy is1/(4pi^2rho^2) and Laplacian gaprho^-2. Halvingrho retains the exact integral period and multiplies energy/gap by4.',
 ['selected-event-and-period-metric-proof-v1.md','selected-event-receipt-v1.json','shared-producer-receiver-watch-v1.md'],
 ['Actual positively oriented root meridian avoiding every other V hyperplane','Declared one-dimensional metric restriction,not full V heat','No global volume,physical mark,period/flow or trace normalization inferred'],
 ['Supply the original native metric/domain/period/trace comparison and actual Ricci/spectral limit.','Global fixed normalized spectral determinant and moving-trace controls remain pending.'],
 ['ricci-integral-period-heat-bridge','ricci-normalized-spectral-trace-choice','poly-affine-metric-distortion','ricci-spectral-rdic-bridge'],
 ['t361-complete-root-pair-graph-products','t365-global-variational-quadrature-question'],'affine-period-metric-separation'))
C.append(component('compact-Kahler-RCD-native-guard-boundary','Compact Kähler RCD source guard boundary',
 'The compact Kähler source requires compact normal klt Kähler space, bounded potentials, finite adapted Lp density and Ricci lower bound. The actual angular torus is realdim3; its R6 algebraic embedding is still realdim3. The local Fermat chart and new affineV supply no such compact/global metric data; V has zero positive-codimension Chow groups despite nontrivial topological log periods.',
 ['skeptical-reconstruction-proof-v1.md','skeptical-receipt-v1.json','shared-producer-receiver-watch-v1.md'],
 ['Exact source2609.28986v1 hypotheses and source-scoped authority','Actual receivers/dimensions/completion/global volume retained','No compactness/Kähler/native receiver substitution from cohomology or determinant equality'],
 ['Supply an actual metric completion,Kähler class,adapted density/Ricci and original heat/native map before any source theorem application.','Keep physical integral periods,Chow/MHS and original state/form bridges as distinct producers.'],
 ['ricci-integral-period-heat-bridge','ricci-spectral-rdic-bridge','object-jacobian-metric-gamma-rdic','poly-affine-metric-distortion'],
 ['t361-source-normal-compensated-metric','t361-complete-root-pair-graph-products'],'affine-period-metric-separation','source-scoped-and-independently-reconstructed-guard'))

new_facets=[]
residuals=[]
for c in C:
 m=c['metadata'];fid='t368-'+c['slug']
 residual=dict(id=fid+'-residual',parents=m['affected_parent_ids'],facets=m['affected_facet_ids'],
  question='Can the actual '+c['title'].lower()+' be extended to the remaining original native/global receiver with the preserved guards?',
  remaining=c['debt'],guards=c['guards'],proof_refs=c['proof'],status='pending',broad_parent_closed=False,
  registered_producer_commitment_ids=m['affected_parent_ids'],watch_lines=['gamma','object-per-dimension','rdic','poly','all-lines'])
 residuals.append(residual)
 new_facets.append(dict(facet_id=fid,title=c['title'],question=residual['question'],
  statement=m['statement'],parents=m['affected_parent_ids'],original_parent_bindings=[r['full_original_parent_ref'] for r in coverage['parent_attempts'] if r['parent'] in m['affected_parent_ids']],
  authority=m['authority'],automatic_promotions=0,guards=c['guards'],full_proof_and_receipts=c['proof'],
  remaining_operand=c['debt'],original_broader_parents_pending=True,
  reopening_conditions=c['debt'],producer_watches=dict(commitment_ids=m['affected_parent_ids'],lines=residual['watch_lines']),
  actual_current_watch=pin('actual-current-receiver-watch-v1.json'),mathematical_family=m['mathematical_family']))
manifest=dict(schema='Theory368ClockScienceComponents-v1',automatic_promotions=0,owner_phase_complete=True,
 all17_broad_parents_pending=True,whole_four_campaign_complete=False,
 components=C,persistent_new_residuals=residuals,
 coverage=pin('coverage-v1.json'),coverage_receipt=pin('coverage-check-v1.json'),
 full_historical_variant_consultation=pin('complete-variant-consultation-v1.json'),
 independent_source_guard_verification=pin('skeptical-receipt-v1.json'),
 exact_finite_receipts=[pin(n) for n in ('exact-receiver-receipt-v1.json','weighted-adjoint-receipt-v1.json','actual-BKM-receipt-v1.json')],
 outward_receipts=[pin(n) for n in ('supplied-interval-receipt-v1.json','selected-event-receipt-v1.json')],
 complete_receiver_counts={'parents':17,'operative_incidences':261,'operative_unique_facets':78,'all_touched_facets':99,'full_historical_variants':734,'auxiliary_requests':10,'manual_source_actions':1,'candidate_requests':0},
 source_freeze_before_constructor_choice=[pin(n) for n in ('source-discovery-freeze-v1.json','source-discovery-freeze-v2.json','source-discovery-freeze-v3.json')],
 scope_current_watch_authority='Actual standalone metadata arm plus new receiver-local constructions/source pin checks/actual changed-producer comparisons. Full Source293 is separately root required.',
 atlas_promotions=0,atlas_grammar_live_owner_canonical_data_Git_mutations=0,
 selective_formal_lane='Evaluated literal order3 pinching and rank2 algebraic kernels; no kernel proof claimed. Analytic/geometry/source hypotheses stay in written receiver-local proofs.',
 strongest_successor='Actual original angular/deck generator/domain action on the entangled BKM modes and faithful selected form inputs, with controlled full-state variational entropy comparison; separately native six-rank/chart/cellular/state maps and effective Mellin/Stein/random interfaces.')
components_pin=write('science-components-v1.json',manifest)
write('new-discovered-facets-v1.json',dict(schema='Theory368ClockDiscoveredFacetsAdvisory-v1',automatic_promotions=0,
 root_adjudication_required=True,authoritative=False,new_discovered_facets=new_facets,complete_original_scope_preserved=True))
write('final-advisory-packet-v1.json',dict(schema='Theory368ClockFinalAdvisory-v1',automatic_promotions=0,
 authoritative=False,owner_phase_complete=True,whole_campaign_closed=False,writes_limited_to_clock_object=True,
 science_components=C,components_pin=components_pin,new_discovered_facets=pin('new-discovered-facets-v1.json'),
 complete_coverage=pin('coverage-v1.json'),coverage_receipt=pin('coverage-check-v1.json'),
 all17parents_pending=True,full_original_questions_tests_actions_guards_variants_preserved=True,
 source_guard_audit=pin('skeptical-receipt-v1.json'),actual_later_changed_input_pass=pin('shared-producer-receiver-watch-v1.md'),
 exact_and_outward_receipts=manifest['exact_finite_receipts']+manifest['outward_receipts'],persistent_new_debt=residuals,
 counts=manifest['complete_receiver_counts'],Source_live_owner_atlas_Git_mutations=0,
 source_discovery_chronology='Fresh source spans/prospective metadata frozen before specific constructors; no retrospective first-origin credit for inherited mathematics.',
 remaining_root_obligations=['Adjudicate the written mathematics, typed local authority and full Source293 current watches.','Publish append-only atlas/grammar/evidence/work/commitment/successor deltas and run full campaign coverage/closure.','Run or integrate all recurrent benchmark,cursor-observatory,orthogonal and trajectory lanes; unaffected clients get scoped no-change receipts.'],
 strongest_successor=manifest['strongest_successor']))
print('PASS:13 science components and complete new-facet/residual questions; root admission and broad campaign closure remain separate')
