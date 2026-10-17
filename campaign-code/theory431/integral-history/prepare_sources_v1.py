from common_v1 import *
OLD=R/'campaign-code/theory430/integral-history'
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
role=read('campaign-code/theory431/opening-engineering/projection-v1/integral-history-view-v1.json');rec={r['family_id']:r for r in read(D/'mathematical-family-records-v1.json')['records']};byord={r['ordinal']:i for i,r in enumerate(read(D/'per-test-results-v1.json')['rows'])}
apps=[
('1607.03654v2','campaign-code/theory430/integral-history/sources/interval-1607.03654.pdf','AppendixA, printedpp25-26, suspended barcoalgebra signs','cup','Cofree recursion extends the actual initializedF/h; universal tensor-length induction is proved locally, not imported as a theorem about this receiver. Ninety-four exact changed arity2..5 checks.',['ainfinity-output-v2.json','ainfinity_v2.py']),
('1607.03654v2','campaign-code/theory430/integral-history/sources/interval-1607.03654.pdf','Theorem1.3, printedp7, ordered iteratedintegrals','connection','Polynomial curved-path recursion, exactsubdivision/gauge and operatornormtails on actualrank8connection. Whole-fibre supmetric hypothesis of23831 remains unfulfilled.',['curved-path-output-v1.json','curved_path_v1.py']),
('2105.08025v3','campaign-code/theory430/integral-history/sources/cup-i-2105.08025.pdf','Definition7/Theorem10 and proofSection8','postnikov','New nonconstantframe transport adapts the exact subsetformula, with gauge/descent proof and curvedtriangle hostile. ActualglobalP3/k4 is still absent.',['twisted-descent-output-v1.json','twisted_descent_v1.py']),
('2609.19341v1','../poly-assist/sources/arxiv/2609.19341v1/source/hodge_realization.tex','lines409-574, boundarycone/shiftedW/F','localization','Actualblowup charts and residue/Gysin/F2cohomology implement part of the mechanism. Sourcecurve/unipotentvariation theorem is not a surfacecomparison; globalCechgluing remains.',['log-blowup-output-v2.json','log_blowup_v2.py']),
('OAI376','../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex','lines145-285, seven-rule recorder table and invariants','machine','Actualtwo-law finite machine lowered by seven-ruleAST with exactcompressedscan proof, changedvalid and nestedREFINE/REJECT. Nativehistoricalvalidator caps and physicalclock are not bypassed.',['recorder-output-v2.json','recorder_v2.py']),
('2610.02987','../poly-assist/sources/arxiv/2610.02987/source/chainext.tex','lines956-1029, Proposition integral cohomological fillings and proof','unit','Actualsignedstrand25 cochains f=f0+deltaa use the sourceF/Z correction withg=0 and centeredlift. Three changed integral-coboundary cases preserve target exactly; naivecoordinate rounding is hostile. This is separate from the new PBWHomcoherence formula.',['integral-cochain-fill-output-v2.json','integral_cochain_fill_v2.py']),
('candelori-1712.02437-SIGMA2018','campaign-code/theory431/integral-history/sources/chevalley-weil-sigma18-071.pdf','Theorem3.1 printedp4; no ramification/orbifold terms','marking','Conditional on actualrootC49unramifiedQ8cover, source multiplicities and independent cellular Eulercharacter give actualrationalrepresentationtype. Abstract98model/projections are checked; literal98marking andoldQ8 identification are not constructed.',['q8-chevalley-weil-output-v1.json','q8_chevalley_weil_v1.py'])]
rows=[]
for sid,p,anchor,k,desc,ev in apps:rows.append(dict(source_id=sid,source_body=pin(p),exact_anchor=anchor,actual_execution=True,actual_source_to_execution_boolean=True,family_id=k,actual_receiver=rec[k]['actual_receiver'],consumer_test_ordinals=rec[k]['consumer_test_ordinals'],new_implementation_and_hypothesis_comparison=desc,implementation_evidence=[pin(D/n)for n in ev],prospective_questions=pin(D/'search-freeze-v1.json'),authority='new receiver-local source adaptation; independent review and rootadmission required',native_composable=False,original_source_predicate_closed=False,reading_setup_and_generated_rows_credit=0,automatic_promotions=0))
write('source-to-execution-v1.json',dict(schema='Theory431IntegralSourceToExecution-v1',rows=rows,receiver_execution_families=7,unique_source_bodies=6,shared_families_counted_once=True,automatic_promotions=0))
write('source-body-verification-v1.json',dict(schema='Theory431IntegralExactSources-v1',sources=[dict(source_id=s,body=pin(p),exact_anchor=a,read_selected_body=True)for s,p,a,k,d,e in apps]+[dict(source_id='2609.23831v1',body=pin('../poly-assist/sources/arxiv/2609.23831v1/source/groupoid_sewing_holonomy_rough_paths_final.tex'),exact_anchor='235-280 and2557-2640',actual_execution=False,result='Wholefibre supmetric fails for distinctlinear maps; operatornorm estimate is proved separately.')],mirror_read_only=True,external_new_primary_url='https://sigma-journal.com/2018/071/sigma18-071.pdf',chronology='Original12retrieval questions frozen before own constructors. Root changedC49cover triggered later primaryChevalley-Weil search/read before its conditional exact characteradapter.',automatic_promotions=0))
ifs=read(D/'interface-applications-v1.json')['families'];mapping=[14,21,31,0,1,1,0,14,31,32,24,26,2,29,15,2,14,5,1,26,36,1,37,37,12,13,8,6,4,17,16,33,8,11,3,19,20,19,27,18,22,22,27,19,27,20];orig=[]
for i,o in enumerate(read(OLD/'original46-source-comparisons-v1.json')['rows']):
 z={k:v for k,v in o.items()if k not in['current430_hypothesis_comparison','historical_comparison','current_interface_application']};z.update(current431_hypothesis_comparison=ifs[mapping[i]]['current431_receiver_local_comparison'],historical_comparison=ref(OLD/'original46-source-comparisons-v1.json',f'/rows/{i}'),current_interface_application=ref(D/'interface-applications-v1.json',f'/families/{mapping[i]}'),actual_execution=False,guard_comparison_only=True);orig.append(z)
write('original46-source-comparisons-v1.json',dict(schema='Theory431IntegralOriginal46SourceComparisons-v1',rows=orig,actual_source_executions_separately_registered=pin(D/'source-to-execution-v1.json'),automatic_promotions=0))
# The first sentence is the new source-specific applicability pass; original source predicates follow by pinned record.
N={
'1212.4375-first-order-lumpability':'Reversible recorder retains history rather than making its nonlumpable projection Markov.',
'2401.04477v3':'New flat-frame cup-i descent needs an actualglobalP3 model; finite chart conjugacy is not a cylinder-equivalence theorem.',
'2603.26321v2':'History-dependent recorderlatency survives source representation changes; retaining registers does not identify physical time.',
'2609.09509v2-stable-kernel-twist':'Local log/Gysin data do not identify the same nonzero conductor kernel required for twisting.',
'2609.14957v1-conditional-fibre-law':'Exact recorder retains both conditional-law registers and source bits; fibre projection still requires its conditional hypothesis.',
'2609.15486v1':'Allarity rational quasi-isomorphism remains nonpositive and has no source sharpentropy/domain authority.',
'2609.17703v1-prym-polarization':'ConditionalgeometricQ8type permits rationalcopies but selects no primitivePrym or polarizedmarkedsubobject.',
'2609.17802v1-conditional-coupling':'The exactsevenrule lowering preserves the maximal finitepairlaw while changing latency; continuouscoupling and physicalclock hypotheses remain.',
'2609.19115v1-Green-separator':'Actual0.60countersector is a finiteweightedprimal, not a fullGreen/resolvent separator.',
'2609.19560v1':'PBWrelatorHomcoherence is integral only through actualunitfactors; no uniformfieldtointegral syzygy inference.',
'2609.20517v1':'Curvedpath operatornorm controls a retainedconnection; it does not identify Work2weightednorm with geometricCayley-Menger metric.',
'2609.20556v1':'DependentDPPconditioning now remains nestedREJECT through recorder lowering, preserving the originalconditioning guard.',
'2609.21271v1-block-inversion':'The0.59globalcertificate and0.60primal use actualfiniteperiodmatrix, with no fullcable blockinverse claim.',
'2609.21620v1':'New192sector inequalities extend only the actualparameter interval; source spectralsharpness is not promoted.',
'2609.22685v1':'Newsevenrule syntax executes finite arithmetic source transitions but does not compile the continuousdensity observer.',
'2609.23831v1':'Curvedpolynomial transport has an independentoperatornorm tail; whole-fibre supremum metric remains infinite, so generalsource sewing is still blocked.',
'2609.23871v1':'Nonconstantflatframe descent is now constructed; globalfirstk4/Sq2nullhomotopy andPostnikovidentification remain unsupplied.',
'2609.23941v1':'Actualblowup overlap andGysin are local/cohomological; sourceproperconductor/degeneration cycle is not obtained.',
'2609.24951v1-polynomial-Shapiro':'ConditionalC49freeQ8 regularrepresentations require complexcurvecover; originalpolynomialShapiro degree/coefficient hypotheses remain distinct.',
'2609.27916-polarized-lattice':'RationalQ8 isotypicdimensions do not choose an integral polarizedlattice or its saturation.',
'2609.30236v1':'Allarityrationalmap repairs multiplication without supplying positiveanalytic generators or filteredtransition bounds.',
'2609.30700':'Actualprismhomotopy now feeds a cofree-bar allarityextension; the sourceweakhomotopy alone did not prove that extension.',
'2609.30976':'Newcurvedpath same-endpointdefect requires any period/Floer pullback to preserve actualcurvature and branches.',
'2609.31389':'The0.60actualwinnercountersector changes optimization, not the completed hollow-rounding theorem into a fullfan certificate.',
'2609.33826-integral-transfer':'PBWpair/braidHomcoherence is finite; new integralcochain correction preserves coboundary with explicitwitness, not uniformmodulelinearity.',
'2610.01731':'CM15complement is analyticopen but contains no algebraicopen in fixedmixedcarrier; sourceproper/open transfer must respect this corrected guard.',
'2610.01948':'MarkedF2sectiondenominator3 andactualcochaindenominator81 distinguish cohomology and literalrepresentatives, retaining integralbranch guards.',
'2610.02987':'TheactualsourceF/Z correction is executed on three signedstrand25cochains; directrounding changescoboundary. PBWcoherence is a distinct Homargument.',
'2610.06136-fractional-Gamma-kernel':'Sevenrule recorder is finite rational. AnalyticinverseGamma prefixservice does not supply nativecontinuousdensity or physicaliid source.',
'DLMF7.7.1-and8.4.6':'Analytic specialfunctionprefix bounds are separate from oursourceAST; no fixedphysicaltime or nativeGamma call is inferred.',
'DLMF8.8.5-inherited-positive-series':'PositiveCDFseries now supports analyticprefixreceipts, while recorderlowering does not enumerate its infinite arithmetic tail.',
'OAI376':'Theliteral sevenruleAST is applied to the combinedfinite machine with exactrunlengthscan proof and nestedREFINE/REJECT.',
'Stacks07HQ':'Actualintegercochain correction andPBWcoherence are not ordinaryWittV/F/restriction maps.',
'brown-higgins-sivera-20231109':'Flatlocalframecup-i is explicit, but basedcrossedmodule words/globalattaching maps are still needed.',
'bruin-flynn-testa-1401.0580-genus2-3torsion':'RootC49three-torsion cover is concrete but distinct from requestedgenus2conductor/gluing divisor; no carrieridentification.',
'cantor-af-2610.01460':'Freelyindexed actualGamma x373kernel fails atfixedpoint; approximatewindowstates are nontight, soAFsurrogate gives no originalnormalPFmap.',
'carry-2609.19299v1':'LocalF2/logchart construction retains sectiondenominator3; no integraltranslationinvariant section appears.',
'conditional-dpp-2609.20556':'Recorder preserves exactconditionalDPP rejection instead of replacing it with the dynamichistorylaw.',
'dembele-honda-tate-2023-dieudonne-kernel':'ConditionalcomplexQ8cover representation has no finitecharacteristicDieudonne specialization or kernel authority.',
'dlmf-gamma-beta-2026-10-15':'AnalyticBeta inverseprefix has declaredindependentstreams; ourrationalrecorder does not produce their physicalindependence or normalize periodmaps.',
'farsi-1701.05321v1':'Newactualorbitkernel obstruction tests a source-to-boundary candidate before spectraltriple analogies; originaloperator/state map remains.',
'finite-transfer-2609.27799':'Full84F2pullback is rational and contravariant; ordinaryfinite transfer does not make its residue sectionintegral.',
'frauendiener-klein-1510.09063':'ConditionalC49Q8characters lack actual98cycles and perioderrors; numericalquadrature still needs those exactmarking/branch inputs.',
'gardella-tracial-amenability-2024':'Near-equivariant finite373windowstates lose tightness onorbitindex; tracialamenability hypotheses cannot manufacture normalstate return.',
'hatcher-AT-20261016':'Completedpi5 is retained, andnewnonconstantframecup-i tests itsnextlocalcochain gate without claimingglobaltower realization.',
'hesselholt-big-de-rham-witt-notes':'CharacteristiczeroF2/logresidue data is not deRham-Witt; sourceF/V/inverselimit maps remain.',
'huybrechts-K3-Picard-injectivity-Chow':'ConditionalQ8curvecover andmarkedF2cohomology supply no K3Picard/Chow map or propertargetcycle.',
'kerz-saito-2015-finitefield-chow-modulus':'MixedCM15algebraicopen obstruction andcomplexlogresidues do not satisfy finitefieldmodulus/effectivity data.',
'lang-1998':'The originalboundarycandidate now fails a preciseequivariantprobability test; analyticoperator/core/reference must still be specified.',
'milne-JV-Jacobian-divisorial-correspondence':'ActualC49deckcover supports rationalrepresentationtype, but no chosenoldrank4 Jacobianhomomorphism orfull98markedtransfer.',
'milne-abelian-varieties':'OldCM15complement remainsanalyticopen; totalreality blocks its being an algebraicopen ofthefixedcarrier. Compactalgebraicprojector does not repairthat.',
'milne-cft-v403-II3':'FreeQ8cellular Eulercharacter gives conditionalregularrepresentationtype; no originalarithmetic normshift or integralgluing is identified.',
'milne-monic-modular-integrality':'Rootorder-minus60 donorprojector remainsindex2/squaredcharacter; integralitycriterion does not extractprimitiveCM15tensorroot.',
'milne-svi-Riemann-integral-Hodge':'ActualmarkedF2cohomology is computed with admittedMHSsplit, butC49rationalisotypic type does not determine a Hodge/polarizedoldrank4 copy.',
'molin-neurohr-1707.07249':'C49Q8type is conditional and unmarked; periodalgorithm still needs literalcycles, branchcontinuation andcertified quadrature.',
'neurohr-thesis-2018':'Neither newF2chart norQ8character replaces full98periodmarking oranalyticenclosures.',
'nilmanifold-2609.40042v1':'Actualblowup/logresidue is not a nilmanifold invariantform theorem; globalgluing andnoninvariantpuncture classes remain.',
'ntnu-pi4s3-20261016':'The accepted sphereinput remains complete; flatframecup-i is thechangednextoperand, notglobalSq2nullhomotopy.',
'numerical-Cartan-2609.29598v1-polarized-integral-lattice':'NewCM15topology obstruction andconditionalQ8type do not turn a numericalfit into an integralpolarized marking.',
'pearson-bellissard-0802.1336v2':'Orbit-indexed373windowloss blocks this concretecontinuouskernel/state route; no spectraltriple/reference is inferred.',
'resolution-2609.24573v1':'Localblowup chart/Gysin construction advances actualresolution operands, but globalfilteredchain gluing andVtethers remain.',
'riesz-2609.24458v1':'New0.60radiuscounterexample is finitecochain data; no fullRieszbound without domain/norm identification.',
'schur-2609.34751':'Work2finite KKT/primal calculations do not supply wholeoperator Schurmemory orphysicalclock.',
't415-graph-bidomain-2609.18351v1':'The new orbit-indexedboundarykernel obstruction preserves the requirement of actualgraphoperator/domain/reference maps.',
't415-root-Cech-Cartier-2609.34819':'LocalCechlogform and F2section are characteristiczero; no Cartier/filteredcrystalline transition follows.',
'1607.03654v2':'AppendixA now supplies the exact bar language for allarityactualhistory recursion; Theorem1.3 separately feeds genuinelycurvedpath iteratedintegrals.',
'2105.08025v3':'The actualsubsetformula now descends through nonconstantQ8frames and rejectscurvedtriangle transports; globalP3remains distinct.'}
old={r['source_id']:r for r in read(OLD/'supplemental-source-comparisons-v1.json')['rows']};ids={z['source_id']for z in role['current_source_consumers']if z['source_kind']=='supplemental'};assert set(N)==ids,(ids-set(N),set(N)-ids)
srcpath=role['current_complete_inputs']['source_followups']['path'];src=read(srcpath);supp=[]
for sid in sorted(ids):
 i=next(i for i,x in enumerate(src['additional_source_followups'])if x['id']==sid);k=old[sid]['changed_receiver_family']if sid in old else'cup'if sid=='1607.03654v2'else'postnikov'
 matches=[j for j,r in enumerate(rows)if r['source_id']==sid]
 supp.append(dict(source_id=sid,current_source_watch=ref(srcpath,f'/additional_source_followups/{i}'),exact_original_hypotheses_and_applications_preserved=True,current_receiver_local_comparison=N[sid],changed_receiver_family=k,new_family_statement=rec[k]['statement'],family_evidence=rec[k]['evidence'],actual_execution=bool(matches),source_execution_records=[ref(D/'source-to-execution-v1.json',f'/rows/{j}')for j in matches],source_execution_credit=0,original_source_predicate_closed=False,automatic_promotions=0))
write('supplemental-source-comparisons-v1.json',dict(schema='Theory431IntegralSupplementalComparisons-v1',rows=supp,automatic_promotions=0));si={r['source_id']:i for i,r in enumerate(supp)};cons=[]
for z in role['current_source_consumers']:
 sid=z['source_id'];r=dict(**z,current_consumer_pass=ref(D/'per-test-results-v1.json',f'/rows/{byord[z['consumer_test_ordinal']]}'),original_consumer_interface_supplied=False,full_parent_closed=False,reference_expansion_execution_credit=0,actual_execution=False,execution_boolean_scope='This consumerjoin is not a separate implementation; explicit actual applications are linked in the sourcecomparison.',automatic_promotions=0)
 if z['source_kind']=='supplemental':r['specific_source_comparison']=ref(D/'supplemental-source-comparisons-v1.json',f'/rows/{si[sid]}')
 else:
  a=src['source_actions'][int(sid)];js=[i for i,x in enumerate(orig)if x['registered_producer_obligation']==a['registered_commitment_id']];assert js;r['specific_source_comparisons']=[ref(D/'original46-source-comparisons-v1.json',f'/rows/{i}')for i in js]
 cons.append(r)
write('source-consumer-passes-v1.json.gz',dict(schema='Theory431IntegralSourceConsumers-v1',rows=cons,actual_new_implementations=pin(D/'source-to-execution-v1.json'),automatic_promotions=0));print('PASS7sourceexecutions46literal',len(supp),'supplemental',len(cons),'consumers',flush=True)
