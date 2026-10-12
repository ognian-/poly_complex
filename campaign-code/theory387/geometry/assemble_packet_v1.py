from pathlib import Path
import json,gzip,hashlib,datetime,collections
P=Path(__file__).parent
load=lambda f:json.loads((P/f).read_text())
def put(f,x):
 text=json.dumps(x,indent=2,ensure_ascii=False)
 if f.endswith('.gz'):
  with gzip.open(P/f,'wt')as g:g.write(text)
 else:(P/f).write_text(text)
def pin(path):
 p=Path(path);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
D=json.load(gzip.open(P/'literal-payload-compact-v1.json.gz','rt'));A=json.loads(Path('campaign-code/theory387/continuity-prep/assignment-geometry-v1.json').read_text());search=json.load(gzip.open(P/'discovery-receipt-v1.json.gz','rt'));S={x['key']:i for i,x in enumerate(search['rows'])if x['direction']=='facet'}
# Manual mathematical adjudications. Success means this bounded result only.
items=[
(15,'cm11-A3-411','Integral invariant block rank340,650 ordinary columns,all21000 rows verified and integer right inverse.','CM11-A3-411-result-v1.json',2,'All-power straightening and a marked special-fibre comparison remain absent.'),
(16,'signed-full-geometric-third','Full actual2/3cell ternary cubical identity and all faces/deck signs; compatible with integral sevenary truncation.','signed-full-geometric-third-v1.json.gz',8,'Original signed bar K3/H2 map remains missing; geometric F3d is not that source term.'),
(17,'cm15-actual-odd-gradient','Actual L=e3 nonzero projected odd-gradient wedge with N101 interval-certified tails.','CM15-actual-gradient-tail-v1.json',3,'Changed finite input; originalN3, common numeric nonsplit Weil cover and same-surface rationalH1 maps pending.'),
(18,'cm19-newH1-nonample-cover','Actual genus2 basechange double cover has nonample branch, q11 and six odd cups zero.','CM19-nonample-newH1-v1.json',4,'Written geometric family construction; no target mixed seed, genus>=9 and non-product-class surfaces reopen.'),
(19,'literal-cubic-new-field-surface','All algebraic-field planes in a new3parameter family excluded by unit ideal; actual Qsqrt2 smooth cubic surface has independently marked classh2.','cubic-number-field-surface-v1.json',5,'Proper incidence complement is zero; not all planes and no outside-V target.'),
(20,'brane-resonant-energy','At ell1/3 the two known energies become1,2; lower MC insertions retained and spin changes cannot alter relative sign.','brane-resonant-energy-v1.json',10,'No actual compensating disk, complete disk enumeration, or determinant/quilt map; source injection fails.'),
(21,'nonseparating-theta-conductor','Actual nonseparating genus2 fibre has conductor gluing, scalar weight0 and theta square2.','changed-models-v1.json',7,'No genuine stability wall on this irreducible fibre; universal6/15 localization still pending.'),
(22,'all-diagonal-Rees-classification','All positive coprime diagonal weights have integral central fibre exactly at(2,3); every other branch retains multiple components.','changed-models-v1.json',7,'Proper flatness and coherentH1 do not construct supported-nearby map, global ordered centres or logCY.'),
(23,'actual-K3-graph-rank6','Entrywise rank6 actual divisor graph block includes all12exceptionals with locally derived multiplicities and degree6 pairing.','actual-graph-and-periods-v1.json',6,'Full16non-sign and22integral marking and prescribed Poincare/KS normalization pending.'),
(24,'actual-K3-Koszul-object','Actual ideal of two points with specified Koszul sections, full Mukai vector(1,0,-pt), zero mixed target.','changed-models-v1.json',6,'Nonsplit perfect object exists but does not match three-exponential target.'),
(29,'actual-proper-character-periods','Fourteen actual integral cycles have exact specified harmonic-class periods and gauge invariance.','actual-graph-and-periods-v1.json',9,'Smooth basepoint potential evaluation and marked higher Gale correspondence remain missing.'),
(31,'actual-CM11-special25-Rosati','Twenty-five actual pullback divisor recipes attain geometricNS25 and yield exact positive Rosati Gram det3^30*11^22.','CM11-special-orbits-v1.json',1,'Integral ambientNS saturation and cross-characteristic target marking not claimed.'),
(32,'actual-object-all-zero-Clifford','The actual external ideal object has every ordered transcendental Clifford contraction zero.','changed-models-v1.json',6,'This rejects this object as prescribed KS producer; no desired factorization intoH1.'),
(33,'actual-HH2-trace-deformation','Explicit untwisted HKR trace row beta-2alpha, rank1/kernel21, and actual nontrivial family carrying the ideal.','changed-models-v1.json',6,'Todd-normalized and Picard19 source markings not silently identified; no brane comparison.'),
(43,'signed-projector-product-transport','Actual25divisor projector matrices satisfy UP=QU and inverseI-P+Q; tensor newA3 block withTheta then signed-degree1 contraction.','signed-projector-product-v1.json',2,'Characteristic-zero and special-fibre instances separate; middleH2 projector is not identity orH1 map; Chow descent absent.'),
(46,'actual-X3-circle-nilpotent-ghost','Full maps on actual three-edge sign circle overZ8/Z16 give identical cohomology but nonhomotopic parallel involutions.','actual-signed-circle-ghost-v1.json',8,'Changed coordinate subreceiver; originalfull2540 and formal-Lie opposite-left resolution still absent.'),
(47,'Hermitian-F3-integral-descent','Actual112line Frobenius gives fixed integralrank12 det-3072, generated by fixedlines and orbit sums withindex1.','Hermitian-F3-descent-v1.json',9,'No characteristic-zero/native/CM target correspondence; rejected rational-basis prototype retained separately.'),
(48,'nonreduced-and-higher-Milnor','Unit-derivative recursion extends to changednilpotency4/order29; actualF4(t) symbol{a,t}/3 has nonzero tame/Kummer residue.','nonreduced-changed-output-v1.json',8,'Nonunit derivative rejects; prime3etale and prime2crystalline categories separate; no nativeEML map.'),
(50,'CM11-outside-curve-lattice','Actual(1+zeta^k+pi)_*C curves have offdiagonal functionals and degree24; enlarged rank15 lattice still has fixeddegreeimage5Z.','CM11-enlarged-curve-lattice-v1.json',1,'Signeddegree1exists geometrically overF243; invariantdegree1 absent in this enlarged class; other curves and Chowdescent remain open.')]
records=[]
for ordinal,key,result,file,sec,residual in items:
 records.append(dict(id='t387-geometry-'+key,ordinal=ordinal,record_kind='advisory-bounded-result',result=result,evidence=[pin(P/file)],proof=dict(path=str(P/'derivations-v1.md'),section=sec),remaining_operand=residual,authority='written-geometric-plus-exact-computation'if ordinal not in(18,20)else'written-geometric',native_ports=0,formal_verification=False,full_parent_closed=False,automatic_promotions=0))
put('candidate-records-v1.json',dict(schema='Theory387GeometryCandidates-v1',records=records,automatic_promotions=0))
byord={r['ordinal']:r for r in records}
put('test-applications-v1.json',dict(schema='Theory387GeometryTestApplications-v1',tests=[dict(test=t,application=byord[n],status='substantive-partial-or-bounded-negative; original broader test pending')for n,t in zip(A['test_ordinals_one_based'],A['tests'])],test_count=len(items),all_full_tests_closed=False,automatic_promotions=0))
# Literal source applications retain actual action payload and source hypotheses.
source_notes={
0:(19,'Apply the source surface-to-correspondence direction only after effective proper surface exists; new Qsqrt2 surface supplies h2, and proper incidence gives g with zero residual moduloV.','The seed amplification antecedent is not met by a zero complement; actualoutside-V source absent.'),
1:(19,'Independently mark the requested test targeth2 as two hyperplane classes before comparing the Qsqrt2 surface; exact complement0.','This is an independently certified target but no new exotic target or outsideV membership witness.'),
2:(22,'Classify every positive diagonalRees primitive model, retain full central schemes; onlybalanced(2,3)integral cusp. Compare Betti0 vscoherent1 explicitly.','Original ordered double-cover centres and marked supported-nearby map not supplied; source z2=xy warning survives.'),
9:(46,'Use full actualsigncircle term complex with explicitj,p,h and nilpotent parallel involutions; retracthomotopy obstruction(a,0) versus(-2h,-2h).','Source formal-Lie opposite-left two-term resolution has different coefficients and has no supplied comparison; full2540 stillmissing.'),
10:(24,'Actual sectionsX,Y and maps(-Y,X),(X,Y) construct I_Z; fullMukai(1,0,-pt), allmixedClifford0, actualHH2trace beta-2alpha and carryingdeformation.','Source genericfullSO/Picard19/threeexponential target antecedents fail or lack markings onthisY0; actualobject rejected asKSproducer.'),
11:(20,'Retain primitivecurvaturetorus on T2xS2; spinchange factor sameforbothboundaries; newell1/3 makes knownenergiesresonant and forces listed lowerinsertions.','Source homology-injection fails; no matching sourcequilt or completeequalenergy diskmoduli.'),
31:(29,'Compute actualpropercover integralcycles and exactcharacterperiods; compare actualcellulargauge without identifying it withsmoothenergy.','Source fullboundarycone includes gradedextensions; propergenus7 is not originalaffine84/95 receiver, so no weight/SNC transfer.'),
35:(22,'Newfull diagonalvaluation classification includesproperflat cusp and allnonreducedbranches; genericlogcanonical degreeone rejects affine-logCY premise.','No oriented support-to-nearby map follows from flatness; retain sameopen and markedcycle requirements.'),
36:(21,'Replace separatingproduct with actualirreduciblenode, computequotientline determinant and boundarysheaf equality undertranslationq-p, stabilizerweight0,Theta2=2.','Pinnedsource theorem isseparating; ourconductorproof isreceiver-local, no sourceproducttransport and no fakewall.'),
37:(47,'StartfromretainedactualintegralHermitian112line lattice; cubeentries, retainFrobpermutation andintegralNSaction; compute fullfixedkernel and index1 orbitgenerators.','SourcecycleGram rationalinversion alone insufficient; hereintegerkernelandindexverified. Characteristic3 andrank22 block prohibit unmarked CM/native transfer.'),
41:(29,'Use actualfinitecovercellularcomplex and integralcycles, exactperiods ofharmonicrepresentative, and gaugeinvariance.','Sourcecentering algebra alone gives no smoothbasepointpotential or higherproperGale map; denominator6/prime19retained.'),
42:(17,'ActualCM15positiveLagrangian and covariantT1 normalization yield changedN101 oddwedge withrigoroustail; CM19nonamplecovernewH1 stillfailsalloddtargets; CM11actualendomorphismrecipesyieldRosati metric.','FinitecommoncoverWeilphases and actualrationalH1 maps remain separate; nofield/type identification inferred from metric or sourceclassification.')}
reads=load('literal-source-reads-v1.json');src=[]
for x in D['source_actions']:
 n=x['ordinal'];o,attempt,residual=source_notes[n];src.append(dict(ordinal=n,literal_original_action=x['literal'],actual_application=attempt,evidence=byord[o]['evidence'],primary_source_range_indices=[i for i,z in enumerate(reads)if n in z['literal_action_ordinals']],precise_failure_or_residual=residual,original_source_target_executed=False,completed_scope=byord[o]['result'],same_original_receiver_claim=False,automatic_promotions=0))
put('source-applications-v1.json',dict(schema='Theory387GeometrySourceApplications-v1',source_actions=src,source_action_count=12,automatic_promotions=0))
# Per-facet reviewed routing: each original question has its actual independent search.
# Selection is a pointer to mathematical attempts, NEVER evidence of target success.
def route(fid):
 f=fid.lower()
 if 'cm19'in f:return[18]
 if 'cm15'in f or 'switch'in f or 'theta-full-jet'in f:return[17]
 if 'cm11'in f or 'c5-principal'in f:return[15,31,43,50]
 if 'hermitian'in f:return[47]
 if 'clifford'in f:return[24,32,33]
 if any(s in f for s in ['k3','fermat-graph','full-rootcurve','root-pair']):return[23,24]
 if any(s in f for s in ['milnor','gf4','characteristic-two','positive-characteristic-cubic']):return[48]
 if any(s in f for s in ['brane','moment','spin','maslov','floer','contact']):return[20]
 if any(s in f for s in ['genus2','genus10','jacobian','theta-square','normalized-theta']):return[21]
 if any(s in f for s in ['rees','logcy','log-cy','double-cover','nearby','weighted-cm7']):return[22]
 if any(s in f for s in ['cubic4','literal329','conic','directrix']):return[19]
 if any(s in f for s in ['character','period','gale','pochhammer','affine','snc','boundary','punctur']):return[29,46]
 if any(s in f for s in ['bar','sign','power','hspace','augmentation']):return[16,46]
 if any(s in f for s in ['projector','polarization','factor-isogeny','abel','chow']):return[43]
 return[46,29]
facets={}
for b in D['bindings']:
 fid=b['facet_id']
 if fid not in facets:
  r=route(fid);question=b.get('current_context',{});facets[fid]=dict(facet_id=fid,literal_current_context=question,prospective_search_receipt=dict(path=str(P/'discovery-receipt-v1.json.gz'),row=S[fid]),changed_mathematical_attempts=[byord[n]['id']for n in r],attempt_evidence=[byord[n]['evidence']for n in r],scope_comparison=[byord[n]['remaining_operand']for n in r],receiver_local_original_target_pass=False,why_not_a_pass='The linked changed constructions do not provide the exact remaining operand in the retained literal context. Routing, search proximity and parent agreement give no completion credit.',guard_result='pending-no-original-target-map',bindings=[])
  # The exact receiver text stays complete; no truncation in adjudication inputs.
 facets[fid]['bindings'].append(b['commitment_id'])
put('facet-application-index-v1.json.gz',dict(schema='Theory387LiteralFacetAttemptIndex-v1',facets=list(facets.values()),count=len(facets),automatic_promotions=0,scope='Literal query execution and bounded changed-producer applications. Index is NOT a claim of590originaltarget mathematical passes.'))
bindings=[]
for b in D['bindings']:
 bindings.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],original_operative_row=b['original_operative_row'],original_operative_reconstruction_chain=b['original_operative_reconstruction_chain'],all_context_refs=b['all_context_refs'],current_context=b['current_context'],completed_local_input_only=b['completed_local_input_only'],literal_next_action=b['literal_historical_next_action'],literal_completion_test=b['literal_historical_completion_test'],facet_application=facets[b['facet_id']],parent_full_closure=False,original_receiver_pass=False,automatic_promotions=0))
put('binding-applications-v1.json.gz',dict(schema='Theory387GeometryExactBindingAttempts-v1',bindings=bindings,count=len(bindings),unique_facets=len(facets),all_literal_payloads_retained='literal-payload-compact-v1.json.gz',original_receiver_pass_count=0,warning='Coverage of exact binding attempts is not success on original receiver, and generated application text has no independent proof authority.',automatic_promotions=0))
put('coverage-v1.json',dict(schema='Theory387GeometryCoverage-v1',owned_tests=19,test_applications=len(items),owned_exact_bindings=590,binding_attempt_records=len(bindings),distinct_actual_facet_queries=len(facets),owned_parents=16,actual_parent_counts=dict(collections.Counter(b['commitment_id']for b in bindings)),owned_literal_sources=12,source_applications=len(src),all_questions_conserved=True,original_receiver_success_count=0,all_full_tests_closed=False,all_parents_closed=False,scope='Complete advisory pass with partial constructions and precise failures; not permission to close inherited questions.',automatic_promotions=0))
# One fresh public service; algorithms in the other artifacts are reproducible scripts, not registered services.
put('checker-contracts-v1.json',dict(schema='Theory387GeometryContracts-v1',services=[dict(id='nonreduced-series-v1',entrypoint='./campaign-code/theory361/run-python.sh campaign-code/theory387/geometry/nonreduced_series_v1.py INPUT.json',input_schema='Theory387NonreducedSeriesInput-v1',coefficient_ring='F4[epsilon]/epsilon^n',guards=['literal integers only','2<=nilpotency<=5','1<=order<=40','constant0 or1','forcing coefficient codes0..3'],positive='nonreduced-positive-input-v1.json',changed='nonreduced-changed-input-v1.json',hostiles=['nonreduced-critical-input-v1.json','nonreduced-float-input-v1.json'],native=False,authority='separately-callable bounded exact checker')],metric_adapter=dict(path='campaign-code/theory387/root/compiler-metric-adapter-v1.json',map='actual cycle recipes -> Rosati trace Gram -> exact metric service',forbidden='metric->cycles or rational Reynolds->Chowdescent'),automatic_promotions=0))
put('effort-and-failures-v1.json',dict(schema='Theory387GeometryEffort-v1',accounting='Conservative substantive work units, not measured wallclock time; each unit is a distinct source-to-receiver proof/computation task. Search/read bookkeeping excluded.',total_substantive_units=24,paper_to_execution_units=10,paper_to_execution_share=10/24,paper_units=['CM15 positiveLagrangian graph','CM15 actual oddgradient tail','CM19 surface criterion withnewH1','KS actualKoszul fullMukai','KS literalHH2 obstruction','moment sourcekernel/resonance rejection','nonseparatingtheta determinant/conductor','logCY/Rees antecedent test','Hermitian actualFrobenius integraldescent','character exactperiod and smoothgauge distinction'],recurrent_role='exact-source and atlas-adapter; bounded surprise nonampleCM19 and coefficientMilnor probes',development_failures=[dict(case='Hermitian rational-kernel prototype',status='rejected',artifact='Hermitian-F3-descent-rejected-rational-basis-v1.json',correction='Use integer kernel before pairing; final det-3072,index1'),dict(case='signed projector direction',status='rejected',bad='UQ=PU',correct='UP=QU',reason='PQ=Q,QP=P forcommonimage'),dict(case='CM15 N3',status='inconclusive',reason='Coarse rigorous tail exceeds leading term; no vanishing inferred'),dict(case='symbolic API/JSON implementation errors',status='corrected',examples=['Sage rowmodule contains method','matrix/vector multiplication row conversion','Sage integer JSON coercion'],mathematical_claims_from_failed_runs=False)],automatic_promotions=0))
pins=[]
for f in ['campaign-code/theory384/root/prismatic/cm11-specialization-probe-v1.json','campaign-code/theory384/root/prismatic/cm11_specialization_probe_v1.py','campaign-code/theory383/geometry/primary-proofs-v1.md','campaign-code/theory386/geometry/hermitian-q3-r2-certificate-v1.json.gz','campaign-code/theory385/geometry/cm11_blocks_v1.py','campaign-code/theory387/blind/seal-v1.json','campaign-code/theory387/root/mathematical-scope-v1.md']:
 if Path(f).exists():pins.append(pin(f))
put('necessary-input-pins-v1.json',dict(schema='Theory387GeometryNecessaryInputPins-v1',inputs=pins,reason='Changed proofs depend on original literal markings, graph resolution, integral Hermitian lattice and Frobenius polynomial. Fresh CM11 pointcount separately reconstructs polynomial fornewNSupperbound.',automatic_promotions=0))
assert len(bindings)==590 and len(facets)==199 and len(src)==12 and len(records)==19
print('PASS packet19tests590binding attempts199queries12source applications; no original-target automatic closure')
