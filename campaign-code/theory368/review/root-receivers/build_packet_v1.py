"""Lossless root-lane advisory coverage and receiver-specific changed inputs.

Only this child directory is written. No live Source, atlas, grammar, default,
ledger, historical source or Git writes occur. Mathematics is stated explicitly
below; canonical hashes preserve original questions, not their truth.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json,gzip,sys
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent; R=O.parents[3]
sys.path.insert(0,str(R/'campaign-code/theory368/scope-design'))
from common_v1 import Resolver,canonical,walk
def read(p):
    b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
def pin(p):
    p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,v):
    with (O/n).open('x') as f:json.dump(v,f,indent=2,sort_keys=True,ensure_ascii=False);f.write('\n')
V='campaign-code/theory368/scope-design/assignment-view-v1.json'
C='campaign-code/theory368/scope-design/root-context-v1.json'
view=read(V);ctx=read(C);res=Resolver(view['scopes'])
res.verify_references(ctx)
meta='campaign-code/theory368/scope-design/runs/metadata-arm-v1/receipt.json'
mr=read(meta); assert mr['status']=='PASS' and mr['completed_requests']==298
queries={x['request_id']:x for x in mr['requests']}

groups={
 'power':['root/actual-topological-power-Frobenius-proof-v1.md','root/actual-power-exact-receipt-v3.json','root/actual-power-authority-qualification-v1.json'],
 'Witt':['root/Witt-complete-projective-cones-v1.md','root/Witt-limit-transition-receipt-v1.json','root/nygaard-completion-source-adjudication-v1.json','root/nygaard-perfection-completion-238-268-v1.tex'],
 'cover':['root/literal-refined-cover-integral-transfer-proof-v1.md','root/literal-cover-transfer-receipt-v1.json','root/original-signed-local-system-cover-derived-proof-v2.md','root/original-twisted-cover-receipt-v2.json','root/original-twist-homology-variance-qualification-v1.json'],
 'moment':['root/affine-period-local-Hamiltonian-moment-proof-v1.md','root/local-moment-exact-receipt-v1.json','root/moment-source-adjudication-v1.json','root/moment-chart-actual-source-proposal-v1.json.gz'],
 'Q':['geometry/continuous-Q-full95-proof-v1.md','geometry/reconstruction-corrections-v1.md','geometry/science-components-v1.json'],
 'V':['geometry/affine-arrangement-integral-periods-proof-v1.md','geometry/reconstruction-corrections-v1.md'],
 'CM':['geometry/CM7-comparison-and-mixed-switch-proof-v1.md','geometry/reconstruction-corrections-v1.md'],
 'higher':['higher-history/advisory-proof-v1.md','higher-history/science-components-v1.json'],
 'clock':['clock-object/skeptical-reconstruction-proof-v1.md','clock-object/science-components-v3.json'],
 'runtime':['profile/runtime-result-v2.json','profile/phase-stats-v2.json','review/runtime-reuse/independent-review-v1.md','review/runtime-reuse/comparison-and-hostiles-receipt-v2.json'],
 'search':['scope-design/runs/metadata-arm-v1/receipt.json','root/constructor-selection-gate-v1.json','recurrent/readiness-evaluation-v1.json'],
 'local':['review/root-receivers/receiver-adaptor-pass-v1.md','review/root-receivers/independent-arithmetic-receipt-v1.json','review/root-receivers/independent-goals-v1.json']
}
group_guards={
 'power':['Original grid3 X has no attached C4; ordinary integral coefficients. Arithmetic Frobenius is only m=2^s in characteristic two; other m scalar grading is formal. Genuine cover and self-map differ.'],
 'Witt':['Actual supplied perfect projective W(k) receiver with perfect residue field, retained sigma twist and fixed finite r,s; actual reduction maps, not stabilized lengths. No solid or arbitrary geometric limit exchange.'],
 'cover':['Original signed local system has monodromy -1 on axis0; genuine grid6 degree16 cover and explicit gauge. Homology and cohomology have different integral torsion degrees; rho cup rho has trivial coefficients.'],
 'moment':['Actual open root/coordinate polydisk with positive radii, retained Kähler form and orientations; shared covectors at composition. No global action, closed-spin theorem, branes or Floer count inferred.'],
 'Q':['Actual retained roots, paths, whiskers, relative three-cell pinches and orientations. Strictness is on singular cochains; finite cellular cup hostile and chosen full-product extension obstruction remain.'],
 'V':['Literal Q-defined affine localization is nonproper; Betti normalization is complex. SOME minimal CW model is not chosen Q; positive-codimension ordinary Chow groups vanish.'],
 'CM':['Relative three-equation base specialization differs from absolute six-equation excess-rank-three Gysin. Mixed cycle has codimension3 on dimension10 and degree24 coefficient compositum; no pure K7 or cubic329 cast.'],
 'higher':['Actual tagged initialized recorder, physical time, full boxes and seam maps remain; bounded signature level needs length bound. Exact global dense84 certificates use full branch coverage, not LP status. Free enrichment kills Heisenberg center.'],
 'clock':['Actual weighted angular form, positive original clock, selected domains, retained fixed81 expectation and state are required; compression does not identify full heat, and open real/local charts do not satisfy compact Kähler/RCD hypotheses.'],
 'runtime':['Complete inherited content authorization, route transaction, runtime invariants and permanent poison retained. Isolated batch speed does not imply actual whole-owner speed; new-owner and full293 Source checks pending.'],
 'search':['Standalone actual metadata retrieval retains complete pools and source chronology; no theorem/native guard certificate, inferred operand, constructor execution or automatic promotion. ESS remains zero.'],
 'local':['Advisory independent receiver derivation only; finite arithmetic sentinels do not prove deeper analytic/geometric claims or close broader parents.']
}

# Explicit application of every operative facet, with the original receiver
# supplied separately and preserved intact. These are mathematical comparisons.
F={
 't361-coupled-central-polynomial-stokes':(['higher','Q'],'The new literal six/eight-chain apex coherence retains full target maps and signs, while the singular Q pullback gives a cochain map. Neither makes an original C4 or a general polynomial/group-ring Stokes comparison; the actual four-extension class -(a3-1)B_v survives augmentation.'),
 't361-heis-native-filtered-comparisons':(['higher','cover'],'The genuine signed original cover is an integral derived coefficient comparison, but its abelian pi1 cannot retain the Heisenberg center. Even the new F570 times Z3 receiver kills z under every ordinary Heis map, so a filtered comparison must change its operation/loop receiver rather than count ranks.'),
 't361-heis-original-hseries-pbw':(['higher'],'The new Q universal complex has graph differential g_a-1 and torus Koszul factors t_i-1; its pi3 is Z[G]^570. This is actual higher module data, not the Heisenberg PBW/H-series. The whole ordinary Heis-to-Q map obstruction rejects central faithfulness on that candidate.'),
 't361-source-filtered-localization-strictness':(['Witt','V'],'The supplied perfect projective cone now has a proved compatible Witt-length completion. The free integral residue sequence on V is a different filtration; neither coefficient completion nor a same-rank residue basis supplies strictness of a non-split original filtered/Rees comparison.'),
 't361-source-nonlinear-zero-basepoint':(['higher'],'The new actual composition I(I(x)) has asymptotic t/logt outside the existing rational atom field. Retaining new argument DAGs gives guarded first/second chain rules, while the source zero-basepoint syntax does not classify that enlarged operation receiver or identify smooth germs.'),
 't361-source-quadratic-exterior-integral-segment':(['cover','Q'],'The sign complex supplies an actual two-primary nonflat reduction control on X, and strict ordinary singular pullback exists on Q. A field exterior syzygy recipe still lacks an arbitrary integral right-module Schreyer producer; rho cup rho must change coefficient character.'),
 't361-source-stack-scaled-central-ray':(['cover','higher'],'A literal degree16 original-poly cover and signed deck transfer now realize finite-index chain data without degree inversion. This is abelian Z4 data; the new free enrichment still kills the Heisenberg commutator and supplies no property-T lattice or building ray.'),
 't361-source-stein-flat-test':(['clock'],'The newly reconstructed local/damped jump identity repairs the source finite-first-scale-moment mismatch on the actual infinite-mean clock. Expectation identities use declared test domains; flat pointwise tests and finite tables still do not supply a native score service or full selected inverse-weight bounds.'),
 't361-source-torsion-derived-cone':(['Witt','cover'],'The fixed projective reduction has both K_n and Q_n, with pro-zero versus stable transition maps; the signed original chain has a different degree-three Tor correction. These provide exact hostile controls against cohomology-before-derived-reduction, without identifying the two coefficient receivers.'),
 't362-faithful-filtered-heisenberg-forgets-pbw':(['higher','cover'],'The new enriched ordinary Q group still rejects a faithful Heisenberg central image, while the original signed cover adds only a character and derived torsion. A free-meridian word observer can retain ordered histories but cannot by itself replace the noncommuting PBW receiver.'),
 't362-prospective-query-operand-intent-feedback':(['search','moment','Witt'],'The original literal293 requests and five additional questions were probed before current constructor choices; fresh power, cover, moment and signature questions are separately frozen. Local moment and Witt constructions are useful actual partials, but metadata did not infer their missing operands or prove them.'),
 't363-regular-pbw-fox-filtration-receiver':(['higher'],'The new actual group-ring graph/Koszul complex exposes pi3(Q)=Z[G]^570 even though ordinary dQ=0. This distinguishes a native higher module from abelianized periods; no receiver-local PBW right-module order or arbitrary infinite Fox H-series has been constructed.'),
 't364-heisenberg-mapping-torus-three-cell':(['higher'],'Adding free meridians and an actual universal three-skeleton module strengthens the candidate topology but still kills every Heisenberg central commutator under ordinary maps. Literal six/eight singular fillers supply choice homotopies, not a faithful Heisenberg mapping-torus attachment in X.'),
 't364-native-graph-Heisenberg-higher-receiver':(['higher','Q'],'The actual Q carrier has a continuous all95 map and explicit nonzero four-extension sphere. Its free-times-abelian pi1 admits no faithful Heisenberg-center image. Native graph/higher comparison must retain a changed enriched operation receiver and its full boundary maps.'),
 't365-Heisenberg-central-killing-comparison-question':(['higher'],'The old central-killing obstruction extends from original Z4 to actual F570 times Z3: nontrivial free-group center image would force both generators into one cyclic centralizer, contradicting their commutator. This closes that candidate ordinary-map route only, not all enriched/derived comparisons.'),
 't365-closed-periodic-moment-Floer-question':(['moment','Q'],'Actual local Hamiltonian moment graphs now compose with shared covectors and have beta_v unit periods. They are open, and the explicit global rotation leaves V. Closed spin/brane/common-potential and actual quilt/continuation operands remain absent; ordinary singular DGA functoriality gives no quantum sphere square.'),
 't365-full-native-twisted-cohomology-question':(['cover','local'],'The original grid3 sign complex, literal grid6 signed transfer, homology and derived F2/F3 groups are now constructed. A power pullback changes its character for even m, and rho cup rho lands in ordinary coefficients. This one complete coefficient example is not an arbitrary twisted native building receiver.'),
 't365-hermitian-discriminant-gluing-question':(['V','CM','power'],'The actual arrangement has integral primitive95 periods yet zero positive-codimension ordinary Chow groups. The mixed CM six-slot cycle has a different grading and field; neither supplies the missing Hermitian numerical-to-Chow kernel or characteristic-zero cubic329 cycle. Topological powers are not that Frobenius map.'),
 't365-original-cubical-exterior-question':(['Q','cover','higher'],'Actual ordinary singular pullback on Q lifts the full95 cohomology shadow, but the chosen finite cubical cup remains non-strict and the full-product extension sphere is nonzero. Signed coefficients further require a character-indexed cup. No arbitrary integral exterior resolution or new original C4 follows.'),
 't365-original-native-coefficient-twist-question':(['cover','local'],'The requested original carrier now has literal rho seam coefficients, exact signed P/T maps and independent mod2/mod3 reductions. This changes the missing-example operand while retaining arbitrary coefficient families, local-system morphisms and native filtered/building implementation as broader debt.'),
 't365-prime-to-characteristic-Milnor-observer-question':(['power','Q','V'],'Actual doubling cannot intertwine any injective degree-preserving characteristic-two Milnor embedding because beta_1(f2 B0)=1 differs from scalar8. Q gives a faithful topological receiver and V integral periods, but their additive observers and CH vanishing do not supply prime-to-p Galois/crystalline maps.'),
 't366-actual-derived-P1-cone-Rees-strictness':(['Witt'],'For fixed r,s on the actual projective receiver, all coefficient lengths are now connected by actual reduction, pro-zero kernels and stable quotients. This completes that coefficient tower without claiming non-split Rees strictness or a varying geometric/solid tensor limit.'),
 't366-actual-inseparable-degree4-graded-Milnor':(['power','Q'],'The scalar Milnor Frobenius comparison now fails on an actual original topological map, independently of marking. Degree>=4 truncation remains mandatory, and the full Q product has actual cup and universal-cover extension obstructions. No field reconstruction or untruncated cast follows.'),
 't366-closed-moment-global-product':(['moment'],'Each actual local root chart has a signed Lagrangian action graph with literal unit/composition. Distinct chart Kähler forms and the global-action hostile prevent declaring a single global product. A Floer Kunneth or A-infinity product still needs branes, regular counts and a common potential.'),
 't366-moment-relative-Maslov-common-potential':(['moment'],'The supplied compact local angular torus is genuinely Lagrangian and has exact root periods. Its local form, radius and orientation are retained operands. No global relative Maslov/spin extension, brane grading, common disk potential or closed source hypothesis is supplied.'),
 't366-native-exterior-periodic-Tor81':(['cover'],'The actual signed original chain gives top homology Z81 and derived F2 rank84 with three Tor(H2,F2) classes. Integral cohomology instead has three top Z/2 classes. Matching F3 rank81 never identifies a periodic Tor81 receiver without its actual coefficient chain map.'),
 't366-positive-dimensional-first-cut-Nygaard':(['Witt'],'The actual positive-dimensional projective complex now survives coefficient completion with its precise derived transition maps and D^i pullbacks. Perfection and fixed cuts are inputs; arbitrary native filtered prismatic and infinite/solid towers remain missing.'),
 't366-wrap2-mod3-finite-index-sign':(['cover','local'],'The literal integer sign character specializes to wrap2 over F3, with all original matrices and actual degree16 transfer. Its mod2 derived ranks differ, and even power pullback makes the character trivial. These exact typed maps strengthen the former rank comparison without enabling division by16 or a building cast.'),
 't367-Milnor-graded-Frobenius-crystalline-contrast':(['power','Witt'],'The new actual f2 action is non-scalar on eighty top boundary classes, while characteristic-two Milnor Frobenius is scalar8. The projective crystalline sector D^i acts on another actual geometric carrier. This gives an explicit naturality obstruction and leaves a changed comparison map, not a degree-label identification, as the frontier.'),
 't367-all-ordinary-moment-maps-lose80':(['Q','moment','V'],'The new continuous Q->X and actual local root tori retain all eighty top classes on richer receivers, so the program has concrete alternatives to ordinary S1xS2 maps. They respect the old universal loss bound; CH(V)=0 and missing global Floer maps prevent claiming a standing categorical/Hodge response.'),
 't367-central-Laurent-derived-nonformality':(['higher','cover'],'New free-meridian higher group data still forces an ordinary Heis map to kill its center. Signed finite-index data changes coefficients, not the nonformality of the old derived augmentation. The candidate enriched/derived central-preserving adapter remains a genuinely changed receiver question.'),
 't367-central-torus-index2-span':(['cover'],'The genuine original-poly index16 cover now has full cellwise integral P/T maps and retained sign gauge, beyond the auxiliary central index2 span. It supplies a finite-index correspondence on Z4 with no integral splitting; property-T/ICC lattice, cocycles and building/boundary arrows stay separate.'),
 't367-faithful-receiver-ring-return-and-equivariant-normalization':(['Q','power','cover'],'Continuous all95 singular pullback now exists and admits a retained additive evaluation observer. No ring return or root/deck equivariance is supplied. Actual power matrices and cover H1 non-splitting reject a scalar grading or normalized integral transfer shortcut.'),
 't367-full95-integral-truncated-Milnor-adapter':(['Q','V','power'],'The full95 finite shadow now has a continuous Q producer and strict singular-cochain pullback, and V has actual primitive integral log periods. Actual doubling naturality is disproved for any faithful graded characteristic-two Milnor embedding. Chow and original native cochain/field adapters remain distinct.'),
 't367-full95-mod2-rational-dlog-Cartier-receiver':(['power','Witt'],'The new topological power test makes the ordinary-Frobenius versus Cartier distinction operational: field Frobenius multiplies integral Milnor symbols but kills positive differential forms, whereas Cartier fixes log forms. Fixed-cut Witt completion has an actual semilinear geometric receiver, but no named map from this imperfect field or mod2 dlog complex.'),
 't367-full95-punctured-torus-three-skeleton-pinch-hypothesis':(['Q','higher'],'The missing actual continuous marked Q map and singular-cochain producer are supplied with relative pinches, full attaching boundaries and whiskers. Its chosen universal four-cell extension has nonzero -(a3-1)B_v, so successful three-skeleton construction cannot close full-product/native/algebraic or arbitrary higher coherence obligations.'),
 't367-history-family-visibility-to-useful-action':(['search','moment','Witt'],'The complete actual metadata portfolio exposes ecf-polygon and fresh geometric/Witt proposals before choices. Receiver-local reconstruction now yields actual local moment and completion partials, while original source chronology is retained. These reviewed applications are advisory labels, not independent training samples or held-out discovery success.'),
 't367-integral-unit-sign-derived-Tor':(['cover','local'],'The original sign receiver is now constructed cellwise and compared through the actual refined cover. Correct variance puts top Tor in derived homology and integral torsion in top cohomology; even powers change character. A nonflat derived comparison on an arbitrary native group/building still requires its producer.'),
 't367-marked-moment-lost-fibres-oriented-span':(['moment','Q'],'Actual local angular tori detect beta classes and Q singular pullback retains all95. Neither replaces the ordinary moment complement fibre or supplies its categorical response. The ninety-one retained choices and brane/common-potential data must be carried through a separately supplied adapter.'),
 't367-native-moment-receiver-composition':(['moment','Q'],'The new root graph supplies actual source/action/unit/composition with correct -Omega-omega+omega signs and common covectors. Singular pullback can compose ordinarily, but no native response constructor, Floer polygon count or retention of every ordinary complement is inferred.'),
 't367-native-nygaard-receiver-composition':(['Witt'],'The arithmetic cone now connects to the actual projective coefficient tower by free derived reduction and functorial D^i maps. Actual pro-zero transitions replace a fake length-only limit. Native non-split filtered comparisons remain absent; the existing finite arithmetic budget cannot silently represent an infinite tower.'),
 't367-projective-all-finite-higher-Nygaard':(['Witt'],'At every fixed finite r,s the supplied all-sector perfect projective cone is reconstructed from its actual Witt reductions. Its nonzero finite kernels vanish in the complete limit through multiplication-p transitions. Varying cuts, non-split geometric filtration and solid/perfectoid comparisons remain unproved.'),
 't367-residual-history-and-contract-display-binding':(['search'],'Actual family-cap4 retains top1 and all pool records, but literal residual copies still occupy distinct displayed groups in several parent queries. This concrete visibility defect remains despite useful moment/filtration actions. A reviewed exact residual/contract family map, actual held-out usefulness and native guard preservation are still needed.'),
 't367-verifier-work-reuse-and-resource-bounded-search':(['runtime','search'],'The measured old full queries and independent exact batch equivalence justify a lexical route-plan reuse candidate that observes fresh metadata and retains complete SHA transactions. The observed batch factor is scoped; root new-owner full-query results, complete source portfolio and actual row/posting/POLICY/callable permanent-poison controls remain required.')
}
assert set(F)==set(ctx['operative_facet_records'])

P={
 'categorical-moment-floer-adapter':(['moment','Q','V','higher'],'Apply actual beta-period Lagrangian tori and action graphs, their signed common-covector composition, and continuous all95 Q pullback. Open-chart/global-action/ordinary-Chow hostiles prevent a categorical promotion. The nonzero chosen Q4 extension and retained complement fibres remain visible.','Actual branes, relative Maslov/spin/local systems, Novikov coefficients, common potential, regular disk/quilt counts, continuation/descent and the named response adapter on a declared global carrier.'),
 'discrete-lie-boundary-building':(['cover','higher','local'],'Constructively apply actual original sign cohomology, grid6 degree16 signed chain transfer and derived reductions; then test free enriched pi1 and the new power-character variance. This is real finite-index data with integral torsion, yet no faithful Heis-center image or property-T building follows.','An actual property-T/ICC arithmetic lattice, its explicit subgroup indices/cocycles, native coefficient morphisms and equivariant boundary/building arrows.'),
 'prismatic-filtered-native-receiver':(['Witt','cover'],'Apply actual perfect projective fixed-cut cones to the entire compatible coefficient tower, retaining pro-zero finite kernels, stable quotients and sigma-twisted D^i maps. Use original signed nonflat reduction as a hostile to rank-only transport.','An actual non-split original filtered prismatic/Rees producer and functorial comparison; a compatible geometric perfectoid/solid tower with controlled tensor-limit bridge if that broader receiver is claimed.'),
 't356-source-filtration':(['higher','Q','power','Witt','cover'],'Apply new universal group-ring pi3(Q), strict singular pullback, exact all-three dense84 modular radii, actual signed original transfer and fixed-cut Witt completion. These separate receivers expose higher extension, central-killing and coefficient-limit guards; no field-only Schreyer promotion or native original higher algebra follows.','General integral right-module exterior/Schreyer and infinite H-series comparison, original native cochain/filtered operation maps, faithful noncommuting/derived producer and non-split prismatic comparison.'),
 't356-source-inseparable':(['power','Q','V','Witt','cover'],'Apply the actual f2 beta period as an independent obstruction to every faithful graded characteristic-two Milnor/Frobenius square. Actual Q and V retain all95; signed powers have parity-dependent coefficient carriers. Fixed-cut projective crystalline maps do not identify that arithmetic field receiver.','A newly typed named field/topological/crystalline comparison preserving imperfect-field, Cartier, actual grading and local-system guards; Galois/prime-to-p observer maps and actual higher Chow/Hodge carriers where claimed.'),
 'search-prospective-cross-lineage':(['search','runtime','higher','clock','moment','Witt'],'Compare complete original literal requests and separately frozen fresh questions against actual prospective metadata pools, manually applying moment, fixed-Witt, signature, EML composition and dense Work2 results. Retain residual-crowding failures, zero checker budgets and exact chronology. Evaluate measured guarded runtime reuse without a full-query speed claim.','Root actual new-owner/native hostiles, all293 full Source requests, post-publication current watches, reviewed residual/contract display binding, temporal and whole-lineage usefulness/abstention evaluation with independent labels and ESS accounting.')
}
assert set(P)==set(ctx['primary_parents'])

candidate_work={
 't361-actual-nodal-conic-cover':(['CM','V'],'The CM7 relative diagonal slice and arrangement genericity are actual new geometric inputs, but neither identifies Y=Bl_L X or the seven rank-one conic charts/Fano normalization. Absolute specialization has excess rank3, so a diagonal slice cannot silently stand for the conic global bundle.','Literal global conic bundle transition functions, normalized Fano cover, seven scheme-theoretic node maps and actual target field/branch choices.'),
 't361-conic-fold-gluing-and-current-search':(['higher','CM','search'],'Time-enriched signatures retain initialized ordered recorder histories, and the CM7 common-slice comparisons retain loops. Neither produces the conic seven-node scheme gluing graph or a faithful conic/fold adapter. The actual current conic candidate question was queried with its full guarded context.','Actual seven-node conic gluing data, nonabelian/groupoid versus anti-part/norm-kernel comparison and a typed native initialized-history adapter.'),
 't361-conic-incidence-compact-three-local':(['CM','cover','V'],'The actual mixed CM cycle is codimension3 on a tenfold, the transfer has index16 on a different cubical receiver, and V has unit integral periods but CH-positive zero. None supplies the old compact conic middle-incidence matrix or removes its 3-primary index243.','Actual incidence push/pull, Tate twist/orientation, Nagel--Saito receiver hypotheses, marked Z_(3) matrices and explicit missing mod3 direction.'),
 't361-conic-marked-affine-comparison':(['V','Q','higher'],'The actual new V periods and continuous Q singular map supply strong marked receivers, but V is not the fixed Fermat open and chosen Q is not the source theorem chosen minimal model. New full-map singular prisms do not correct compact cylinders crossing the old divisor D.','Same-open affine boundary correction, actual compact/conic cylinder map, preserved native84/MHS/integral markings and old nonsplit Z9 plus Z3^4 extension.'),
 't361-conic-normalized-quotient-field-guards':(['CM','higher'],'The mixed K4K7 tensor has compositum degree24 and explicit grading; it is not the conic S order3 quotient field or a genus/rank identification. Whole-history signatures retain marks but give no anti-sigma polarization map or removal of a 3-denominator.','Explicit quotient maps, anti-sigma action, kernels/polarizations, coefficient4 and Q/K/cubic-extension field data on the original conic carrier.')
}

A={
 'new-route.directed-moment-poly-pinch':(['moment','Q','V'],'The new all95 Q producer and local beta-period moment tori supply richer alternatives while the old S1xS2 map keeps exact lost ranks3/5/83 and no ring section. Their strict singular map does not implement the old finite cellular g or its full compiler/fold response.','Full original route: named cellular g, complete marked complement fibres, actual response correspondence/Floer operands and native fold/recorder dispatch.'),
 'new-route.history-family-ranking':(['search','runtime'],'The unchanged original293 requests retain raw and family cap4 with complete pools. Parent categorical retrieval exposes ecf-polygon but prismatic/search residuals remain crowded. The new metadata route-plan candidate addresses verifier cost, not mathematical equivalence or display-family completeness.','Reviewed exact residual/contract grouping plus root full Source/hostile/held-out useful-action comparison at equal checker budgets.'),
 'old-route.t365-closed-moment-relative-Maslov-route':(['moment'],'The actual local product torus and signed action/unit/composition supply geometric inputs; its open chart fails the closed connected spin hypothesis. Distinct retained Kähler forms do not produce a global HF product or common potential.','Actual closed/global carrier, spin/Maslov branes, HF Kunneth, quilts/continuation and original response maps.'),
 'old-route.t365-wrap2-mod3-local-system-route':(['cover','higher','local'],'The original integer sign chain and degree16 signed cover now give actual integral-derived maps, with complete derived F2/F3 variance. Free enriched Q still kills Heis center and even powers change rho, so rank agreement cannot replace a coefficient-preserving group/building comparison.','Faithful enriched/derived ordered group or building producer, original coefficient actions and full boundary maps.'),
 'prym-test.P1':(['CM','V'],'Actual CM7 relative graph comparisons and flatwise-transverse V do not identify the original smooth projective conic blowup, bundle transition functions or seven rank-one fibre charts. Nonproper arrangement geometry and diagonal slices fail this specific carrier test.','Original Y=Bl_L X global conic rank3 projective-bundle data and seven smooth charts.'),
 'prym-test.P2':(['CM','higher'],'The unit-slice CM7 diagonal has multiplicity1 only in the relative product; the absolute specialization has excess rank3. Recorder tags retain discrete seams, but are not a normalization of the conic Fano scheme, so seven-node branches and x²/y² local maps remain unverified.','Actual normalized T,T,S schemes, seven glued nodes, retained involution orientation and cover field.'),
 'prym-test.P3':(['CM','V'],'The mixed six-slot cycle carries codimension3 and rational coefficient extraction on a fixed complex carrier. It supplies no three conic incidence correspondences or blowdown to literal I_j in X. V log tori cannot count line-cone families twice or define the missing proper pushforward.','Actual three incidence cycles, blowdown, source/target variance, Tate twist, complex orientation and transpose signs.'),
 'prym-test.P4':(['cover','CM'],'A genuine degree16 cubical transfer proves chain identities but has no map to conic middle H3. A CM7 diagonal unit slice does not give the Nagel--Saito global operator. Neither proves the requested Z_(3) surjection or excludes hidden3 denominators there.','Verified Nagel--Saito hypotheses and exact middle operator with independent free-Betti Z_(3) matrix comparison.'),
 'prym-test.P5':(['V','CM'],'The new primitive95 matrix is on V and the mixed tensor has another field/grading. There is no literal incidence vector in the compact conic lattice, so determinant1 cannot alter index243, identify a missing mod3 direction or the conic two-primary index.','Actual current compact incidence matrix for ten/thirty cones, marked missing mod3 direction and integral2-primary index.'),
 'prym-test.P6':(['V','Q','higher'],'The new V local residue tori and Q relative sphere/prism maps have full marked boundaries on their own carriers. They do not supply a cylinder correction on the old exact affine Fermat divisor D. Compact generation would still leave the original nonsplit integral extension untouched.','Actual same-open compact-cylinder boundary corrections and preserved native/MHS/integral Z9 plus Z3^4 extension.'),
 'prym-test.P7':(['CM'],'The degree24 K4K7 compositum and six-slot coefficient components cannot identify the original conic S order3 quotient or remove a3 denominator. Explicit anti-sigma maps, norm kernels and polarization data are still absent on that carrier.','Literal S quotient maps, anti-sigma action, kernels, polarizations, coefficient4 and Q/K/cubic-extension field guards.'),
 'prym-test.P8':(['higher','Q'],'Time-enriched moments recover complete bounded ordered histories with retained initialization/tails, and actual Q exposes nonabelian pi1 and pi3. These distinguish H1 from full groupoid information but do not reconstruct the conic seven-node incidence graph or finite norm-kernel.','Full conic seven-node graph and finite scheme gluing, typed groupoid/anti-part/norm-kernel transfer to initialized fold receiver.'),
 'prym-test.P9':(['search','CM'],'The literal prospective P9 current metadata pool is frozen with all original context, and CM7 new target grading is checked receiver-locally. This remains visibility plus manual type rejection, not a normalized conic-incidence construction or automatic native projector.','Root full Source/native guards and actual normalized-incidence/3-local operator maps on the original carrier.'),
 'ranking-test.current-mechanism-diversity-test':(['search','moment','Witt'],'Exact cap4 retrieval now exposes ecf-polygon and actual filtration leads in some literal parents, while others remain residual-crowded. Local moment and fixed-Witt partials are reviewed independently. Companion receipt volume is not independent construction diversity or a held-out success score.','Actual updated backend whole-lineage/temporal held-out usefulness and hostile abstention at fixed checker budget.'),
 'ranking-test.history-family-cap-test':(['search'],'Only exact registered-question ids are grouped; full historical guards remain visible and top1 is retained. The actual prismatic/search displays reveal residual aliases are not yet bound as one reviewed family. No semantically changed receiver is collapsed by a textual stem.','Reviewed exact residual/contract family mapping with complete provenance and bounded actual updated-backend tests.'),
 'ranking-test.source-and-guard-nonpromotion-test':(['search','runtime'],'The standalone arm records zero Source/native/constructor calls and no operand inference. Independent receiver proof and runtime batch review are separate authority packets; neither promotes a metadata group. Actual owner-wide mutation/native guards still need root execution.','Root actual row/posting/POLICY/callable tamper rejection, unchanged registry/contracts and full Source/native checks.'),
 'topology-test.Floer-response-and-quantum-guard':(['moment','Q'],'Actual local beta-period moment tori and strict ordinary singular pullback add geometric inputs. The open charts fail the closed source theorem, and no Novikov potential, quantum sphere square or quilt count appears. Rank4 agreement remains insufficient.','Actual branes, spin/local systems, Novikov/gradings, regular product/continuation/quilt counts and categorical response.'),
 'topology-test.directed-family-producer-span':(['Q','moment'],'The richer actual Q and local beta tori retain the eighty spherical classes while all ordinary X->S1xS2 producers retain the old universal rank4 ceiling. This is an actual separation of receiver capability, not a counterexample to the ordinary family bound.','Implement retained full ordinary-family span/complement data in the named compiler and construct its response adapter.'),
 'topology-test.genuine-span-correspondence-response':(['cover','moment','Q'],'The genuine refined cover now supplies integral variance-correct P/T, and the local moment graph gives an actual oriented Lagrangian action correspondence. Neither is an inverse to the ordinary S1xS2 producer or a Floer response retaining all lost choices.','Specific two-arrow oriented response span, shifts/coefficients, actual spherical pairing and full lost-choice categorical adapter.'),
 'topology-test.lost-class-choice-fibre':(['Q','cover'],'All95 are detected by actual Q singular pullback, but this does not replace the original g homology kernels3/5/83 or their complete complement fibre. The genuine cover is H1-nonsplit integrally, providing another concrete hostile to pretending a retained observer is an inverse.','Named original g full primitive B basis, all lost cups/attachments and entire module-complement choice fibre in compiler dispatch.'),
 'topology-test.marked-native-cellular-g':(['Q','moment'],'A compatible continuous all95 Q map and strict singular pullback now exist on another carrier. The particular finite cellular cup retains its nonclosed-cochain defect, so those cannot be relabelled the requested addressed finite g matrices with strict cup compatibility.','Actual addressed original g integer matrices, chosen homotopy/subdivision and receiver-local finite cup checks.'),
 'topology-test.module-versus-ring-splittings':(['Q','cover'],'The primitive95 evaluation is a retained additive observer. Actual full-product cups and extension sphere, the old sphere product defect and cover H1 non-splitting all reject a ring/topological inverse. Whole parallel/complement fibres must remain stored as choices.','Typed complete original module splitting fibre with multiplication defect and explicit parallel-choice transport.'),
 'topology-test.retained-fold-compiler-data':(['higher','Q','moment'],'The initialized time-enriched observer and whole-box singular prisms retain actual tails/tags/seams, while Q pinches and moment charts retain their own choices. No original-address cubical projection or composed native fold/response map joins these different carriers.','Actual native original-address compiler/fold/recorder adapter preserving full tails/history and all complement fibres.')
}
assert set(A)==set(ctx['auxiliary_test_route_action_records'])

variant_records={}
for fid,x in list(ctx['operative_facet_records'].items())+list(ctx['all_other_historical_facet_records'].items()):
    ref=x['all_full_historical_variants'] if 'all_full_historical_variants' in x else x
    record=res.resolve(ref)
    refs=[z['full_record'] for z in record['variants']]
    for z in refs:res.resolve(z)
    variant_records[fid]=dict(full_facet_record=ref,all_full_variant_refs=refs,variant_count=len(refs))
for ref in ctx['parent_records'].values():
    p=res.resolve(ref);res.resolve(p['full_parent']);res.verify_references(p)
for ref in ctx['pending_candidate_records'].values():
    x=res.resolve(ref)
    for z in x['variants']:res.resolve(z['full_record'])
for ref in ctx['auxiliary_test_route_action_records'].values():res.verify_references(res.resolve(ref))
for ref in ctx['inherited_manual_source_action_records'].values():res.verify_references(res.resolve(ref))

def evidence(gs):
    paths=[p for g in dict.fromkeys(gs+['local']) for p in groups[g]]
    return [pin('campaign-code/theory368/'+p) for p in dict.fromkeys(paths)]
def watch(req):
    q=queries[req];p=q['raw'];res.verify_pin(p);d=read(p['path'])
    assert d['status']=='PASS' and d['standalone_metadata_only'] and not d['full_Source_called']
    assert d['frozen_request']['request_id']==req
    return p,dict(request_id=req,eligible_pool_count=q['eligible_pool_count'],raw_cap4_ids=q['raw_cap4_ids'],family_cap4_ids=q['family_cap4_ids'],top1_preserved=q['top1_preserved'],authority='Standalone prospective metadata watch only; full Source and later post-publication watch remain root obligations.')
def attempt(gs,work,remaining,parents,request):
    p,w=watch(request)
    ev=evidence(gs)+[p]
    return dict(preserved_guards=[z for g in dict.fromkeys(gs+['local']) for z in group_guards[g]],
        actual_current_watch=p,current_watch_qualification=w,
        parent_closed=False,full_parent_closed=False,
        substantive_attempt=dict(kind='source-mechanism' if gs==['search'] else 'construction',
            receiver_local_work=work,evidence=ev,
            authority='Fresh independently reconstructed written receiver application with qualified bounded computational and source inputs; advisory until main-root adjudication.',
            atlas_disposition='guarded-candidate',remaining_operand=remaining,
            reopening_conditions=['A registered watched producer supplies the literal missing receiver operand, changes the coefficient/variance guard, or supplies a new same-carrier comparison.',remaining],
            blocked=False,exact_missing_input=remaining,registered_producer_commitment_ids=parents,
            changes=dict(lines=list(dict.fromkeys(gs)),inputs=[x['path'] for x in ev],commitment_ids=parents)))

packet=dict(schema='Theory368OwnerReceiverCoverage-v1',owner='root',automatic_promotions=0,
    main_root_mathematical_adjudication_pending=True,advisory_only=True,
    campaign_executed_by_this_packet=False,complete_assignment=pin(V),root_context=pin(C),
    parent_attempts=[],receiver_facet_applications=[],candidate_attempts=[],auxiliary_attempts=[],manual_action_attempts=[])
for cid in ctx['primary_parents']:
    p=view['parents'][cid];gs,work,remaining=P[cid]
    row=attempt(gs,work,remaining,[cid],'parent.'+cid)
    row.update(parent=cid,full_original_parent_ref=p['full_parent'],original_question=p['question'],completion_test=p['completion_test'],full_original_parent_record=ctx['parent_records'][cid],all_parent_fields_proofs_guards_preserved=True)
    packet['parent_attempts'].append(row)
for fid,x in ctx['operative_facet_records'].items():
    gs,work=F[fid]
    for y in x['owner_receiver_interpretations']:
        cid=y['parent'];old=res.resolve(y['full_interpretation']);remaining=old.get('current_remaining_operand') or P[cid][2]
        worklocal='On '+cid+': '+work+' Broader receiver obligation remains: '+P[cid][2]
        row=attempt(gs,worklocal,remaining,[cid],'facet.'+fid)
        row.update(parent=cid,facet_id=fid,full_original_interpretation_ref=y['full_interpretation'],
            all_historical_variants_consulted=variant_records[fid],full_current_receiver_operand_preserved=old.get('current_remaining_operand'),
            original_full_interpretation_and_guards_retained=True)
        packet['receiver_facet_applications'].append(row)
for fid,ref in ctx['pending_candidate_records'].items():
    d=res.resolve(ref);gs,work,missing=candidate_work[fid]
    row=attempt(gs,work,missing,d['parents'],'candidate.'+fid)
    row.update(facet_id=fid,full_original_candidate_ref=ref,all_historical_variants_consulted=[z['full_record'] for z in d['variants']],all_literal_P1_P9_tests_preserved=True)
    packet['candidate_attempts'].append(row)
for ident,ref in ctx['auxiliary_test_route_action_records'].items():
    d=res.resolve(ref);gs,work,missing=A[ident]
    row=attempt(gs,work,missing,d['parents'],ident)
    row.update(request_id=ident,full_original_request_ref=ref)
    if 'literal' in d:row['literal_full_original_test']=res.resolve(d['literal'])
    if 'literal_segment' in d:
        text=res.resolve(d['literal_text_carrier']);segment=d['literal_segment']
        row['literal_full_original_test']=text[segment['start']:segment['end']+1]
        assert sha256(canonical(row['literal_full_original_test'])).hexdigest()==segment['canonical_sha256']
    packet['auxiliary_attempts'].append(row)
for ident,ref in ctx['inherited_manual_source_action_records'].items():
    d=res.resolve(ref);action=res.resolve(d['full_action'])
    row=attempt(['moment','Q','search'],
        'The manually accepted ecf-polygon gradient-tree/Floer-polygon lead now has actual positive local angular torus, signed action graph and shared-covector composition inputs. Its branes/common potential and counts remain unsupplied; the source closed-spin carrier guard fails on the open chart. The full earlier action and every source authority boundary remain intact.',
        'Actual branes, Novikov/local-system/spin data, common-potential polygon counts, regularity, continuation/quilt and named response comparison on a declared global carrier.',d['parents'],'manual-source-action.'+ident)
    row.update(request_id=ident,full_original_action_record_ref=ref,full_original_action_ref=d['full_action'],original_next_action=res.resolve(d['next_action']),first_origin_claimed=False)
    packet['manual_action_attempts'].append(row)
assert len(packet['parent_attempts'])==6 and len(packet['receiver_facet_applications'])==60
assert len(packet['candidate_attempts'])==5 and len(packet['auxiliary_attempts'])==23 and len(packet['manual_action_attempts'])==1
save('coverage-v1.json',packet)
save('consulted-references-v1.json',dict(schema='Theory368RootReceiverFullReferenceConsultation-v1',automatic_promotions=0,
    full_assignment=pin(V),full_context=pin(C),checked_pin_count=len(res.checked_pins),checked_canonical_reference_count=len(res.checked_refs),
    touching_historical_facet_ids=len(variant_records),touching_full_variants=sum(x['variant_count'] for x in variant_records.values()),
    historical_variants=variant_records,all_original_questions_guards_sources_alternates_and_tests_preserved=True,
    authority='Verified full canonical record access; mathematical applications are separately explicit in coverage and receiver-adaptor-pass.'))

# Local checker invokes the canonical checker for each row, then independently
# enforces this owner's complete expected set. Missing other owners is expected.
from audit_coverage_v1 import required_attempt
problems=[]
for field in ['parent_attempts','receiver_facet_applications','candidate_attempts','auxiliary_attempts','manual_action_attempts']:
    for i,row in enumerate(packet[field]):required_attempt(row,field+'/'+str(i),res,problems,True)
assert not problems,problems
observed={(x['parent'],x['facet_id']) for x in packet['receiver_facet_applications']}
expected={(y['parent'],fid) for fid,x in ctx['operative_facet_records'].items() for y in x['owner_receiver_interpretations']}
assert observed==expected and len(observed)==60
assert {x['parent'] for x in packet['parent_attempts']}==set(ctx['primary_parents'])
assert {x['facet_id'] for x in packet['candidate_attempts']}==set(ctx['pending_candidate_records'])
assert {x['request_id'] for x in packet['auxiliary_attempts']}==set(ctx['auxiliary_test_route_action_records'])
assert {x['request_id'] for x in packet['manual_action_attempts']}==set(ctx['inherited_manual_source_action_records'])
save('scoped-coverage-audit-v1.json',dict(schema='Theory368RootReceiverScopedCoverage-v1',status='PASS',automatic_promotions=0,
    packet=pin(O/'coverage-v1.json'),consultation=pin(O/'consulted-references-v1.json'),
    counts=dict(parents=6,receiver_incidences=60,candidates=5,auxiliary=23,manual_actions=1),problems=[],
    all_original_parent_questions_and_tests_unchanged=True,all_full_historical_variants_consulted=True,
    current_watch_authority='Actual standalone metadata arm; no complete Source/native or post-publication watch claimed.',
    root_adjudication_pending=True,official_commitment_closure_pending=True,broader_parent_closed=False))

new=dict(schema='Theory368AdvisoryDiscoveredFacet-v1',automatic_promotions=0,adjudication='pending-root',
    facet_id='t368-power-parity-sign-local-system-variance',
    parents=['discrete-lie-boundary-building','t356-source-filtration','t356-source-inseparable','categorical-moment-floer-adapter','poly-work2-polynomial-extension','retained-splitting-parallel-transfer'],
    question='Can a character-indexed integral coefficient receiver implement actual original-poly power pullbacks and cup products while retaining the even-power change from sign rho to trivial coefficients, singular-cochain variance and finite-index deck transfer?',
    completion_test='Supply actual character-indexed cochain/derived maps for declared powers and their coherent composition/cup types; retain source local systems, based generators, coefficient reductions and cover gauge. A single monodromy calculation does not close the native family parent.',
    discovery='For every positive integer m, f_m^*rho is rho for odd m and trivial for even m. In particular f2 is not an endomorphism of the fixed rho receiver; rho cup rho takes values in trivial coefficients.',
    authority='Independent written all-positive-integer character argument with bounded exact arithmetic sentinel; no native family constructor.',
    guards=group_guards['power']+group_guards['cover']+group_guards['local'],
    remaining_operand='Actual character-indexed singular/cellular comparison, cochain pullbacks with correct coefficient morphisms, coherent cup/composition and native filtered transfer adapter.',
    reopening_conditions=['A changed producer supplies the named character-indexed cochain maps, coefficient morphisms or native transfer interface; a mod2 comparison must declare the coefficient change.'],
    evidence=evidence(['local','cover','power']),
    broader_parent_closed=False)
new['full_original_parent_bindings']={cid:view['parents'][cid]['full_parent'] for cid in new['parents']}
save('discovered-facet-v1.json',new)
save('advisory-packet-v1.json',dict(schema='Theory368RootReceiverAdvisoryPacket-v1',automatic_promotions=0,status='complete-advisory',
    coverage=pin(O/'coverage-v1.json'),audit=pin(O/'scoped-coverage-audit-v1.json'),consulted_references=pin(O/'consulted-references-v1.json'),
    written_receiver_pass=pin(O/'receiver-adaptor-pass-v1.md'),independent_exact_controls=pin(O/'independent-arithmetic-receipt-v1.json'),
    proposed_new_facet=pin(O/'discovered-facet-v1.json'),
    root_mathematical_arguments_independently_reconstructed=['actual topological power/Frobenius obstruction','fixed-cut Witt completion','genuine refined integral cover','original signed local coefficients and homology/cohomology variance','local Hamiltonian moment graph'],
    additional_mathematical_fault_found=False,
    root_only_remaining=['manual atlas/grammar/coordinate authority','actual full Source293 and native guards','post-publication changed-producer watches','official complete commitment closure and successor conservation','writable-Git coherent mathematical phase/synthesis commits'],
    full_broader_parents_remain_pending=True,source_first_origin_not_inferred_from_later_visibility=True))
print(dict(status='PASS',parents=6,incidences=60,candidates=5,auxiliary=23,manual_actions=1,canonical_refs=len(res.checked_refs)))
