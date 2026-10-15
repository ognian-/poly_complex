"""Receiver-local joins. Repeated consumers receive no experiment/source credit."""
from pathlib import Path
import json,gzip,hashlib,re,datetime,ast
D=Path(__file__).parent;cache={};pins={}
def read(p):
 p=str(p)
 if p not in cache:cache[p]=json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p))
 return cache[p]
def pin(p):
 p=str(p)
 if p not in pins:
  b=Path(p).read_bytes();pins[p]={'path':p,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
 return pins[p]
def ref(p,ptr):return {'manifest':pin(p),'json_pointer':ptr,'full_record_preserved':True}
def deref(r):
 d=read(r['manifest']['path'])
 for k in r['json_pointer'].strip('/').split('/'):d=d[int(k)]if isinstance(d,list)else d[k]
 return d
def save(n,d):
 b=(json.dumps(d,indent=2,sort_keys=True)+'\n').encode();p=D/n
 if n.endswith('.gz'):
  with gzip.GzipFile(filename='',mode='wb',fileobj=open(p,'wb'),mtime=0)as f:f.write(b)
 else:p.write_bytes(b)
M={}
def add(k,f,result,residual,source=None):
 M[k]={'id':k,'evidence':[pin(D/f)],'new_receiver_local_result':result,'precise_missing_original_producer':residual,'source_mechanism':source,'automatic_promotions':0,'root_adjudicated':False,'native_composable':False}
add('npt','normalized-npt-gradient-output-v1.json','The entire1457-dimensional quotient gradient is now recomputed AFTER exact mass normalization of final417. Two exacttrace1 positiveNPT steps strictly decrease the normalized quotient to2.6198942518662171744..., with negative directional derivatives. This supplies the specifically missing normalizedgradient operand.','Stationarity,globaloptimum,allspatialvariations,originalsmooth/Floer/physicalmetric andoffdiagonalM54 resetextension remain. Other unselected411--413 historicalpoints are not audited.','2609.15902v1 Frechet/BKM logarithm on actualstate')
add('mellin','noninteger-mellin-output-v1.json','The actual original selectedGamma law now executes rational noninteger offsets1/2,3/2 at integerselectionshapes1,2. PositiveGamma/Tonelli reduces thekernel to finitepowers; explicit positive tails certify requestederror1e-8. Exactstrip boundary anddivergentrequests reject.','Generalnonintegerselectionshape,complexMellin,fulldensity/score andnativeanalyticprimitives remain; finitebudgetrefusal and precisiondeterioration nearstripboundary retained.','2609.22952v1 Gamma integral/Tonelli')
add('clock','clock-rescaling-output-v1.json','The exact originalB81 andunequalPF G81 admit a strictlypositive unitalstatepreserving rank2intertwiner atc=264/185, retainingonenonconstantstatistic. Everyc>0 forbids injectivity because G eigenspacemultiplicity77 exceeds B maximum8.','Fullinformationnonlinear/changedgeneratorcomparison,originalmarking,PFtail andonephysicalclock remain. Thismap changes time andlosesatleast69 dimensions foranylinearintertwiner.')
add('cable','cable-vertical-defect-output-v1.json','The originalcorrectedrho(E00) is nonclosable on originalL2. The81 actualdiagonaloutputcorrections spanexactly80dimensions; eachbelongs toitsownoperator graphclosure abovezero. Equivalentgraphstar metricremainsa completedinput.','Minimaltraceaugmentedcarrier,actualenergy/domain/state/sourceactionandclock comparison remain. The80span isnotasingleoperator multivaluedpart; nooriginalL2identificationfollows.')
add('af','af-quantum-completion-output-v1.json','At allnine actualAFsamegrade endpointblocks, bothfullcorneralgebras plusoneactualcrosscorner matrixunit andadjoint generate thefullmatrixalgebra. ExactEki Eij Ejl=Ekl suppliesall2|I||J|missingrealcoherencecoordinates.','WholeunitalAFstagecompatibleinclusion,graphexpectation,weakerF2sourceaction,physicalclock andinfinitedomain remain. Classicalphase/grade labels do notsupply thequantumbridge.','2609.15902 conditionalentropy/pinching motivates exactactualcarriercompletion')
add('quantum','entropy-dissipation-measure-output-v1.json','For theactualnormalUHFQMS witharbitraryspatialancilla andnormalfiniteArakientropy, D(t) isdecreasingrightcontinuous anddefines finitepositiveStieltjesdissipationmeasure mu((s,t])=D(s)-D(t), totalmassD(0). ActualCPfloors yield positivewindowmassbounds.','Absolutecontinuity ofmu,identificationwithformal generatorproduction,instantaneousMLSI,fullconditionalchainrule,optimalrate,singularstates andoriginalPF/physicalclock remain.','Hiai1805.02050v1 Theorem4.1(i),(iv) lowersemicontinuity andDPI')
add('bits','gem-conditional-tail-output-v1.json','ActualnonintegerGamma/GEMprefixes arejoined toaconditionalfractionalmoment tailbound andGammaCDF selection. An8-term declaredprefixhas failurebound<3.36e-7 atabsolutetailtolerance1e-3.','Externalfutureiid andpredictablefairallocation remainpremises; finiteprefixesalonecannotprove law. Infinitecomputablerealcompletion,nativegeneralcontroller andonephysicalclock remain.')
add('witt','witt2-kernel-output-v1.json','For actualW2(F3[t,e]/e10)->W2(F3[t,d]/d27), kernelI×I withI=(e9) hasordinaryadditivecoordinates sinceI²=0; F killsit,Rreturnsfirstcoordinate,Vtwistscoefficients. [t]V(e9)=V(t³e9) rejectsordinaryscalarlinearity. Untruncatedpolynomialtand72changedringmapchecks retained.','Fullpositive-lengthdifferential/basicforms,length>=3,FVRdquotientclosure andPD/Nygaard/solidmaps remain. SeparateAS3globalF/V,deckandoriginalcomparison are not supplied.','Hesselholt Wittcoordinatepolynomials andV')
add('physical','physical-cubic-output-v1.json','Originalfixedforce cubic-y equationsq0..q5 areexpanded; leadingd=A(t)r^s hasonlys0,3/2 candidates. AnactualA0stationaryshear solvesfullmomentum/continuity. Theb=B(t) branchforcescommon squaredradialendpointincrement.','Fullnonpolynomialcubic/higher-ycoefficients,generalA0b(r,t),c(r,t),actual12initializedendpointmaps,boundariesandonephysicalclock remain.')
add('boundary','boundary-return-defect-output-v1.json','Actualseven-cylinder inverseworddefects haveexactranks3,6,7 atn1,2,3. The n3defect ispositivedefinite anddominatesalllaterroundtrips; no nonzero retainedsubspace givesexactinversewordmultiplication forallpowers.','Mixedfullsource/shear action,neededmemoryspace,originaldepth6PFextension andonephysicalclock remain. Completedallforwardpowers do notgivegroupaction.')
add('observer','observer-noise-budget-output-v1.json','Theoriginalfour-observer envelope isoptimized atcontraction1/2, improvingcertifiedobservationimage andgiving explicitinverseLipschitz2N withN16623. Noise/residual budgetsarecalculated forparameterprecision1e-12,1e-15,1e-20.','Global/whole81chartimageselection,actualdensityFisher/RKHS andglobalinverse remain. Numericalprecision cannotremove unresolvedobservationnoise.')
add('period','period-marking-precision-output-v1.json','Rootexactmovingdegree6octicisogeny isconsumed beyondjets. Fixeddegreeandanalyticmultiplier admit symplecticremarkingswithentry-n²-2, so theycannotbound originalmarkedcoefficientheight. Conditionalrecoverycriterion retainsactualP,inversenorm andheight producers.','Original24octicmarking/period/cochaincomparisonandheight/denominatorbounds,originalWork2/NS18/134/312comparison andfullsameWglobalExt/d2 remain. DeclaredEplusindex4 isnotNSindex16 nororiginalocticmarking.')
# Exact peer receiver joins are genuine comparisons, never duplicate execution credit.
peer=[]
def join(k,path,comparison,missing):
 p=pin(path);M[k]['evidence'].append(p);M[k]['new_receiver_local_result']+=' Peeroperand: '+comparison;M[k]['precise_missing_original_producer']+=' '+missing;peer.append({'family':k,'evidence':p,'comparison':comparison,'missing':missing,'independent_execution_credit':0})
join('physical','campaign-code/theory418/integral/physical-polynomial-v1.json','Everypolynomial-r leadingcoefficient at ydegreen>=3 mustbeconstant; fullcoupled cubic polynomial-r branchisruledoutby36D²resonance.','Nonpolynomialr²logr andr3/2 cubicbranches andn>=4remainequations.')
join('bits','campaign-code/theory418/integral/adaptive-multistream-v1.json','Actualfinite50-statecontroller allocates3+3bits bypast-onlyschedule; conditionalproductlaw follows frombijection. All7recorder rules andresumechecked.','These3bitstreamsdo notsupply indefinitelyrefiningGamma/GEMnames; starvation/fairnessandphysicaliid stillneeded.')
join('period','campaign-code/theory418/geometry/same-W-chart-output-v1.json','Actualquadraticnormalization complexnowhasaffineandMobiuschartchainmaps,stricttriplecomposition andAtiyahgaugeh omotopies.','Everyactualglobaloverlap,collision/stalkrestriction andCechdifferentialstillneededbeforeglobalExt/d2.')
join('period','campaign-code/theory418/root/octic/native-source-graph-output-v1.json','Actualplaneocticquotientsanddegree6graphpullbackhave explicithomogeneoussaturatedidealrecipes; directruledtargetimagehasgenericpushdegree1.','Thisdirectcycleisnotyetthe prescribedoriginalrank24class; inverse1/64exceptionalcorrection isaseparatereceiver.')
join('period','campaign-code/theory418/geometry/mixed-projective-output-v1.json','ActualmixedquotientP15 hasboundaryorbitseparation andexactdegree2/3multiplicationkernels,plusdualpolarizationexponent4.','Fullsaturatedideal andoriginal134polarizedmarking/Picard0/Brauerdata remain.')
add('metric','observer-noise-budget-output-v1.json','Theobserverprecisionbound isconditional onactualcoordinateidentification; itdoesnot identifyWork2harmonicmetric withageometricpolarization.','Actualoriginalcochain/deRham/cup/period map andstate/clockcomparisonremain.')
M['metric']['evidence']=[]
join('metric','campaign-code/theory418/integral/metric-symplectic-v1.json','ActualnonuniformWork2Gram isnot scalarJ-compatible underanyJ-symplecticremarking. ThethreeChernclasses spanapositive3plane andcannotallbe(1,1) underretainedorientation; oppositeorientationisascopechanginghostile.','DeclaredproductE_i² isnotoriginalunspecifiedE; actualglobalcochainmapandvaryingpolarizationcomparison stillrequired.')
join('witt','campaign-code/theory418/integral/as3-mod9-fv-v1.json','ActualsmoothproperAS3 nowhas source-reconstructedF/Vmod9 onitsordered6forms withworkingmodulus729 andexplicit tailprecisionproof; FVandcupadjunctionchecks pass.','FullZ3precision,originalAS3quotientmarkingandorder3integraldecklift remain; thissmoothcrystalisnotthesingularW2kernel.')
add('heisenberg','witt2-kernel-output-v1.json','ThepositiveWittkernel retains its owncoefficientgrading; comparisonwithhigherHeisenbergcoherence requiresanactualchainmap.','Actualgeometrictransportandallaritycoherence remain.')
M['heisenberg']['evidence']=[]
join('heisenberg','campaign-code/theory418/integral/heisenberg-catalan-v1.json','Universalexactpolynomialexpansion nowverifiesCatalan identitiesatn5,n6 with integralbinomialvalues.','Allarityremainsconjectural; actualgeometricchainmapandcoefficient/degreeguards stillrequired.')
per={8:['physical','observer','mellin','bits'],9:['npt','quantum','cable','clock'],10:['af','cable','quantum','boundary'],11:['physical','bits'],12:['cable','clock','physical'],13:['observer','mellin','bits'],14:['observer','physical','mellin','bits'],26:['witt'],27:['witt'],30:['physical','quantum','clock'],34:['af','quantum'],35:['quantum','clock','metric'],41:['observer','mellin','bits'],45:['npt','quantum'],49:['observer','physical','mellin','bits'],52:['period','quantum','physical'],59:['cable','boundary','clock'],62:['af','quantum','boundary'],64:['af','cable','observer','mellin','bits'],65:['physical','quantum','clock','metric','bits'],70:['quantum','clock','metric'],71:['af','physical'],74:['af','boundary'],84:['period'],85:['period']}
opening=read('campaign-code/theory418/root/opening/analytic-portfolio-v1.json');assert set(per)==set(opening['ordinal_list']);tests={deref(r)['ordinal']:deref(r)for r in opening['tests']}
save('peer-receiver-comparisons-v1.json',{'schema':'Theory418AnalyticPeerComparisons-v1','rows':peer,'peer_execution_credit':0,'automatic_promotions':0})
save('mechanism-comparisons-v1.json',{'schema':'Theory418AnalyticMechanismComparisons-v1','mechanisms':M,'automatic_promotions':0})
records=[]
for n,ms in per.items():
 t=tests[n];result=' '.join(M[k]['new_receiver_local_result']for k in ms);residual=' '.join(M[k]['precise_missing_original_producer']for k in ms);ev=list({p['path']:p for k in ms for p in M[k]['evidence']}.values())+[pin(D/'primary-proofs-v1.md')]
 records.append({'id':f't418-analytic-{n}','ordinal':n,'test_ordinals':[n],'title':M[ms[0]]['new_receiver_local_result'].split('.')[0],'actual_receiver':t['actual_receiver'],'statement':result,'construction':result,'changed_receiver_local_result':result,'remaining_operand':residual,'new_remaining_operand':residual,'remaining':residual,'missing_registered_producer':residual,'next_exact_test':residual,'frozen_next_exact_test':t['next_exact_test'],'semantic_family_ids':ms,'evidence':ev,'evidence_paths':[p['path']for p in ev],'source_action_ordinals':t['source_action_ordinals'],'full_test_ref':opening['tests'][opening['ordinal_list'].index(n)],'full_original_guards_ref':t.get('full_inherited_question_and_guards_ref',opening['tests'][opening['ordinal_list'].index(n)]),'completed_inputs_not_replayed':True,'changes':[{'lineage':k,'new_producers':M[k]['evidence']}for k in ms],'authority_class':'written-receiver-proof-and-exact-or-certified-interval-computation','authority':{'written_derivation':True,'exact_or_interval_computation':True,'native_composable':False,'Lean':False,'root_adjudicated':False},'root_adjudicated':False,'root_adjudication_required':True,'automatic_promotions':0,'native_composable':False,'semantic_executable':False,'native_ports':[],'full_parent_closed':False})
save('proposed-records-v1.json',{'schema':'Theory418AnalyticProposedRecords-v1','records':records,'root_adjudication_required':True,'automatic_promotions':0})
save('per-test-results-v1.json',{'schema':'Theory418AnalyticPerTest-v1','tests':[{'ordinal':r['ordinal'],'actual_receiver':r['actual_receiver'],'substantive_current_pass':ref(D/'proposed-records-v1.json','/records/'+str(i)),'completion_status':'partial; originalcompoundpredicateremainspending','all_source_discovery_literal_consumers_retained':True}for i,r in enumerate(records)],'automatic_promotions':0})
def classify(txt,available):
 s=txt.lower();available=list(available)
 if any(w in s for w in ['heisenberg','catalan','allarity'])and 'heisenberg'not in available:available.append('heisenberg')
 rules={'witt':['witt','nygaard','frobenius','prismatic','cartier','solid','inseparable'],'period':['period','elliptic','genus','conic','k3','hodge','marking','gluing','torsion','chow','octic'],'bits':['bit','random','perpetuity','gem','brownian','stopped','recorder','tape','carry','instruction','law','stream'],'observer':['observer','identifi','fisher','cumulant','chart','stein'],'mellin':['thorin','normalizer','mellin','fox','gamma-selected','selected'],'npt':['npt','stationar','rotation','angular','population'],'af':['cantor','bratteli','amenab','grade','zeta','natural-boundary','offdiagonal','corner'],'cable':['cable','domain','spin','modular','operator','core','memory'],'clock':['bidomain','poisson','clock','state','rdic','heat','intertwiner'],'quantum':['entropy','ancilla','coherent','noncommut','qms','quantum'],'physical':['force','flow','shear','endpoint','jet','solenoidal'],'boundary':['boundary','building','projective','pf-extension'],'metric':['metric','polariz','chern','symplect'],'heisenberg':['heisenberg','catalan','allarity','highercoherence']}
 hit=[k for k in available if any(w in s for w in rules[k])]
 if 'af'in available and re.search(r'\baf\b',s)and'af'not in hit:hit.append('af')
 return hit or available
# Consume exact current argument bodies; old completed operands override old missing prose.
def scoped_text(v):
 txt=json.dumps(v);seen=[]
 if isinstance(v,dict):
  for k in ['actual_current_consumer_passes','consumer_scoped_argument_must_be_read','actual_current_consumer_pass','current_qualified_discovery_question','current_qualified_next_test','current_missing_original_interface','primary_source_consumer_pass','all_primary_source_consumer_views']:
   a=v.get(k,[]);a=a if isinstance(a,list)else[a]
   for r in a:
    if isinstance(r,dict)and'manifest'in r and'json_pointer'in r:txt+=' '+json.dumps(deref(r));seen.append(r)
 return txt,seen
Drows=[]
for x in opening['complete_current_discovery_consumers']:
 n=x['consumer_test_ordinal'];v=deref(x['complete_current_question']);txt,seen=scoped_text(v);ms=classify(x['discovery_id']+' '+txt,per[n]);Drows.append({'discovery_id':x['discovery_id'],'consumer_test_ordinal':n,'exact_consumer_question':x['complete_current_question'],'prior_actual_scoped_arguments_read':seen,'actual_changed_mechanism_passes':[{'mechanism':k,'current_comparison':ref(D/'mechanism-comparisons-v1.json','/mechanisms/'+k)}for k in ms],'receiver_local_join':'Apply the listed exact current result only to its named actual receiver. Compare its retained source/domain/state/marking guards to the complete original question. Any missing original interface below stays pending; new partial operands supersede stale absence claims only for the identical operand.','precise_missing_original_producer':' '.join(M[k]['precise_missing_original_producer']for k in ms),'remaining_exact_consumer_question':x['complete_current_question'],'original_question_closed':False,'independent_experiment_credit':0,'automatic_promotions':0})
save('discovery-consumer-results-v1.json.gz',{'schema':'Theory418AnalyticDiscoveryConsumers-v1','rows':Drows,'exact_consumer_count':len(Drows),'automatic_promotions':0})
sources=[];sf=opening['complete_inputs']['source_consumer_probes']['path']
for i,x in enumerate(read(sf)['rows']):
 n=x['consumer_test_ordinal']
 if n not in per:continue
 txt,seen=scoped_text(x);ms=classify(str(x['source_id'])+' '+txt,per[n]);sources.append({'source_id':x['source_id'],'source_kind':x['source_kind'],'consumer_test_ordinal':n,'complete_original_source_consumer':ref(sf,'/rows/'+str(i)),'prior_scoped_source_arguments_read':seen,'current_receiver_comparisons':[ref(D/'mechanism-comparisons-v1.json','/mechanisms/'+k)for k in ms],'remaining_marked_source_receiver_input':' '.join(M[k]['precise_missing_original_producer']for k in ms),'source_specific_original_question_preserved':True,'original_source_predicate_closed':False,'independent_execution_credit':0,'automatic_promotions':0})
save('source-action-results-v1.json',{'schema':'Theory418AnalyticSourceConsumers-v1','rows':sources,'automatic_promotions':0})
bf=opening['literal_binding_obligations']['exact_binding_manifest']['path'];bs=read(bf)['rows'];lit=[];parents={}
for i in opening['literal_binding_obligations']['mandatory_literal_binding_indices']:
 x=bs[i];p=x['commitment_id'];parents.setdefault(p,{'original_question':x['original_parent_question'],'original_completion':x['original_parent_completion_test'],'bindings':[]});parents[p]['bindings'].append(i)
 av=[]
 for n in x.get('current_changed_producer_test_ordinals',[]):
  if n in per:
   for k in per[n]:
    if k not in av:av.append(k)
 if not av:av=list(M)
 txt=json.dumps([x['original_question'],x['original_completion_test'],x['facet_id'],p]);ms=classify(txt,av)
 # Read all current receiver views, not just a historical last-owner string.
 prior=[]
 for v in x.get('all_current_receiver_views',[]):
  r=v.get('actual_pass')
  if r:body=deref(r);prior.append({'view':r,'body_sha256':hashlib.sha256(json.dumps(body,sort_keys=True).encode()).hexdigest()})
 lit.append({'binding_index':x.get('binding_index',i),'current_array_index':i,'commitment_id':p,'facet_id':x['facet_id'],'full_literal_question_guard_completion_ref':ref(bf,'/rows/'+str(i)),'original_required_producer':x.get('registered_required_producer'),'original_required_producer_is_historical_and_current_completed_inputs_take_precedence':True,'current_changed_comparisons':[ref(D/'mechanism-comparisons-v1.json','/mechanisms/'+k)for k in ms],'current_exact_residual':' '.join(M[k]['precise_missing_original_producer']for k in ms),'prior_actual_receiver_views_read':prior,'receiver_local_join':'The exact new partial operands and obstructions are compared to this original question and completion predicate. They apply only at their recorded coefficient/domain/branch/marking/state/clock receiver; no missing original map is replaced by a declared alternate carrier.','original_parent_completion_retained':True,'broader_parent_closed':False,'facet_closed':False,'independent_experiment_per_binding':False,'root_substantive_adjudication_required':True,'automatic_promotions':0})
save('literal-results-v1.json.gz',{'schema':'Theory418AnalyticLiteralComparisons-v1','rows':lit,'mandatory_count':len(lit),'owned_indices':opening['literal_binding_obligations']['owned_literal_binding_indices'],'watched_indices':opening['literal_binding_obligations']['watched_literal_binding_indices'],'peer_only_owned_bindings':opening['literal_binding_obligations']['peer_only_owned_bindings'],'whole_binding_closed':0,'automatic_promotions':0})
save('parent-interface-inputs-v1.json',{'schema':'Theory418AnalyticParentInterfaces-v1','parents':parents,'automatic_promotions':0})
discussion=[]
for x in opening['mandatory_discussion_consumers']:
 v=deref(x['question']);discussion.append(dict(x,actual_new_attempt=ref(D/'mechanism-comparisons-v1.json','/mechanisms/period'),original_completion_predicate=v['success_predicate'],outcome='Exact movingisogeny/sourcegraphideal operand consumed; fixeddegree cannotbound markedheight under symplecticremarking. Actualoriginal24matrix, height and prescribedclass remain pending.',original_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('discussion-consumer-results-v1.json',{'schema':'Theory418AnalyticDiscussionConsumers-v1','rows':discussion,'automatic_promotions':0})
coverage={'schema':'Theory418AnalyticCoverage-v1','status':'PASS','tests':len(records),'test_ordinals':list(per),'literal_comparisons':len(lit),'discovery_identities':len(set(x['discovery_id']for x in Drows)),'discovery_consumers':len(Drows),'source_identities':len(set(str(x['source_id'])for x in sources)),'source_consumers':len(sources),'discussion_consumers':len(discussion),'parents_touched':len(parents),'mathematical_families':len(M),'independent_experiment_per_consumer':False,'automatic_promotions':0,'full_parent_closures':0,'root_substantive_adjudication_required':True}
save('coverage-v1.json',coverage)
questions=[]
for k,m in M.items():
 ns=[r['ordinal']for r in records if k in r['semantic_family_ids']]
 if not ns:ns=sorted(set(x['consumer_test_ordinal']for x in Drows if any(z['mechanism']==k for z in x['actual_changed_mechanism_passes'])))
 questions.append({'id':f't418-analytic-{k}-original-interface','consumer_test_ordinals':ns,'completed_scoped_input':m['new_receiver_local_result'],'question':m['precise_missing_original_producer'],'next_exact_test':m['precise_missing_original_producer'],'completion_test':'Supply or obstruct the named actual original interface with its original full guards. A scoped partial or changed receiver cannot close the broader original parent.','question_status':'pending','evidence':m['evidence'],'reopening_conditions':['An actual marking/domain/state/source-law/clock producer changes this receiver guard.','A stronger source theorem or a declared alternate receiver supplies a testable comparison map.'],'automatic_promotions':0})
save('new-discovery-questions-v1.json',{'schema':'Theory418AnalyticNewQuestions-v1','questions':questions,'automatic_promotions':0})
print(json.dumps(coverage))
