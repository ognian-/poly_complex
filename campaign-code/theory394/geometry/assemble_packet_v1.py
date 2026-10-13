"""Seal fresh Theory394 advice; historical data are inputs, never new results."""
from pathlib import Path
from functools import lru_cache
import json, hashlib, ast
P=Path(__file__).parent
@lru_cache(None)
def pin(path):
 p=Path(path);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def local(n):return pin(P/n)
def ref(path,ptr):return dict(manifest=pin(path),json_pointer=ptr,full_record_preserved=True)
def dump(n,d):P.joinpath(n).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
assignment='campaign-code/theory394/root/assignment-geometry-v1.json'
A=json.load(open(assignment));T={t['ordinal']:t for t in A['tests']}
portfolio=A['inputs']['portfolio']['path'];coverage=A['inputs']['current_coverage']['path'];sources=A['inputs']['literal_and_supplemental_sources']['path']
S=json.load(open(sources));peer='campaign-code/theory394/integral-history/actual-torus-residue-cofiber-v1.json'
rootchow='campaign-code/theory394/root/experiments/rank14-chow-v1.json'
# statement, authority, evidence, exact current receiver, remaining interface
R={
15:('All actual cross-Hom divisors complete integral NS(J11²) of rank100 and NS(J11³) of rank225. Full25 symmetric divisor plus/minus relations extend the actual compiler.','exact-full-product-matrices-and-written-integral-Picard-sandwich',['full-product-NS-v1.json'],
 'Actual J11=Jac(y²=x^11−1)/F3 and products J11²,J11³. The full geometric End50/NS25 and their full NS100/225 product bases are defined over F243; F3 Frobenius acts by the displayed matrices, and these are not bases of the F3-invariant sublattices. Chosen actual2-adic marking modulo64,128.',
 'Identify the original marked higher-product receiver and required cycle/maps; extend relations beyond the now constructed cross-Hom and plus/minus family without discarding earlier monic-ideal predicates.'),
17:('Actual K0 conjugation coinvariants improve honest-splitting ratio triviality to3-depth1 and5-depth3. One possible order5 character onK2/K3 remains.','exact-integral-K0-actions-and-conditional-written-Hensel-proof',['ramified-coinvariants-v1.json'],
 'Actual integral rank32 Lie lattice of SU(H), H=diag(2,2,3−2(zeta15+zeta15^-1)), localized at3 and5, with34 displayed actual K0 matrices; original chart is not yet identified with honestK0 splitting.',
 'Identify the original chart with an honest K0 splitting and evaluate the surviving5-coordinate; supply original Betti/Hecke/filter and all fourH1/cup maps.'),
18:('All1842 signature-compatible ordered cyclic19 four-branch tuples (89 multisets) have connected projective monodromyPGL2 and no equivariant family Prym line after finite base change. A new actual genus18 Fermat-base family has nef/nonsemiample Hodge bundle.','exact-cyclotomic-monodromy-and-written-source-scoped-family-proof',['CM19-monodromy-v1.json'],
 'Actual genus18 cyclic19 four-branch families overC, including y^19=x(x−1)(x−lambda)^5; for semipositivity, its normalized/resolved pullback over Fermat19 U^19+V^19=W^19, lambda=(U/W)^19, with further finite semistable reduction if needed. Neither prescribed CM19 factor nor original elliptic-sum fibration is identified.',
 'Test isolated algebraic fibres with actual periods/endomorphisms or a different donor; construct the original same-surface mixed class and noncomponentwiseH1/cup map. The individual(1,1,5,12) monodromy theorem is historical377, not new.'),
19:('A new actual Fano-incidence surface on cubic329 has fullCH2 class36h² and degree108; its complete complement moduloV is stillzero.','exact-projective-bundle-and-Schubert-checks-with-written-actual-cycle',['geometric-controls-v1.json'],
 'Literal smooth cubic329 overQ and its Fano fourfold F(X); three general Plucker hyperplanes over their rational parameter field give a curve whose universal-line family pushes to the actual surface cycle.',
 'Produce a marked full class outsideV beyond tangent, point-secant and this Fano-incidence mechanism, then execute source ordered amplification with every exceptional term.'),
20:('Relative Serre trace supplies the exact node/Fourier comparison in a rigidified doubled-normal conic model; the original Blaschke frame scalar remains uncomputed.','written-linear-plumbing-model-with-exact-residue-normalization',['wall-disk-comparison-v1.json'],
 'Actual explicit conic plumbing XY=tZ² with normal model omega_(C/base)⊕omega_(C/base), ordered node residues and exchange real structure; original degree2 Blaschke normal pullback is only compared up to an uncomputed base-line scalar.',
 'Compute the actual Blaschke-to-rigidified-model scalar in the retained Fourier marking and every same-energy disk/MC/sphere/quilt contribution.'),
21:('Each actual wall normalization component contains an exact-order2 CH2 classxi²; unmarked rational bridge stability introduces a genuine Gm-stabilizer guard.','written-projective-bundle-Chow-proof-and-exact-stability-check',['wall-disk-comparison-v1.json'],
 'Each fixed-curve normalization component P(O⊕M)→Pic^d(E), with M the actual nontrivial order2 Poincare line fromp−q, and retained two endpoint gluings; no universal stable family or finite-only quotient has been constructed.',
 'Globalize with the correct stabilization and degree-dependent sheaf rigidification, then compute marked/unmarkedCH2 push, torsion survival, both conductors/normals and the rational-tail cross term.'),
22:('Even Rees ramification normalizes to a constant genus2 family; odd ramification retains nontrivialH1 monodromy. The changed residue target has an actual weighted logCY pair, but original rank2H1 kills its decomposable degree3 detector pullbacks.','exact-integral-monodromy-and-written-normalization-log-pair-and-cup-guards',['nearby-log-adapter-v1.json'],
 'Three explicitly separate receivers: repaired actual Rees familyw²=tf; residue target(P1 minus{0,t,2,3,infinity})×Gm² with compactification(P1)^3; peer actual four disjointT3 maps to this target. None is silently identified with the original84/95 same-open source.',
 'Supply the original same-open filtered/residue/MHS comparison with all95 marks and a producer not killed by the rank2H1 triple-cup obstruction; preserve actual supported2,1,1 multiplicities.'),
23:('The rank16 candidate admits an explicit primitive embedding into an even unimodular(3,19) lattice with complementU(3)⊕A2(−1)² and glue index81.','exact-abstract-lattice-construction-with-written-primitivity-proof',['geometric-controls-v1.json'],
 'Abstract rank16 latticeN of signature(2,14), its full3-primary discriminant form, and explicitly glued rank22 even unimodular lattice; no actual K3 geometric3-adic marking or quotient-generator identification.',
 'Construct the independent actual geometric3-adic marking, identify every radical/quotient generator there, and retain ordered Poincare/KS normalization.'),
24:('A genuine nonexternal graph sheaf has complete ch and Ext2≤132865<523779, but tau0 and onlyone K3 coefficient; the original sourcePicard19 K3 remains unidentified.','written-actual-graph-GRR-and-Ext-spectral-sequence-bound',['geometric-controls-v1.json'],
 'Retained literal K3 with explicit rationalC0, B=E0^512 overC withE0:y²=x³−x+1, and O_Graph(f) wheref uses the first factor and degree2 mapE0→P1=C0. This is not an identified originalPicard19-source object.',
 'Construct one actual original-source object with all18 coefficients, nonzerotau and lowExt simultaneously, then evaluate all ordered corrected-HKR/H1 contractions.'),
29:('Every order3 Kummer automorphism induced by an affine abelian automorphism normalizing inversion has fullH2 fixedrank10; none can intertwine the retained original fixedrank6 action.','exact-affine2torsion-enumeration-and-written-entire-induced-class-obstruction',['geometric-controls-v1.json'],
 'Actual Kummer surfacesKm(A) with affine-induced order3 automorphismsx↦a+gx,a∈A[2], including the retainedA6 donor. Their full rationalH2 includes all exceptional orbits. Original named Gale/K3 target still needs an actual map.',
 'Find a compatible non-induced Kummer automorphism or an actual unmarked map to the original target; retain full saturated cycles and ordered pairings.'),
31:('The actual chosen Tate marking reaches64/128 with allEnd50/Rosati andNS25 squares; actual cross-Hom geometry gives fullNS100 and225 product markings.','exact-finite-precision-checks-and-written-full-integral-product-construction',['full-product-NS-v1.json'],
 'Actual J11/F3 and productsJ11²,J11³, with full geometric End50/NS25 and full NS100/225 product divisors defined over F243, and their nontrivial F3 arithmetic action. These are not F3-invariant Picard bases. Chosen actual unramified2-adic Tate marking modulo64,128; no original Betti or3-adic crystalline comparison.',
 'Supply the requested original higher-product identification or actual3-adic crystalline comparison and full cycle pullback; separately preserve original84/95 source obligations.'),
32:('The new nonexternal graph object supplies a real lowExt bound with all Chern degrees retained, but cannot span the required18 K3 coefficients and hastau0.','written-actual-derived-object-and-complete-GRR-control',['geometric-controls-v1.json'],
 'O_Graph(f) on the retained literal K3×E0^512 overC, withf through its explicit rationalC0; not the unidentified originalPicard19-source fullp kernel.',
 'Construct an actual original-source kernel meeting fullp/nonzerotau/lowExt together and compute every ordered corrected-HKR factor; lowExt alone is insufficient.'),
33:('Allseven actual rational boundary lifts are serialized and their transition identities checked on the literal K3; the full mixed obstruction matrix remains.','exact-rational-Cech-identities-and-written-independent-boundary-basis',['K3-boundary-lifts-v1.json'],
 'Literal K3v²=x(x−1)(x−2)(x−3)(x−4)−u6 overQ(i), a=v−iu³, with actual C0,C1 Cartier charts and O_(2C0)(2C1); seven boundary classes are distinct from the graph object and original fullp source.',
 'Choose lifts of the three separate normal classesu^-1,u^-2,u^-3 and compute the complete mixed Atiyah/Hochschild obstruction matrix in the resulting ten-class basis.'),
43:('On actual swappedJ11 copies an integral swap-commutingH1 idempotent can act only0 orI. The proper rank10 symmetricH1 projector is rational with essentialden2; root66 separately supplies actual rationalNS-rank14 Chow projector.','written-integral-Albanese-division-algebra-obstruction-and-watched-actual-Chow-input',['geometric-controls-v1.json'],
 'Actual J11 disjointunionJ11 with component swap, fullH1 andNS50. Rational(Delta+Graph(swap))/2 acts onH1; root66 divisor×curve projector acts onNS rank14 and hasH1zero. Neither is an identified original state-chain map.',
 'Construct the original coefficient-chain/state comparison while respecting H1den2, rootNSden10 and displayedChowden330; retain67torsion invisibility in rational Chow.'),
47:('F2 descent with the exact old contracted-line kernel is impossible by Frobenius multiplicities. An actual different F2 corestricted correspondence has rank6, imageindex8 and anti-invariant one-dimensional kernel.','exact-Frobenius-norm-matrix-and-written-actual-cycle-corestriction',['arithmetic-adapters-v1.json'],
 'Hermitian cubic surface overF2 with full geometricPicard7, and actualE²/F2 whose geometricNS6 was marked overF4. New integralcycleGamma0+FrobGamma0 has an explicitly changed kernel; oldF4 map remains input.',
 'Bind the actual target to the intended original receiver, or investigate an F2 map with different allowed kernel/index. Preserve nonisometry,H1zero and the separate characteristic3 bridge.'),
50:('The actual newF3 branch2torsion translation gives exactorder2 Chow difference with identical full25 functional, outside the old67orbit; all134 translates have a completeZ⊕Z/67⊕Z/2 presentation.','written-principal-divisor-Pontryagin-Albanese-proof-with-exact-full-matrix-detector',['arithmetic-adapters-v1.json'],
 'Actual C11:y²=x^11−1/F3 embedded inJ11, s=[(1,0)−infinity] oforder2 and retainedt oforder67; cyclesF3-defined, nonvanishing divisor detector overF243, full geometricNS25.',
 'Test a specified actual target outside this now classified134-translate span or a larger universal Chow-kernel sector; invariantdegree1 exclusion and rationalC/5 remain.'),
51:('Proper swap-equivariantH1 projection needsden2; single-prime3 Cartier realization kills the actualorder5 connecting datum. Root66 actual rationalNS-rank14 projector hasH1zero and does not solve the original state map.','written-H1-integrality-and-source-coefficient-obstructions-plus-watched-Chow-construction',['geometric-controls-v1.json'],
 'Actual swappedJ11 disjointunion with fullH1/NS50 and retainedorder5 connecting class; separate formal-group Cartier targetoverF3; separate root rational rank14NS divisor×curve Chow correspondence.',
 'Construct the full original coefficient/state comparison with an integral orprime5 component for the connecting class and preserve the different H1/NS projection actions.'),
57:('A new targettranslation_sC has exactorder2 difference fromC and identicalfull25 functional. Every relation in the expanded134-translate subgroup is characterized by coefficient sum, weightedmod67 and weightedmod2.','written-complete-expanded-orbit-Chow-classification',['arithmetic-adapters-v1.json'],
 'Actual C11 andJ11/F3 with genuine branchpoint2torsion s and retained67torsiont, full geometricNS25; actual curves overF3 and detector overF243.',
 'Investigate an actual full-functional target outside the expanded classified orbit or universal kernel, without inferring universal classification from this finite orbit.'),
68:('ActualC13 branch2torsion yields exactorder2 Chow difference with all18 functionals equal; adding it to the actual degree1 product cycle gives new full43-functional targets outside the previous67difference.','written-actual-Chow-construction-and-Albanese-detection-with-full-retained-basis',['arithmetic-adapters-v1.json'],
 'Actual C13:y²=x^13−1/F3, J13 with full integralNS18/End36, and J13×J11 with full43 divisor basis; new s13=[(1,0)−infinity], all new cyclesF3-defined. No CM15H1 donor identification.',
 'Test further targets outside both known torsion sectors or serialize the requested originalCM15 H1 comparison; retain full integralC13 basis and actual arithmetic descent.'),
69:('Integral Tate realization and actual quotient descent now give an integral degree1 Chow pair/projector overF9, improving the existingF729 construction. NaiveF3 integral splitting failsat2.','written-actual-Tate-Hom-and-Chow-existence-with-exact-integral-congruences',['arithmetic-adapters-v1.json'],
 'Actual B=(J7×J11)/<(delta7,delta11)> overF9, Jr=Jac(y²=x^r−1)/F3 anddeltar=[(1,0)−infinity]; actual trace3 ellipticE/F9, actualF9 mapsf,psi supplied by integralTate/CRT. Explicit isogeny equations and fullNS40 are absent; this is not the original CM15H1 receiver.',
 'Establish F3 descent or obstruction, serialize actual isogeny equations, and compute full integralNS40; retain characteristic-zero specialization, retainedt and originalCM15 H1/cup targets separately.')}
assert set(R)==set(T) and len(T)==20
records=[];receivers=[]
for i,t in T.items():
 statement,authority,files,receiver,nxt=R[i]
 ev=[local(n)for n in files]+[local('geometry-derivations-v1.md')]
 if i in [43,51]:ev.append(pin(rootchow))
 if i==22:ev.append(pin(peer))
 records.append(dict(id=t['id'],ordinal=i,campaign='Theory394',automatic_promotions=0,root_adjudication_required=True,
 full_current_test=t,full_test_ref=ref(portfolio,f'/tests/{i-1}'),full_assignment_ref=ref(assignment,f'/tests/{list(T).index(i)}'),
 statement=statement,authority_class=authority,evidence=ev,actual_receiver=receiver,
 literal_completion_predicate={k:t[k]for k in ['bounded_success','next_exact_test','success_criteria']},
 literal_completion_advisory='Changed substantive pass on the precise receiver below; every original broader predicate remains.',
 consumes_record_ids=t['consumes_record_ids'],current_scoped_input_ref=t['current_scoped_input_ref'],inherited_guards=t['current_qualified_guards'],
 guards={'actual_receiver':receiver,'coefficient_domain_marking_variance':'All original guards retained; full new fields, signed/rational/integral cycle, source identity and ordered-marking restrictions in derivation.','no_original_CM15_H1_substitution':True,'source_or_family_success_is_not_full_original_success':True},
 remaining_operand=nxt,next_exact_test=nxt,missing_registered_producer=t['missing_registered_producer'],changed_producer_or_guard=statement,
 changes=[dict(receiver=receiver,new_argument=statement,remaining=nxt)],whole_binding_coverage_from_this_test_alone=False,broader_parent_closed=False,
 atlas_disposition_proposed='receiver-local-advisory-awaiting-root',native_composable=False))
 receivers.append(dict(ordinal=i,current_actual_receiver=receiver,actual_receiver=receiver,changed_result=statement,remaining_original_interface=nxt,original_target_identification_inferred=False,evidence=ev))
dump('per-test-results-v1.json',dict(schema='Theory394GeometryPerTestResults-v1',automatic_promotions=0,count=20,records=records))
dump('receiver-descriptions-v1.json',dict(schema='Theory394GeometryCurrentReceivers-v1',automatic_promotions=0,count=20,records=receivers,rule='Current actual receiver overrides historical donor labels; the full inherited test remains preserved.'))

oldpins=json.load(open('campaign-code/theory393/geometry/source-pins-v1.json'))
pins=[]
for old in oldpins['pins']:
 p=old['path'];a=old['start_line'];b=old['end_line'];lines=Path(p).read_text().splitlines()
 pins.append(dict(**pin(p),start_line=a,end_line=b,span_sha256=hashlib.sha256(('\n'.join(lines[a-1:b])+'\n').encode()).hexdigest(),fresh_targeted_read_after_blind_release=True,mirror_mutations=0))
web=[]
for old in json.load(open('campaign-code/theory393/root/sources/geometry-primary-web-pins-v1.json')):
 now=dict(old);now['actual_cached_content_verified']=pin(old['local_cache']);assert now['actual_cached_content_verified']['sha256']==old['sha256']
 now['current_application']=R[69][0]if old['id']=='tate-1966-integral-hom'else R[18][0]
 now['prior_verified_scope_is_historical_not_current_receiver']=True;now['fresh_read_pages']=old['read_pages'];web.append(now)
bh=json.load(open('campaign-code/theory377/geometry/CM19-monodromy-source-first-v1.json'))['source']
hu=json.load(open('campaign-code/theory377/geometry/CM19-finite-PGL2-primary-v1.json'))
web += [dict(**bh,title='Beukers–Heckman1989',fresh_read_pages=[6,7],historical_pin_ref=pin('campaign-code/theory377/geometry/CM19-monodromy-source-first-v1.json'),current_application='Exact Levelt matrices for all89 changed branch families; no independent credit for old377family.'),dict(**hu,title='Hu2024 finite PGL2 classification',current_application='FinitePGL2 classification from the retained reviewed377 proof; not a new external theorem or fresh independent paper execution.',historical_pin_ref=pin('campaign-code/theory377/geometry/CM19-finite-PGL2-primary-v1.json'))]
dump('source-pins-v1.json',dict(schema='Theory394GeometrySourcePins-v1',pins=pins,primary_web_sources=web,mirror_mutations=0,source_authority='Exact stated source hypotheses plus receiver-local derivations; source proximity never promotes.'))
SP={
0:([19],R[19][0],'Actual full-class input guard executed; ordered amplification is rejected for zero complement.',R[19][4]),
1:([19],'The actual Fano incidence cycle is defined over the rational hyperplane parameter field and its full class36h² has zeroV-complement.','Source rational-span descent guard executed on the new full cycle; nonzero-input route remains inactive.',R[19][4]),
2:([22],'Actual covering equations classify all tested ramificatione1..6 by parity, with minimumgood normalizedramification2 and both supportedbranchcentres retained.','Actual changed normalization and monodromy adapter; original84/95 comparison remains distinct.',R[22][4]),
9:([51],'Any Z-linear functor into single-prime3 Cartier formal-group objects kills the retainedorder5 connecting morphism because5 is invertible.','New exact coefficient-retention obstruction; the full original1215 adapter remains absent.',R[51][4]),
10:([24,32,33],'Actual nonexternal graph sheaf meetslowExt but failsrank18fullp/tau; allseven separate literalK3 boundary lifts are now explicitrationalCechclasses.','Source target guards tested on an explicitly changedcarrier; originalPicard19source identification and fullp remain unproved.',R[24][4]+' '+R[33][4]),
11:([20,43,51],'A rigidified doubled-normal plumbing model has explicittrace/residuecomparison; actualBlaschke Fourier scalar remains. Separate integralH1 swapprojector requiresden2.','Sourceorientation/realnormal interface advanced in explicitmodel; fullclosed/connected/spin/fixedlocus/pi1 and originalgeometricreceiver guards retained.',R[20][4]+' '+R[43][4]),
31:([22],'Peer constructs actual4T3 residue maps and changed collision cones; originalrank2H1 kills everytargetH3triplecup.','Actualchanged-source topology supplied by peer withzeroduplicatecredit; thisdoesnotidentifyoriginalMHS/95marks.',R[22][4]),
35:([22],'Actualresiduetarget has ample effective weightedlogCYpair on(P1)^3. Inverseopen support failsatx=1, and the chosencrepantfamilyblowup hasEcoeff−1/5.','Sourcehypotheses and cheapestfalsifiers executed onactualtargetpair, notoriginalsameopen.',R[22][4]),
36:([21],'Actualwallnormalization carries exactorder2CH2classxi²; rationalbridgeGm stabilizer prevents an automaticfiniteS2universalquotient.','Integralprojective-bundleandstabilityguardsexecuted; fulluniversalmarked/unmarkedCH2push notconstructed.',R[21][4]),
37:([15,23,31,47,50,57,68,69],'Fullalgebraicmarkings nowincludeactualNS100/225products, actualF2normmap, newfullfunctionalChowtargets andF9quotientdegree1pair; abstractK3glue isexplicitlyseparate.','Fullintegralbasis andactualgeometry guards executed; noabstractlattice-as-geometricmembership promotion.',R[23][4]+' '+R[69][4]),
41:([29],'Entireaffine-inducedorder3Kummerclass hasfixedrank10, excluding theoriginalrank6intertwiningprescription.','Changedgeometricautomorphismclassfalsifier; centeredcocyclecohomology isstillnotanisogenyproducer.',R[29][4]),
42:([17,18,68,69],'ActualCM15K0coinvariants sharpenlocalbounds; all89compatibleCM19families failfamilyPrymprojection; actualC13/F9Chowreceiversretain theirfields.','CMfield/centralconjugationguards retained andnewreceiver-localcalculations executed; no imaginarynonCM substitution orH1transport inferred.',R[17][4]+' '+R[18][4])}
assert set(SP)==set(A['literal_source_action_ordinals'])
src=[]
for i,(tests,attempt,role,nxt)in SP.items():
 ev=[local('geometry-derivations-v1.md'),local('source-pins-v1.json')]+[local(n)for n in sorted(set(n for j in tests for n in R[j][2]))]
 if i==31:ev.append(pin(peer))
 src.append(dict(source_action_ordinal=i,full_inherited_action=S['source_actions'][i],full_source_action_ref=ref(sources,f'/source_actions/{i}'),associated_test_ordinals=tests,
 actual_changed_source_application=attempt,source_role_and_authority=role,actual_receivers=[R[j][3]for j in tests],remaining_operand=nxt,next_source_application=nxt,
 source_hypotheses_preserved=True,full_original_predicate_preserved=True,source_authority='source-scoped-guard-and-local-execution-or-written-proof',literal_source_action_closed=False,native_source_composition=False,automatic_promotions=0,evidence=ev))
supp=[]
for ident in A['supplemental_source_ids']:
 idx=next(j for j,x in enumerate(S['additional_source_followups'])if x['id']==ident);i=69 if ident=='tate-1966-integral-hom' else 18
 supp.append(dict(id=ident,full_inherited_source_record=S['additional_source_followups'][idx],full_ref=ref(sources,f'/additional_source_followups/{idx}'),actual_receiver=R[i][3],new_application=R[i][0],remaining=R[i][4],source_pins=local('source-pins-v1.json'),evidence=[local(n)for n in R[i][2]],automatic_promotions=0,whole_original_source_action_closed=False))
dump('source-actions-v1.json',dict(schema='Theory394GeometrySourceActions-v1',count=12,records=src,supplemental_count=2,supplemental_records=supp,source31_peer_inputs=[pin(peer)],peer_effort_credit=0))

C=json.load(open(coverage))['rows'];by_parent={}
for i,t in T.items():
 for parent in t['missing_registered_producer']['registered_commitment_ids']:by_parent.setdefault(parent,[]).append(i)
by_parent['affine-pochhammer-full-period-producer']=[22,31];by_parent['poly-affine-period-compactification']=[22,31];by_parent['compiler-definable-algebraization']=[33,47,69]
bindings=[]
for index in A['binding_row_indices']:
 old=C[index];parent=old['commitment_id'];cs=by_parent.get(parent,[]);assert cs,(index,parent)
 row={k:old[k]for k in ['binding_index','commitment_id','facet_id','all_context_indices','original_question','original_question_ref','original_completion_test','original_parent_question','original_parent_completion_test','literal_question_and_guard_input','registered_required_producer','reopening_conditions']}
 row.update(full_current_binding_ref=ref(coverage,f'/rows/{index}'),incoming_current_residual=old['current_residual'],
 changed_receiver_followups=[dict(ordinal=i,result_ref=ref(P/'per-test-results-v1.json',f'/records/{list(T).index(i)}'),actual_receiver=R[i][3],changed_argument=R[i][0],remaining_transport=R[i][4],original_receiver_execution_claimed=False,whole_binding_closed=False)for i in cs],
 receiver_local_argument='The preserved literal facet is tested against every linked changed producer with its current field, carrier, complete marking and map. The producer supplies only the displayed local clause; applying it to the literal facet still requires the listed original interface. No local example closes this parent.',
 automatic_promotions=0,root_adjudication_required=True,original_literal_guard_executed=False,whole_binding_closed=False,broader_parent_closed=False,facet_closed=False,independent_experiment_per_binding=False)
 if parent in ['affine-pochhammer-full-period-producer','poly-affine-period-compactification']:
  row['changed_original_residue_probe']=dict(evidence=pin(peer),argument=SP[31][1],remaining=SP[31][3],peer_effort_credit=0)
 assert row['original_completion_test']==old['original_completion_test'];bindings.append(row)
assert len(bindings)==590 and len({(x['commitment_id'],x['facet_id'])for x in bindings})==590
dump('binding-local-followups-v1.json',dict(schema='Theory394GeometryBindingLocalFollowups-v1',count=590,automatic_promotions=0,complete_predicates_preserved=True,independent_experiment_count_is_not_590=True,rows=bindings))

units=[('IntegralTate source implemented on changed nonscalarF9 factors and actualquotient',8,8),('All89newCM19families and newCD2016 compactbaseHodgebundle application',12,10),('ActualCM15K0 matrices and shallower local-splitting sourceguard',8,6),('Source10 genuinegraphlowExt and sevenrationalCechlifts',12,10),('Sources0/1 newFanosweep andcompleteclassguard',5,4),('Sources2/35 changedramification andactualweightedlogCYpair',6,6),('Sources11/36 relative-dualitymodel and integralwalltorsion/stability',6,5),('Source9 retainedorder5 coefficientobstruction',2,2),('PrimaryfullproductNS/Tatemarking, newChowtorsion, F2corestriction, abstractK3glue andinducedKummerclass',25,0)]
total=sum(u[1]for u in units);paper=sum(u[2]for u in units);assert paper/total>=.4
dump('effort-accounting-v1.json',dict(schema='Theory394GeometryEffort-v1',measurement='Retrospective estimated substantive mathematical research/implementation units, not time telemetry.',total_primary_units=total,paper_to_execution_units=paper,paper_to_execution_fraction=paper/total,minimum_requested_fraction=.4,
 units=[dict(family=n,primary=p,paper=s)for n,p,s in units],reading_only_units_counted=0,administrative_serialization_units_counted=0,old377single_family_replay_credit=0,peer_implementation_credit=0,
 authority_split={'native_composition':0,'separately_callable_exact_checkers':'Eight mathematical scripts with explicit inputs and assertions.','written_results':'Actual Tate existence, Chow and Picard constructions, Hodge/monodromy interpretation, Cech and gluing arguments are written mathematics, not formal kernel certification.'}))
dump('service-proposals-v1.json',dict(schema='Theory394GeometryServiceProposals-v1',automatic_promotions=0,native_constructor_admissions=0,new_bounded_services=0,candidate_contracts=[
 dict(name='nonscalar-integral-Tate-factor-to-quotient-Chow-pair',successor_consumers=[69],producer='Unramified localFrobenius order modules, integralHom/CRT, actualkernelannihilation and coprime actualpairings',guards=['actual finitefieldTate modules','all designatedprime congruences','actual quotientkernels killed','signed integralChowcycles'],falsifier='Nonunitresultant or nonfree ordermodule blocks the proposedintegral splitting.',status='portablecontractproposal-awaiting-review'),
 dict(name='coprime-translation-Chow-kernel-extension',successor_consumers=[50,57,68],producer='Actual principalfunctions give integralCH0torsion; Pontryagin mixedterm vanishes atcoprimeorders; actualAlbanese detector provesexactness.',guards=['actual rationalfunctions','full divisorfunctional','nonzeroactual detector','only generatedorbitsubgroup classified'],status='portablecontractproposal-awaiting-review')]))
dump('discovery-record-v1.json',dict(schema='Theory394GeometryDiscovery-v1',automatic_promotions=0,frozen_questions=local('questions-before-probe-v1.json'),actual_current_search=[local('search-cm19-v1.json'),local('search-chow-v1.json'),local('search-descent-v1.json')],
 roles=['fresh exact-source reader','receiver adapter','orthogonal-surprise and historical reopening'],role_arrangement='Combined local fresh role under the assigned geometry lane; root arranges fresh independent review after seal.',
 question_proposal_probe_feedback=[dict(ordinal=i,question=T[i]['next_exact_test'],proposal=R[i][0],probe_evidence=[local(n)for n in R[i][2]],actual_receiver=R[i][3],feedback=R[i][4],promoted=False)for i in T],
 historical_correction='Current search exposed Theory377 prior finite-base-change proof for(1,1,5,12). It is an input withzeroindependentcredit; changedexhaustive89familytest andcompactFermatbaseapplication areseparate.',
 orthogonal_surprises=['ActualF9pair improvesF729 despite failureofnaiveF3factorizationat2.','Newbranch2torsioncreates a secondprime inactualChowkernel.','ActualgraphlowExt succeeds whilefullp/tau fails.','WeightedresiduetargetlogCY exists whilecrepantfamilyblowup failseffectivity.'],
 recurrent_lanes={'blind':'Root strictblindseal frozen beforeassignment/source release.','benchmark':'Conditionedmathematicalstress forassignedgeometryclients; allfourstandingsentinels remaininrootblindpacket.','source':'All12literal and2supplemental actions receivechangedmath/sourceguardpasses.','trajectory':'Frozenquestion/proposal/probe/feedback exported, no learnedrankingorautomaticpromotion performedinthislane; rootownsrecurringpolicyadjudication.','independent_review':'Pendingfreshreviewafterthisseal, notselfcertified.'},
 root_watched_construction=pin(rootchow),peer_watched_construction=pin(peer),watcher_duplicate_credit=0))
scripts=['arithmetic_adapters_v1.py','cm19_monodromy_v1.py','ramified_coinvariants_v1.py','full_product_ns_v1.py','geometric_controls_v1.py','k3_boundary_lifts_v1.py','wall_disk_comparison_v1.py','nearby_log_adapter_v1.py']
for f in P.glob('*.py'):ast.parse(f.read_text())
for f in P.glob('*.json'):json.loads(f.read_text())
dump('validation-v1.json',dict(schema='Theory394GeometryValidation-v1',status='pass',exact_scripts_executed=scripts,runner='OPENBLAS_NUM_THREADS=1 ./campaign-code/theory361/run-python.sh',python_parse_all_owned_scripts=True,json_parse_all_owned_artifacts=True,
 tests=20,current_precise_receivers=20,literal_sources=12,supplemental_sources=2,bindings=590,full_original_predicates_preserved=True,automatic_promotions=0,formal_Lean_claims=0,
 hostile_controls=['F3tracefactorsresultant108nonunitat2.','All89families excludeonlyequivariantfamilyPrym, notisolatedfibres.','NewFanosurface fullclass36h² stillinV.','GraphlowExt hasonlyoneK3coefficient,tau0,unidentifiedoriginalsource.','K3glueisabstract,notgeometricmembership.','ActualBlaschke frame scalar notcomputed.','F2normmap hasindex8 andchangedkernel.','IntegralH1swapprojector den2 androotNSden10 remain distinct.','Originalrank2H1 kills targettriplecups; doesnotkillalloriginalH3.']))
packet=dict(schema='Theory394GeometryAdvisoryPacket-v1',automatic_promotions=0,root_adjudication_required=True,sealed=True,owned_tests=list(T),all20_received_changed_substantive_pass=True,
 baseline='1de56b21e6de4e137d03a96f2298ccbffeb529f3',blind_seal=pin('campaign-code/theory394/blind-strict/seal-v1.json'),
 per_test_results=local('per-test-results-v1.json'),receiver_descriptions=local('receiver-descriptions-v1.json'),derivations=local('geometry-derivations-v1.md'),source_actions=local('source-actions-v1.json'),source_pins=local('source-pins-v1.json'),binding_followups=local('binding-local-followups-v1.json'),effort=local('effort-accounting-v1.json'),discovery=local('discovery-record-v1.json'),validation=local('validation-v1.json'),service_proposals=local('service-proposals-v1.json'),
 authority_boundary='Advisory only; no atlas/grammar/global mutations, no commit/push or nativeadmission. Exactcomputations, writtenactualconstructions and missingoriginalinterfaces staydistinct. Fullparentsopen.',root_review_priority=[69,18,17,50,68,33,43,51,47,24,20],strongest_successors=[R[i][4]for i in [69,18,17,33,24,22]])
dump('advisory-packet-v1.json',packet)
dump('seal-v1.json',dict(schema='Theory394GeometrySeal-v1',automatic_promotions=0,packet=local('advisory-packet-v1.json'),artifacts=[pin(f)for f in sorted(P.iterdir())if f.is_file()and f.name!='seal-v1.json']))
print(f'SEALED:20 precise receivers/tests,12 literal+2 supplemental sources,590 bindings; paperexecution {paper}/{total}={paper/total:.3f}')
