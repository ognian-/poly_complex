from pathlib import Path
import json,gzip,hashlib,datetime,sys
D=Path(__file__).parent;cache={};pincache={}
def pin(p):
 p=Path(p)
 if str(p)not in pincache:
  b=p.read_bytes();pincache[str(p)]=dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 return pincache[str(p)]
def read(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def save(n,z):
 b=(json.dumps(z,indent=2,sort_keys=True)+'\n').encode();p=D/n;p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b)
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def resolve(r):
 p=r['manifest']['path'];v=cache.setdefault(p,read(p))
 for tok in r['json_pointer'].strip('/').split('/'):
  tok=tok.replace('~1','/').replace('~0','~');v=v[int(tok)]if isinstance(v,list)else v[tok]
 return v
F={
'physical':('physical-output-v1.json','physical_probe_v1.py','Every nonzero three-halves leading stationary quadratic stream fails the actual pressure curl, including all irrationalB modes and mixtures. Together with inherited constant-leading obstruction this excludes every nonzero pure-power leadingA.','General non-powerA,higher-y fields, original pressure/boundary/global continuation, all12 endpoints and physicaliidclock remain.','Investigate non-powerA through its actual nonlinear leadingODE, preserving initialized endpoint andpressure data.'),
'condition':('condition-output-v1.json','source_execution_v1.py','The actual PF81 classical head has exact trace-zero inverse norm1/lambda_minus, computed through its two conditional-projection principalangle and independently checked annihilator.','No full quantum/UHF unbounded residual conditioner or source state/clock identification.','Construct an actual full-quantum or finite-cylinder residual infsup constant and compare its norm with the head conditioner.'),
'entropy':('kms-domain-output-v1.json','kms_domain_v1.py','Actual81 commutators realize the GNS form and its KMS pullback. Arbitrary noncentral actual finite-cylinder states in a fixed-envelope weighted generator graph slice have a summable explicit production dominant, continuous production and fixed-reference regularization convergence.','This is a sufficient closed weighted graph-log domain, not maximal, not an Orlicz identification; fullselfdualKMS correspondence, nontracial/typeIII, sharpcompleteMLSI and geometricclock maps remain.','Construct the source09678 fullselfdual module and extend beyond fixed relative envelopes with a genuine noncentral logarithmic form norm or verified Orlicz dilation.'),
'observer':('observer-output-v1.json','source_execution_v1.py','A strictly positive explicit stochastic81-outcome kernel sends the actual selectedshape1 Gamma-Thorin law exactly to original PF81 weights, with nonzero location tangent and exact positive outputFisher strictly below fullsourceFisher.','No PFdynamic intertwining, original geometric coordinate identities, full80dimensional tangent/RKHS, arbitraryselectionshape, FoxH continuation or physicaliidclock.','Compare the actual stochastic kernel with original coordinate observables and test PFsemigroup naturality; extend the Laplace-normalizer construction to other selectionshapes.'),
'npt':('npt-output-v1.json','source_execution_v1.py','The actual reset/dephasing infimumR_min extends to arbitrary common positive diagonal and arbitrary bipartite multiple coherences in each corner; changed unequal-diagonal noncommuting strictNPT probes retain exactnegativePTminors.','Nonbipartite coherence graphs,differentcornerdiagonals, fullM54crosscornercoherences and unrestrictedconditional optimum remain.','Test the first triangle-coherence cubic entropy term or construct a lowerbound without the bipartite grading.'),
'cable':('cable-rate-output-v1.json','cable_rate_v1.py','Actual exact-potentialP1 full-cable Galerkin resolvents have explicitL2operatorerror <=(2+1/(4s))²[h²/pi²+(s+1/4)h4/pi4], including the fullsigned endpointform and retained projection.','No time-domain derivative/memory rate, sharpendpointasymptotic, continuousCarleman observation inequality, nonorthantcone or originalPF/Work2 stateenergyclock map.','Derive a full-time resolvent-contour estimate from the newmeshbound or construct continuous cableobservability and weighted source02983 compatibility.'),
'laurent':('laurent-guard-output-v1.json','laurent_guard_v1.py','The actualfinite detector stages vanish after derived3completedLaurentization atI=T-3 and over sufficiently outerordinaryRobba annuli; thefamily has no common annulus.','No alternativegeometricNygaard/crystalline model,sourceRobbaperiodsheaf realization,F/R/V or original95/solid comparison is supplied or excluded.','Construct a nonzero supportpreserving geometricprism or coefficientfunctor; test itsactualunitFrobenius andspecialization order.'),
'period':('period-mellin-output-v1.json','period_mellin_v1.py','Actual selected scalarperiod Mellin moments satisfy source10578 hypotheses and give exactmeromorphic generatingpolesn² with rationalresidues; the actualGauss equation is regularsingular so the source13331 irregularFanoStokes receiver does not identify it.','No nonequivariantsector1degree2/3map,commoncover,correspondence,markedcycletransport,fullGaussManin,original24/Pham or CM11/CM19period comparison.','Construct an actualcurve correspondence or sharedJacobianfactor and transport selecteddifferential/integralmarking; retain scalarMellin moments as a distinctreceiver.'),
'theta':('theta-multiplication-output-v1.json','theta_multiplication_v1.py','The actualDGR CM3 type(1,6) sixsection multiplicationtensor Sym²6toH0(2L) has ballcertifiedrank21, so nohomogeneousquadraticrelation exists; compactcomplexpoint Gaussian tails follow by completing squares.','No rationalalgebraic expressions,originalprintedcoordinate conversion,boundarysectioncoefficients,fielddescent,Abelinversion,dynamicsorclock; centralCMi type(1,9) distinct.','Compute degree3multiplication and actualprojectiveideal, then compare theactualboundarysection andprintedDGR coordinates.'),
'kummer':('kummer-subsystem-output-v1.json','kummer_subsystem_v1.py','Exactinversion F_k(-w)=-F_-k(w) yields13independent evenquadraticsections descending to theactualDGRKummerquotient.','No basepointanalysis,chosenresolution,projectivequotientequations,Greeninverse,Kählerbackground,residual,globalgluingmetric ororiginalcoordinatecomparison.','Construct theactualquotientmodel/resolution andsource11077 Green/residual operators before anyCatalanmetricrecursion.'),
'arithmetic':('../integral-history/arithmetic-schedule-output-v1.json','../integral-history/arithmetic_schedule_v1.py','Peer literalunaryaddition andmultiplication composeactualGammaexp-step term/series fractions onthreechangedoriginalstates; ownanalyticcreditzero.','Wholeonehead rationalinterpreter,reducedsignedencodings,nonintegerGamma/Thorin,efficientbitcost,sourceindependence andphysicaliidclock remain.','Compose actualaddition,multiplication,comparison/division,sourceprefixcontrol into a single finitealphabet interpreter and preserveall lawregisters.')}
T=read(D/'materialized-tests-v1.json');ords=[t['ordinal']for t in T]
def families(t):
 s=t['remaining_operand'].lower();out=[]
 for needle,fs in [('non-power a',['physical']),('modular characterization',['entropy','condition']),('observer',['observer']),('coherences',['npt']),('galerkin',['cable']),('nygaard',['laurent']),('nonequivariant',['period']),('six analytic',['theta','kummer']),('whole rational',['arithmetic'])]:
  if needle in s:out+=fs
 return list(dict.fromkeys(out))
tf={t['ordinal']:families(t)for t in T};assert all(tf.values())
records=[]
for k,(out,code,st,guard,nxt)in F.items():
 records.append(dict(id='t434-analytic-'+k,mathematical_family=k,statement=st,changed_receiver_local_result=st,authority_class='advisory-written-receiver-proof-and-exact-or-certified-computation'if k!='arithmetic'else'advisory-peer-execution-consumption',authority=dict(root_adjudicated=False,written_derivation=True,Lean=False,native_composable=False),evidence=[pin(D/out),pin(D/'derivations-v1.md')],code=pin(D/code),guard=guard,remaining_operand=guard,next_exact_test=nxt,consumed_test_ordinals=[o for o in ords if k in tf[o]],full_parent_closed=False,automatic_promotions=0,native_composable=False,root_adjudicated=False))
save('proposed-records-v1.json',dict(schema='Theory434AnalyticDistinctRecords-v1',records=records,record_count=len(records),automatic_promotions=0));rp=D/'proposed-records-v1.json';ix={r['mathematical_family']:i for i,r in enumerate(records)}
tests=[]
for i,t in enumerate(T):
 ks=tf[t['ordinal']];tests.append(dict(ordinal=t['ordinal'],id=t['id'],exact_full_materialized_test=ref(D/'materialized-tests-v1.json','/'+str(i)),substantive_current_pass=[ref(rp,'/records/'+str(ix[k]))for k in ks],changed_result=' '.join(F[k][2]for k in ks),remaining_operand=' '.join(F[k][3]for k in ks),next_exact_test=' '.join(F[k][4]for k in ks),full_original_test_and_completion_preserved=True,original_compound_predicate_executed=False,completion_status='partial; broaderparentpending',full_parent_closed=False,automatic_promotions=0))
save('per-test-results-v1.json',dict(schema='Theory434AnalyticAll25TestHandoff-v1',tests=tests,automatic_promotions=0));tp=D/'per-test-results-v1.json';ti={o:i for i,o in enumerate(ords)}
# All current433 consumers are read in full; bind each to its actual changedreceiver pass.
V=read('campaign-code/theory433/opening-engineering/projection-v1/analytic-view-v1.json'); inherited_literal={(r['commitment_id'],r['facet_id']):r for r in V['literal_obligations']}
bp=Path('campaign-code/theory433/publication-engineering/assembled-v1');sc=read(bp/'source-consumer-probes.json');dc=read(bp/'complete-discovery-handoff.json');lb=read(bp/'complete-binding-supplement.json.gz');sr=[];dr=[];lr=[]
for i,r in enumerate(sc['rows']):
 o=r['consumer_test_ordinal']
 if o not in ti:continue
 ks=tf[o];sr.append(dict(source_id=r['source_id'],source_kind=r['source_kind'],consumer_test_ordinal=o,exact_current_source_consumer=ref(bp/'source-consumer-probes.json','/rows/'+str(i)),actual_current_consumer_pass=ref(tp,'/tests/'+str(ti[o])),specific_changed_producer_hypothesis_comparison=[dict(producer=k,actual_new_operand=F[k][2],unprovided_source_hypothesis=F[k][3])for k in ks],original_source_interface_supplied=False,source_execution_credit=0,independent_execution_credit=0,full_parent_closed=False,automatic_promotions=0))
for i,q in enumerate(dc['questions']):
 for oo,consumer in q.get('declared_primary_next_questions_by_consumer',{}).items():
  o=int(oo)
  if o not in ti:continue
  dr.append(dict(question_id=q['id'],consumer_test_ordinal=o,exact_current_question=ref(bp/'complete-discovery-handoff.json','/questions/'+str(i)),exact_current_consumer=ref(bp/'complete-discovery-handoff.json','/questions/'+str(i)+'/declared_primary_next_questions_by_consumer/'+oo),actual_current_consumer_pass=ref(tp,'/tests/'+str(ti[o])),changed_receiver_probes=[dict(family=k,new_operand=F[k][2],residual=F[k][3])for k in tf[o]],lifecycle_preserved={k:q[k]for k in ['question_closed','automatic_reopening','successor_research_mode','prior_discovery_state']if k in q},original_consumer_predicate_completed=False,source_execution_credit=0,independent_execution_credit=0,full_parent_closed=False,automatic_promotions=0))
for i,r in enumerate(lb['rows']):
 os=[o for o in r.get('current_changed_producer_test_ordinals',[])if o in ti]
 if not os and (r['commitment_id'],r['facet_id'])in inherited_literal:os=[o for o in inherited_literal[(r['commitment_id'],r['facet_id'])]['selected_producer_ordinals']if o in ti]
 if not os:continue
 ks=list(dict.fromkeys(k for o in os for k in tf[o]));lr.append(dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],binding_index=r['binding_index'],exact_current_binding=ref(bp/'complete-binding-supplement.json.gz','/rows/'+str(i)),all_analytic_contexts=os,substantive_current_pass=[ref(tp,'/tests/'+str(ti[o]))for o in os],specific_receiver_applicability=[dict(family=k,new_operand=F[k][2],still_missing=F[k][3])for k in ks],original_full_predicate_executed=False,original_full_predicate_closed=False,independent_execution_credit=0,source_execution_credit=0,full_parent_closed=False,automatic_promotions=0))
#31 inherited facets have no current test ordinal. Give them an explicit changedreceiver
#comparison without inventing a test context or reopening completed scoped inputs.
have={(r['commitment_id'],r['facet_id'])for r in lr}
for i,r in enumerate(lb['rows']):
 ident=(r['commitment_id'],r['facet_id'])
 if ident not in inherited_literal or ident in have:continue
 facet=r['facet_id']
 if 'choice' in facet or 'grid-entropy' in facet or 'carrier-classification' in facet:
  ks=['observer','entropy'];comparison='ActualPF81 stochasticobserver reachesreferenceweights andnoncentralproductiondomain hasanexplicitdominant. Neither suppliesa native27choicefibre,integeraffinecarrier,anisotropicchoiceenumerator orfourperiodgrid law; theoriginalexactpredicate/scopedcompletedinput remainsoperative.'
 elif 'work2' in facet:
  ks=['cable','physical'];comparison='ActualcableP1resolventrate andpurepowerphysicalobstruction arechangedoperators. Theydo notidentify originalWork2 radius/attachment response or itsphysicalclock; peeroriginalWork2 geometrystaysdistinct.'
 elif 'rootcurve' in facet or 'root-pair' in facet or 'root-conic' in facet:
  ks=['period','physical'];comparison='ActualscalarMellinperiodreceiver andcompletepurepowerquadraticobstruction testanalyticcomparisons. Theydo notsupplyoriginalrootcurveproductgeneration/physicalconic maps orcoprimeconstructor.'
 elif 'integral' in facet or 'least3' in facet:
  ks=['laurent','theta'];comparison='ActualdetectorvanishesundernamedLaurentization andactualDGRquadraticproductsareindependent. Neither clearsan originalintegrallattice/equivariantsplitting obstruction; newcoefficientchangesmustretain the originalmarking.'
 else:
  ks=['theta','kummer','period'];comparison='ActualCM3DGR21quadraticproducts/13Kummerinvariants andactualscalarperiodmoments supplyboundedanalyticproducers. None is a nativePostnikov/Laurentextension,Hspace/Mooreloop,retract,radialcongruence orfaithfulringreturn morphism; original objectandcoefficient guardsremain.'
 lr.append(dict(commitment_id=r['commitment_id'],facet_id=facet,binding_index=r['binding_index'],exact_current_binding=ref(bp/'complete-binding-supplement.json.gz','/rows/'+str(i)),all_analytic_contexts=[],specific_receiver_applicability=[dict(family=k,new_operand=F[k][2],still_missing=F[k][3])for k in ks],substantive_current_pass=[ref(rp,'/records/'+str(ix[k]))for k in ks],facet_specific_comparison=comparison,no_current_test_ordinal_in_inherited_view=True,scoped_completion_and_guard_precedence_preserved=True,original_full_predicate_executed=False,original_full_predicate_closed=False,independent_execution_credit=0,source_execution_credit=0,full_parent_closed=False,automatic_promotions=0))
save('source-consumer-results-v1.json.gz',dict(schema='Theory434AnalyticSourceConsumers-v1',rows=sr,automatic_promotions=0));save('discovery-consumer-results-v1.json.gz',dict(schema='Theory434AnalyticDiscoveryConsumers-v1',rows=dr,automatic_promotions=0));save('literal-results-v1.json.gz',dict(schema='Theory434AnalyticLiteralBindings-v1',rows=lr,automatic_promotions=0))
# Accepted discussions remain distinct, including original CM11/CM19/CM15 parentfacets.
V=read('campaign-code/theory433/opening-engineering/projection-v1/analytic-view-v1.json');dis=[]
for r in V['current_discussion_consumers']:
 o=r['consumer_test_ordinal'];dis.append(dict(**r,current434pass=ref(tp,'/tests/'+str(ti[o])),changed_actual_receiver='ActualDGR21independentquadraticproducts and13Kummerinvariantsections are CM3type1,6. CentralCMitype1,9,CM11/CM19periods and CM15tensor marking/cycle remain distinct; noquadraticrelation orscalarMellinmoment supplies the originaltargetcomparison.',question_closed=False,automatic_promotions=0))
save('discussion-consumer-results-v1.json',dict(rows=dis,automatic_promotions=0))
new=[dict(id='t434-analytic-'+k+'-successor',question=F[k][4],producer=ref(rp,'/records/'+str(ix[k])),consumer_test_ordinals=[o for o in ords if k in tf[o]],question_closed=False,original_broader_parent_retained=True,automatic_promotions=0)for k in F]
save('new-discovery-questions-v1.json',dict(schema='Theory434AnalyticPersistentQuestions-v1',questions=new,automatic_promotions=0))
save('prospective-feedback-v1.json',dict(schema='Theory434AnalyticQuestionProposalProbeFeedback-v1',questions=pin(D/'prospective-questions-v1.json'),proposal=pin(D/'proposal-v1.json'),searches=[pin(p)for p in sorted(D.glob('query-*-atlas-v1.json'))],rows=[dict(question=k,probe=pin(D/v[0]),feedback=v[3],next_test=v[4])for k,v in F.items()],automatic_promotions=0))
save('coverage-v1.json',dict(schema='Theory434AnalyticCoverage-v1',test_count=len(tests),ordinals=ords,test_families=tf,literal_bindings=len(lr),source_consumers=len(sr),discovery_consumers=len(dr),discussion_consumers=len(dis),distinct_own_mathfamilies=10,peer_mathfamilies=1,original_full_predicates_closed=0,all_original_fields_preserved=True,automatic_promotions=0))
print('PASS25 handoff',len(lr),len(sr),len(dr),len(dis))
