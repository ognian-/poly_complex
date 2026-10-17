from pathlib import Path
import json,gzip,hashlib,sys
D=Path(__file__).resolve().parent;R=D.parents[2];exec((D/'prepare_packet_v1.py').read_text().split('role=read(')[0])
role=read('campaign-code/theory428/opening-engineering/projection-v2/integral-history-view-v1.json');passes=read(own('per-test-results-v1.json'))['rows'];byord={r['ordinal']:i for i,r in enumerate(passes)};families=read(own('mathematical-family-records-v1.json'))['records'];fam={r['family_id']:r for r in families}
apps=[
('2609.19560v1','../poly-assist/sources/arxiv/2609.19560v1/source/main_arxiv.tex','448-531','unit','Implement finite integer weak contraction and second/third comparison homotopies using actual unit sections; source field theorem is not imported overZ.'),
('2610.01948','../poly-assist/sources/arxiv/2610.01948/source/2026-10-01_Invertible_sums_arXiv.tex','228-284','q8','Retained complementary section suppliesactualQ8matrices; originalpuncturedUaction,84residueblocksanddecktethersare independentlyderived geometricadapters, notunital-ringtheoremconclusions.'),
('2609.15486v1','../poly-assist/sources/arxiv/2609.15486v1/source/asymptotic_on_metric_graph_least_energy_sol.__Sep.14.tex','Green energy representation and477-535','cable','Fresh Green/Riesz variational mechanism adaptedtoactualfullHpluspolynomialspace; sourceDirichletKirchhoff/maximizer theorem notimported; endpointderivativehostile retained.'),
('2609.20517v1','../poly-assist/sources/arxiv/2609.20517v1/source/ch-general.tex','623-674','metric','Fresh positiveprincipalminor/Schur lemma executed onactualWork2phaseJacobianGram andQ8pullbackmetric, withchangedpositiveweights andPSDguards.'),
('2609.20556v1','../poly-assist/sources/arxiv/2609.20556v1/source/conditional_dpp.tex','conditional projection Schur kernel, full-row-rank hypothesis','choice','KeepactualconditionalDPP andoriginalMarkovmarginals inexactmaximalcoupling; newinjectivemovingprofilepushretainsTV insteadofoldobservercollapse.'),
('2609.23831v1','../poly-assist/sources/arxiv/2609.23831v1/source/groupoid_sewing_holonomy_rough_paths_final.tex','235-245 and2557-2673','thin','Extendactualcurvedtransport toglobalUandallQ8pullbacks; prove rank2gaugeobstruction andconstructrank16inducedconnection withorderedtransport.'),
('2609.30976','../poly-assist/sources/arxiv/2609.30976/source/Manuscript1.tex','1317-1373','thin','Freshcentralcurvature-shiftmechanism testedonactualrank2connection andtwoLagrangianfoliations; no prequantumline,unitarityorBKSclaim.'),
('hatcher-AT-20261016','campaign-code/theory427/integral-history/hatcher-AT-20261016.pdf','Example4.52 pp380-381, relativeHurewicz','postnikov','Adapt wedge/product relativehomotopyproof toactual3spherepairs; exactaffinedecktransport preservesintegralWhitehead signs. No wholeHiltonclassification imported.')]
rows=[]
for sid,body,anchor,k,application in apps:rows.append(dict(source_id=sid,source_body=pin(body),exact_anchor=anchor,prospective_questions=pin(own('search-freeze-v1.json')),actual_receiver=fam[k]['actual_receiver'],consumer_test_ordinals=fam[k]['consumer_test_ordinals'],family_id=k,new_implementation_and_hypothesis_comparison=application,implementation_evidence=fam[k]['evidence'],authority='source-informed receiver-local proof/checker; rootadjudicationrequired',native_composable=False,original_source_predicate_closed=False,new_paper_body_credit=0,reading_setup_and_generated_rows_credit=0,automatic_promotions=0))
write('source-to-execution-v1.json',dict(schema='Theory428IntegralSourceToExecution-v1',rows=rows,source_rows_counted_by_mathematical_family=True,automatic_promotions=0))
C={
'I0':'ActualWork2JacobianGram andQ8metricreceiveexactminor/CMbounds, buta commonoriginalmetricoperatorisstillabsent.',
'I1':'Signed24weakpaircoherenceisexplicit; originalbasedarithmeticgroupcellsandaugmentationcomparisonare notsupplied.',
'I2':'Newfull84affineQ8actionretainsresidueblocks; originalhigherdiagonal/cup identification remainsmissing.',
'I3':'Mixedpi5spherebracketsandactualdecktetherssupplyhigherdata; originalnonabelianorderedcharacteristicmapisnotproduced.',
'I4':'Globalrank16inducedconnectionretainsallQ8choices; originalgeometriccarrier/nativeoperationbinding remainsrequired.',
'I5':'Moving81profilelawhastrivialstabilizerandretainsTV; originalsharedphysicalclockisnotintroducedbycoupling.',
'I6':'Actualbuildinglatticepanelsintertwineoriginalgeneratorsonlywithmovingvertex; oldfixedstarpermutationfails.',
'I7':'Signed24unitsectionsandhigherhomotopiesarefiniteintegraloperations, notuniformsourcecoefficient/volume bounds.',
'I8':'PeerfinitePDtransitionandnewintegerhomotopiesuse differentrings; originalincomingd2cokernel/inversetowerremain.',
'I9':'Peerfixed-Xfilteredselectionspacerestrictsproperlifts; originalprime-to-psymbol/dlog/95mapstillmissing.',
'I10':'InjectivemovingprofilemapretainsalllabelTV; actualmetricJacobiansdonotidentifygeometric/cubevolumepriors.',
'I11':'Actual427prospectivesearchand20publiccallsretainauthorityguards; nolearnedpromotionornativeconstructionisclaimed.',
'I12':'PeerfractionalGammaextendsaselectedcall; originalpositiveexponentialDAGloweringofintegral/inverseprimitivesremains.',
'I13':'Full84affineactionhasactualtethersand5184seams, butoriginalorderedshadowcircuits/centralobserverremaindistinct.',
'I14':'ActualQ8tetherhomotopiesliveonU/X, notoriginaltreepathcliques orfixedgeneratorAndrewsCurtismoves.',
'I15':'PeeractualendpointmetricnarrowsCKdata; noall12common-timesolutionororiginalLog0/reciprocalinstructionexecution.',
'I16':'Actualmixedpi5pairsretainintegralhigherattachments; signed24exactnesscannoteraseoriginalcharacteristicmaps.',
'I17':'Weaksecond/thirdhomotopiesareactualfinitechainmaps, notoriginalendpoint-relativebased-freecylinderwithmonotoneconstants.',
'I18':'Exactmaximalcouplingretainsbothlawsandmovingprofiles; originalwhole-boxmeasurableselectorandfinehistoryfibresremain.',
'I19':'Actualrank16Q8connectionpreservesretainedchoices butnotoriginalConducheunique-liftorallsevenfillers.',
'I20':'RootC49rank30projectorisactualalgebraic;UcontinuousH1rankboundpersists, socomparisonrequiresanotheractualroute.',
'I21':'PeerfractionalGammacallandmovingcouplingdonotloweroriginaltag/stoppedcompiler, principal-logor floorseamguards.',
'G0':'Newconicintersectionandsameocticnorminputsaredifferentreceivers; original329residualclassnotconstructed.',
'G1':'Full84Q8actionhasnomarkedproper329targetcycle; exacttargetcoordinatesmustprecedeaspanclaim.',
'G2':'Newpi5sphereoperationdoesnotreplaceoriginalliteralblowupbranchparity, stricttransformandexceptionaldata.',
'G3':'PeerCartier/PDtransitionremainsfinitewithitsownring; originalfulltwo-termderivedfibre/nilpotentsremain.',
'G4':'RootactualC49projectorandelliptictransferdonotgiveoriginalKSClifford/twist/codimensioncomparison.',
'G5':'TwoactualLagrangianfoliationsareleafwiseflatforarank2connection, butprequantum/BKS/Floerbranesanddiskcountsareabsent.',
'G6':'OriginalU/XaffineactionretainsresidueandLaurentseams; rootactualocticcohomologicalnormdoesnotidentifyoriginalconstantTateboundarymarks.',
'G7':'Smooth-familyGysincomparisonisactual,butoriginalReesfinitegeneration/flatcentralfibreandorientedvaluationinputarenotproved.',
'G8':'PeerlocalconductortangentsintegratewithoutglobalCech; rank16UconnectionisnotoriginalcompactifiedJacobiangluing.',
'G9':'C49rank30nonprincipalalgebraicfactorhasintegralgluing,butnooriginalHermitianpropercyclebasisfollows.',
'G10':'Integralpi5pair signsandQ8decktethersdo notsupplyproperGaledivisorsorordinaryChowtarget.',
'G11':'InheritedrealCM19operatoriscompleted; new84metricdoesnotprovideimaginaryCMfield/type/properoutsideseed.',
'A0':'ActualQ8gaugefailureandmetricchoicecovariancearetwoexplicitdifferenttensors; originallowerjetdualitystillneedsactualchartmap.',
'A1':'NewRayleigh26.91273534isafull-domainuppertrial,notsharpquantum/geometricconstantortransportedequalitycase.',
'A2':'Peernewnoncentralentropyhascoreguards; lowerenergytrialandmaximalcouplingdonotgiveoriginalarbitraryancillaBKMdomains.',
'A3':'Newrational-logtrialenergiesandactualC49periodrowdonotproveoriginalRDICcontour/weakstaranalyticitydomain.',
'A4':'ExactnewKKTchamberandphaseJacobianGramareoptimizationdata, notoriginalgap-separatedspectralderivative.',
'A5':'Actualendpointmetricandfull-domaintrialstilllackphysicalALEprism/weightedenergy/clockintertwiner.',
'A6':'Movingprofilelawretainslabeldependence; peerfractionalGammaadapterdoesnotmakeoriginaljumplegsindependent.',
'A7':'ActualMarkov/DPPcouplingandpositiveGramSchurboundsarefiniteotherreceivers, notoriginalpositiveThorinapproximationwithtailerrors.',
'A8':'NewenergytrialretainscorrectW butnotoriginalcontactheatcoefficientsorvolume-normalizedshortgeodesicexpansion.',
'A9':'InjectiveprofileTVandbuildingmassescapeareexplicitstatecontrols; originalGammajumpcorelowersemicontinuouslimitsremain.',
'A10':'Actualglobalcurvatureandorderedbuildingdirectionsdonotsupplyoriginalcontacttracemajorantsorcriticalu3residueinterchange.',
'A11':'EnergytriallosesnormisometryandpeerordinaryconeMarkovroutefails; originaltwoCPmapsstillneedallLipschitz/reference/generator/clock squares.'}
p='campaign-code/theory427/integral-history/original46-source-comparisons-v1.json';old=read(p)['rows'];assert set(C)=={r['id']for r in old}
orig=[]
for i,r in enumerate(old):orig.append(dict(id=r['id'],original_source_action=r['original_source_action'],registered_producer_obligation=r['registered_producer_obligation'],literal_source_hypotheses=r['literal_source_hypotheses'],literal_source_guards=r['literal_source_guards'],current428_hypothesis_comparison=C[r['id']],exact_missing_original_input_retained=r['exact_missing_original_input_retained'],historical_comparison=ref(p,f'/rows/{i}'),original_source_action_executed=False,original_completion_predicate_closed=False,new_source_theorem_automatically_imported=False,source_execution_credit=0,automatic_promotions=0))
write('original46-source-comparisons-v1.json',dict(schema='Theory428IntegralOriginal46SourceComparisons-v1',rows=orig,new_original46_executions=0,automatic_promotions=0))
S={
'lang-1998':'ActualmovingprofileG81isnotbinaryCantor/XOR; energy-adaptedcablebasisdoesnotidentifyintegralHaarlattice.',
'pearson-bellissard-0802.1336v2':'Newfullcabletrialstrictlylowersenergyatfixedreadoutbutchangesnorm; nooriginalnonproductCantorDirichletdomainmap.',
'farsi-1701.05321v1':'Actualbuilding21chambersareQ2latticeflags, nothigher-rankgraphfactorizationorirreducibledecoratedpaths.',
'carry-2609.19299v1':'Movingnonzero81profilepushretainsfullTV; coarsezero-profileobserverdoesnotdeterminecorrelatedcarryhistory.',
'riesz-2609.24458v1':'Newactualtrialchangesnormanddoesnotrepairoriginalmodularadjoint/statepreservingalgebrainclusion.',
'resolution-2609.24573v1':'Signed24pairthirdhomotopiesandmixedpi5dataremainseparatefromoriginalaugmentedgroupresolution.',
'schur-2609.34751':'Newsource20517SchurlemmaexecutesonactualWork2Gram; thisisnotoriginalcube/gasketstateinequality.',
'nilmanifold-2609.40042v1':'GlobalUcurvature/Q8inductionretainsallbranchesbutdoesnotconstructcentralHermiteevolvingnilmanifoldcore.',
'conditional-dpp-2609.20556':'NewmaximalcouplingusesactualconditionalprojectionkernelandMarkovlaw; injectivemovingprofilepushpreservesTV8/11.',
'cantor-af-2610.01460':'Newactualbuildinglatticeactionrequiresmovingvertices; noAFamenableactionorPFnormalstatefollows.',
'finite-transfer-2609.27799':'Finiteweakpaircoherenceisactualintegraltransferdata; uniformnonproductcup/geometriccomparisonremains.',
'kerz-saito-2015-finitefield-chow-modulus':'PeerfilteredselectionspaceobstructiondoesnotconstructproperfinitefieldChowcycleorcharacteristiczerocomparison.',
'gardella-tracial-amenability-2024':'BoundaryUIfailurepersistsundernewmovingpanelgeometry; peerentropydoesnotidentifyPF-preservingamenableaction.',
'2609.21271v1-block-inversion':'Energyadaptedtriallowersformwithnormcorrection; fullgenerator/resolventmemoryandinitialdetailnoteliminated.',
'1212.4375-first-order-lumpability':'InjectivemovingprofilesnowretainalllabelTV; exactcouplingdoesnotmakeoriginalprocessesdynamicallylumpable.',
'hesselholt-big-de-rham-witt-notes':'PeerCartiertransitionisnotordinarylength4WittV; originalcoefficient/FrobeniusvarianceandNygaardlimitsremain.',
'milne-abelian-varieties':'RootnonprincipalC49factorisactualup-to-isogenygeometry; nooriginal95filtered/polarizedgroup-schemecorrespondence.',
'2609.14957v1-conditional-fibre-law':'Actualmovingprofilelawhastrivialstabilizerandconditionaldeltafibres; originalinitializedhistory/cochainclockmapremains.',
'2609.17802v1-conditional-coupling':'ExactmaximalcouplingnowretainsoriginalMarkovandDPPmarginals; nativephysicalclockandmeasurableinfinitefibreextensionremain.',
'2609.19115v1-Green-separator':'Rootactualsixdualellipticrowandrank30factoraredifferentfromoriginalGreen/separatorcomparison; UcurveH1boundstillholds.',
'2609.09509v2-stable-kernel-twist':'Actualocticnormlatticeandhigherjetsretainoriginalstablekernel/twist distinction; no rationaldescentfromcharacterdata.',
'2609.17703v1-prym-polarization':'Rootrank30algebraicfactorretainsnonprincipalpolarizationtypeandgluing; originalWork2/polyperiodmapstillmissing.',
'2609.27916-polarized-lattice':'Primitiveunimodularrank14isnotHodgestable; newrank30factorispolarizedwithnontrivialgluing, notdimension-onlyoriginal84identification.',
'2609.33826-integral-transfer':'Signed24weakcontractionsandpaircoherenceareintegeroperations; noactualarithmeticorC8normcomparisonhasbeensupplied.',
'2609.24951v1-polynomial-Shapiro':'ActualQ8deckseamsandlatticepanelsdonotgivepolynomialShapiroresolutionoforiginalbasedarithmeticcells.',
'numerical-Cartan-2609.29598v1-polarized-integral-lattice':'NewactualGramprincipal-minorboundsareexactmetrics; nooriginalCartan/polarizedgeometriccomparisonfollows.',
't415-graph-bidomain-2609.18351v1':'Newtrialretainsactualfullflux/derivativedomainbutchangesnorm; originalphysicalbidomain/clockintertwinerremains.',
'2401.04477v3':'ActualU/Xbasedaffinetethersandmixedpi5bracketsareexplicit; originalconfigurationcover/V,K,Lcoefficientmapnotconstructed.',
'2603.26321v2':'Energyadaptedreadoutmapdoesnotrepairoriginalforward-power/inverse-wordcompressionorproducecommutingstrictpair.',
'2609.21620v1':'ActualWork2JacobianGramandQ8pullbackmetricaredistinctpositiveinputs; common-framegeometricperiod/symplecticderivativemapmissing.',
'2609.23871v1':'Newmixedpi5classesareinfiniteorderbutdo notidentifyoriginalHeisenbergB0/O8obstructionfunctors.',
'2609.23941v1':'Full84affineactionandrootC49projectorarenotcoupledfivefoldsaturatednormalizationwithoriginal134marks.',
'2609.30236v1':'Peerfixed-Xfilteredselectionspaceisbounded; actualcoefficientchangingpolar/deRhamliftwithoriginal95stillrequired.',
'OAI376':'PeerendpointmetricandfractionalGammacalladdactualinputs; initializedall12common-timeflow/tapeclockstillabsent.',
'bruin-flynn-testa-1401.0580-genus2-3torsion':'RootactualC49elliptictransferandnewconicintersectionsdonotconstructtheoriginalC6toGdegree3Prymnormmap.',
'dembele-honda-tate-2023-dieudonne-kernel':'PeerfilteredselectionrankobstructiondoesnotidentifyoriginalpolarizedDieudonnekernelor95marking.',
'dlmf-gamma-beta-2026-10-15':'PeerfractionalGammaadapterisnewselectedlawoperand; originalnativeEML/stoppedclockcompilerstillneedsbinding.',
'huybrechts-K3-Picard-injectivity-Chow':'NoactualprincipalfunctionsforK3relationsarise fromnewQ8/highermaps; properK3/degree/fixedpointguardsremain.',
'milne-JV-Jacobian-divisorial-correspondence':'ActualC49rank30projectorisgraphcorrespondenceandelliptictransferisgeometric; originalUhighrankcontinuousrouteisstillblocked.',
'milne-monic-modular-integrality':'ActualocticGysin/normcomparisonpreservesintegralcohomologybutdoesnotproduceoriginalmodularcycleequations/Qdescent.',
'milne-svi-Riemann-integral-Hodge':'Actualnonprincipalrank30Hodgestructureispossiblewhereunimodularrank14isnot; originalcommonintegralHodgecorrespondencemissing.',
'molin-neurohr-1707.07249':'Newactualsixdualellipticperiodrowisgeometric; full49differentialmatrixandoriginalWork2cycletransportremain.',
'neurohr-thesis-2018':'Rootellipticpush/transfercomputesactualmarks; nofullGaussManin/originalpolytransportisprovidedbyour84action.',
'frauendiener-klein-1510.09063':'ActualC49newdualperiodrowisavailablebutnotfullgeometricperiodoperator; originalUconnectionisadifferentreceiver.',
'2609.19560v1':'Actualsigned24unitsectionsyieldsecondhomotopiesandPBWpairthirdhomotopies; finiteweakcoherenceisnotuniformmodulelinearity.',
'2610.01948':'Retainedsectionnowfeedsfull84affineactionanddecktethers; originalarithmeticmetricconnectionstillneedsactualcomparison.',
'2609.22685v1':'Newenergytrialpreservesold85readoutsbutchangesnorm; noStinespringstate/generatoridentityororiginalPFidentification.',
'2610.02987':'Actual24unitfillersandpaircoherenceextendfiniteintegerdata; originaluniformaffinecorrectionboundandliftingvolumeremain.',
'brown-higgins-sivera-20231109':'ActualU/Xretractionandmixedpi5actionareexplicit; globaltwistednextk5representativestillneedsfirstk4compatibility.',
'2610.06136-fractional-Gamma-kernel':'Peernewfractionalnormalizeroperationdoesnotbindoriginal81history/clock; movingcouplingretainsfinedataforfuturebinding.',
'Stacks07HQ':'PeeractualPDtransitionmustretaindividedpowers; signedintegercontractionsdonotconstructcrystallinePDthickeningmaps.',
'DLMF7.7.1-and8.4.6':'Selectedhalf/fractionalGammabranchesarenewpeeroperands, notwholeFoxHanalyticcontinuationororiginalDAGlowering.',
'DLMF8.8.5-inherited-positive-series':'InheritedpositiveGamma seriesremaininput; nooriginalinverseclockproducedbynewfinitecoupling.',
'2609.20556v1':'Newactualmaximalcouplingretainstwooriginalconditionalmarginalsandmovingnonzeroperiodprofiles; sourceSchurfullrankguardkept.',
'2609.23831v1':'ActualglobalUconnectiongives6Q8gaugeobstructionsandrank16inducedrepair, retainingorderedcurvatureandtransportvariance.',
'hatcher-AT-20261016':'NewrelativeHurewiczproofgivesinfiniteordermixedpi5pairs; exactaffineactionnotfullPostnikovclassification.',
'ntnu-pi4s3-20261016':'Inheritedpi4F2moduleunchanged; newintegralpi5mixedbracketscannotbeidentifiedwithmod2Hopfclasses.',
'milne-cft-v403-II3':'Rootactualcohomologicalnormimageindex8usesoppositeshiftvariancefromhomologicalPBWstrands; actualC8mapstillrequired.',
'2610.01731':'InheritedCMrealoperatorremainscompleted; newlattice/connectiondataarenotimaginaryCMtype,QdescentororiginalmarkedH1cycle.',
't415-root-Cech-Cartier-2609.34819':'PeerCartiertransitionretainssemilinear/perfectfieldguards; originalCech/solid/coefficientcomparisonnotprovidedbyQ8maps.'}
sp=role['current_complete_inputs']['source_followups']['path'];source=read(sp);selected=role['current_source_consumers'];ids={x['source_id']for x in selected if x['source_kind']=='supplemental'};assert ids==set(S),(ids-set(S),set(S)-ids)
supp=[]
for sid in sorted(ids):
 i=next(i for i,r in enumerate(source['additional_source_followups'])if r['id']==sid);supp.append(dict(source_id=sid,current_source_watch=ref(sp,f'/additional_source_followups/{i}'),exact_original_hypotheses_and_applications_preserved=True,current_receiver_local_comparison=S[sid],source_execution_credit=0,original_source_predicate_closed=False,automatic_promotions=0))
write('supplemental-source-comparisons-v1.json',dict(schema='Theory428IntegralSupplementalSourceComparisons-v1',rows=supp,automatic_promotions=0));si={r['source_id']:i for i,r in enumerate(supp)}
rows=[]
for r in selected:
 sid=r['source_id'];kw={}
 if r['source_kind']=='supplemental':kw['specific_source_comparison']=ref(own('supplemental-source-comparisons-v1.json'),f'/rows/{si[sid]}')
 else:
  src=source['source_actions'][int(sid)];js=[i for i,z in enumerate(orig)if z['registered_producer_obligation']==src['registered_commitment_id']];assert js;kw['specific_source_comparisons']=[ref(own('original46-source-comparisons-v1.json'),f'/rows/{i}')for i in js]
 rows.append(dict(**r,**kw,actual_current_pass=ref(own('per-test-results-v1.json'),f'/rows/{byord[r["consumer_test_ordinal"]]}'),original_consumer_interface_supplied=False,full_parent_closed=False,reference_expansion_execution_credit=0,automatic_promotions=0))
write('source-consumer-passes-v1.json.gz',dict(schema='Theory428IntegralSourceConsumerPasses-v1',rows=rows,actual_new_implementations=pin(own('source-to-execution-v1.json')),automatic_promotions=0));print('PASS8sourceapplications46literal60supplemental',len(rows),'consumers')
