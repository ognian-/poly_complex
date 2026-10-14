"""Advisory integration with exact question references and semantic-family guards.
Generated consumers are one research family, never independent experiments.
"""
from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent;BASE=D.parent;cache={}
def read(p):
 p=str(p)
 if p not in cache:cache[p]=json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
 return cache[p]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,pointer):return dict(manifest=pin(p),json_pointer=pointer,full_record_preserved=True)
def resolve(r):
 d=read(r['manifest']['path'])
 for k in r['json_pointer'].strip('/').split('/'):d=d[int(k)]if isinstance(d,list)else d[k.replace('~1','/').replace('~0','~')]
 return d
def write(name,d):
 p=D/name;b=(json.dumps(d,indent=2,sort_keys=True)+'\n').encode()
 if name.endswith('.gz'):
  with p.open('wb')as f:
   with gzip.GzipFile(filename='',mode='wb',fileobj=f,mtime=0)as g:g.write(b)
 else:p.write_bytes(b)
def ev(*names):return [str(D/(s+'-output-v1.json'))for s in names]
P={
 'native':ev('native-event','sum-budget','cir-clock'),
 'period':ev('geometric-period','period-metric'),
 'spin':ev('spin-connection','vector-seam'),
 'entropy':ev('entropy-domain'),
 'law':ev('mellin-objective','sum-budget'),
 'derived':ev('derived-perfection'),
 'angular':ev('angular-continuation'),
 'state':ev('actual-h-transform','positive-spectral-channel'),
 'ancilla':['campaign-code/theory403/root-cantor/minimal-state-preserving-ancilla-v1.json'],
 'haar':['campaign-code/theory403/root-cantor/genuine-period-haar-adapter-v1.json'],
 'AF':['campaign-code/theory403/root-cantor/af-intertwining-v1.json']}
def evidence(*keys):return [p for k in keys for p in P[k]]
T={
8:(['native'],'Original BetaCDF uses positive Bernstein numerator; three literal binary-to-unary/add/mul/comparator tapes now execute, retaining exact <= and > boundaries. Two-leg total tolerance allocates1/2000 perleg for1/1000 total, yielding163terms,96ternarydigits,129rootbits.','A single shared-address original seven-rule program, physical initialization/force/clock and full-tail inverse are still required. Unary output cost is exponential in bitlength; smalltapes do not execute the huge schedule.'),
9:(['angular'],'Six simultaneous nine-direction steps continue the actual positiveNPT receiver outside the old cube. Full original nonconstant direction now has LH=i(Bf)[T,A]+fLp(i[T,A]) on the actual smooth spectralcore, with both reference and second-order denominator terms.','The original geometric energy E_B(f,f), full marked state/core identification and an all-direction stationary point remain; finiteNPT continuation is not a spatial optimum.'),
10:(['spin','state','ancilla'],'Actual Levi-Civita spin connection is Dgeo=D0-1/4 with H1 spinor domain and corrected square. Root supplies a minimalM162 state-preserving UCP retract; actual killedQ ground-state comparison has a rank2 constant-reference defect.','These are three explicitly different receivers. Original H/E81-to-PB normalstate/expectation, spinorrepresentation and commonphysicalclock maps remain unsupplied.'),
11:(['native'],'Actual stopped A3/2,b0 CIR now has exact conditional duration and inverse-radius-clock expectations, verified by zero-parameter BVP derivatives. Physical duration stays finite while the radius-clock mean diverges4log(1/a).','Original initialized product-history/path coupling, boundary conventions at the zero limit and source-to-physical observer remain. Finite stoppedclock does not delete the endpoint singularity.'),
12:(['spin'],'Full covariant vector Laplacian of literal xY includes a central-Z term. The periodic sawtooth produces delta-prime Y and delta Z seam terms and pairs1/2 with harmonicdy, excluding a stationary compactHodge solution for thatunchangedforcing.','Original strip boundary/pressure/initial12tube data and Ricci/vector state transport remain; compact quotient obstruction is not nonexistence for the original boundaryproblem.'),
13:(['law'],'Whole-perpetuity Mellin functional relation and exact integer recurrence now distinguish actual full-law moments from jumpFox-H moments on three changedfinite-mean branches.','No gamma-product/whole-lawFox-H identity or complete constrainedbranch classification follows; original alpha5/2,k1,r2 firstmoment remains divergent.'),
14:(['native','law'],'Requested absolute sum error is now explicitly split across independentlegs; exact stopping schedule and three original eventtapes execute at their declaredlevels.','The large unary lawtape, exact randomstream admission, Steinobjectivephysicalreadout and originalclock comparison remain; deterministic traces are not empiricalexpectations.'),
26:(['derived'],'Declared directperfection R=F3[e]/e10 ->F3 is an actual changed coefficientreceiver. Frobeniuscubed kills everypositive e-power; its cotangent comparisoncone retains two9-dimensional groups.','This does not construct original inverse-Frobenius roots, Galoisaction or F/V transition. Constant-e inverse cannot be imported through a nonquasi-isomorphic cone.'),
27:(['derived'],'A continuous finite discrete derivedcomparison is supplied; relative cotangent has F3 in degrees-2,-1 and alternatinge,e9 resolution proves Tor_i^R(F3,F3)=F3 in everydegree.','No original Ainf/solid/completed tensor-limit equivalence is supplied. Ordinarytensor throughperfection would discard these derivedclasses.'),
30:(['native'],'Original corrected event has a literal finite-machine polynomialprogram and boundaryhostile; actualCIR stoppedphysical/angularclock comparison is computed separately.','A common original initialized source-to-recorder map and posterior/force/clock square remain; declaring productindependence is not theirconstruction.'),
34:(['entropy','state','ancilla'],'Actual boundedfaithful nestedGamma states now have positive-time weightedJeffreys-tail UI with originalrates. Actualh-transform andM162 retract expose the preciseexpectation thatmust be transported.','No original Gammaexpectation-to-fixedB/E81 square or sharpcompleteGrossconstant2 is identified. Fullfiniteentropy and varyingancilla references remain different.'),
35:(['entropy'],'Using the actual unboundedrates, a boundedrho between3/4 and5/4 has infiniteinitialproduction. Positive-time weightedtail UI is proved for everyboundedfaithfulrho using spectraldamping.','This settles a scopedhostile and a positive-time domain, not allLlogL states outsideeveryLp or moving-supportoriginalPF production.'),
41:(['law','period'],'A supplied whole-law scaleobjective has exactlyone criticalpoint and uniformfirst/secondcollisionderivativebounds. SourceGamma-power Fishermatrix and actualgeometricperiod Fishermetric are separatelycomputed.','A generalmoving-support/constrainedk,r,alpha objective or actualoriginal RKHS/Fisherpullback remains; sourceG Fisherinformation is not wholeX information.'),
45:(['angular'],'Six actual coupledNPT descentsteps retainstrictpositivity and partialtranspose negativity, with allnine directionsrecomputed at eachstep.','An eventual all-directionstationary point and fullnonconstant spatialcomparison remain; no globaloptimum claim.'),
49:(['native'],'Actualoriginal BetaCDF arithmetic is lowered into literalfinite-machine read/write/head semantics usingbinary-to-unary andadd/mul, exactstopping andpreservedprimitiveinputs.','Fullsignedlog/roottape sharedDAGlayout, originalseven-rule admission andphysicalclock remain. The priorlarge arithmeticbudget is not relabelled a performedunary run.'),
52:(['period'],'The actualK3 Eulerperiod supplies a positiveFishermetric g=Fsecond/(4F)-(Fprime/F)^2 and a nonzero periodline connection. Fourrationalparameters arecertified.','This declaredgeometricintegral chart is not the85-mark object/cablemap or a globalrepair of theoldrank8metric at itsomitteddivisor. An actualcomparisonmap isstillrequired.'),
59:(['spin'],'Actual compactHeisenberg geometricDirac, H1closure, chargewise eigenpairs and squaredheatpair are nowcomputed withconnectionshift-1/4; sourceTheorem3.1 independentlychecks conventions.','Originalvectorforcing/pressure/domaintransport, finitecover spinstructure and unchangedhorizontal/centralclocks remain separate.'),
62:(['state','ancilla','AF'],'Root minimalM162 ancillaryretract gives exactstatepreserving matrixrecovery beforeforgettingancilla. Root explicitBratteli lift supplies a changedinfiniteAF embedding; finite-bandpositiveheatkernels have a preciseeigenoperator gate.','Neither newfactor has beenidentified withoriginalPB state/core/generator. OriginalAF bounded eigenoperator input andthe unchangedWork2clock must bechecked independently.'),
64:(['state'],'Positivefinite-band channel theorem replaces a signedisometry by Kx=1+epsilon sumpsi_i e_i, with normalUCP/state/heatintertwining and exactreturn E+epsilon²Pi. Actualfirststar bound isverified.','Original boundedAF eigenoperators stillneed literalinstantiation; displayedPauli is a modelpositivitycheck. Fullkernel collapse andomittedspectrum remain; no fullstate/domain equivalence.'),
65:(['native'],'Corrected pointwiseevent, retainedprimitiveinputs and Bernsteinarithmetic are executed inactualfinite-machine semantics, includingt3=4/9 strictboundaryrejection.','The fullindependenttail decoder, retainedfair-extractor globalprogram, physicalinitialization andtiming remain. Sourceproductlaw independence is a separateprovedpremise.'),
70:(['state','ancilla'],'The actualexisting killedQ now has positiveh, Perronlambda, reversibleoriginalstate, stationaryDoobstate and fullfinitedomain. Groundstateprojection intertwines exactly; oldconstantexpectation defecthasrank2 andclockrequireslambda.','InfiniteCantorPB andoriginalH/E81 expectations/generators are notthese finiteoperators. Ancillaryretraction doesnotremove thisstate/clock comparison.'),
84:(['period','haar'],'Actual C_a K3 period is independentlyreconstructed as a^-2/3 B(1/3,2/3)/2 times2F1(1/3,1/3;1;a^-2), with rationaltails, Gauss-ManinODE, markedcyclefactor and guardeddenominatorrecognition. Root actualDperiodHaaradapter supplies another genuineperiod operand.','A complete markedgeometric periodmatrix, octicperiodadapter, arithmeticheight/separation bounds and certified class-to-equations use remain. Unique rationalnear aninterval is not exactrecognition without membershippromise.')}
tests=read('campaign-code/theory402/root/successor-test-portfolio-v1.json')['tests']
discussion=read(BASE/'continuity-opening/discussion-integration-proposal-v1.json')['tests']
records=[]
for t in tests+discussion:
 n=t['ordinal']
 if n not in T:continue
 keys,claim,debt=T[n];sources=evidence(*keys)
 r=dict(ordinal=n,id=t['id'],actual_receiver=t.get('actual_receiver',t.get('question')),frozen_next_exact_test=t['next_exact_test'],
  changed_receiver_local_result=claim,statement=claim,construction=claim,applicability=debt,new_remaining_operand=debt,remaining=debt,
  complete_current_residuals=t.get('current_exact_residuals',[]),next_exact_test='On the literal originalreceiver construct and test: '+debt,
  evidence_paths=sources,evidence=[pin(p)for p in sources],guards=[debt,'No source proximity or model result promotes an originalreceiver claim.'],
  authority={'written_derivation':True,'exact_or_interval_computation':True,'native_composable':False,'Lean':False},full_parent_closed=False,automatic_promotions=0)
 records.append(r)
write('per-test-results-v1.json',dict(schema='Theory403AnalyticPerTest-v1',records=records,tests=len(records),automatic_promotions=0))
write('proposed-records-v1.json',dict(schema='Theory403AnalyticCandidateRecords-v1',records=records,root_adjudication_required=True,automatic_promotions=0))
# Manual family applicability, deliberately independent of ordinal similarity.
F={}
def fam(id,keys,attempt,probe,reject):F[id]=dict(id=id,evidence_paths=evidence(*keys),new_receiver_local_attempt=attempt,prospective_missing_producer_probe=probe,rejected_implication=reject,whole_parent_closed=False,automatic_promotions=0)
fam('prescribed-force-and-whole-box',['spin','native'],'Computed fullvectorcovariantseam and harmonicforcingobstruction; actualnativeevent nowhas a finite-machinearithmetictape.','For theliteralstrip/tubes supply boundary,pressure,initialdata and observer; test whether transportedforce retains its harmoniccomponent anddelta-seams.','SpinH1domain orpolynomialtape doesnot supply a wholeboxforcedflow.')
fam('geometric-metric-and-closed-domain',['spin','period','state'],'ActualspinH1closure, actualperiodFisherchart andfiniteh-transform have explicitdifferent domains/references.','Construct theliteralmarkedmetric/form map and compare fulloperators, notdeterminants; use positiveperiod metric only after supplying itsactualobjectargument.','A positiveperiodchart or spinorconnection is not theoriginal85-mark domainmap.')
fam('original-Thorin-law-and-Stein',['law','native'],'Whole-law Mellinrecurrence, uniformscaleobjective derivatives and correctedtwolegsum budget areconstructed.','Check theliteralobjective andoriginalindependent sourceaddresses; then test its derivativeconstraints andphysicalreadout with the allocatederror.','JumpFox-H orfinitefirstmoment of achangedbranch doesnot identifytheoriginalinfinite law.')
fam('normal-CP-state-and-core',['state','ancilla','AF'],'Actualh,groundstateexpectation, minimalM162 retract and changedBratteliembedding provide explicitstateproducers.','On each literalalgebra writeboth states andconditionalexpectations; compare them withEhH=HEpi and test generatorintertwining separately.','Finite h-transform, newAFembedding andmatrixretract do notautomatically identifyoriginalPB/H/E81.')
fam('original-entropy-and-support',['entropy'],'Actualsparserates give boundedfiniteentropy butinfiniteinitialproduction; positive-time weightedtailUI holdswithuniformfloor.','For eachliteralstate decidewhether it has afixedreducing support anduniformm,M; otherwise estimate itsownweightedtail beforeusing thisbound.','Finiteentropy alone doesnot satisfy theweightedproductiondomain.')
fam('complete-conditional-Gross-and-Gamma-modified-entropy',['entropy','state'],'Preservedactualrates andexpectations inweightedJeffreys theorem; finiteh-transformexposes rank2reference defect.','Test theliteralnormalstate map against theexactexpectation before importing anycompleteentropyconstant, thencheck allancillarymarginals.','Positive-time productionUI is not acompleteGrossinequality orsharpconstant2.')
fam('AS-Witt-and-prismatic-coefficients',['derived'],'Explicitperfection andcotangentcomparisoncone expose9+9 absoluteclasses andall-degreeTor.','SupplyliteralinverseFrobenius/Galois/FV comparison andmap thedisplayedcone; use peeractualWittclasses as separatecoefficientevidence.','Killingnilpotents byperfection isnot a derivedcoefficient equivalence.')
fam('full-jet-density-connection-and-object',['period'],'Actualgeometricperiod nowhas a rationallycertified Fisherchart andperiodlineconnection, giving a nonconstant geometricnormalizer operand.','Construct theliteral85-mark object-to-thisperiodargument map and compose withactualrank8contragredientoverlaps, preservingdivisorandorientation.','A realEuler-densitymetric cannot be substitutedfor theglobaloriginaljetmetric.')
fam('contact-Ricci-spectral-and-Gamma',['spin','entropy'],'Geometricspinconnection shift andchargewiseheatreturn arecomputed; vectorseam andharmonicforce retained.','Test theliteralcover spinstructure andfullvector/Ricci generator, includingboth clocksandpressure, then applyGammafunctionals onthatverifieddomain.','ToralClifford cancellation orscalarentropy doesnot supplycontactvectortransport.')
fam('initialized-recorder-and-retained-history',['native'],'Corrected BetaCDF nowruns throughactualfinite-machine unaryarithmetic; stoppedCIR durationandradiusclock separateexactly.','Supplyliteralinitializedstate/recorder map; test fulladdresssharing, bothcarries, strictboundaries, retainedrejects andphysicaltime.','Finite halted primitives do notgive a singleoriginalseven-rulephysicalprogram.')
fam('finite-moment-retained-degree7-law-choice',['native','law'],'Originaleventtape can select thecompleted distinctfull degree7 laws; newwhole-law Mellinrecurrence provides anindependentlawguard.','Implement literalretainedunitary-law choice onoriginalhistory andcompare allmoments andphysicaltime, notonlyfinitelymany residues.','Eventarithmetic doesnot identify theoriginaltimefiveThorinlaw or nativeconditionalchoice.')
fam('EML-Fold-operation-and-raw-branch',['native'],'A positiveBernstein rewriting avoids signedcancellation inactualsource-event arithmetic andkeeps primitiveinputs.','Compile theliteraloriginalrawbranch operationtable andsharedDAG layout; execute its exactfloor/logseams rather than treating hostcomposition asprogramadmission.','Arithmeticexpressibility is notnativeEML/Fold realization.')
fam('Work2-full-metric-and-sector',['period','ancilla'],'ActualperiodFisherchart andminimalancillarymatrixretract are distinctnewmetric/state operands.','Buildliteralfull84/85-markcomparison, test Gram/cup/covariance/clock and then comparetheperiodmetric orancillaretract onthatmap.','NewpositiveFishermetric doesnot prove originalWork2geometry equivalence.')
fam('affine-marks-and-native-comparison',['period','native'],'MarkedK3two-cycle factor andactualCIRclock supply concretebranch/grade/clock diagnostics; literalfiniteevent arithmetic isavailable.','Supplytheactualbasedcellular/deRham map withallmarks andcup, andtest orientationandretainedhistory against these particularperiod/clock operands.','Nonzerotranscendental2-period isnot an algebraicdivisor or afullnativecomparison.')
fam('native-cellular-higher-and-coefficient-variance',['derived','native'],'All-degreeTor failure afterperfection andexplicitfinite-machineencoding supply concrete coefficient andinstruction probes.','On literalhighercellularmaps test coefficientbasechange withderivedTor retained andexecute thedeclaredinstructions before assertinghigherrelation compatibility.','Finite arithmetic orordinarytensor doesnot supplyhighercellular coherence.')
fam('fermat-integral-SNC-target',['period','derived'],'NewgeometricperiodODE retains branch/orientation andrecognitionpromise; perfectionTor warns against coefficientflattening.','Buildliteralcompact/residueBetti maps andprime3saturation, then compare fullmarkedperiodvectors; do notidentifyK3periodwithFermatSNC bynotation.','Certified oneperiod cannotrecover all84/95marks orintegralSNCgluing.')
fam('building-group-and-arithmetic-action',['AF','state','derived'],'ChangedAFBrattelilift, finiteh-transformstate andperfectioncone give explicit action/reference/coefficient stressoperands.','For literalbuildingmap provide subgroupindices,cocycle andsemilinearcoefficientaction; checkcommutative action/state/transition squares withthese domains retained.','ChangedAF orderedaction doesnot prove originalarithmeticbuildingmap orGaloisequivariance.')
fam('degeneration-and-filtered-strictness',['period','derived'],'Actualperiodhas singularparametersz=0,1,infinity andperfectioncomparison retainsnegativecotangentgroups.','Specifyliteraldegeneration chart,monodromy/weight filtration andintegraltransition minors; transporttheperiodODE andderivedcone beforecheckingstrictness.','Interiorpositiveperiodmetric orfiniteperfection doesnot proveglobalfilteredstrictness.')
fam('C5-symmetric-powers-Abel-Jacobi-native-adapter',['native','period','ancilla'],'Originalevent tape andmarkedperiodnormalization can nowbe appliedto a suppliedPicard/decklaw adapter;ancillaryexactstate recovery isavailableon achangedmatrixreceiver.','SupplyliteralPicardbundle/deck/nativehistory lift, compareitsstate,periodmarks andclock, retainingcompletedAbel-Jacobidata asinputs.','A finiteevent ormatrixretract isnot itself theoriginalPicardbundlemap.')
fam('native-deck-equivariant-integral-selector-and-retained-average',['native','ancilla'],'Finite-machineinitialencoding andancillaryexactmatrixretract are newretainedchoice primitives.','Variant0 stillneeds literalrationalstate/core/markedMHS comparison;variant1 needsfull84covariance/randomselector andactualreference. Testthetwo separately.','Ancillarymemory doesnot createan integraldeck-equivariantselector.')
fam('moment-brane-and-Floer',['period','spin'],'ActualperiodFishermetric andgeometricspinconnection supply honestdifferentialgeometry operands withcomputedguards.','ConstructliteralHamiltoniancarrier/actioncorrespondence andcategorical/Floeradapter, matchingdegree,symplecticform,branechoices andobstructionmaps beforeusing theseoperands.','SpinororEulerperiodgeometry isnot Floerdescent or thecategoricalresponse receiver.')
write('family-applicability-v1.json',dict(schema='Theory403AnalyticSemanticFamilies-v1',families=list(F.values()),automatic_promotions=0))
routing=read(BASE/'continuity-opening/exact-binding-routing-v1.json.gz');oldrows=read(routing['row_index_manifest']['path'])['rows'];lr=[]
for x in routing['rows']:
 if x['owner']!='analytic':continue
 old=oldrows[x['semantic_row_index']];previous=resolve(old['actual_primary_pass']);literal=previous['exact_original_literal'];variant=resolve(old['literal_variant_adjudication']);fs=[F[k]for k in old['family_ids']]
 lr.append(dict(**x,exact_original_literal=literal,literal_variant_adjudication=variant,completed_input_pass=old['actual_primary_pass'],
  family_ids=old['family_ids'],family_attempts=fs,exact_remaining_literal_clauses=variant.get('exact_remaining_literal_clauses'),
  literal_specific_application=dict(question=literal['literal_question'],completion_predicate=literal['literal_completion_test'],
   original_operands=literal['exact_original_receiver_operands'],
   current_probe='Apply each namednew producer only on the exactoperand inthisquestion; each familyabove states itsreceiver test and concretecounterexample. Allunmatched originaloperands andliteralexceptions remainpending.',
   scoped_completed_producers=[f['new_receiver_local_attempt']for f in fs],literal_closed=False),
  full_parent_closed=False,independent_experiment_credit=0,automatic_promotions=0))
assert len(lr)==934
write('literal-results-v1.json.gz',dict(schema='Theory403AnalyticLiteralPass-v1',rows=lr,row_count=len(lr),literal_rows_are_not_independent_experiments=True,automatic_promotions=0))
tr={r['ordinal']:r for r in records};dr=read(BASE/'continuity-opening/discovery-consumer-routing-v1.json.gz');questions=read(dr['complete_questions']['path'])['questions'];dc=[]
for qi,did,n,owner in dr['rows']:
 if owner!='analytic':continue
 q=questions[qi];local=q['declared_primary_next_questions_by_consumer'][str(n)];t=tr[n]
 dc.append(dict(discovery_id=did,consumer_test_ordinal=n,owner=owner,full_discovery_question_ref=ref(dr['complete_questions']['path'],f'/questions/{qi}'),
  exact_consumer_question=local,new_receiver_local_attempt=t['changed_receiver_local_result'],
  original_receiver=t['actual_receiver'],new_specific_remaining_operand=t['new_remaining_operand'],
  applicability='The scoped result above addresses the namedcurrentreceiver only. Preserve the fullhistorical question andits originalproducer; use the attachedfamilyguards to testchanged state,field,degree,domain andclock beforecomposition.',
  evidence_paths=t['evidence_paths'],whole_discovery_closed=False,independent_experiment_credit=0,automatic_promotions=0))
assert len(dc)==458
write('discovery-consumer-results-v1.json.gz',dict(schema='Theory403AnalyticDiscoveryConsumers-v1',consumer_pairs=dc,pair_count=len(dc),automatic_promotions=0))
# Each source is assigned a changed mechanism and its exact authority limit.
S={
'3':(['period'],'Originalthird-jetdual convention now meets a genuineperiodFisher/lineconnection producer; the exactnew probe is a markedargument pullback, witholddivisor/orientation guarded.'),
'4':(['angular','entropy'],'BKM Frechetcalculus executes sixnewNPTsteps andfullnonconstantsecondvariation withfixedreference; samecalculusprovesactualweightedproductiontails.'),
'5':(['entropy','state','ancilla'],'Actualnonprimitive referencecannot be replaced byconstants: h-transformhasrank2constant-expectationdefect; newM162retract preservesitsdeclaredtrace.'),
'6':(['angular','spin'],'Fulloriginalspectral B on smoothcore and actualellipticspinH1closure replace finiteFourierclosure. SourceweakstarLinf-sector estimates remainunsupplied rather than inferredfromL2selfadjointness.'),
'7':(['spin'],'ActualgeometricDiracchargepairs andvectorseam arecomputed; sourceRobin simplebranch hypotheses cannotbe appliedat thefullcontactcrossing withouta separatedeigenvalueanddomain.'),
'14':(['spin','native'],'Fullvectorcovariantseam andharmonicforcepairing preventimporting ALE transportfrom adeterminant1 chart; actualnativeevent hasseparateinitialization obligation.'),
'28':(['law','native'],'Whole-law Mellinrecurrence andexplicitperlegsum allocation keep twoindependentlegs inside theprovedstrip; originaldivergentfirstmoment isretained.'),
'29':(['law','period'],'A genuinewhole-lawscale objective hasuniformcollision derivatives anduniquecriticalpoint. SourceFishermatrix andgeometricperiodFisherchart retain differentexperiments anddo notclaim theoriginalunprovidedRKHS.'),
'38':(['spin'],'Actualgeometricconnectionandchargewiseheatpair replace scalarreturn. Finitenonnormalcover multiplicities/spinstructure andnormalizedmovingmetric must beprovided beforeheat/curvaturetransfer.'),
'39':(['entropy'],'Actualunboundedrate sparseboundedstate disprovesfiniteentropy=>initialproduction; positive-time UI isprovedwithfloorandbound. CuspoutsideallLp remains anexplicitnonapplicableextension.'),
'40':(['spin','state'],'Commutingtorus sourceClifford identity isreplaced by actualKoszulspinconnection; boundedfinitebandCPkernel offers a separate guardedstate route.'),
'45':(['state','ancilla','AF'],'Measurement-space/relativekernel source now has exactancillaryrecovery beforeforgettingmemory and a changedAF embedding; neither supplies originalgeometricC1 approximation orfullcore.'),
'pearson-bellissard-0802.1336v2':(['state','haar'],'Actualfiniteh-transformgroundstate andgenuineperiodweightedHaar adapter distinguishboundarymultiplication,conditionalexpectation andHilbertspectraltrace.'),
'carry-2609.19299v1':(['native'],'Actual binary-to-unary finite-machinetape preservesinput andexecutes correctedpolynomialevent; finitecarryarithmetic has anexplicit exponentialoutputcost, notnativeuniversality.'),
'riesz-2609.24458v1':(['state','period'],'Adjointsarecomputed in theactualh-weightedstates; groundstateprojection replaces thewrongconstantexpectation. TheperiodFishermetric retainsits ownvariance andnormalizer.'),
'pseudo-riemannian-2609.17183v1':(['spin'],'ActualpositiveHeisenberg Koszulcalculation yields scalarcurvature-1/2 andDiracshift-1/4. The sourcetimelike/indefinite assumptions remainexcludedfrompositiveheattransfer.'),
'qprocess-2609.22499v1':(['state'],'SourcePerronDoob construction executes onexistingQ withpositiveh,lambda,closedfinitedomain andexactstationarystate; referenceandphysicalclock defects arecomputed.'),
'complex-heat-math0609429':(['entropy','state'],'Positive-time spectralweightedtailcontrol avoidsassumingunproveddoublingGaussianbounds onstar/PB. FinitebandCPintertwining isseparatefromfullcomplexheatkernel estimates.'),
'holomorphic-subordination-1408.1417':(['angular','entropy'],'OriginalspectralB andnestedoriginalrates areusedonselfadjointL2cores; positivetimeweightedtailcontrol doesnot assertweakstarLinfholomorphy or an undeclaredexpectation.'),
'insertion-tower-2609.36089v1':(['derived'],'Actualchangedperfectioncone and periodicTor showpreciselywhich deriveddegrees an ordinarysplitinsertion wouldlose; originalinverseFrobenius/Galoistower remains.'),
'james-roynette-yor-0708.3932v2':(['law'],'Proposition1.6 reciprocal-scaleperpetuity now gives awhole-law Mellinfunctionalrelation, cumulants andan identifiableLaplace-scaleobjective; jumpFoxH isnotpromoted towholelaw.'),
'yao-2609.17303v1-free-group-lsi':(['entropy'],'Source scalarGrossconstant2 remains scalar. Changedactualrate state andproductiondomain areconstructed independently; no completeconditionalGrossconstant is claimed.'),
'13':(['derived'],'Perfectioncotangentcone andall-degreeTor retain singularcoefficientdefects; peergenuineWittclasses areseparatelytyped.'),
'16':(['native'],'Literalfinite-machinearithmetic admits correctedsourceevent atsmalltapes, preservinginputs; seven-rulephysicalrecorder stillrequires itsownadapter.'),
'17':(['native'],'Correctedsource-event normalization iscomputed byactualfinitearithmetic andstrictboundaries; originaldensityprefix-tail productlaw remainsseparatefromCIR pathcoupling.'),
'22':(['native'],'PositiveBernstein forwardCDF isexecuted; the inherited20/81sourceevent isnotmultiplied byCIRexitmass withoutdeclaredindependence.'),
'23':(['native','period'],'Newfrozenmathfamilies expose exactpositive andhostileactions forroottrajectoryevaluation; nolearnedproposal promotesa periodzero orphysicalprogram.'),
'33':(['native'],'Conditionalcoordinate-memory sourceconsumes thesameperformedsourceevent; sharedfamilyearns no duplicateimplementationcredit.'),
'44':(['native'],'LiteralFiniteMachine semantics execute positiveeventarithmetic; completedM1zero-sweephostile isnotreplayed orremoved.'),
'nilmanifold-2609.40042v1':(['spin'],'ActualpositiveHeisenberggeometricspin connection andvectorseam tested; finitecovers retain theirspinstructure andcentralmultiplicities.'),
'oai-conditional-coordinate-memory-2026-09-26':(['native'],'Performedcorrectedeventcomparator retains primitiveinputs; separatephysicalsource/pathinitialization remains.'),
'gardella-tracial-amenability-2024':(['AF','state'],'RootexplicitBrattelilift supplies changedstrict-orderAFembedding, withactiondefect anddifferentgenerator guarded.'),
'puchta-2002-fabry-gap':(['state'],'Completednaturalboundary remainsinput. NewpositivefinitebandCPkernel discardsunselectedspectrummodes andcannotremove thefullzeta naturalboundary.')}
sp=read(BASE/'continuity-opening/source-obligations-v1.json');sf=read(sp['source_portfolio']['path']);sa=[]
for i,x in enumerate(sf['source_actions']):
 if sp['literal_source_owners'][str(i)]!='analytic':continue
 keys,attempt=S[str(i)];sa.append(dict(source_id=i,source_kind='literal',full_original_source=ref(sp['source_portfolio']['path'],f'/source_actions/{i}'),
  source_question=x['next_source_application'],new_source_mechanism_attempt=attempt,evidence_paths=evidence(*keys),source_literal_closed=False,automatic_promotions=0))
for i,x in enumerate(sf['additional_source_followups']):
 if sp['supplemental_source_owners'][x['id']]!='analytic':continue
 keys,attempt=S[x['id']];sa.append(dict(source_id=x['id'],source_kind='supplemental',full_original_source=ref(sp['source_portfolio']['path'],f'/additional_source_followups/{i}'),
  source_question=x['next_source_application'],new_source_mechanism_attempt=attempt,evidence_paths=evidence(*keys),source_literal_closed=False,automatic_promotions=0))
sc=[]
for i,x in enumerate(read(sp['inherited_source_consumer_mapping']['path'])['rows']):
 n=x['consumer_test_ordinal']
 if n not in tr:continue
 sid=str(x['source_id']);keys,attempt=S[sid];t=tr[n]
 sc.append(dict(source_id=x['source_id'],consumer_test_ordinal=n,source_kind=x['source_kind'],
  full_original_source_consumer=ref(sp['inherited_source_consumer_mapping']['path'],f'/rows/{i}'),
  source_specific_attempt=attempt,consumer_receiver=t['actual_receiver'],new_consumer_result=t['changed_receiver_local_result'],
  exact_new_remaining_operand=t['new_remaining_operand'],evidence_paths=list(dict.fromkeys(evidence(*keys)+t['evidence_paths'])),
  original_source_predicate_closed=False,independent_experiment_credit=0,automatic_promotions=0))
write('source-action-results-v1.json',dict(schema='Theory403AnalyticSourcePass-v1',source_actions=sa,consumer_pairs=sc,source_action_count=len(sa),consumer_pair_count=len(sc),reading_execution_credit=0,automatic_promotions=0))
write('producer-reopening-v1.json',dict(schema='Theory403AnalyticProducerReopening-v1',
 producers=[pin(p)for k in ['ancilla','haar','AF']for p in P[k]],
 applications=[dict(producer='M162minimalancilla',tests=[10,34,62,70],result='Supplies exactmatrixstate recovery withretainedancilla; compareactualh/state/expectation andoriginalphysicalclock separately.'),
 dict(producer='genuineDperiodHaar',tests=[52,84],result='Combines withindependentlyderived actualCperiod; weightedaverage andunweightedHaarmean differ, soFisherchart/periodnormalization mustcarryactualdensity.'),
 dict(producer='strict-orderBratteliAF',tests=[62,64,70],result='Changedinfinitealgebraembedding isactual. OldAFheat doesnottransfer untilgeneratorandboundedeigenoperator mapsareidentified.')],automatic_promotions=0))
write('trajectory-handoff-v1.json',dict(schema='Theory403AnalyticCanonicalTrajectories-v1',
 records=[dict(family=k,evidence_paths=v,positive_action='Execute thedeclaredreceiver constructor with allguards.',hostile_action='Promote missingoriginalstate/clock/mark or numericzero byproximity.',hostile_verdict='reject',consumer_independence_credit=1)for k,v in P.items()],
 learned_training=False,reinforcement_enabled=False,root_evaluation_required=True,automatic_promotions=0))
write('effort-v1.json',dict(schema='Theory403AnalyticEffort-v1',unit='relative substantive effort estimate, not elapsed billing',
 units=dict(paper_to_changed_execution=63,other_new_mathematics=24,semantic_guard_qualification=15,reading_and_packaging=12),
 paper_examples=['Euler-integralK3periodandFishermetric','Ammann-BaractualHeisenbergspinconnection','BKMpositive-timeproductionandNPTcontinuation','JRYwhole-lawMellinandscaleobjective','Q-processactualstate/clocktransform','sourcefinite-machineeventlowering','insertion/perfectionderivedcomparison'],
 substantive_total=102,paper_fraction_substantive=63/102,source_reading_credit=0,duplicate_consumer_credit=0,unchanged_replay_credit=0,minimum25percent_met=True))
write('advisory-packet-v1.json',dict(schema='Theory403AnalyticAdvisory-v1',authority='advisorywrittenandcomputational; rootadjudicationrequired',
 baseline='6bf1f2d446055afa896370dc20d8a3fed145f769',blind_freeze=pin(BASE/'blind/freeze-manifest-v1.json'),
 tests=len(records),inherited_tests=21,discussion_tests=1,pending_literal_rows=len(lr),semantic_families=len(F),
 source_actions=len(sa),source_consumer_pairs=len(sc),discovery_consumer_pairs=len(dc),full_parents_closed=0,native_ports=0,Lean_new_proofs=0,automatic_promotions=0,
 primary_new_discoveries=['GenuineK3hypergeometricODE/rationaltails and positiveperiodFishermetric','ActualgeometricHeisenbergspinconnection andvectorseam/harmonicforceobstruction','Boundedfiniteentropy infiniteinitialproduction, positive-timeweightedtaildomain','Actualh-transformgroundstatevsconstantreference mismatch','Whole-lawMellinrecurrence anduniformidentifiablescaleobjective','Literalfinite-machineoriginalevent andcorrectedsumerrorbudget','Perfectioncotangentcone andall-degreeTor'],
 files=['primary-proofs-v1.md','per-test-results-v1.json','proposed-records-v1.json','family-applicability-v1.json','literal-results-v1.json.gz','source-action-results-v1.json','discovery-consumer-results-v1.json.gz','producer-reopening-v1.json','trajectory-handoff-v1.json','effort-v1.json'],
 recurrent_lanes=dict(blind='Rootsealedfreezeconsumedbeforecorpus.',paper='Source-to-changedexecution estimate63/102; allownedsourceactions qualified.',trajectory='13canonicalfamilies handedtoroot; no localtraining.',surprise='PeriodFishermetric, spinconnection, h-reference andderivedperfection reopen otherlineages.'),
 strongest_successor='Actualmarkedclass-to-equations use ofthecertifiedK3period andgeometriccomparison; originalnormalstate/clock andnativeglobalprogram; allLlogLproductiondomain andsameoriginalderivedcoefficientmaps.'))
print(json.dumps(dict(tests=len(records),literal_rows=len(lr),families=len(F),sources=len(sa),source_pairs=len(sc),discovery_pairs=len(dc))))
