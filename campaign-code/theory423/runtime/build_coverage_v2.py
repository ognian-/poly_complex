from common_v1 import *
cache={};verified=set()
def load(p):
 if p not in cache:cache[p]=read(p)
 return cache[p]
def deref(r):
 if r['manifest']['path']not in verified:checked(r['manifest']);verified.add(r['manifest']['path'])
 x=load(r['manifest']['path'])
 for k in r['json_pointer'].strip('/').split('/'):x=x[int(k)]if type(x)is list else x[k]
 return x
opening=read('campaign-code/theory423/root/opening/root-runtime-portfolio-v1.json');test=deref(opening['tests'][0]);inputs=opening['complete_inputs']
# These are actual current argument applications, with explicit unprovided interfaces.
mechanisms={
'runtime':dict(result='Five exact receiver checkers now expose current C49 closed periods, rational arity5, noninteger Gamma quantiles/GEM and central graph-fiber polarizations. Thirty-eight changed/hostile invocations retain38 expected outcomes and zero implicit receiver conversions.',remaining='No native Source port, arbitrary constructor language, atomic package/repository snapshot, permanent A-B-A history or proof-equivalent cache is supplied.',evidence=[pin(D/'service-tests-v1.json'),pin(D/'ns-service-tests-v1.json')]),
'routing':dict(result='An explicit manually annotated current-producer registry binds seven exact receiver/output families and quotients repeated consumer aliases. Within equal3-check caps, current-contract recovery is0,1,7,7 of8 for full/core/typed/typed-diverse; deduplication reduces21 checks to7. Unannotated historical hits remain unresolved, not false mathematical labels.',remaining='Independent fresh semantic judgments, expanded registry coverage, fairness costs for annotations and prospective generalization remain; current default unchanged.',evidence=[pin(D/'search-experiment-v2.json')]),
'geometry':dict(result='Actual C49 six-turn cycles/periods and partial integral intersections, selected octic t14 specialization with four multiplicity12 cones, and a central ample Cartier divisor class are now distinct typed producers. None is cast to original134/24 markings or a full inverse class-to-equations algorithm.',remaining='Original marked cochain/de Rham comparisons, Chow witnesses, expanded section equations, full98 basis and higher geometric gluing remain.',evidence=[pin(D/'producer-contracts-v2.json'),pin('campaign-code/theory423/root/octic-native-coordinate-qualification-v1.json')]),
'recorder':dict(result='Rational noninteger GEM request(alpha7/3,a2/3) makes an actual bounded REJECT with103terms,208streams,32bits and unchanged unconditional-tail law. Explicit cost and fixed schedule travel with output; physical-iid receiver is rejected.',remaining='A physical iid clock, native recorder lowering, posterior guarantee and unselected observer map are absent.',evidence=[pin(D/'responses/gem-rational-changed-valid-v1.json')]),
'crystalline':dict(result='Actual A5 full-rank coefficient existence and square-zero Witt constructions remain typed written producers; current source/routing checks do not manufacture a selected normal coefficient, filtered95 chain map or original tower from them.',remaining='Original filtration, polarization, nonsplit prismatic/solid maps and effective normal coefficient selection remain.',evidence=[pin('campaign-code/theory423/geometry/crystalline-fullrank-output-v1.json')]),
'entropy':dict(result='Current analytic normal-state finite-ancilla entropy theorem is a distinct written receiver result; the five runtime checkers do not accept it as a universal entropy semigroup constructor or as a GEM posterior guarantee.',remaining='Full infinite-ancilla/unrestricted semigroup/source identification requires its own producer.',evidence=[pin('campaign-code/theory423/analytic/proposed-records-v1.json')]),
'policy':dict(result='46 actual routing/guard traces export22 canonical question cases over7 producer families, including7 hostile receiver abstentions and7 useful partial routes. Five newly executed service outputs are shared by reference, never counted as new per-episode computations.',remaining='No fitted policy, learned gain, native AST semantics or RL readiness; family ESS at most7 and training ESS0.',evidence=[pin(T/'manifest-v2.json')])}
put('mechanism-comparisons-v1.json',dict(schema='Theory423RuntimeMechanismComparisons-v1',mechanisms=mechanisms,automatic_promotions=0))
def mref(names):return[ref(D/'mechanism-comparisons-v1.json','/mechanisms/'+n)for n in names]
facetmap={'t370-exact-source-action-integral-hostiles':['runtime','geometry','crystalline','entropy'],'t370-signed-M7-fixed-AST-cost-prototype':['policy','recorder'],'t371-budgeted-signed-M7-typed-AST-environment':['policy','recorder'],'t372-frontier-native-Work2-fullcertificate-budget-environment':['policy','geometry'],'370-frontier-general-ATS-typed-action-environment':['policy'],'t362-prospective-query-operand-intent-feedback':['routing','policy'],'t367-history-family-visibility-to-useful-action':['routing','recorder'],'t367-residual-history-and-contract-display-binding':['routing','geometry'],'t367-verifier-work-reuse-and-resource-bounded-search':['runtime']}
rows=[];contexts=set()
for rr in test['complete_literal_binding_obligations']:
 b=deref(rr);names=facetmap[b['facet_id']];pr=b['actual_primary_pass'];body=deref(pr);contexts.update(b['all_context_indices']);rows.append(dict(binding_index=b['binding_index'],current_array_index=b['current_array_index'],commitment_id=b['commitment_id'],facet_id=b['facet_id'],full_binding=rr,all_context_indices=b['all_context_indices'],inherited_primary_argument=pr,inherited_primary_body_sha256=sha256(canonical(body)).hexdigest(),current_receiver_comparisons=mref(names),receiver_local_statement=' '.join(mechanisms[n]['result']for n in names),remaining_marked_original_input=' '.join(mechanisms[n]['remaining']for n in names),whole_binding_closed=False,full_original_predicate_closed=False,consumer_test_ordinal=87,independent_execution_credit=0,automatic_promotions=0))
put('runtime-literal-coverage-v1.json',dict(schema='Theory423RuntimeLiteralCoverage-v1',rows=rows,automatic_promotions=0))
variants=load(inputs['complete_literal_variants']['path'])['rows'];vr=[]
for i,v in enumerate(variants):
 if v['facet_id']in facetmap:
  ns=facetmap[v['facet_id']];vr.append(dict(facet_id=v['facet_id'],full_original_variant=ref(inputs['complete_literal_variants']['path'],'/rows/'+str(i)),current_receiver_comparisons=mref(ns),exact_remaining_literal_clauses=v['exact_remaining_literal_clauses'],new_receiver_residual=' '.join(mechanisms[n]['remaining']for n in ns),complete_literal_question_answered=False,independent_execution_credit=0,automatic_promotions=0))
put('literal-variant-passes-v1.json',dict(rows=vr,automatic_promotions=0))
source_map={'MS1908.03221v2':['geometry'],'CPS2104.05576v1':['geometry'],'DFV2112.14818v2':['geometry'],'dlmf-gamma-beta-2026-10-15':['runtime','recorder'],'OAI376':['recorder'],'hesselholt-big-de-rham-witt-notes':['crystalline'],'2609.22952v1-positive-Gamma-Tonelli':['recorder'],'1805.02050v1-normal-Araki-entropy':['entropy'],4:['runtime'],'kedlaya-2001-monsky-washnitzer':['geometry']};sr=[]
for x in test['source_specific_consumer_followups']:
 body=deref(x['current_result']);ns=source_map[x['source_id']];sr.append(dict(source_id=x['source_id'],source_kind=x['source_kind'],consumer_test_ordinal=87,full_original_source_consumer=x['current_result'],inherited_body_sha256=sha256(canonical(body)).hexdigest(),current_receiver_comparisons=mref(ns),receiver_local_statement=' '.join(mechanisms[n]['result']for n in ns),remaining_marked_source_receiver_input=' '.join(mechanisms[n]['remaining']for n in ns),source_specific_original_question_preserved=True,original_source_predicate_closed=False,independent_execution_credit=0,new_source_read_credit=0,automatic_promotions=0))
put('source-consumer-passes-v1.json',dict(rows=sr,automatic_promotions=0))
dr=[]
for x in opening['complete_current_discovery_consumers']:
 body=deref(x['complete_current_question']);ident=x['discovery_id']
 if any(k in ident for k in ['snapshot','mutation','byte','atomicity']):ns=['runtime','recorder']
 elif any(k in ident for k in ['recorder','cost']):ns=['recorder','policy']
 elif any(k in ident for k in ['Chow','132','174','hodge-transfer']):ns=['geometry','routing']
 elif 'ranking'in ident:ns=['routing','policy']
 else:ns=['runtime','routing','geometry']
 dr.append(dict(discovery_id=ident,consumer_test_ordinal=87,full_current_consumer_question=x['complete_current_question'],question_body_sha256=sha256(canonical(body)).hexdigest(),current_receiver_comparisons=mref(ns),receiver_local_statement=' '.join(mechanisms[n]['result']for n in ns),remaining_marked_original_input=' '.join(mechanisms[n]['remaining']for n in ns),original_discovery_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('discovery-consumer-passes-v1.json',dict(rows=dr,automatic_promotions=0))
ds=[]
for rr in test['mandatory_discussion_consumer_followups']:
 b=deref(rr);ds.append(dict(full_original_discussion_consumer=rr,consumer_test_ordinal=87,inherited_body_sha256=sha256(canonical(b)).hexdigest(),current_receiver_comparisons=mref(['runtime','routing','policy']),receiver_local_statement=mechanisms['routing']['result'],remaining_marked_original_input=mechanisms['routing']['remaining'],whole_original_question_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('discussion-consumer-passes-v1.json',dict(rows=ds,automatic_promotions=0))
put('coverage-v1.json',dict(schema='Theory423RuntimeCoverage-v1',test_ordinal=87,full_test=opening['tests'][0],literal_bindings=len(rows),literal_variants=len(vr),original_contexts=len(contexts),all_context_indices=sorted(contexts),source_consumers=len(sr),discovery_consumers=len(dr),discussion_consumers=len(ds),facets=len(facetmap),parents=sorted({x['commitment_id']for x in rows}),checked_input_paths=sorted(verified),all_whole_original_predicates_remain_open=True,mathematical_family_credit_not_consumer_count=True,automatic_promotions=0));print('COVERAGE',len(rows),len(vr),len(contexts),len(sr),len(dr),len(ds))
