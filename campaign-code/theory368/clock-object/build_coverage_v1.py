#!/usr/bin/env python3
"""Scoped clock evidence binding. Mathematical applications are explicit below.
No search/native owners, live services, canonical data, atlas or ledger mutation.
"""
from pathlib import Path
import sys,json,gzip
from hashlib import sha256
from datetime import datetime,timezone
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'campaign-code/theory368/scope-design'))
from common_v1 import Resolver,pointer,digest,pin,manifest_reference
VPATH='campaign-code/theory368/scope-design/assignment-view-v1.json'
CPATH='campaign-code/theory368/scope-design/clock-context-v1.json'
VIEW=json.loads((ROOT/VPATH).read_text()); CONTEXT=json.loads((ROOT/CPATH).read_text())
R=Resolver(VIEW['scopes'])
def write(name,obj):
 path=HERE/name
 if path.exists():
  assert json.loads(path.read_text())==obj,'Append-only output already differs: '+name
  return pin(path)
 with path.open('x') as f:json.dump(obj,f,sort_keys=True,indent=2,ensure_ascii=False);f.write('\n')
 return pin(HERE/name)
def raw_watch(kind,ident):
 path=ROOT/'campaign-code/theory368/scope-design/runs/metadata-arm-v1/queries'/kind/(ident+'.json.gz')
 if not path.exists():
  choices=list((ROOT/'campaign-code/theory368/scope-design/runs/metadata-arm-v1/queries').rglob(ident+'.json.gz'))
  if not choices and '.' in ident:
   request_kind, request_name=ident.split('.',1)
   addressed=ROOT/'campaign-code/theory368/scope-design/runs/metadata-arm-v1/queries'/request_kind/(request_name+'.json.gz')
   if addressed.exists():choices=[addressed]
  assert len(choices)==1,(kind,ident,choices)
  path=choices[0]
 row=json.loads(gzip.decompress(path.read_bytes()))
 assert row['standalone_metadata_only'] and row['status']=='PASS'
 assert not row['full_Source_called'] and not row['source_theorem_verified']
 return pin(path)

PROOFS={
 'rate':'rate-endpoint-Mellin-cancellation-proof-v1.md',
 'Mellin':'rate-endpoint-Mellin-cancellation-proof-v1.md',
 'Stein':'compact-jump-Stein-proof-v1.md',
 'metric':'fullmetric-lower-enriched-state-proof-v1.md',
 'Fermat':'higher-rank-Fermat-law-metric-proof-v1.md',
 'entropy':'selected-event-and-period-metric-proof-v1.md',
 'BKM':'actual-entangled-BKM-two-mode-proof-v1.md',
 'EML':'higher-rank-Fermat-law-metric-proof-v1.md',
 'ordered':'actual-entangled-BKM-two-mode-proof-v1.md',
 'history':'weighted-recorder-adjoint-proof-v1.md',
 'period':'selected-event-and-period-metric-proof-v1.md',
 'filtered':'skeptical-reconstruction-proof-v1.md',
 'topology':'skeptical-reconstruction-proof-v1.md',
 'Work2':'fullmetric-lower-enriched-state-proof-v1.md',
 'forcing':'weighted-recorder-adjoint-proof-v1.md'
}
GUARDS={
 'rate':['unchanged original Psi and u>0','positive-real Ei/E1 keyhole branch','positive-rate probability iff0<u<=2','signed cut for larger u is distinct from positive convolution'],
 'Mellin':['M(w)=E[T^w] literal domain separated from meromorphic continuation','even u=2m,m positive integer','finite-order endpoint jets do not claim convergent Taylor series','right-logarithmic mechanism retained separately'],
 'Stein':['finite Thorin mass; infinite first scale moment allowed only by the new Laplace proof','compact support or positive damped test domains','selected inverse weight only away from0','event normalization and pointwise floor distinct'],
 'metric':['actual full H=I+aa^T+bb^T and original weighted mass','0<r<1/3,q>0','same H1/character domain and (2pi)^-2 normalization','Rayleigh bounds and branch gap are not entropy optima'],
 'Fermat':['actual local Fermat graph cube and full G_Q','rank6 only on open cube','common kernel and its positive finite normalization','endpoint degeneracy and shared randomness retained'],
 'entropy':['original nonscalar E with all81 coefficient slots','explicit selected/delta changed producer','positive lower/upper normal density bounds','normal ancilla supplied; first-factor mixture does not make ancilla faithful'],
 'BKM':['actual original crossed-M3 tensor literal M3 ancilla','rho>=1/2,normalized tr/9','state-specific resolvent BKM metric','full angular generator/domain and entropy optimum unprovided'],
 'EML':['actual local smooth chart with full tensor and retained fibres','no native atom/primitive parser from smooth diffeomorphism','complex branch/global gluing separate','ordered/unital operation and equality guards retained'],
 'ordered':['actual ordered noncommuting matrix operands retained','commutative de Rham pullback is not a Nambu operation','native identities and global tensor map separate','finite compression remains nonmultiplicative'],
 'history':['actual weighted field/domain and complete recorder markings','velocity changes under density correction','detector may recover mu*v only with supplied mu/domain','no constructed-force to prescribed-force cast'],
 'period':['literal affine V log forms with positive integral winding orientation','declared Euclidean meridian restriction,not full V heat','same period with changing radius changes norm/gap','no compact Kahler/RCD,physical marking or Ricci-flow inference'],
 'filtered':['literal coefficient/grading/variance and derived-limit guards','bounded normal state is not a Nygaard filtered complex','common Hilbert-space form embedding required','no topology-to-arithmetic Frobenius identification'],
 'topology':['actual X3 retains C4=0','integer orientation/variance and full95 source marks','strict singular pullback distinct from finite cellular cup','no metric/heat/native compiler/Floer map from continuous f alone'],
 'Work2':['same actual receiver coefficients/signs/radii and cycle data','full tensor and energy data distinct from polynomial optimization','no exact Work2 optimum from spectral comparison','all original certificates and higher relations retained'],
 'forcing':['weighted-divergence stationarity and boundary/test core','positive smooth density and stated ellipticity','prescribed forcing and actual work term retained','source common coercivity min(mu,1), not viscosity-only floor']
}
# One explicit new mathematical investigation for each touching operative facet.
# Full literal receiver debt is preserved separately on every incidence.
APPLICATIONS={
 't361-actual-deck-crossed-carrier-seams':('entropy','Apply the selected faithful reference mixture and original Markov resolvent to the actual deck multiplication density. E(h_eps)=1 retains all81 group coefficient slots; the literal entangled block supplies one nonproduct normal example. This supplies a bounded form-domain input without making Fourier compression multiplicative or extending to arbitrary nonnormal states.'),
 't361-algebraic-eml-actual-operations':('EML','The rank6 quantile-plus-fibres diffeomorphism now transports all local real tangent directions and ordered de Rham wedge pullback. Its positive original f_u inverse remains an analytic operation; no inclusion in the inverse-enriched EML field, native ordered atom or generic classification follows.'),
 't361-complete-root-pair-graph-products':('period','The new V has actual primitive95 log periods, and its meridian has unit period at every small radius while normalized energy changes by radius^-2. Root-pair product periods therefore do not determine the original heat normalization or a target329/KS marked map.'),
 't361-full-rootcurve-product-family-obstruction':('period','The new affine arrangement V supplies a different integral cohomology receiver and actual log tori, avoiding a silent rootcurve family replacement. The small-meridian metric test leaves cusp degree-one data, original family cone image and affine boundary repair separate.'),
 't361-noncritical-auxiliary-polynomial-graph-compiler':('Fermat','Replace the old rank1 chart observation by the actual rank6 quantile-plus-five-fibres map. D^T G_Q D gives the full local tensor and J*f_u/4 the volume; no proper global expression compiler, original marked cellular map or unbounded-energy equivalence is supplied.'),
 't361-nonlinear-zero-eml-and-steinsmooth-hostile':('Stein','The positive-domain jump identity is reconstructed by tilted Laplace measures for compact tests and all damped exponentials. It is an expectation identity, so it neither imposes a pointwise zero equation nor gives active EML primitive/equality semantics.'),
 't361-original-clock-actual-law-cell':('rate','The exact original law now has a positive exponential-rate probability at the previously omitted u=2 endpoint; u>2 is excluded by sL_u(s)->0. Supplied outward density/CDF/score at u2,u4 retains signed-cut and positive-convolution proofs, without random semantics.'),
 't361-source-filtered-localization-strictness':('filtered','Test the new bounded faithful resolvent input against the actual derived/Witt producer requirement: it lives in a real weighted L2 algebra and retains E, whereas Nygaard strictness needs an actual coefficient/filtration/derived map. Form-domain regularity supplies none of those operations.'),
 't361-source-nonlinear-zero-basepoint':('EML','The rank6 map supplies an actual local inverse with derivative1/f_u, with positive compact lower bounds required. This is a branch-specific real analytic operation, not an invariant generated by zero-basepoint polynomial labels or a generic EML active-signature theorem.'),
 't361-source-normal-compensated-metric':('forcing','The weighted adjoint formula identifies div(mu*v), not flat divergence, as the conservation guard. The density correction v=mu^-1*u preserves the weighted skew core but changes velocity and forcing; the new rank6 tensor cannot substitute determinant compensation for whole-box energy transport.'),
 't361-source-poisson-channel-primitivity':('entropy','The literal fixed order3 projection P has trace1/3 and violates ordinary p<q contraction. Faithful delta regularization does not remove this fixed algebra. The finite primitive KMS endpoint theorem therefore fails its actual receiver guards, while relative entropy/order and bounded form inputs remain usable.'),
 't361-source-selection-versus-cell-law':('Fermat','The rank6 map now retains selection coordinate and all five fibres. Uniform prior pushes to lambda_u times uniform5, while volume prior is tilted by the actual J/EJ; common selection preserves its likelihood bounds. A selected event law remains different from the independent original clock.'),
 't361-source-stein-flat-test':('Stein','A full family of damped positive tests characterizes the original law through a Laplace ODE, and compact positive supports support inverse-selection precomposition. No t=0 characteristic derivative or finite table is used. Endpoint inverse-weight/native-full-test extension remains open.'),
 't362-commuting-expectation-relative-factorization':('entropy','The selected faithful density retains original E(h)=1 under its actual semigroup resolvent, and its product-normal order inequality tensors without changing E. The actual entangled M3 block gives a separate complete pinching order3 example. It does not prove global factorization/optimal complete rate.'),
 't362-incomplete-beta-gamma-source-corrections':('Stein','Use the exact a1 event1-exp(-x), whose original u1 mass is certified between1/2 and3/5. General incomplete-Gamma selections admit compact precomposition only after their actual positive compact floor/normalizer is supplied; the source finite-first-moment theorem still fails for Y=3/(4Z^2).'),
 't362-nested-poisson-higher-density-tensor':('Fermat','Keeping the five formerly lost fibres gives a full real rank6 local map and literal D^T G_Q D tensor; integrating them out recovers the old conditional-J scalar law. It supplies no native ordered noncommutative operation or global singular filler comparison.'),
 't362-smooth-chiral-original-clock-entropy':('entropy','The actual selected anchored state is made faithful by a declared delta-reference mixture, then original Markov resolvent regularization gives Dom(B) and Lipschitz entropy convergence on[delta,M_delta]. This is a real original-algebra state/form input, not global chiral/native conjugacy or arbitrary states.'),
 't363-hsi-real-inverse-value-receiver':('EML','The rank6 map has a genuine local inverse using F_u, with derivative f_u/4. The actual Gamma quantile has not been shown to belong to the x^x inverse-enriched field or to preserve its native polynomial fibre; these two inverse receivers remain explicitly distinct.'),
 't363-nambu-second-jet-algebraic-eml':('ordered','The actual entangled crossed-M3 block supplies two noncommuting Hermitian modes with a nonzero ordered commutator and explicit state metric. This goes beyond a scalar or finite-jet observer, but it is not a ternary Nambu operation, its identities or an original global poly tensor map.'),
 't363-noncommuting-two-mode-bkm-surface':('BKM','Supply literal state-specific noncommuting X,Y on the actual M3 tensor M3 block with rho spectrum1/2,5. The exact BKM Gram=(4log10/81)I2 and commutator2i(Ppsi-Pchi) give the previously missing finite native inner-product operands. Full angular generator/eigenpair/global variational optimum remain separate.'),
 't363-physical-root-conic-coprime-generation':('period','The new V meridians and95period matrix give positively oriented integral singular periods, but the same root meridian at half radius changes its norm and gap by4. Coprime geometric generation therefore does not deliver physical period normalization or native heat transport.'),
 't363-rdic-original-clock-complete-reset-minorization':('entropy','The exact enlarged branch regime q^2 D^2(1+C^2)<=9 supplies a controlled original gap and monotone original-Psi response. Selected faithful form inputs and actual entangled order3 are now available; no scalar reset or global primitive minorization is substituted for the original nonscalar E.'),
 't363-selected-gamma-original-clock-laws':('Stein','The new compact jump operator acts on the actual selected law via phi/w on[epsilon,R]. The actual a1 mass and bounded-TV observable error are supplied independently of a pointwise floor. General-a stochastic/chart/global EML maps and inverse endpoints remain open.'),
 't364-analytic-germ-operation-congruence':('EML','The full-rank local inverse needs f_u bounded below on the addressed compact interval; its derivative bounds cannot be inferred globally. At u2 the new original density is C-infinity but nonanalytic at0, furnishing an actual endpoint obstruction to promoting compact germs to a global analytic checkpoint language.'),
 't364-araki-normal-ancillary-clock-decay':('entropy','The actual entangled density on the original crossed-M3 tensor M3 is faithful, satisfies complete pinching order3 and has PPT eigenvalue-1. The selected faithful product family supplies resolvent/entropy approximation on bounded intervals. These are actual normal operands, not every entangled/nonnormal or channel-convergence theorem.'),
 't364-global-orientation-density-tensor':('Fermat','The six-rank map preserves all real tangent directions and ordered local de Rham wedge pullback with its orientation/positive f_u. It still does not bind the original signed singular filler orientation, density state, chart seams and global marked cellular tensor into one native map.'),
 't364-ordered-nambu-matrix-hostiles':('ordered','The actual native X,Y commutator is nonzero even though the real quantile/de Rham receiver is commutative. Thus there is now a genuine ordered matrix operand to test, but no automatic Nambu identity or closure; original finite Fourier nonmultiplicativity is retained.'),
 't364-original-clock-dirichlet-gamma-realization':('rate','The rate-probability endpoint u2 and positive convolution at higher times enrich the original Gamma-GEM analytic construction. Supplied interval evaluation and the full-rank quantile still have deterministic semantics, so no random Gamma/Beta/Exp primitive binding or certified whole-law sampler is inferred.'),
 't364-original-selected-measure-Stein-characterization':('Stein','The full damped original jump tests characterize the law with normalization at0; selected compact tests are obtained by actual inverse-weight precomposition. This corrects the infinite-mean source mismatch without claiming arbitrary selected test families or zero-endpoint weights.'),
 't364-positive-cut-FoxH-clock-mixture':('Mellin','The positive cut extends exactly through u2, whose exponential high-rate damping gives smooth nonanalytic endpoint jets. For u=2m the negative Mellin poles are simple at-m-j and the earlier Gamma poles cancel. Positive-rate representations fail beyond2, while positive convolution and broader FoxH remain separate.'),
 't364-quantitative-fullmetric-original-clock-entropy':('metric','The rank2 graph eigenvalues improve the original tensor lower to1/sqrt(1+C^2), hence invariant spectral lower9/[D sqrt(1+C^2)]. The squared branch test gives a strictly larger certified3q regime; actual faithful and BKM operands still do not produce an entropy optimum or native metric/trace conjugacy.'),
 't364-real-EML-threejet-family':('EML','The full-rank quantile/fibre inverse is beyond a three-jet description, and u2 has all finite endpoint jets but zero Taylor radius. This demonstrates why full primitive/composition and branch semantics cannot be replaced by finite jets; original EML atom/equality completeness remains unprovided.'),
 't364-recorder-heisenberg-history-collision':('history','The density-corrected recorder has a precise recoverable mu*v observation when mu and the original detector domain are retained. It changes velocity and force, and its weighted adjoint is controlled. It does not supply the missing faithful central-history/native group observer or original chain/PDE state map.'),
 't364-selected-branch-singular-prism-compiler':('history','Rank6 local law/tensor transport and the weighted recorder correction now supply distinct smooth data. Neither equips the original source with a missing C4 nor supplies the selected higher singular prism norm/field comparison; original chain, branch, orientation and forcing receivers must be bound explicitly.'),
 't364-unequal-star-nonuniform-work2-radius':('Work2','The stronger full-tensor lower gives an actual receiver energy scale on a declared radius. It has no map to the unequal-star signed coefficient optimizer or its full84 native relation certificate. The original radii/signs/cycles and exact optimum question remain independent operands.'),
 't364-unital-HSI-enriched-Fold-boundary':('EML','Retaining all six Fermat coordinates gives a smooth inverse and local differential algebra pullback, but does not create a unital HSI polynomial inverse or preserve full-tail fold transitions. The actual nonanalytic u2 endpoint and native atom/domain debt remain explicit.'),
 't365-TV-certified-random-completion-question':('rate','The u2,u4 outward density/CDF/score receipts and actual event mass are operational deterministic operands. The full damped Stein family identifies the law analytically; neither bound implies a random primitive or whole-law sampling algorithm. Random-source binding remains the exact missing input.'),
 't365-clock-channel-cb-approximation-question':('entropy','The new selected faithful state has original Markov resolvent approximants in Dom(B), with identical order bounds and explicit entropy L1/L2 continuity. The literal entangled block supplies one complete normal state. Statewise approximation is kept separate from full cb channel-norm and heat-conjugacy claims.'),
 't365-closed-periodic-moment-Floer-question':('topology','Test the new actual continuous Q->X map and strict singular pullback against the moment Floer receiver: they preserve ordinary integral cohomology variance but supply no brane, common potential, spin/local systems, Novikov coefficient or quilt/continuation product. The metric rank6 chart cannot fill these missing operations.'),
 't365-compact-score-native-evaluation-question':('Stein','The supplied original u2,u4 density lower and derivative enclosures support actual compact score division; the selected jump operator has a rigorously bounded compact shift integral. This supplies analytic/finite operands but not a typed native score/test/random dispatch binding.'),
 't365-finite-FoxH-pole-multiplicity-question':('Mellin','Even-time endpoint jets establish exactly simple left poles at-m-j and removable Gamma poles at-1 through-(m-1). The inherited growing right pole order is a different mechanism; these cancellations do not identify a finite gamma quotient or settle broader/infinite FoxH representation.'),
 't365-full-field-energy-metric-question':('forcing','The weighted adjoint identity and v=mu^-1*u provide a declared field change with kinetic energy between m1^-1 and m0^-1 times flat energy. A detector can recover mu*v only on its actual supplied domain; prescribed/global forcing and original marked whole-field norms remain missing.'),
 't365-full-metric-variational-question':('metric','Minmax on the same weighted mass/character domain now gives a strictly stronger invariant lower, while the old centered trial supplies the upper. The actual scalar restricted Markov form and enriched torus coordinates explain which comparisons exist; no general eigenpair or entropy optimum is invented.'),
 't365-global-variational-quadrature-question':('metric','Combine the new full-tensor lower with the existing exact trial upper and strict original-Psi monotonicity. The q13/5,r1/8 branch is now certified where the old lower did not certify it. The actual noncommuting BKM Gram supplies a testable state metric, without global quadrature/eigenpair/flow closure.'),
 't365-log-analytic-Mellin-effective-evaluator-question':('Mellin','The even-u convolution jet gives compatible meromorphic continuations to every left strip and exact residues, with zero earlier signed-cut moments. It is a finite-order asymptotic proof, not a convergent endpoint series or executable all-pole evaluator. Right logarithmic subtraction remains separate debt.'),
 't365-original-cubical-global-prism-projection-question':('history','The actual continuous Q->X preserves original X3 and yields a singular pullback, while the density-corrected field supplies a weighted test core. A continuous map with local pinches supplies no bounded cellular/PDE projection or missing source four-cells; original prism and prescribed-force comparison remain.'),
 't365-original-selected-total-variation-question':('Stein','The compact selected jump identity has an explicit observable bound and the factor2 TV expectation estimate. The actual event mass is outward bounded and never used as a weight floor. This supports finite typed law comparison but leaves random primitive and whole-law numerical binding pending.'),
 't365-real-polynomial-differential-inverse-boundary-question':('EML','The rank6 inverse uses the original F_u with positive local derivative f_u/4. At u2 its density endpoint is smooth nonanalytic, so a local polynomial differential inverse language cannot be assumed to contain the global analytic law. Primitive/composition closure and complex branches remain explicit.'),
 't365-selected-compact-score-question':('Stein','For any supplied incomplete-Gamma w_a, inverse precomposition is valid on[epsilon,R] using its actual w_a(epsilon)>0. The exact a1 event has mass1/2<A<3/5 but no global floor. Compact jump/score identities do not automatically extend through zero or to arbitrary native tests.'),
 't365-three-star-original-work2-question':('Work2','The stronger original metric spectral lower and exact branch guard provide scalar response/energy data only after a native signed multistar/cycle map is supplied. They do not settle the full84 circuit/network optimum or transform polynomial coefficients into geometric radii.'),
 't366-actual-Fermat-cube-volume-selection':('Fermat','The new rank6 map transports full local G_Q and all five fibres instead of only the scalar marginal. Uniform versus graph-volume law remains exactly J/EJ, and one common selection changes the normalizer but retains the envelope. Global gluing and effective full event-kernel integration remain.'),
 't366-actual-branch-controlled-spectral-gap':('metric','The exact squared q guard uses the improved rank2 tensor lower. At r1/8,q13/5 it certifies the actual branch gap3q despite failure of the old sufficient guard. Static same-domain subordination is valid; no Ricci-flow or physical-period normalization is supplied.'),
 't366-actual-invariant-spectrum':('metric','The new same-domain lower9/[D sqrt(1+C^2)] strengthens the old9/[D(1+C^2)] while retaining the original strict trial upper and centered mass. This is an honest interval outside the branch regime, not an exact invariant eigenpair.'),
 't366-closed-moment-global-product':('topology','The new continuous Q construction supplies an actual singular DGA arrow into the retained X3, but the sphere degree2 and ordinary directed moment span still require their own variance/product comparison. No smooth local Fermat tensor or singular cup arrow supplies Floer spin/Novikov/continuation data.'),
 't366-common-selected-Fermat-prior-entropy':('entropy','Apply exactly the same actual event weight to uniform and geometric Fermat priors, using E[Jw]>=A>0, then declare the anchored selected and delta-mixture state. This retains original E and form-domain regularization, without recasting the old prescribed reference or common kernel as a heat conjugacy.'),
 't366-common-selected-geometric-entropy-adapter':('entropy','The actual selected phase density has orderM_anch/A and original E(h)=1; delta-reference mixing and original Markov resolvent give faithful bounded Dom(B) inputs. The full-rank local geometric map preserves tensor but does not produce an originalpoly/RDIC source algebra/reference/heat map.'),
 't366-effective-actual-literal-Mellin':('Mellin','Even-u finite convolution jets extend the Mellin function leftward with exact simple poles and cancellations, retaining the literal moment strip. For u4 the zero zeroth signed-cut moment and first moment-c^2 separate inversion from unsigned mixture. Executable noninteger/right continuation remains unprovided.'),
 't366-effective-compact-density-score':('rate','The new supplied u2,u4 ball receipts operate on the original positive law and signed inversion with explicit tails. The endpoint positive-rate guard is now sharp; finite numerical positivity and score division still require certified positive lower and cannot deliver stochastic/native semantics.'),
 't366-initialized-rational-checkpoint-decoder':('history','Density-corrected velocity is an actual weighted conservative field, and retaining mu lets a supplied initialized detector recover its original u. The correction changes trajectory speed/forcing and does not itself conjugate the full initialized machine clock, whole-box map or prescribed fluid equation.'),
 't366-monotone-original-Psi-evaluator':('metric','The supplied monotone parameter-family enclosure and original s1 endpoint now bound a genuine event mass, feeding a faithful state order normalization. The stronger same-domain metric gap is subordinated by the unchanged Psi. None of these finite values computes entropy optimality or a sampler.'),
 't366-order-bound-native-entropy-interface':('entropy','Supply a faithful selected original-state/form-domain family plus the literal nonproduct entangled crossed-M3×M3 density with order3. This advances the native normal operand beyond product ancilla, retaining original E; unrestricted entangled/nonnormal states and effective complete channel approximants remain.'),
 't366-order-bounded-normal-entropy-approximation':('entropy','The selected bounded state is delta-faithful and its actual Markov resolvent converges in L2 with explicit xlogx Lipschitz entropy error. The actual entangled block has lower1/2 and complete order3. This gives statewise normal approximants, not global channel convergence or arbitrary nonnormal extension.'),
 't366-practical-positive-mixture-density':('rate','Extend the old thin positive rate mixture exactly to u2; u>2 is rigorously excluded by its sL(s) asymptotic, while original positive convolution persists. The u4 operational signed receipt and even-u endpoint jet are retained alternate evidence, not a positive-rate or stochastic substitution.'),
 't366-strict-actual-metric-trial-ceiling':('metric','Combine the old necessary centered upper ceiling with the new rank2 same-mass lower and enlarged exact branch regime. This supplies a stricter spectral enclosure on the actual weighted domain. The purebranch entropy hostile and fixed-projection HC obstruction remain, so no optimum follows.'),
 't367-Fermat-rank1-quantile-common-selection':('Fermat','The new map T=(F_u^-1(4t+1/2),y) retains every lost fibre and is a rank6 smooth interior diffeomorphism. Its full tensor and volume formula compare common selection exactly. Boundary/global distortion, marked cochains and shared-clock independence remain guarded.'),
 't367-Gamma-event-mass-order':('entropy','Execute the nontrivial original u1 event1-exp(-Pi), certify1/2<A<3/5 and henceM_anch/A<2M_anch, then use a declared delta-faithful mixture and actual original Markov resolvent. All81 expectation coefficients and a supplied normal ancilla are retained; A is never a pointwise floor.'),
 't367-all-u-original-signed-cut':('rate','The u2,u4 supplied outward certificates implement original density/CDF/derivative/score, retaining actual keyhole branch and tail error. The new positive-rate endpoint and higher-time convolution explain positivity separately from sign-changing rate inversion. No native sampler follows.'),
 't367-anchored-phase-order-UCP-reference':('entropy','The explicitly changed delta-reference producer has lowerdelta and upperdelta+(1-delta)M, original E(h)=1 and all81 coefficients. Selected original event normalization and Markov resolvent retain these bounds and give Dom(B)/entropy input. The original anchored state is not retrospectively called faithful.'),
 't367-constructed-force-work-coercivity':('forcing','The weighted energy balance now has the exact extra term(1/2)int f^2 div(mu*v)dx, and density correction removes it on the declared core. External forcing still appears as<F,f>; constructing it from a chosen field does not realize a prescribed force or unforced decay.'),
 't367-cosine-nonlumpability-shared-clock':('metric','All three sine/cosine pairs with branch/deck labels smoothly recover the full actual torus/tensor and conjugate its form. The theta1 restricted form supplies its own conservative Markov generator but compressed full heat fails semigroup law. The rank6 Fermat draw still shares time/state randomness; an independent product copy remains mandatory.'),
 't367-faithful-receiver-ring-return-and-equivariant-normalization':('topology','The new actual Q CW with continuous relative pinches supplies strict singular pullback on the full95 classes, repairing the missing continuous producer. Its particular finite cellular dual remains nonmultiplicative; no ring return, V->X map or canonical deck-equivariant averaging follows. Coefficient units and choices remain explicit.'),
 't367-first-left-Mellin-continuation':('Mellin','For each u=2m the full finite convolution jet gives every further left strip, simple poles at-m-j, and regularity at-1 through-(m-1). Signed rate moments up to m-2 vanish. This advances actual cancellations without a numerical Gamma-factor guess or claiming noninteger/right-log completion.'),
 't367-marked-moment-lost-fibres-oriented-span':('topology','The new full95 Q singular pullback can be compared as an ordinary integral cohomology arrow to the retained oriented moment span. It neither reverses g nor supplies a Floer brane/Novikov/common-potential product; rank6 local metric transport leaves all91 module choices and native response data separate.'),
 't367-native-angular-receiver-composition':('entropy','The exact enlarged angular branch guard is connected to an actual delta-faithful original density and its Markov resolvent in Dom(B). The actual selected mass and entangled order3 block supply declared state operands. Rayleigh intervals are never relabelled entropy rates or general state interfaces.'),
 't367-original-Psi-removable-tail-evaluator':('metric','The supplied monotone s-family enclosure retains the original endpoint/tail sandwich. Its s1 endpoint feeds an actual event mass1/2<A<3/5 and reciprocal<2; the same unchanged Psi subordinates the improved original branch/spectral bound. This is an actual finite downstream use, not law substitution.'),
 't367-selected-TV-compact-Stein':('Stein','The actual compact positive-domain jump operator is reconstructed without the invalid finite-mean source hypothesis and characterizes the original law on full damped tests. Selected inverse precomposition and bounded-observable TV error2K*tau retain endpoint/normalizer guards. Quantitative Stein solution/RKHS/native tests remain pending.'),
 't367-weighted-PDE-adjoint-source-hostile':('forcing','The actual adjoint B*_m=-B-mu^-1 div(mu*v) exposes the exact stationary compatibility; flatdivu0 withmu1+x^2 givesweighteddiv2x. Density correction gives0, while force work and norm-index source qualification remain. The old categorical A2 separation cannot be cast to kinetic dissipation.'),
 't367-weighted-invariant-trial-ceiling':('metric','The new rank2 tensor lower complements the original necessary centered trial upper, giving9/[D sqrt(1+C^2)] and a larger exact branch regime. Actual faithful and BKM state inputs make a later entropy variation test possible but do not supply the invariant eigenpair or optimum.')
}
assert set(APPLICATIONS)==set(CONTEXT['operative_facet_records'])
PARENT_WORK={
 'object-variety-law-adapter':('Fermat','Supply the actual six-rank local Fermat law/metric diffeomorphism with retained fibres and common selection, and compare the new actual Q singular arrow to native object requirements. Local tensor transport is a real advance; native operation/transition/compiler and global variety maps remain unprovided.'),
 'gamma-relative-optimal-entropy':('BKM','Use the stronger original spectral lower, enlarged branch guard and actual noncommuting entangled-state BKM Gram as concrete variational operands. The fixed order3 projection rejects ordinary HC; no optimization over all original states or complete entropy-production minimizer has been supplied.'),
 'gamma-native-finite-ancilla':('entropy','Construct a literal unital crossed-M3 with its original expectation and actual M3 ancilla, faithful entangled normalrho and complete pinching order3. Also supply the selected faithful form-domain family. These are native operands, with arbitrary entangled/nonnormal state and complete channel-convergence scope still pending.'),
 'rdic-normalized-diffuse-gamma':('entropy','The actual selected faithful density and original Markov resolvent supply bounded trace-preserving Dom(B) inputs with E(h)=1. The unchanged original Psi has a supplied compact-family certificate. An originalpoly/RDIC algebra/form/kernel/reference map and general strict filtered comparison remain missing.'),
 'ricci-spectral-rdic-bridge':('metric','Strengthen the original static weighted spectral lower and exact branch regime and provide bounded faithful normal form inputs. The actual V unit-period radius-change hostile shows that primitive integral periods do not determine heat normalization. A genuine geometric flow/trace/domain-preserving convergence map remains open.'),
 'foxh-positive-heat-producer':('Mellin','Prove the sharp positive-rate range0<u<=2, endpoint smooth nonanalytic density, every even-u negative Mellin pole and cancellation, with supplied outward u2/u4 density/CDF/score. Right logarithmic/effective continuation, noninteger left strips, native stochastic and full FoxH representation remain distinct debt.'),
 '376-rdic-smooth-core':('forcing','Derive the actual weighted transport adjoint and energy balance; construct the density-corrected weighted-divergencefree field and preserve force work/coercivity. Read the exact historical separated-complex dissipation interface and identify the absent kinetic/metric map. Prescribed/global initialized fluid and original whole-domain adapter remain pending.'),
 't356-source-cube-prior':('Fermat','Use the actual rank6 Fermat map to keep tangent/fibre data and derive exact uniform/product versus geometric J likelihood with one common selection. The actual u1 event normalizes its anchored state. Global conditional integration, chart gluing and random execution remain unprovided.'),
 'gamma-stein-jump':('Stein','Replace the invalid finite-first-scale-moment theorem with a receiver-local positive Laplace/convolution reconstruction. Compact and all damped tests give an actual characterizing jump operator, selected compact precomposition and bounded-TV error. General endpoint/inverse/RKHS/native measure-test semantics remain pending.'),
 'gamma-stein-charts':('Stein','Retain the actual continuous intrinsic Thorin measure betaLaw(3/(4Z^2)), infinite first scale moment and conventions. Full damped tests identify its law, while finite score/chart observations remain nonidentifying. No finite atomic chart or generic active-operation law equality is inferred.'),
 'object-jacobian-metric-gamma-rdic':('Fermat','The actual higher-rank law map transports D^T G_Q D and J*f_u/4, proving full tensor transport locally while keeping volume tilt and selection distinct. Enriched torus coordinates and original faithful form inputs exist separately. A global marked source/native field-state-form/heat map is still absent.'),
 'poly-affine-metric-distortion':('period','Compare the new actual continuous Q map and V primitive log periods with literal energy data: a V meridian at half radius retains period1 but multiplies normalized energy/gap by4. Continuous pinch/singular pullback supplies no derivative/norm bound, original C4 or prescribed recorder-field comparison.'),
 'metric-attachment-response':('metric','Construct the stronger full-tensor spectral lower and actual enriched torus/conditional scalar form. The new local Fermat rank6 map retains tangent information but the moment lost-choice, Work2 full84 and original attachment observer maps have independent coefficients/domains and remain open.'),
 'ricci-integral-period-heat-bridge':('period','Use actual new V log periods and the radius-change energy/gap factor4 to test the missing metric/heat normalization. The original angular realdim3 receiver fails compact-Kahler source hypotheses; no integral physical marking, flow or target329/Pochhammer normalization is produced.'),
 'gamma-diffuse-torus-subordination':('metric','The enriched sine/cosine carrier gives actual full torus/form conjugacy, and restricted theta1 form supplies its own conservative Markov/subordinate receiver. Same original-Psi and strengthened spectral guard apply; compressed full heat is not a semigroup and shared geometric draw remains dependent.'),
 'ricci-normalized-spectral-trace-choice':('metric','Combine the strengthened same-mass spectral lower with the retained trial upper and distinguish branch versus invariant sectors. The V meridian example keeps integral periods fixed while energy/gap changes. Neither a normalized spectral probability nor a global infinite determinant/heat-trace normalization is supplied.'),
 'cosine-metric-gamma-native-adapter':('metric','Enrich scalar cosine to all sine/cosine pairs retaining original branch/deck marks, yielding a smooth actual torus/full tensor/form conjugacy. A scalar restricted-form receiver is valid but does not intertwine full heat. The original native poly/EML/RDIC marking and global endpoint/chart comparison remain pending.')
}
assert set(PARENT_WORK)==set(CONTEXT['primary_parents'])
HISTORICAL_WORK={
 'jacobian-gluing-graph-torus-rigidification':('Fermat','The new six-rank chart transports the whole tensor locally and retains metric-volume likelihood, but does not glue genus2 Jacobian or same-affine torus rigidifications globally.'),
 'milnor-nonzero-degree2-inseparable':('topology','The new actual topological power m2 supplies a marked degree3 non-Frobenius scalar action. It cannot repair an inseparable Milnor degree2 producer or replace coefficient/field guards; actual topology and arithmetic remain distinct.'),
 'moment-cyclic-curvature-and-momentum-cover':('topology','The enriched torus retains angular/deck coordinates and the full tensor, but supplies no moment-groupoid unit/composition, closed Floer brane or curvature/momentum cover map. The actual Q singular map remains a separate ordinary integral arrow.'),
 'original-gamma-sharp-trace-mellin':('Mellin','The sharp u2 positive-rate endpoint and every even-u left pole/cancellation refine the original trace/Mellin receiver. The original literal strip/right poles, branch and physical heat trace remain separate guards.'),
 'recorder-whole-domain-semanticclock':('history','Actual density-corrected recorder transport has weighted skew adjoint but changes speed and force; the new all-clock-word path injectivity requires the same monotone time and retained tags. No whole-domain machine/force conjugacy follows automatically.'),
 'source-origin-restoration':('topology','The actual standalone metadata pools and preconstructor source freezes preserve origin chronology. Their discovery proposals are not a native guard check or retrospective first origin for inherited results; full Source remains separately required by root.'),
 't360-balanced-two-star-sharp-cone':('Work2','The changed full84 cut/window producer acts on native integer cochains and its L-infinity norm. The clock tensor lower is a different quadratic-form norm; exact native coefficient/cycle transport is needed before using balanced-star conclusions.'),
 't360-complex-entangled-support-wall':('entropy','The actual faithful entangled M3 tensor M3 density has lower1/2 and a negative partial-transpose eigenvalue, supplying a complete order3 normal example. This changes the operand without proving a global support-wall or arbitrary entangled/nonnormal theorem.'),
 't360-eml-retained-exp-log-macro':('EML','The new restricted positive composition DAG retains declared inverse/exp/log branches; the full-rank Gamma quantile still needs its own analytic atom binding. Smooth local inverse and endpoint jets do not certify unrestricted native EML completeness.'),
 't360-original-clock-two-sided-mellin':('Mellin','Every even time now has all finite-order endpoint jets and negative simple poles at-m-j; the literal right strip and unbounded positive integer poles remain independent. No finite gamma quotient is inferred from cancellation.'),
 't360-source-both-filtered-projectors-hodge-certificate':('filtered','The changed fixed-cut Witt cone completion has explicit pro-zero finite kernel transitions. The normal-state/Markov resolvent construction supplies no coefficient/filtration/hodge projector map; source filtered and real analytic receivers stay distinct.'),
 't360-source-direct-cube-borel-conditional-observer':('Fermat','The new rank6 cube map retains the former conditional fibres and computes the exact J likelihood before marginalization. It still has Borel boundary marks and no global gluing/random execution or spherical-area identification.'),
 't360-source-eml-exp-plus-log-rational-activation-branch':('EML','The actual Gamma endpoint u2 is smooth nonanalytic at0 and its local quantile inverse carries positive derivative guards. Those facts do not identify its atom with the source inverse-enriched exp/log branch or generic operation congruence.'),
 't360-source-moment-groupoid-unit-and-composition':('topology','The actual singular pullback f# is a strict DGA arrow and has contravariant composition, but neither it nor the rank6 smooth chart supplies an actual moment-groupoid unit/ordered product or Floer response.'),
 't360-source-original-clock-continuous-levy-cbf-and-cyclic-rigidity':('rate','The actual continuous scale measure supplies the compact/damped Laplace jump kernel and sharp positive-rate class. The source cyclic CBF strictness still needs ordered common-space forms; no finite chart or scalar observation substitutes for that support/domain hypothesis.'),
 't360-source-ricci-repeated-eigenspace-basis-versus-fixed-state':('metric','The improved static metric lower and actual faithful state do not choose a basis in a repeated moving Ricci eigenspace or normalize its heat trace. The fixed group expectation remains nonscalar and the V period-radius test defeats period-only metric normalization.'),
 'theory359-actual-direct-upper-cube-prior':('Fermat','The six-rank actual Fermat chart distinguishes uniform cube product law from metric-volume J tilt and applies one common selection exactly; it supplies no spherical-area or proper/global affine-volume equality.'),
 'theory359-actual-nonzero-milnor-degree2':('topology','The new continuous Q full95 singular lift repairs a topological realization for that literal skeleton but cannot identify its integral classes with the old characteristic2 arithmetic operation. The actual f2 Frobenius mismatch remains a new guard.'),
 'theory359-actual-snc-full-log-metric-domain':('period','Actual new V logarithmic periods and the rank6 local full tensor use different domains. The small-meridian radius test keeps same integral period with changed energy, so SNC log cohomology alone supplies neither the required original weighted H1 domain nor global norm comparison.'),
 'theory359-actual-snc-local-exact-moment':('topology','The actual new Q singular DGA preserves ordinary local cohomological operations on its declared CW carrier; the Fermat six-rank map preserves local de Rham operations on a different smooth carrier. Neither is a supplied global SNC moment/Floer/native map.'),
 'thorin-finite-observer-nonidentifiability':('Stein','All damped Laplace jump tests characterize the actual continuous intrinsic law, whereas any finite score/chart table remains nonidentifying. The source finite-first-scale-moment operator is rejected and no finite atomic chart is inferred from the new rate endpoint.')
}
assert set(HISTORICAL_WORK)==set(CONTEXT['all_other_historical_facet_records'])
AUX_WORK={
 'new-route.Fermat-clock-quantile':('Fermat','Advance the exact registered quantile route to the rank6 map retaining five fibres, full local tensor and common-selection likelihood. Uniform and graph-volume laws remain different; global event integration, marked native maps and random semantics remain pending.'),
 'new-route.square-angular-normal-state':('entropy','Use the actual original selected phase pushforward, its mass-scaled order and all81-slot expectation. Add a declared delta-faithful state and original Markov resolvent in Dom(B), plus a literal nonproduct entangled block. Radial phase still loses tangent directions and an independent clock copy remains required.'),
 'new-route.directed-moment-poly-pinch':('topology','Compare the new actual continuous Q->X3 singular DGA with the original directed g:X3->S1xS2 route. Both are correctly contravariant on cohomology; the Q arrow gives no reverse L->X ring retraction or derivative/metric map. Original g markings, lost91 choices and categorical native maps remain required.'),
 'topology-test.marked-native-cellular-g':('topology','The new Q cellular/singular lift demonstrates why an actual continuous producer and model comparison matter, but it is f:Q->X3 rather than the requested g:X3->L0. Its finite cellular dual is nonmultiplicative, so it cannot substitute matrices/cup data for the literal g; original cubical g matrix and markings remain pending.'),
 'topology-test.lost-class-choice-fibre':('topology','The actual Q injection retains all95 source cohomology and choices, but does not calculate ker(g_*) or coker(g*) on X3->L0. Keep the original3/5/83 lost lattice and all91 complement choices; tensor/law transport has no map to those lost integer classes.'),
 'topology-test.module-versus-ring-splittings':('topology','The new Q strict singular pullback is an injection, and its particular finite cellular dual still fails cup multiplication. This independently preserves the distinction between additive projections and ring returns. No clock smooth chart changes the original defect r(xi1xi2)-r(xi1)r(xi2)=b or its complete module fibre.'),
 'topology-test.directed-family-producer-span':('topology','The new actual root-power maps act on the full84 marked H3 and are not merely the rank4 coordinate action; the beta1/f2B0 test shows this concretely. They are not g:X3->L0 moment producers and do not invalidate or prove the original family-span bound. Coefficient/variance/native family construction remains mandatory.'),
 'topology-test.genuine-span-correspondence-response':('topology','The actual Q->X singular pullback and V period injection are one-way ordinary maps. They do not reverse the actual moment correspondence j_*q^! or eliminate its degree/orientation/transfer guards. The clock full tensor/normal state is a separate receiver; all arrows and lost-choice response must still be supplied.'),
 'topology-test.Floer-response-and-quantum-guard':('topology','None of the actual Q singular DGA, V log tori, rank6 Fermat tensor or native entangled BKM modes supplies a Floer brane, spin/local-system/Novikov datum, virtual regularity or quilt/continuation product. The ordinary sphere square remains different from a quantum square; register the exact common-potential/product producer requirement.'),
 'topology-test.retained-fold-compiler-data':('history','The changed all-clock-word initialized path moments preserve full based finite-horizon histories only with clock/tag data. The actual Q and whole-tagged-box singular functors do not implement native fold/recorder dispatch of the original moment91 choices. The density correction changes clock/force, so an explicit full-transition/choice adapter remains pending.')
}
assert set(AUX_WORK)==set(CONTEXT['auxiliary_test_route_action_records'])
# These pins are changed producers, not assertions that every receiver inherits
# their properties. The written watch compares their literal types explicitly.
CROSS_PATHS=[
 'campaign-code/theory368/geometry/continuous-Q-full95-proof-v1.md',
 'campaign-code/theory368/geometry/affine-arrangement-integral-periods-proof-v1.md',
 'campaign-code/theory368/root/actual-topological-power-Frobenius-proof-v1.md',
 'campaign-code/theory368/root/actual-power-exact-receipt-v3.json',
 'campaign-code/theory368/root/Witt-complete-projective-cones-v1.md',
 'campaign-code/theory368/root/Witt-limit-transition-receipt-v1.json',
 'campaign-code/theory368/higher-history/clock-moments-receipt-v1.json',
 'campaign-code/theory368/higher-history/tagged-box-chains-receipt-v1.json',
 'campaign-code/theory368/higher-history/dense84-cuts-receipt-v1.json',
 'campaign-code/theory368/higher-history/restricted-composition-receipt-v1.json'
]
assert all((ROOT/p).exists() for p in CROSS_PATHS)

def source_evidence(group):
 groups={'rate':['cbf-representation'],'Mellin':['cbf-representation'],
  'Stein':['thorin-positive-domain'],'metric':['resolvent-form-cyclic'],
  'entropy':['finite-entropy-fixed-algebra','hypercontractivity-nonprimitive'],
  'BKM':['finite-entropy-fixed-algebra'],'filtered':['resolvent-form-cyclic'],
  'forcing':['weighted-stationary-adjoint'],'history':['weighted-stationary-adjoint'],
  'period':['kahler-RCD-native-guards'],'Fermat':['kahler-RCD-native-guards'],
  'topology':['kahler-RCD-native-guards'],'EML':['cbf-representation'],
  'ordered':['finite-entropy-fixed-algebra'],'Work2':['resolvent-form-cyclic']}
 rows=[]
 for fn in ('source-discovery-freeze-v1.json','source-discovery-freeze-v2.json','source-discovery-freeze-v3.json'):
  x=json.loads((HERE/fn).read_text())
  for z in x.get('sources',[x] if 'physical_path' in x else []):
   if z['source_id'] in groups[group]:rows.append(pin(ROOT/z['span_path']))
 return rows

def evidence(group):
 out=[pin(HERE/PROOFS[group]),pin(HERE/'skeptical-reconstruction-proof-v1.md'),
      pin(HERE/'skeptical-receipt-v1.json'),pin(HERE/'shared-producer-receiver-watch-v1.md')]
 extra={'rate':['supplied-interval-receipt-v1.json'], 'Mellin':['supplied-interval-receipt-v1.json'],
  'Stein':['supplied-interval-receipt-v1.json','selected-event-receipt-v1.json'],
  'metric':['exact-receiver-receipt-v1.json','supplied-interval-receipt-v1.json'],
  'Fermat':['selected-event-receipt-v1.json'], 'entropy':['exact-receiver-receipt-v1.json','selected-event-receipt-v1.json'],
  'BKM':['actual-BKM-receipt-v1.json'], 'ordered':['actual-BKM-receipt-v1.json'],
  'forcing':['weighted-adjoint-receipt-v1.json'], 'history':['weighted-adjoint-receipt-v1.json'],
  'period':['selected-event-receipt-v1.json']}.get(group,[])
 out.extend(pin(HERE/n) for n in extra)
 out.extend(source_evidence(group))
 if group in ('period','topology','filtered','history','EML','Work2'):out.extend(pin(ROOT/p) for p in CROSS_PATHS)
 return out

def attempt(group,text,remaining,parents):
 return dict(kind='source-mechanism' if group in ('filtered','topology','Work2') else 'construction',
  receiver_local_work=text, evidence=evidence(group),
  authority='Receiver-local independently reconstructed written mathematics and separately bounded exact/source checks; advisory pending root adjudication. No finite receipt is a kernel proof of the analytic/geometric claim.',
  atlas_disposition='guarded-candidate', remaining_operand=remaining or 'All broader native/global/optimality scope outside the explicit constructed receiver remains pending.',
  reopening_conditions=['Supply and bind the exact remaining operand on this original receiver with all inherited coefficient/domain/branch/variance/mark guards.',
     'Changed producer/source/metric/field/clock/expectation triggers a new receiver-local pass; no example closes its broader parent.'],
  changes=dict(lines=['gamma','object-per-dimension','rdic','poly'],
      inputs=['Theory368 clock endpoint/Stein/rank6/faithful-state/fullmetric/weighted-adjoint/BKM packets'],
      commitment_ids=list(parents)),
  broader_parent_completion_claimed=False, automatic_promotions=0)


def current(group,work,raw,remaining):
 return dict(group=group,receiver_local_later_test=work,
  exact_current_metadata_watch=raw, metadata_authority='Actual standalone current367 unchanged-score metadata arm; full Source293 separately required; no native/theorem check.',
  new_primary_source_evidence=source_evidence(group),
  mathematical_comparison=pin(HERE/'shared-producer-receiver-watch-v1.md'),
  actual_changed_producers=[pin(ROOT/p) for p in CROSS_PATHS],
  remaining_operand=remaining,
  conclusion='Only the explicitly bound local construction/domain or typed mismatch is established; original broader receiver scope remains pending.',automatic_promotions=0)

# Consult every full historical variant, including its complete proof/source/
# guard/residual fields, before producing any final scoped incidence records.
consulted=[]; total_variants=0; all_guards={}
for fid in list(CONTEXT['operative_facet_records'])+list(CONTEXT['all_other_historical_facet_records']):
 rec=VIEW['facet_records'][fid]
 apps=APPLICATIONS if fid in APPLICATIONS else HISTORICAL_WORK
 group,work=apps[fid]
 rows=[]
 for variant in rec['variants']:
  ref=variant['full_record']; value=R.resolve(ref)
  # Full canonical bytes bind all proof paths, rejected hypotheses, earlier
  # interpretations and watches. We extract guards without dropping variants.
  guard_fields={k:v for k,v in value.items() if any(s in k.lower() for s in ('guard','branch','coefficient','variance','orientation','grading','domain','remaining','nonclaim','debt'))} if isinstance(value,dict) else {'full_scalar':value}
  rows.append(dict(full_variant=ref,full_record_canonical_sha256=digest(value),
      retained_guard_residual_fields=guard_fields, application=work,
      applicability='Compared against the new literal receiver; preserve every prior nonclaim/residual unless the explicit local construction addresses it.'))
 total_variants+=len(rows)
 all_guards[fid]=dict(full_historical_record=manifest_reference(pin(ROOT/VPATH),'/facet_records/'+fid,rec),
    local_receiver_guards=GUARDS[group])
 consulted.append(dict(facet_id=fid,variant_count=len(rows),full_variant_applications=rows))
consult_pin=write('complete-variant-consultation-v1.json',dict(schema='Theory368ClockFullVariantConsultation-v1',
 automatic_promotions=0,owner='clock',full_assignment=pin(ROOT/VPATH),full_context=pin(ROOT/CPATH),
 facet_count=len(consulted),full_variants_consulted=total_variants,operative_incidences=261,
 all_facet_applications=consulted,authority='Lossless historical consultation plus explicit new mathematical application; root still adjudicates pertinence.'))

WATCH=dict(schema='Theory368ClockActualCurrentReceiverWatch-v1',automatic_promotions=0,
 source_selection_gate=pin(ROOT/'campaign-code/theory368/root/constructor-selection-gate-v1.json'),
 standalone_current_metadata_receipt=pin(ROOT/'campaign-code/theory368/scope-design/runs/metadata-arm-v1/receipt.json'),
 full_Source293_owned_by_root_and_separately_required=True, first_origin_for_inherited_constructors_claimed=False,
 parent_watches={},incidence_watches={},auxiliary_watches={},manual_watches={},
 changed_producer_receiver_mathematics=pin(HERE/'shared-producer-receiver-watch-v1.md'))
PACKET=dict(schema='Theory368OwnerReceiverCoverage-v1',owner='clock',automatic_promotions=0,
 complete_original_context=pin(ROOT/CPATH),full_historical_consultation=consult_pin,
 parent_attempts=[],receiver_facet_applications=[],candidate_attempts=[],auxiliary_attempts=[],manual_action_attempts=[],
 historical_facet_applications=[], full_Source293_watch_still_root_required=True,
 original_parent_questions_tests_actions_preserved=True,broader_parent_closures=0,
 authority='Complete scoped advisory mathematical work; source/search/finite checks are not automatic promotions or campaign closure.')
for p in CONTEXT['primary_parents']:
 row=VIEW['parents'][p]; full=R.resolve(row['full_parent']);group,work=PARENT_WORK[p]
 remaining=full.get('current_parent_remaining_operand_from_theory367',full.get('current_parent_remaining_operand',full.get('exact_missing_operand')))
 WATCH['parent_watches'][p]=current(group,work,raw_watch('parent',p),remaining)
 PACKET['parent_attempts'].append(dict(parent=p,full_original_parent_ref=row['full_parent'],
     original_question=row['question'],completion_test=row['completion_test'],
     original_registered_next_action=row['original_registered_next_action'],all_original_parent_fields=row['every_parent_field_reference'],
     preserved_guards=dict(original_retained_guards=full.get('retained_guards',[]),
       full_original_parent=row['full_parent'],new_receiver_guards=GUARDS[group]),
     substantive_attempt=attempt(group,work,remaining,[p]),parent_closed=False))
for fid,record in CONTEXT['operative_facet_records'].items():
 group,work=APPLICATIONS[fid]
 for z in record['owner_receiver_interpretations']:
  p=z['parent'];full=R.resolve(z['full_interpretation']);parent_work=PARENT_WORK[p][1]
  remaining=full.get('current_remaining_operand',full.get('remaining_operand'))
  mathematical_work=work+' Receiver application to '+p+': '+parent_work
  ident=p+'::'+fid
  WATCH['incidence_watches'][ident]=current(group,mathematical_work,raw_watch('facet',fid),remaining)
  PACKET['receiver_facet_applications'].append(dict(parent=p,facet_id=fid,
     full_original_interpretation_ref=z['full_interpretation'],
     all_historical_variants_consulted=dict(consultation=consult_pin,full_historical_record=record['all_full_historical_variants']),
     preserved_guards=all_guards[fid],
     substantive_attempt=attempt(group,mathematical_work,remaining,[p]),parent_closed=False))
for fid,ref in CONTEXT['all_other_historical_facet_records'].items():
 group,work=HISTORICAL_WORK[fid]
 PACKET['historical_facet_applications'].append(dict(facet_id=fid,full_historical_ref=ref,
  all_historical_variants_consulted=consult_pin,preserved_guards=all_guards[fid],
  substantive_attempt=attempt(group,work,'Historical full parent/facet residual and all original tests remain preserved; no retrospective closure.',VIEW['facet_records'][fid]['parents'])))
for request in CONTEXT['auxiliary_test_route_action_records']:
 row=VIEW['auxiliary_requests'][request];full=R.resolve(row.get('full_route',row.get('literal'))); group,work=AUX_WORK[request]
 remaining=full.get('completion',full.get('first_test','The full original route/test with all native/Floer/transition/choice operands remains pending.'))
 WATCH['auxiliary_watches'][request]=current(group,work,raw_watch('auxiliary',request),remaining)
 PACKET['auxiliary_attempts'].append(dict(request_id=request,parents=row['parents'],
  full_original_request_ref=row.get('full_route',row.get('literal')),
  registered_original_test=full.get('test',full.get('first_test')),preserved_guards=dict(original_guards=full.get('guards',[]),
     full_original_request=row.get('full_route',row.get('literal')),new_receiver_guards=GUARDS[group]),
  substantive_attempt=attempt(group,work,remaining,row['parents'])))
for request in CONTEXT['inherited_manual_source_action_records']:
 row=VIEW['inherited_manual_source_actions'][request];full=R.resolve(row['full_action'])
 work='Read the exact t145-work-5798 separated-base source claim: it is an orthogonal sum of minimal rank-one source complexes and its A2 superconnection dissipation. Derive the actual weighted recorder adjoint and density correction; the categorical D<0 assertion supplies no kinetic velocity, stationary weighted divergence, prescribed forcing or pressure/domain map. The work term and source min(mu,1) remain explicit.'
 remaining='An actual categorical-dissipation to weighted kinetic/form map, stationary-compatible prescribed force and initialized whole-domain native observer remain pending under376-rdic-smooth-core and object-jacobian-metric-gamma-rdic.'
 WATCH['manual_watches'][request]=current('forcing',work,raw_watch('manual-action',request),remaining)
 PACKET['manual_action_attempts'].append(dict(request_id=request,parents=row['parents'],
  full_original_action_ref=row['full_action'],original_registered_action=full['next_action'],
  preserved_guards=dict(original_action=row['full_action'],original_source=full['source_record'],
      new_receiver_guards=GUARDS['forcing']),
  substantive_attempt=attempt('forcing',work,remaining,row['parents'])))
watch_pin=write('actual-current-receiver-watch-v1.json',WATCH)
for field,key,ident in [('parent_attempts','parent_watches',lambda r:r['parent']),
 ('receiver_facet_applications','incidence_watches',lambda r:r['parent']+'::'+r['facet_id']),
 ('auxiliary_attempts','auxiliary_watches',lambda r:r['request_id']),
 ('manual_action_attempts','manual_watches',lambda r:r['request_id'])]:
 for row in PACKET[field]:
  name=ident(row); row['actual_current_watch']=watch_pin
  row['actual_current_watch_detail']=manifest_reference(watch_pin,'/'+key+'/'+name.replace('~','~0').replace('/','~1'),WATCH[key][name])
assert len(PACKET['parent_attempts'])==17 and len(PACKET['receiver_facet_applications'])==261
assert len(PACKET['auxiliary_attempts'])==10 and len(PACKET['manual_action_attempts'])==1
R.verify_document(PACKET)
coverage_pin=write('coverage-v1.json',PACKET)
from audit_coverage_v1 import audit
result=audit([str(HERE/'coverage-v1.json')],True)
# Global INCOMPLETE is expected until the other owners are integrated. Local
# completeness requires exactly the assigned primary receiver and request sets.
assert result['problems']==[],result['problems']
assert result['duplicated_primary_coverage']=={'parents':[],'receiver_incidences':[]}
assert result['observed_counts']['parents']==17 and result['observed_counts']['receiver_incidences']==261
result['clock_scoped_status']='PASS'
result['clock_expected_counts']={'parents':17,'receiver_incidences':261,'auxiliary':10,'manual_actions':1,'candidates':0}
result['full_Source293_separately_root_required']=True
write('coverage-check-v1.json',result)
print('PASS clock scoped:17parents261incidences10aux1manual;99historical+operative facets,',total_variants,'full variants; global audit remains INCOMPLETE for other owners')
