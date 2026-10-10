import json,pathlib,hashlib,datetime
P=pathlib.Path('campaign-code/theory369/geometry')
def pin(p):
    b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def proof(name):return pin(P/name)
feedback=json.loads((P/'complete-adapter-feedback-v1.json').read_text())
jetrows=[r for r in feedback['incidences']if any(z['family']=='algebraic_jet'for z in r['actual_new_receiver_probes'])]
jetadd=dict(schema='Theory369GeometryActualThetaJetFeedbackAddendum-v1',
 append_to=proof('complete-adapter-feedback-v1.json'),
 frozen_original_question_proposal=proof('questions-proposals-frozen-v1.json'),
 exact_source_before_construction=proof('selected-source-before-construction-v1.json'),
 actual_new_dependency=pin('campaign-code/theory369/integral-history/generic-full-jet-kernel-receipt-v1.json'),
 actual_probe=proof('theta-actual-full-jet-receipt-v1.json'),
 proof=proof('theta-actual-full-jet-adapter-v1.md'),
 incidences=[dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],
  original_remaining_tests=[z['original_specific_remaining_test_retained']for z in r['actual_new_receiver_probes']if z['family']=='algebraic_jet'],
  question='Does the actual normalized theta-square chart, including the correctly oriented PLUS modular base arrow, supply the complete jet transition?',
  proposal='Apply the general full-jet kernel to r=(wp(z-b)-e)/c and to its inverse with the actual lambda=1+tau base derivative.',
  probe='Exact Laurent-polynomial full F1/F2 substitutions, all lower terms, two-sided inverse jets, actual Weierstrass first-three derivatives and forward det(J)J matrix.',
  feedback='PASS on the declared smooth complex nonzero overlap. This supplies the local filtered jet constructor; the canonical theta section, preferred spin root, fixed metrics and original native/physical EML period receiver remain distinct operands.',
  producer_guard_signature={'declared_receiver':'normalized square-line ruled carrier',
   'coefficient_domain':'smooth complex elliptic curve with fixed normalization point',
   'nonzero_overlap':'E minus {p,b}, c nonzero, discriminant nonzero',
   'forward_base_map':'source E_tau_prime -> target E_tau, z=(1+tau)zeta',
   'full_lower_terms_retained':True,'original_native_EML_adapter':False},
  full_facet_closed=False,full_parent_closed=False)for r in jetrows],
 automatic_promotions=0,all_broader_parents_pending=True)
(P/'actual-theta-jet-feedback-addendum-v1.json').write_text(json.dumps(jetadd,indent=2)+'\n')

def candidate(cid,parents,claim,authority,proofnames,guards,falsifiers,residuals):
 return dict(candidate_id=cid,parent_commitments=parents,claim=claim,
  authority=authority,proof_pins=[proof(n)for n in proofnames],guards=guards,
  hostile_controls=falsifiers,remaining_operands=residuals,
  root_manual_adjudication_required=True,automatic_promotions=0,
  original_parent_completion_claimed=False)
c=[]
c.append(candidate('369-geometry-normalized-theta-square-full-Pic',
 ['compiler-global-retained-choice','retained-splitting-parallel-transfer','hermitian-integral-saturation'],
 'Actual normalized algebraic square-line and ruled-carrier isomorphisms with coherent composition preserve full Pic(E), Chow and filtered periods; canonical theta sections and preferred spin roots remain unequal.',
 'receiver-local written mathematics plus exact divisor/period controls',
 ['nielsen-square-spin-and-integral-fibre-proof-v2.md','exact-new-receiver-checks-v2.json'],
 ['E smooth over C','p,b distinct nonzero two-torsion marks','retained z0 avoids p,b','PLUS f:E_tau_prime->E_tau and inverse scalar direction','line-convention projectivization','metric must be explicitly transported'],
 ['canonical section zero divisors are 2[p] and 2[b]','preferred canonical roots differ by nonzero pullback P','fixed metrics are not inferred isometric'],
 ['arithmetic descent','brane/spin compatibility under actual normalized carrier maps','original native target maps']))
c.append(candidate('369-geometry-integral-Gamma2-full-fibre',
 ['poly-snc-integral-weight-comparison','poly-affine-period-compactification','affine-pochhammer-full-period-producer','retained-splitting-parallel-transfer','compiler-gale-higher-target-cycle-producer'],
 'The actual punctured square-line carrier has H2=Z^2 plus Z/2, rational weights 1/3/4; two explicit degree-one Nielsen lifts have equal rational graded actions but different integral H2 actions. Actual character centering needs 1/2 and kills a nonzero integral sign-cocycle class only after extending coefficients.',
 'receiver-local universal group/Gysin argument plus exact integral hostile controls',
 ['nielsen-square-spin-and-integral-fibre-proof-v2.md','exact-new-receiver-checks-v2.json'],
 ['U=(O_E(2p))^times with its actual two-section proper SNC compactification','orientation degree1 for lifts','PD pullback uses inverse H1 action','smooth gauge is not a holomorphic/algebraic global unit','complex chi(A)=-1, chi(B)=1'],
 ['H3(U) has rank1 rather than84','torsion action survives despite rational agreement','1/2 is not an integral coboundary gauge','theta Pic0 discrepancy differs from deck-sign torsion c1'],
 ['actual full original integral boundary cone map','native Fermat84/95 or EML period chain marking','higher Gale target correspondence']))
c.append(candidate('369-geometry-moment-spin-Maslov4-source-adapter',
 ['categorical-moment-floer-adapter','compiler-global-retained-choice'],
 'Actual compact Hamiltonian spin ruled Y satisfies the source moment-graph carrier premises. Its signed twisted inversion is antisymplectic with fixed graph and retraction; relative pi2=Z, positive Maslov generator4 and area/Maslov=1/(4pi h). Source b=0 remains source-scoped under its cited Floer foundations.',
 'receiver-local written topology and exact signed-form check; Floer consequence source-scoped',
 ['nielsen-square-spin-and-integral-fibre-proof-v2.md','exact-new-receiver-checks-v2.json'],
 ['h>=1 actual positive compact Kähler profile','closed connected spin Y','period-one Hamiltonian circle action','source Omega=-omega_can so actual X form is +omega_can-omega_Y+omega_Y','retained brane and product spin choices','source Floer foundations'],
 ['wrong cotangent sign fails antisymplectic check','twisted inversion fixes g rather than inverting circle','no Maslov2 relative class','carrier H3 rank2 cannot provide injective full84/95 comparison'],
 ['named categorical response object','disk/quilt products and continuation','Nielsen spin-torsor coherence','support descent/native functor']))
c.append(candidate('369-geometry-log-CY-Fano-negative-section-obstruction',
 ['compiler-multi-rees-degeneration'],
 'Although the actual two-section ruled compactification is logCY, its negative section forces (-K-Delta).C<0 for every effective klt Delta. It cannot satisfy the source logCY-Fano or boundary ample-support premises.',
 'receiver-local universal intersection proof with exact hostile samples',
 ['nielsen-square-spin-and-integral-fibre-proof-v2.md','exact-new-receiver-checks-v2.json'],
 ['S=P(O plus O(2p))','negative section C has C^2=-2','Delta effective klt with C coefficient a<1','cited theorem needs actual logCY-Fano and valuations'],
 ['(-K-Delta).C<=-2+2a<0','positive combination of both boundary sections has negative intersection with C'],
 ['different valid compactification','actual valuations and flat integral degeneration','oriented exceptional/full filtered target-cycle comparison']))
c.append(candidate('369-geometry-pure-primitive-CM11-four-kernel-cycle',
 ['compiler-cm-primitive-field-extension','hodge-kuga-satake-tensor','hodge-cubic329-producer-growth','hodge-cubic329-target-membership'],
 'Actual primitive CM field Q(zeta11), C11:y^2=x^11-1 and A11=Jac(C11) supply eleven graph divisors, four actual maps from C11^2 and four Poincare kernels. Their pushed integral CH2 cycle on (A11^dual)^4 has exactly190 of10000 ordered nonzero four-slot supports, all opposite-pair supported. This paired-support bound persists for the declared diagonal-CM Abel-Jacobi producer family.',
 'receiver-local written algebraic construction plus exact cyclotomic full support computation',
 ['primitive-CM11-divisor-support-proof-v1.md','exact-new-receiver-checks-v2.json'],
 ['smooth normalized projective genus5 curve and marked infinity','primitive CM type {1,2,3,4,5}','actual target dimension20 and codimension2','actual Poincare normalization','Fourier spectral split uses Q(zeta11) and 1/11','cup constants kappa_j retained nonzero, not a physical integer marking'],
 ['graph-image cycle would have codimension18 rather than2','all9810zero slots retained','entire output remains paired','no literal cubic329 or KS target map'],
 ['full Hodge-group identification and rational divisor generation on all powers','native full integral period marking','prescribed KS tensor and q(w,w)','actual target correspondence and residual outside marked V']))
c.append(candidate('369-geometry-genus10-rigidified-separating-Jacobian',
 ['compiler-genus2-jacobian-gluing'],
 'Actual separating-node union of two C11 curves with marked infinity and q=(1/3,-1/3) has unique stable multidegree(0,0). Rigidified universal Poincare lines glue to its actual proper fine compactified Jacobian A11 times A11, compatibly with base change; the node-exchange action changes the labelled chamber.',
 'receiver-local written gluing construction plus exact stability controls; general source lemma adapter',
 ['primitive-separating-gluing-proof-v1.md','exact-new-receiver-checks-v2.json'],
 ['actual labelled separating curve of genus10','retained node trivializations and chamber','simple stable rank-one sheaves','general separating-node lemma rather than genus2 CH theorem'],
 ['non-locally-free separating-node sheaf is nonsimple','genus2 rank6/15 theorem does not apply to dimension10 Jacobian','graph swap cannot silently quotient the stability labels'],
 ['original genus2 same-stack cycle pairings','cross-line native correspondence on original receiver','marked graph automorphism action on full cycles']))
c.append(candidate('369-geometry-literal-cubic329-modular-plane-seeds',
 ['cubic329-planes-away-directrix','hodge-cubic329-producer-growth','hodge-cubic329-target-membership'],
 'Fresh exact all-RREF inventory of F2/F3 rational three-planes in the literal cubic329 finds six/five contained planes; five/four are away from the marked directrix. Three outside-directrix F2 seeds lift to mod4, two F3 seeds to mod9; each remaining seed fails its exact first-order unramified lift.',
 'exact finite computation on pinned literal target equations',
 ['finite329-allplanes-receipt-v1.json','finite329-firstorder-lifting-receipt-v1.json'],
 ['literal theory329 cubic polynomial and marked directrix','all20RREF charts','exact homogeneous coefficient restriction','Fp-rational points only','Z/p^2 lifts within the declared RREF chart'],
 ['1395/F2 and33880/F3 candidates checked','two outside seeds fail over each prime','F3 directrix seed also fails mod9','finite point evaluations do not replace polynomial restrictions'],
 ['infinite Hensel tree and ramified extensions','actual characteristic-zero planes','geometric algebraic-closure inventory','marked cycle-class independence and target residual outside V']))
c.append(candidate('369-geometry-CM11-orbit-rank-and-arithmetic-Gamma',
 ['compiler-cm-primitive-field-extension','hodge-kuga-satake-tensor'],
 'Integer Galois orbit of the actual CM11 Hodge-circle signs has rank5. The source reflex-character route gives a pending full-Hodge-group test. Four polarization-equation arithmetic Euler-Gamma values reduce exactly by reflection to positive algebraic sine ratios in Q(zeta11), with the actual minus/plus curve quadratic twist retained.',
 'exact integer/cyclotomic computation plus source-scoped arithmetic specialization; broader Hodge-group/descent pending',
 ['CM11-circle-orbit-and-arithmetic-Gamma-source-v1.md','CM11-followup-exact-source-v1.json','exact-new-receiver-checks-v2.json'],
 ['actual CM11 type and all10Galois actions','positive real Euler-Gamma reflection branch','source J11:y^2=x^11+1 versus actual minus curve related over Q(i)','arithmetical Gamma function differs from spectral/RDIC Gamma channels'],
 ['rank5 alone is not a proof of full rational Hodge-group identification or Chow generation','Q(i) twist does not identify arithmetic monodromy fields','no spectral/RDIC channel transport inferred'],
 ['full reflex-character integer kernel and connected torus proof','explicit rational polarization/CM mixed-factor divisor basis','all-power opposite-pair generation','arithmetic monodromy-field twist descent','composite m15 exceptional tensor and Gamma-field route']))
c.append(candidate('369-geometry-actual-theta-full-jet-constructor',
 ['compiler-definable-algebraization','compiler-global-retained-choice'],
 'The actual normalized Weierstrass theta-square overlap supplies the complete filtered weight-five jet transition, including all lower terms, its exact two-sided inverse and the correctly oriented PLUS source-to-target modular base derivative.',
 'receiver-local written construction plus exact Laurent-polynomial kernel computation',
 ['theta-actual-full-jet-adapter-v1.md','theta-actual-full-jet-receipt-v1.json','actual-theta-jet-feedback-addendum-v1.json'],
 ['smooth complex elliptic curve','retained normalization point c nonzero','declared overlap excludes p,b','lambda=1+tau actual forward base arrow','generic kernel first-three derivative inputs supplied by actual wp equations','full local divisor-generator charts used globally'],
 ['omitting lower terms changes F1/F2','using exponential derivatives does not describe this map','section/spin and fixed-metric equality not implied'],
 ['original native EML/object-per-dimension coordinate receiver','physical period/choice marking','global response or Hodge-target functor']))

followups=[
 dict(id='369-frontier-cubic329-Hensel-trees',parents=['cubic329-planes-away-directrix','hodge-cubic329-producer-growth'],test='Continue all three explicit outside-directrix mod4 and both mod9 seeds through exact higher Hensel equations; preserve every obstruction and test ramified branches separately. Any characteristic-zero solution still needs marked class residual modulo V.',producer='finite329-firstorder-lifting-receipt-v1.json'),
 dict(id='369-frontier-theta-square-spin-brane-coherence',parents=['compiler-global-retained-choice','categorical-moment-floer-adapter','retained-splitting-parallel-transfer'],test='Compute the actual normalized carrier map on the retained spin torsor and transported Hermitian/connection choices; construct compatible brane morphisms and continuation under the PLUS Nielsen base map, without replacing canonical theta-section equality by rational equivalence.',producer='nielsen-square-spin-and-integral-fibre-proof-v2.md'),
 dict(id='369-frontier-original-full-integral-boundary-receiver',parents=['poly-snc-integral-weight-comparison','poly-affine-period-compactification','affine-pochhammer-full-period-producer'],test='Supply the actual original full84/95 coefficient-indexed boundary chain/cone comparison, including torsion, Tate shifts, invariant cycle and physical period choices; the new Gysin/Nielsen hostile must reject rational-only substitutes.',producer='nielsen-square-spin-and-integral-fibre-proof-v2.md'),
 dict(id='369-frontier-multi-Rees-valid-compactification',parents=['compiler-multi-rees-degeneration'],test='Find an actual different logCY-Fano receiver/compactification with ample boundary support and explicit valuations; produce the oriented common-open/crepant map and flat integral central fibre. Reusing the degree2 ruled negative-section carrier must fail the new exact guard.',producer='nielsen-square-spin-and-integral-fibre-proof-v2.md'),
 dict(id='369-frontier-CM11-full-Hodge-torus-divisors',parents=['compiler-cm-primitive-field-extension','hodge-kuga-satake-tensor'],test='Use the pinned source reflex-norm character description to compute and saturate the full integer CM11 kernel; prove the actual Hodge group equals the rank5 norm-one torus, construct rational CM-polarization and mixed-factor Poincare divisor generators, and only then test all-power Hodge tensor generation. Separate this from prescribed KS/cubic target maps.',producer='CM11-circle-orbit-and-arithmetic-Gamma-source-v1.md'),
 dict(id='369-frontier-arithmetic-Gamma-twist-and-composite15',parents=['compiler-cm-primitive-field-extension','hodge-kuga-satake-tensor','hodge-cubic329-producer-growth'],test='Resolve the source plus-curve versus actual minus-curve Q(i) twist at the arithmetic monodromy-field level. Independently compute the composite15 source reflex kernel/exceptional equations and actual cycle producers, preserving root/branch/field choices; inspect apparent CM-type cardinality in the source example before reuse.',producer='CM11-followup-exact-source-v1.json'),
 dict(id='369-frontier-full-jet-native-EML-object-adapter',parents=['compiler-definable-algebraization','compiler-global-retained-choice'],test='Construct the missing original native EML/object-per-dimension coordinate adapter from the actual full theta jet transition; retain all lower filtration terms, divisor generators, period variance and spin/section choices.',producer='theta-actual-full-jet-receipt-v1.json'),
 dict(id='369-frontier-genus10-marked-gluing-and-native-cycle-pairing',parents=['compiler-genus2-jacobian-gluing'],test='Use the actual genus10 rigidified gluing receiver to compute marked graph actions and cycle pairings while separately executing the original genus2 same-stack tests; chamber labels and full Picard data may not be quotiented away.',producer='primitive-separating-gluing-proof-v1.md'),
 dict(id='369-frontier-CM11-physical-marking-and-target-bridge',parents=['compiler-cm-primitive-field-extension','hodge-cubic329-producer-growth','hodge-cubic329-target-membership','hodge-kuga-satake-tensor'],test='Convert the declared source spectral cup constants and field/denominator11 controls into actual integer Betti/period markings when needed. Seek an actual target correspondence with full ordered tensor support; reject analogy or codimension18 graph-image substitution for the constructed codimension2 kernel cycle.',producer='primitive-CM11-divisor-support-proof-v1.md'),
 dict(id='369-frontier-integral-complex-centering-obstruction',parents=['compiler-gale-higher-target-cycle-producer','retained-splitting-parallel-transfer'],test='Classify when the actual centered source-character gauge descends over the declared coefficient ring and retains the chosen splitting; test the nonzero integral Z/2 cocycle class and build the missing stronger target/harmonic-Laurent correspondence rather than discarding it over C.',producer='nielsen-square-spin-and-integral-fibre-proof-v2.md')]
out=dict(schema='Theory369GeometryTypedAdvisoryCandidates-v1',status='FOR_ROOT_MANUAL_ADJUDICATION',
 timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline_commit=feedback['baseline_commit'],
 source_first_freeze=proof('questions-proposals-frozen-v1.json'),
 exact_source_pins=proof('selected-source-before-construction-v1.json'),
 full_coverage_feedback=proof('complete-adapter-feedback-v1.json'),
 new_jet_feedback_addendum=proof('actual-theta-jet-feedback-addendum-v1.json'),
 parent_count=16,parent_facet_count=269,unique_facet_count=77,
 historical_interpretation_occurrences_preserved=1087,accepted_source_actions_tested=12,
 candidates=c,accepted_pending_followup_leads=followups,all_broader_parents_pending=True,
 automatic_promotions=0,authoritative_mutations=0,Source_owners_opened=0,new_native_ports=0,
 mirror_mutations=0,formal_verifications=0)
(P/'advisory-candidates-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(candidates=len(c),persistent_followups=len(followups),full_jet_applications=len(jetrows),coverage_parent_facet_count=269,automatic_promotions=0),indent=2))
