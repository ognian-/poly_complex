"""Full literal joins. These are consumer passes, not independent experiments."""
from pathlib import Path
exec(Path(__file__).with_name('build_records_v1.py').read_text().split('M={}')[0])
# The same immutable input manifests occur in thousands of consumer views.
# Hash each unchanged file once; changed size or mtime invalidates the cache.
_uncached_pin=pin
_pin_cache={}
def pin(p):
 p=str(p);s=Path(p).stat();key=(p,s.st_size,s.st_mtime_ns)
 if key not in _pin_cache:_pin_cache[key]=_uncached_pin(p)
 return _pin_cache[key]
M=read(D/'mechanism-comparisons-v1.json')['mechanisms']
records=read(D/'proposed-records-v1.json')['records']
per={r['ordinal']:r['mechanism_ids'] for r in records}
opening=read('campaign-code/theory423/root/opening/analytic-portfolio-v1.json')
import re
# Freeze actual peer record bodies, including exact remaining operands.
peer={}
for p in ['campaign-code/theory423/integral-history/proposed-records-v1.json','campaign-code/theory423/geometry/proposed-records-v1.json','campaign-code/theory423/root/proposed-records-v1.json']:
 for j,r in enumerate(read(p)['records']):peer[r['ordinal']]={'ref':ref(p,f'/records/{j}'),'body':r}
runtime_path=Path('campaign-code/theory423/runtime/proposed-records-v1.json')
if runtime_path.exists():
 for j,r in enumerate(read(runtime_path)['records']):peer[r['ordinal']]={'ref':ref(runtime_path,f'/records/{j}'),'body':r}
missing_peer_ordinals=sorted(set(range(1,90))-set(per)-set(peer))
assert not (set(missing_peer_ordinals)-{87}),missing_peer_ordinals
peerpasses=[]
for n,v in sorted(peer.items()):
 r=v['body'];peerpasses.append({'ordinal':n,'actual_current_peer_record':v['ref'],'actual_receiver':r['actual_receiver'],'new_statement_read':r['statement'],'remaining_read':r['remaining_operand'],'guards_read':r.get('guards',[]),'independent_execution_credit':0,'automatic_promotions':0})
save('peer-receiver-comparisons-v1.json',{'schema':'Theory423AnalyticActualPeerComparisons-v1','rows':peerpasses,'pending_peer_test_ordinals':missing_peer_ordinals,'pending_peer_reason':'Runtime test87 is separately owned; no runtime adjudication is inferred from analytic math.' if missing_peer_ordinals else None,'peer_execution_credit':0,'automatic_promotions':0})
peerref={r['ordinal']:ref(D/'peer-receiver-comparisons-v1.json',f'/rows/{i}')for i,r in enumerate(peerpasses)}
# Exact facet-level comparisons for the special peer-only obligation set.
facet_cmp={
 't375-analytic-native-power-retained27choice-fibre':'Current NS actual49forms and twoactualclosedellipticHaarperiods supply geometric form operands; headobservability adds minimal3/5UCPobservableports withcorrectdualvariance. They do not construct the original27choice fibre or its nonlinear nativepower/Fold/history map. Preserve exactretainedchoice/metric/state predicates.',
 't364-unequal-star-nonuniform-work2-radius':'The new54positive Work2chamber and18negativewall refine oneactualpath with111identicallysaturated. This is not all unequal(A,B) dualbounds/coarsepolytope upperconstruction; all85nativeperiods/arbitraryphases remain.',
 't365-three-star-original-work2-question':'The actualoneparameter Work2nextchamber remains insufficient for everyrational(a,b,c) chamber ofthe18facecone and itsnative324/486/85lowerwitnesses. No general chamberclassification follows.',
 't375-native-integer-affine-carrier-classification-remaining-operand':'Current integralcontractions, geometricformoperators and rank1buildingactions preserve theirdeclaredcoefficients; none supplies allsignednegativeaxis/permutation/gridtranslation Laurentmaps ontheoriginalmonomialcarrier. OriginalnonlinearEML/Fold/prism/history/fullmetric comparisons remain.',
 't376-native-anisotropic-choice-fibres-remaining-operand':'The nextactualWork2path and quantum bounded-dominationentropy give newmetric/arbitrarynormalpositive-timeentropyoperands; neither classifies genericfull84minimaxselectors nor allminimizerorbits. Fullprofile constraints andoriginalnonlinearoperation maps remain.',
 't376-native-arbitrary-four-period-grid-entropy-remaining-operand':'CurrentWork2chamber andnormaloffdiagonalACentropy do not classify allnativefourperiodminimizers orcovaryingpunctureprofiles. Originalmarkedmetric/state/reference/history/EML/Fold maps remain.',
 't376-native-degree-two-alternating-rank-choice-entropy-remaining-operand':'Currentintegral andperiodproducers retainalternatingforms andactualcoefficients, while theUCPobservableheadport retainsstate. No fullsixperiodsubgroup/minimumorbit/divisibilityclassification is supplied; alternatingforms remain distinctfrommetric/Floeroperators.',
 't367-faithful-receiver-ring-return-and-equivariant-normalization':'CurrentQ8/cellular/contraction producers andnewNSforms are actual inputs but theoriginalmarkedpuncturedtorus threeskeleton ringpullback andadditivereturn observer stillrequiretheir owncomparison. Degree2orboundedcontraction data do not implythisringmap.',
 't368-naive-Q-power-naturality-obstruction':'CurrentpositiveWittlogkernel andactualgeometricoperators do not define anoriginalcontinuous markednon-scalarQselfaction. Naturality requires actualsingular/cohomologicalmaps; Frobenius isnotcastasordinaryQpower.',
 't373-frontier-native-Postnikov-extension-full-Laurent':'Currentintegralcontraction/wordcoherence may supply resolutionoperands but theoriginalfour-extension overZ[Z4], Ext4representative andall81cubehigherclass remain. AnacyclicEGcone orfiniteperiodvector isnot theMooreloopcomparison.',
 't373-marked-native-punctured-abelian-surface-retract-pending-native-comparison':'Current AS3/A5 rank4 finite-grid F/V/O existence and the AS3/J7 rank6 comparison carry their own unselected-coefficient and action/polarization qualifications anddoesnotidentifyselectedC5withhistoricalE2. OriginalaffineFermat84/95/SNCforce/state/core/polarizationmaps remain.',
 't373-native-X3-global-Hspace-obstruction-and-Moore-loops-residual':'Newhighermoment/cellular operands do not construct theoriginalX3chain/state/metric/observercomparison tothechangedMooreloopcarrier. GlobalHspaceobstruction andfullLaurenthigheroperations persist.',
 't373-native81-average-least3-no-integral-equivariant-split-residual':'CurrentWork2path, sourcecoefficientcontractions andminimalUCPheadport do not identifyrationalstate/core withactual[3]cover orchoose anintegralnonequivariantsplitting. MixedHodgemarking andtransposecohomologytransport remain.',
 't373-punctured-partial-law-radial-strict-congruence-separator-pending-native-comparison':'Currenthighermoment andactualcellular/localcoefficientoperations do not defineoriginalpartiallawdomains andcoherentspans. Effectivity/history andchangedMooreloop/symmetricproductcomparison remainexplicit.',
 't368-literal-refined-cover-integral-transfer':'The actual rank196 boundary UCP kernel on all373 original building vertices retains the four registered compact actions, a faithful induced state and its Gram metric. It doesnotconstructthegrid6-to-grid3 originalWork2/group/metric nativecomparison norPropertyT/ICC arithmeticrigidity. Allindices/deckactions/toplatticeguards persist.',
 't361-complete-root-pair-graph-products':'Current new CM/cubic geometry supplies a generically birational Hilbert chart and separates every missing orbit class from the old effective support cone. It still must supply an actual cycle with the five compact mod3 plus one boundary coordinates outside the root-pair family. NewNSforms andpaths alonearenot suchanoutsideproductclass; originalseamorientation remains.',
 't361-full-rootcurve-product-family-obstruction':'Current CM correspondence and central polarization Cartier divisor calculations retain their respective marked quotients; neither is silently identified with the same original index729 root-product quotient. Anewnonzerooutsideproduct compactcone/pushforward remains required; affineboundarydebt isseparate.',
 't363-physical-root-conic-coprime-generation':'Currentgeometric andintegraloutputs do not by themselves identifytheoriginalroot/conic subgroup insideactualcompactFermatH3. Theoriginalj_*f_*image,index243,complexorientation/Poincarevariance andsameH3diagram remainrequired.'}
# Access original scoped arguments without interpreting metadata as proof.
def scoped(v):
 seen=[]
 if isinstance(v,dict):
  for k in ['actual_current_consumer_passes','consumer_scoped_argument_must_be_read','actual_current_consumer_pass','current_qualified_discovery_question','current_qualified_next_test','current_missing_original_interface','primary_source_consumer_pass','all_primary_source_consumer_views']:
   z=v.get(k,[]);z=z if isinstance(z,list)else[z]
   for r in z:
    if isinstance(r,dict)and'manifest'in r and'json_pointer'in r:
     body=deref(r);seen.append({'ref':r,'body_sha256':hashlib.sha256(json.dumps(body,sort_keys=True).encode()).hexdigest()})
 return seen
rules={'witt':['witt','nygaard','frobenius','cartier','solid','inseparable'],'period':['period','elliptic','genus','conic','k3','hodge','marking','chow','octic','gluing'],'bits':['bit','random','gem','recorder','tape','carry','stream','perpetuity'],'observer':['observer','fisher','identifi','cumulant','stein'],'mellin':['thorin','normalizer','mellin','fox','gamma-selected','selected'],'npt':['npt','stationar','rotation','angular','population'],'af':['cantor','bratteli','amenab','offdiagonal','corner','af '],'cable':['cable','domain','spin','modular','operator','core'],'clock':['clock','state','rdic','heat','intertwiner','bidomain'],'quantum':['entropy','ancilla','coherent','noncommut','qms','quantum'],'physical':['force','flow','endpoint','jet','solenoidal'],'boundary':['boundary','building','projective','memory'],'metric':['metric','polariz','symplect']}
def classify(v,av):
 # Per-test relational routing defines allowed receiver mechanisms. Lexical tags only
 # prioritize comparisons; they never discharge a literal predicate or promote authority.
 s=json.dumps(v).lower();hit=[k for k in av if any(w in s for w in rules[k])];return hit or list(av)
def comparisons(ms):return [ref(D/'mechanism-comparisons-v1.json','/mechanisms/'+k)for k in ms]
def residual(ms):return ' '.join(M[k]['precise_missing_original_producer']for k in ms)
Drows=[]
for x in opening['complete_current_discovery_consumers']:
 n=x['consumer_test_ordinal'];v=deref(x['complete_current_question']);seen=scoped(v);ms=classify(v,per[n]);Drows.append({'discovery_id':x['discovery_id'],'consumer_test_ordinal':n,'exact_consumer_question':x['complete_current_question'],'prior_actual_scoped_arguments_read':seen,'actual_changed_mechanism_passes':comparisons(ms),'current_receiver_local_result':' '.join(M[k]['new_receiver_local_result']for k in ms),'precise_missing_original_producer':residual(ms),'remaining_exact_consumer_question':x['complete_current_question'],'original_question_closed':False,'same_family_argument_reused_with_exact_receiver_guard':True,'independent_experiment_credit':0,'automatic_promotions':0})
save('discovery-consumer-results-v1.json.gz',{'schema':'Theory423AnalyticDiscoveryConsumers-v1','rows':Drows,'exact_consumer_count':len(Drows),'automatic_promotions':0})
sources=[];sf=opening['complete_inputs']['source_consumer_probes']['path']
for i,x in enumerate(read(sf)['rows']):
 n=x['consumer_test_ordinal']
 if n not in per:continue
 seen=scoped(x);ms=classify(x,per[n]);sources.append({'source_id':x['source_id'],'source_kind':x['source_kind'],'consumer_test_ordinal':n,'complete_original_source_consumer':ref(sf,'/rows/'+str(i)),'prior_scoped_source_arguments_read':seen,'current_receiver_comparisons':comparisons(ms),'current_receiver_local_result':' '.join(M[k]['new_receiver_local_result']for k in ms),'remaining_marked_source_receiver_input':residual(ms),'source_specific_original_question_preserved':True,'new_execution_is_family_scoped_not_per_source_row':True,'original_source_predicate_closed':False,'independent_execution_credit':0,'automatic_promotions':0})
save('source-action-results-v1.json',{'schema':'Theory423AnalyticSourceConsumers-v1','rows':sources,'automatic_promotions':0})
bf=opening['literal_binding_obligations']['exact_binding_manifest']['path'];bs=read(bf)['rows'];lit=[];parents={};special={x['current_array_index']:x for x in opening['literal_binding_obligations']['peer_only_owned_bindings']}
for i in opening['literal_binding_obligations']['mandatory_literal_binding_indices']:
 x=bs[i];p=x['commitment_id'];parents.setdefault(p,{'original_question':x['original_parent_question'],'original_completion':x['original_parent_completion_test'],'bindings':[]});parents[p]['bindings'].append(i)
 ns=x.get('current_changed_producer_test_ordinals',[]);av=list(dict.fromkeys(k for n in ns if n in per for k in per[n]));ms=classify([x['original_question'],x['original_completion_test']],av) if av else[]
 prior=[]
 for v in x.get('all_current_receiver_views',[]):
  r=v.get('actual_pass')
  if r:body=deref(r);prior.append({'view':r,'body_sha256':hashlib.sha256(json.dumps(body,sort_keys=True).encode()).hexdigest()})
 ps=[n for n in ns if n in peer];pending_ps=[n for n in ns if n in missing_peer_ordinals]
 if i in special:
  ps=special[i]['current_producer_test_ordinals'];assert ps and all(n in peer for n in ps);assert x['facet_id']in facet_cmp
 local=('Current423peer producer statements and exact residuals: '+' '.join(peer[n]['body']['statement']+' RESIDUAL '+peer[n]['body']['remaining_operand']for n in ps)+' Exact original interface comparison with current423 producer: '+facet_cmp[x['facet_id']])if i in special else 'Current typed test producers are compared to the exact literal receiver below. '+(' '.join(M[k]['new_receiver_local_result']for k in ms)if ms else 'The actual peer-only producers are read through the attached current record bodies; no own-line execution is inferred.')
 lit.append({'binding_index':x.get('binding_index',i),'current_array_index':i,'commitment_id':p,'facet_id':x['facet_id'],'full_literal_question_guard_completion_ref':ref(bf,'/rows/'+str(i)),'original_question':x['original_question'],'original_completion_test':x['original_completion_test'],'original_required_producer':x.get('registered_required_producer'),'current_completed_scoped_inputs_retained':x.get('current_completed_scoped_inputs',[]),'original_required_producer_is_historical_and_current_completed_inputs_take_precedence':True,'current_changed_comparisons':comparisons(ms),'actual_current_peer_passes':[peerref[n]for n in ps],'pending_peer_test_ordinals':pending_ps,'peer_only_owned':i in special,'peer_only_receiver_local_comparison':local if i in special else None,'current_exact_residual':residual(ms) if ms else (local if i in special else ' '.join(peer[n]['body']['remaining_operand']for n in ps)),'prior_actual_receiver_views_read':prior,'receiver_local_join':local,'original_parent_completion_retained':True,'broader_parent_closed':False,'facet_closed':False,'independent_experiment_per_binding':False,'root_substantive_adjudication_required':True,'automatic_promotions':0})
assert len([x for x in lit if x['peer_only_owned']])==31
save('literal-results-v1.json.gz',{'schema':'Theory423AnalyticLiteralComparisons-v1','rows':lit,'mandatory_count':len(lit),'owned_indices':opening['literal_binding_obligations']['owned_literal_binding_indices'],'watched_indices':opening['literal_binding_obligations']['watched_literal_binding_indices'],'peer_only_owned_bindings':opening['literal_binding_obligations']['peer_only_owned_bindings'],'whole_binding_closed':0,'automatic_promotions':0})
save('peer-only-owned-results-v1.json',{'schema':'Theory423AnalyticPeerOnlyOwned-v1','rows':[x for x in lit if x['peer_only_owned']],'count':31,'automatic_promotions':0})
save('parent-interface-inputs-v1.json',{'schema':'Theory423AnalyticParentInterfaces-v1','parents':parents,'automatic_promotions':0})
discussion=[];df=opening['complete_inputs']['mandatory_discussion_consumer_results']['path']
for i,x in enumerate(read(df)['rows']):
 n=x['consumer_test_ordinal']
 if n not in per:continue
 discussion.append(dict(persistent_question_id=x['persistent_question_id'],consumer_test_ordinal=n,full_original_question=x['full_original_question'],full_original_success_predicate=x['full_original_success_predicate'],prior_consumer_ref=ref(df,'/rows/'+str(i)),actual_current_consumer_pass=comparisons(per[n]),outcome=' '.join(M[k]['new_receiver_local_result']for k in per[n]),remaining=residual(per[n]),persistent_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('discussion-consumer-results-v1.json',{'schema':'Theory423AnalyticDiscussionConsumers-v1','rows':discussion,'automatic_promotions':0})
# All547 current qualifications are exact authority constraints, not new experiments.
qf=opening['complete_inputs']['mandatory_current_receiver_qualifications']['path'];qs=read(qf)['qualifications'];assert len(qs)==547
qr=[]
for i,q in enumerate(qs):
 ms=classify(q,list(M));qr.append({'index':i,'record_id':q.get('record_id',q.get('id')),'full_current_qualification':ref(qf,f'/qualifications/{i}'),'body_sha256':hashlib.sha256(json.dumps(q,sort_keys=True).encode()).hexdigest(),'current_statement_retained':q.get('current_statement'),'current_guards_retained':q.get('current_guards'),'related_receiver_passes':comparisons(ms),'current_qualification_overrides_historical_prose':True,'new_experiment_credit':0,'automatic_promotions':0})
save('current-qualification-consumers-v1.json',{'schema':'Theory423AnalyticQualificationConsumers-v1','rows':qr,'count':547,'automatic_promotions':0})
questions=[]
for k,m in M.items():
 questions.append({'id':f't423-analytic-{k}-original-interface','consumer_test_ordinals':[n for n in per if k in per[n]],'completed_scoped_input':m['new_receiver_local_result'],'question':m['precise_missing_original_producer'],'next_exact_test':m['precise_missing_original_producer'],'completion_test':'Supply or obstruct the named actual original interface with every original guard; a scoped result or changed carrier does not close the broader parent.','question_status':'pending','evidence':m['evidence'],'reopening_conditions':['An actual original marking/domain/state/source-law/clock producer changes.','A stronger applicable source mechanism supplies a testable original receiver comparison.'],'automatic_promotions':0})
save('new-discovery-questions-v1.json',{'schema':'Theory423AnalyticNewQuestions-v1','questions':questions,'automatic_promotions':0})
coverage=dict(schema='Theory423AnalyticCoverage-v1',status='PASS-MECHANICAL-COVERAGE-ROOT-MATHEMATICS-REVIEW-REQUIRED',tests=len(records),test_ordinals=list(per),literal_comparisons=len(lit),owned_literal=len(opening['literal_binding_obligations']['owned_literal_binding_indices']),watched_literal=len(opening['literal_binding_obligations']['watched_literal_binding_indices']),peer_only_owned=31,peer_only_actual_passes=sum(bool(x['actual_current_peer_passes'])for x in lit if x['peer_only_owned']),discovery_identities=len(set(x['discovery_id']for x in Drows)),discovery_consumers=len(Drows),source_identities=len(set(str(x['source_id'])for x in sources)),source_consumers=len(sources),discussion_consumers=len(discussion),current_qualifications=547,parents_touched=len(parents),mechanism_comparisons=len(M),mathematical_families=len(set(m['conservative_mathematical_family'] for m in M.values())),independent_experiment_per_consumer=False,automatic_promotions=0,full_parent_closures=0,root_substantive_adjudication_required=True,pending_peer_test_ordinals=missing_peer_ordinals)
assert len(records)==25 and len(lit)==1450 and len(Drows)==1908
save('coverage-v1.json',coverage);print(json.dumps(coverage))
