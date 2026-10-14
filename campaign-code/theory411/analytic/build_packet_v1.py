"""Complete current consumer handoff, with references preserving full predicates."""
from pathlib import Path
import json,gzip,hashlib,ast
from packet_config_v1 import F
D=Path(__file__).resolve().parent;ROOT=D.parents[2];cache={}
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p
 if str(p)not in cache:cache[str(p)]=json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
 return cache[str(p)]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,k):return dict(manifest=pin(p),json_pointer=k,full_record_preserved=True)
def resolve(r):
 x=read(r['manifest']['path'])
 for k in r['json_pointer'].split('/')[1:]:x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 return x
def put(n,x):
 b=(json.dumps(x,indent=2,sort_keys=True)+'\n').encode();(D/n).write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b)
def static(path,name):
 t=ast.parse((ROOT/path).read_text());return next(ast.literal_eval(n.value)for n in t.body if isinstance(n,ast.Assign)and any(isinstance(z,ast.Name)and z.id==name for z in n.targets))
role=read('campaign-code/theory411/opening-continuity/analytic-portfolio-v1.json');inputs=role['complete_inputs'];T={n:resolve(r)for n,r in zip(role['ordinal_list'],role['tests'])}
M=static('campaign-code/theory407/analytic/build_packet_v1.py','M')
for n in [8,13,14,41,49,64]:M[n]+=['Mellin']
for n in [8,11,13,14,41,49,64]:M[n]+=['Gamma']
# Retain the explicit old literal-mechanism map but replace each mathematical
# application by the new receiver-local argument and remaining producer.
Aold=static('campaign-code/theory410/analytic/packet_config_v1.py','A')
arg={f:F[f][1]+' Required original comparison: '+F[f][3]for f in F}
R={}
for n,t in T.items():
 fs=M[n];statement=' '.join(F[f][1]for f in fs);remaining=' '.join(F[f][3]for f in fs)
 ev=[pin(D/F[f][0])for f in fs]+[pin(D/'primary-proofs-v1.md'),pin(D/'watched-producers-v1.json')]
 if 'period'in fs:ev+=[pin(D/'elliptic-gluing-output-v1.json'),pin(D/'elliptic-period-basis-proof-v1.md')]
 R[n]=dict(id=f't411-analytic-{n}',ordinal=n,test_ordinals=[n],title=F[fs[0]][1].split('.')[0],actual_receiver=' '.join(F[f][2]for f in fs),statement=statement,construction=statement,changed_receiver_local_result=statement,remaining=remaining,remaining_operand=remaining,new_remaining_operand=remaining,next_exact_test=remaining,frozen_next_exact_test=t['next_exact_test'],guards=t.get('current_qualified_guards',[])+[F[f][3]for f in fs]+['All original literal/source/discovery predicates and38 historical qualifications persist except the precise new scoped clauses explicitly adjudicated by root.'],evidence=ev,evidence_paths=[p['path']for p in ev],authority=dict(written_derivation=True,exact_or_interval_computation=True,native_composable=False,Lean=False,root_adjudicated=False),full_test_ref=role['tests'][role['ordinal_list'].index(n)],full_original_guards_ref=t['full_inherited_question_and_guards_ref'],mandatory_current_receiver_qualifications=t.get('mandatory_current_receiver_qualifications',[]),missing_registered_producer=dict(registered_commitment_ids=t['missing_registered_producer']['registered_commitment_ids'],exact_required_input=remaining),semantic_family_ids=fs,changes=[dict(lineage=f,new_producer=F[f][0])for f in fs],source_action_ordinals=t.get('source_action_ordinals',[]),automatic_promotions=0,full_parent_closed=False,native_ports=0,root_adjudicated=False)
put('per-test-results-v1.json',dict(schema='Theory411AnalyticPerTest-v1',rows=list(R.values()),automatic_promotions=0))
put('proposed-records-v1.json',dict(schema='Theory411AnalyticProposedRecords-v1',records=list(R.values()),automatic_promotions=0,root_adjudication_required=True))
rp='campaign-code/theory410/review-continuity/literal-routing-repair-v1.json.gz';bp='campaign-code/theory410/review-continuity/complete-binding-supplement-v2.json.gz'
routes=read(rp)['rows'];bindings=read(bp)['rows'];indices=sorted({int(r['json_pointer'].rsplit('/',1)[1])for t in T.values()for r in t['complete_literal_binding_obligations']})
lrows=[];wrows=[]
for i in indices:
 b=bindings[i];rt=routes[i];fs=rt['family_ids'];assert all(f in Aold for f in fs)
 ns=[n for n in rt['current_changed_producer_test_ordinals']if n in R]
 aps=[dict(family_id=f,new_mathematical_family=Aold[f][0],receiver_local_argument=arg[Aold[f][0]],evidence=pin(D/F[Aold[f][0]][0]),remaining_original_producer=b['registered_required_producer'])for f in fs]
 row=dict(inherited_exact_binding=ref(bp,f'/rows/{i}'),inherited_exact_routing=ref(rp,f'/rows/{i}'),current_array_index=i,binding_index=b['binding_index'],commitment_id=b['commitment_id'],facet_id=b['facet_id'],all_context_indices=b['all_context_indices'],original_question=b['original_question'],original_completion_test=b['original_completion_test'],original_parent_question=b['original_parent_question'],original_parent_completion_test=b['original_parent_completion_test'],registered_required_producer=b['registered_required_producer'],new_receiver_local_attempts=aps,receiver_local_argument=' '.join(a['receiver_local_argument']for a in aps),current_analytic_test_ordinals=ns,current_changed_results=[dict(test=n,result=R[n]['statement'],remaining_operand=R[n]['remaining_operand'])for n in ns],exact_remaining_literal_clauses=b['original_completion_test'],whole_binding_closed=False,literal_closed=False,original_literal_guard_executed=False,watched_only=rt['execution_owner']!='analytic',independent_experiment_credit=0,automatic_promotions=0)
 (lrows if rt['execution_owner']=='analytic'else wrows).append(row)
put('literal-results-v1.json.gz',dict(schema='Theory411AnalyticLiteralFeedback-v1',rows=lrows,automatic_promotions=0,whole_parent_closures=0))
put('watched-producer-results-v1.json.gz',dict(schema='Theory411AnalyticWatchedFeedback-v1',rows=wrows,automatic_promotions=0,independent_experiments=0))
vp='campaign-code/theory410/review-continuity/literal-variant-adjudications-v2.json';variants=read(vp)['rows'];facets={b['facet_id']for b in lrows};vrows=[]
for vi,v in enumerate(variants):
 if v['facet_id']not in facets:continue
 apps=[r for r in lrows if r['facet_id']==v['facet_id']];fs=sorted({a['new_mathematical_family']for r in apps for a in r['new_receiver_local_attempts']})
 vrows.append(dict(variant_index=vi,facet_id=v['facet_id'],literal_question=v['literal_question'],literal_completion_test=v['literal_completion_test'],exact_inherited_variant=ref(vp,f'/rows/{vi}'),new_receiver_specific_passes=[dict(family=f,argument=arg[f],evidence=pin(D/F[f][0]))for f in fs],owned_pair_indices=[r['current_array_index']for r in apps],remaining_original_clauses=v['exact_remaining_literal_clauses'],historical_completed_inputs_preserved=v['inherited_completed_literal_clauses'],full_predicate_closed=False,automatic_promotions=0))
put('literal-variant-results-v1.json',dict(schema='Theory411AnalyticVariantFeedback-v1',rows=vrows,automatic_promotions=0))
# Reuse the inherited semantic classification, not its old answers.
oldtree=ast.parse((ROOT/'campaign-code/theory410/analytic/build_packet_v1.py').read_text());Smap={};G=static('campaign-code/theory407/analytic/build_packet_v1.py','G')
for node in oldtree.body:
 s=ast.unparse(node)
 if s.startswith('Smap =') or s.startswith('Smap[') or s.startswith('Smap.update('):
  env=dict(Smap=Smap);exec(compile(ast.Module([node],type_ignores=[]),'old-classification','exec'),{},env);Smap=env['Smap']
 if s.startswith('G[')or s.startswith('G.update('):exec(compile(ast.Module([node],type_ignores=[]),'old-classification','exec'),{},{'G':G})
Smap.update({'finite-quotient-2609.26768':['period'],'elliptic-exactness-2609.16444v1':['period'],'milne-svi-Riemann-integral-Hodge':['period']})
sp='campaign-code/theory410/review-continuity/source-consumer-probes-v1.json';srows=[]
for i,s in enumerate(read(sp)['rows']):
 n=s['consumer_test_ordinal']
 if n not in R:continue
 fs=Smap[str(s['source_id'])]
 srows.append(dict(source_consumer_row_index=i,inherited_source_consumer=ref(sp,f'/rows/{i}'),source_id=s['source_id'],source_kind=s['source_kind'],consumer_test_ordinal=n,source_hypothesis_probe=' '.join(arg[f]for f in fs),new_consumer_result=R[n]['statement'],new_mechanism_families=fs,evidence=[pin(D/F[f][0])for f in fs]+[pin(D/'source-pins-v1.json')],evidence_paths=[str((D/F[f][0]).relative_to(ROOT))for f in fs],exact_new_remaining_operand=R[n]['remaining_operand'],original_source_predicate_closed=False,source_role='Actual changed receiver mechanism or explicit missing-source-hypothesis probe; original complete source record retained by digest reference.',independent_experiment_credit=0,automatic_promotions=0))
expected_sources={(str(s['source_id']),n)for n,t in T.items()for s in t['source_specific_consumer_followups']}
assert expected_sources=={(str(s['source_id']),s['consumer_test_ordinal'])for s in srows}
put('source-action-results-v1.json',dict(schema='Theory411AnalyticSourceFeedback-v1',rows=srows,consumer_pairs=srows,consumer_pair_count=len(srows),automatic_promotions=0))
for f,inds in {'period':[568,585,586,605,606],'Thorin':[569],'Mellin':[570],'Gamma':[571],'state':[572],'entropy':[573],'AF':[574],'rotation':[575],'Witt':[576,587,588]}.items():G.setdefault(f,set()).update(inds)
gp='campaign-code/theory410/review-continuity/complete-discovery-handoff-v1.json';drows=[]
for i,q in enumerate(read(gp)['questions']):
 for sn,cq in q.get('declared_primary_next_questions_by_consumer',{}).items():
  n=int(sn)
  if n not in R:continue
  cats=[f for f,ix in G.items()if i in ix];assert cats,(i,q['id'])
  fs=list(dict.fromkeys('Witt'if f=='arithmetic'else'AF'if f=='policy'else f for f in cats));assert all(f in F for f in fs)
  drows.append(dict(inherited_discovery=ref(gp,f'/questions/{i}'),discovery_question_index=i,discovery_id=q['id'],consumer_test_ordinal=n,exact_consumer_question=ref(gp,f'/questions/{i}/declared_primary_next_questions_by_consumer/{n}'),new_receiver_local_result=R[n]['statement'],receiver_local_probe=' '.join(arg[f]for f in fs),new_question_specific_mechanism_passes=[dict(question_mechanism_class=f,new_receiver_local_probe=F[f][1],precise_missing_original_producer=F[f][3],evidence=pin(D/F[f][0]))for f in fs],evidence=[pin(D/F[f][0])for f in fs],current_remaining_operand=R[n]['remaining_operand'],remaining_exact_consumer_question=ref(gp,f'/questions/{i}/declared_primary_next_questions_by_consumer/{n}'),registered_original_producer=T[n]['missing_registered_producer'],current_qualified_consumer_operands=q.get('current_qualified_consumer_operands',[]),original_question_closed=False,independent_experiment_credit=0,automatic_promotions=0))
actual_discovery={(r['discovery_id'],r['consumer_test_ordinal'])for r in drows}
expected_discovery={(q['discovery_id'],n)for n,t in T.items()for q in t['inherited_discovery_consumer_followups']}|{(q['id'],n)for n,t in T.items()for q in t['additional_discovery_questions']}
assert expected_discovery==actual_discovery,(expected_discovery-actual_discovery,actual_discovery-expected_discovery)
put('discovery-consumer-results-v1.json.gz',dict(schema='Theory411AnalyticDiscoveryConsumers-v1',rows=drows,automatic_promotions=0,unique_discovery_questions=len({r['discovery_id']for r in drows}),exact_consumer_count=len(drows),all_original_source_and_discovery_obligations_preserved=True))
new=[
 ('elliptic-period-gluing-genus2torsion',[52,84,85],'Construct a marked map identifying or distinguishing the actual index9 ellipticBetti cokernel/dual kernel and root genus2 isotropic3torsion subgroup. Preserve degree, variance, symplectic pairing and exact bases. Use the completeB matrices and3P=C B as inputs.','period'),
 ('elliptic-local-to-global-period-family',[52,84,85],'Consume the localetale norm-solution family and locallyconstant integralB matrices; compute global branch monodromy, mixed Eplus integral labels and fullsurface134/cup/residue transport.','period'),
 ('original-P-division-equations',[52,84,85],'Turn the exact3P=C B CM homomorphism relation and index9 congruences into polynomial/rational output for the originalP components with the chosen basepoint and division branch.','period'),
 ('arbitrary-shape-certified-normalizer-domain',[8,13,14,41,49,64],'Extend the new allpositivea,u contour theorem to effective request-dependentwork and stronger density/score/Mellin domains, preserving actualselectednormalizer positivity, originalGEMTV input andnative arithmetic boundary.','Mellin'),
 ('adaptive-observer-orbit-beyond-k1r2',[8,13,14,41,49,64],'Extend the exactpositivealpha,b adaptivechartorbit to certifiedk,r centers or compactchart selection, retaining variablewindows andK-and-epsilon dependence; investigate actualFisher/RKHS maps.','Thorin'),
 ('state-corrected-modular-smoothing',[9,10,30,34,45,52,62,65,70],'Use the exactstate-preserving formdomainUCP approximation and its explicitmodular defect to construct a covariant geometric correction or prove a precise originaldomain obstruction; retain actualPF shiftedclock andaction.','state'),
 ('nonproduct-multiscale-coherent-entropy',[34,35,45,65],'Extend the genuinefinitefirstbit coupling and3-jumpCP minorization to declaredmultiscale interactions with preservedstate, support andinfinitecore/domain control; do not inferLF570constants.','entropy'),
 ('AF-boundary-extension-source-mechanism',[10,34,62,64,71,74],'Construct an enlargedCantorspace with anexplicitfactor tooriginalF2boundary satisfying the source commutinglocallyfiniteH hypotheses, or an alternative receiver preservingdeclaredstate/rates. Theoriginalboundarycentralizer obstruction andnonsimplepositiveaction arecompletedinputs.','AF'),
 ('NPT-population-stationarity',[9,45],'Use the newly improvedpositiveNPT population state to evaluate further independentpopulation/angular directions and constrainedstationarity, keeping referenceq2/5 andfull54statecost.','rotation'),
 ('ordinary-Witt-derived-Cech-chain',[26,27],'Consume allfiniteWitt ordinaryKahler vanishing, retainedderivedtorsionH1 andactualnegative-degreecotangent map; construct the exactregular-baseCech andfilteredWitt/PD chain arrows withGalois,solid andAS3marking guards.','Witt')]
put('new-discovery-questions-v1.json',dict(schema='Theory411AnalyticNewQuestions-v1',questions=[dict(id='t411-analytic-'+i,consumer_test_ordinals=ns,question=q,next_exact_test=q,evidence=pin(D/F[f][0]),status='pending',whole_parent_closed=False,automatic_promotions=0)for i,ns,q,f in new],automatic_promotions=0))
src=read(D/'source-pins-v1.json')
put('new-source-followups-v1.json',dict(schema='Theory411AnalyticNewSourceFollowups-v1',sources=[dict(id=s['id'],source=s['source'],consumer_test_ordinals=[n for n in R if any(f in M[n]for f in s['mechanism_families'])],exact_source_windows=s['exact_read_window'],executed_mechanism=s['executed_adapter'],next_source_application=' '.join(F[f][3]for f in s['mechanism_families']),automatic_promotions=0)for s in src['sources']],web_source=src['web_primary_sources'],automatic_promotions=0))
put('successor-test-portfolio-v1.json',dict(schema='Theory411AnalyticCompleteSuccessor-v1',tests=[dict(ordinal=n,id=f't412-analytic-{n}',full_original_test=R[n]['full_test_ref'],exact_next_test=R[n]['remaining_operand'],all_original_questions_and_guards_preserved=True,complete_current_test=ref(D/'per-test-results-v1.json',f'/rows/{j}'),original_source_consumers=T[n]['source_specific_consumer_followups'],original_discovery_consumers=T[n]['inherited_discovery_consumer_followups'],additional_discovery_questions=T[n]['additional_discovery_questions'],complete_literal_binding_obligations=T[n]['complete_literal_binding_obligations'])for j,n in enumerate(R)],complete_literal_handoff=pin(D/'literal-results-v1.json.gz'),complete_watched_handoff=pin(D/'watched-producer-results-v1.json.gz'),complete_variant_handoff=pin(D/'literal-variant-results-v1.json'),complete_source_handoff=pin(D/'source-action-results-v1.json'),complete_discovery_handoff=pin(D/'discovery-consumer-results-v1.json.gz'),new_discoveries=pin(D/'new-discovery-questions-v1.json'),new_sources=pin(D/'new-source-followups-v1.json'),full_original_scope=inputs['complete_successor_scope'],automatic_promotions=0,broader_parents_closed=0,successor_opened=False))
counts=dict(tests=len(R),owned_literal_rows=len(lrows),watched_literal_rows=len(wrows),all_mandatory_literal_rows=len(indices),literal_variants=len(vrows),source_consumers=len(srows),discovery_consumers=len(drows),unique_discoveries=len({r['discovery_id']for r in drows}))
put('coverage-v1.json',dict(schema='Theory411AnalyticExactCoverage-v1',status='PASS',counts=counts,exact_ordinal_set=sorted(R),source_pair_equality=True,discovery_pair_equality=True,literal_reference_union_equality=True,complete_current_qualifications_retained=inputs['mandatory_current_receiver_qualifications'],independent_experiment_per_consumer=False,automatic_promotions=0))
put('advisory-packet-v1.json',dict(schema='Theory411AnalyticAdvisory-v1',authority='Advisory written arguments, exact algebra, intervalcertificates andsource-mechanism probes; rootadjudication/independentreview required.',counts=counts,semantic_families=len(F),new_discovery_questions=len(new),proposed_records=pin(D/'proposed-records-v1.json'),primary_derivations=pin(D/'primary-proofs-v1.md'),period_basis_proof=pin(D/'elliptic-period-basis-proof-v1.md'),source_pins=pin(D/'source-pins-v1.json'),effort=pin(D/'effort-v1.json'),coverage=pin(D/'coverage-v1.json'),service_candidate=pin(D/'service-candidate-v1.json'),successor=pin(D/'successor-test-portfolio-v1.json'),full_parents_closed=0,native_ports=0,Lean_new_proofs=0,automatic_promotions=0,strongest_successor='Explicitperiodgluing/genus2torsion correspondence, mixedcompilerintegrallabels andglobalmonodromy; originalPdivisionequations; state-modular covariant smoothing and multiscaleentropy; actualregular-baseWitt/Cech maps.'))
print('PASS complete packet',counts)
