from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,re
D=Path('campaign-code/theory413/geometry')
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
@lru_cache(None)
def pin(p):
 p=Path(p);assert not p.is_absolute();b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def save(n,o):(D/n).write_text(json.dumps(o,indent=2)+'\n')
checked={}
def resolve(r):
 p=r['manifest']['path'];assert pin(p)==r['manifest'],p
 d=read(p)
 for k in r['json_pointer'].split('/')[1:]:d=d[int(k)]if isinstance(d,list)else d[k.replace('~1','/').replace('~0','~')]
 checked[p,r['json_pointer']]=hashlib.sha256(json.dumps(d,sort_keys=True).encode()).hexdigest();return d
P=read('campaign-code/theory413/opening-continuity/geometry-portfolio-v1.json');inputs=P['complete_inputs'];ords=P['ordinal_list'];tests={resolve(r)['ordinal']:resolve(r)for r in P['tests']};R=read(D/'proposed-records-v1.json')['records'];ri={r['ordinal']:i for i,r in enumerate(R)};F=read(D/'family-results-v1.json')['families'];M=read(D/'family-results-v1.json')['test_families']
def current(o):return ref(D/'proposed-records-v1.json',f'/records/{ri[o]}')
def compare(o,kind,identity):
 return dict(literal_receiver=tests[o]['actual_receiver'],operation_checks=[dict(family=k,changed_receiver_result=F[k]['result'],hostile_boundary=F[k]['falsifier'],remaining_interface=F[k]['remaining'],evidence=F[k]['evidence'])for k in M[str(o)]],comparison_kind='same literal receiver, scoped operand update; original compound predicate retained',full_predicate_closed=False,independent_execution_credit=0)
pertests=[dict(ordinal=o,opening_test=P['tests'][ords.index(o)],record=current(o),inherited_hostiles=tests[o]['inherited_hostile_controls'],current_qualified_guards=tests[o]['current_qualified_guards'],receiver_local_pass=compare(o,'test',o),native_ports=0,root_adjudicated=False,automatic_promotions=0)for o in ords]
save('per-test-passes-v1.json',dict(schema='Theory413GeometryPerTestPasses-v1',rows=pertests,automatic_promotions=0))
# Consumer receipts do not multiply mathematical work; every exact current payload is resolved and retained.
srows=[]
for o,t in tests.items():
 for s in t['source_specific_consumer_followups']:
  old=resolve(s['current_result']);srows.append(dict(source_id=s['source_id'],consumer_test_ordinal=o,exact_original_source_consumer=s['current_result'],exact_payload_sha256=checked[s['current_result']['manifest']['path'],s['current_result']['json_pointer']],current_actual_receiver_pass=current(o),receiver_comparison=compare(o,'source',s['source_id']),source_authority_qualification=old.get('source_authority_qualification'),source_scope_preserved=True,source_version_unresolved='version' in str(s['source_id']),original_source_predicate_closed=False,independent_execution_credit=0))
drows=[]
for x in P['complete_current_discovery_consumers']:
 o=x['consumer_test_ordinal'];q=x['complete_current_question'];d=resolve(q)
 # Read its explicitly preserved immediate original question as well as the final current view.
 if isinstance(d,dict) and isinstance(d.get('exact_inherited_consumer_question'),dict):resolve(d['exact_inherited_consumer_question'])
 drows.append(dict(discovery_id=x['discovery_id'],consumer_test_ordinal=o,exact_current_question=q,exact_payload_sha256=checked[q['manifest']['path'],q['json_pointer']],current_actual_receiver_pass=current(o),receiver_comparison=compare(o,'discovery',x['discovery_id']),full_question_closed=False,independent_execution_credit=0))
assert len(drows)==len(P['complete_current_discovery_consumers'])
save('source-consumer-passes-v1.json',dict(schema='Theory413GeometrySourceConsumers-v1',rows=srows,automatic_promotions=0));save('discovery-consumer-passes-v1.json',dict(schema='Theory413GeometryDiscoveryConsumers-v1',rows=drows,complete_opening_selection=True,automatic_promotions=0))
source_reads=[
('../poly-assist/sources/arxiv/math-9912245v1/source/article.tex','475-535','Actual-object Atiyah trace; compare sameWglobalquadraticmodel without substituting itsnormalbundle',['w']),
('../poly-assist/sources/arxiv/2609.18454v1/source/arxiv-with-exercises.tex','534-552','Normalcone/Rees/refinedGysin mechanism instantiatedonORIGINALocticideal andclosedfieldKummercenters',['octic','cm11','cubic']),
('../poly-assist/sources/arxiv/1712.02252v3/source/Floer_Theory.tex','124-160','Local-systemparalleltransport; executeEndcoefficients foractualselfmorphism problem',['moment']),
('../poly-assist/sources/arxiv/2610.01829/source/CohomologyJbar2_v2.tex','285-310','FineJacobianssheaf/rigidificationguard; actualglobalPoincarejets beforecompactifiedfamilyadapter',['conductor']),
('campaign-code/theory404/geometry/sources/ozeki-2209.01811v2.tex','538-557','Rationalcomparisonboundary; actualintegralFiterates arederivedonCMlines',['a5','c11']),
('../poly-assist/sources/arxiv/2609.27916/source/tate_conjecture_all_powers_abelian_fourfolds.tex','350-431','Hodgetorus/charactermechanism instantiatedonjointJ15withmixedsixfoldtargets',['cm15']),
('../poly-assist/sources/arxiv/2609.17703v1/source/PrymTautological.tex','2179-2240','Actualpullback/norm/dual-isogenykernel mechanism: complementary[21]map andprimekernelguards',['hermitian'])]
save('source-read-pins-v1.json',dict(schema='Theory413GeometrySourceReads-v1',mirror_read_only=True,reads=[dict(pin=pin(p),lines=l,mechanism=m,families=f,receiver_execution=[F[k]['evidence']for k in f],authority='source mechanism with receiver-local proof; no automatic transfer')for p,l,m,f in source_reads],reading_execution_credit=0,automatic_promotions=0))
questions=[]
for k,f in F.items():
 if f['peer_only']:continue
 questions.append(dict(id='t413-geometry-'+k+'-successor',question=f['remaining'],proposal=f['result'],consumer_test_ordinals=[o for o in ords if k in M[str(o)]],guard=f['falsifier'],falsifier=f['falsifier'],next_exact_probe=f['remaining'],evidence=f['evidence'],status='pending',full_parent_closed=False,automatic_promotions=0))
save('new-discoveries-v1.json',dict(schema='Theory413GeometryDiscoveredQuestions-v1',questions=questions,automatic_promotions=0))
identities={'math-9912245v1':'BFmath9912245v1','2609.18454v1':'2609.18454v1','1712.02252v3':'floer-1712.02252v3-intersection-complex','2610.01829':'t408-compactified-cusp','sources':'ozeki-2209.01811v2','2609.27916':'2609.27916-polarized-lattice','2609.17703v1':'2609.17703v1-prym-polarization'}
save('new-source-followups-v1.json',dict(schema='Theory413GeometryNewSourceConsumers-v1',rows=[dict(source_id=identities.get(Path(p).parent.parent.name,'ozeki-2209.01811v2'),pin=pin(p),identity_kind='new-version-pinned-source'if'2609.17703'in p else'existing-bytes-mechanism-addendum',families=f,consumer_test_ordinals=sorted({o for o in ords if set(f)&set(M[str(o)])}),question=' '.join(F[k]['remaining']for k in f),proposal=' '.join(F[k]['result']for k in f),guard=' '.join(F[k]['falsifier']for k in f),falsifier=' '.join(F[k]['falsifier']for k in f),next_exact_probe=' '.join(F[k]['remaining']for k in f),source_reading_credit=0,full_parent_closed=False)for p,_,_,f in source_reads],automatic_promotions=0))
save('successor-tests-v1.json',dict(schema='Theory413GeometrySuccessorTests-v1',tests=[dict(ordinal=o,exact_original_test=P['tests'][ords.index(o)],completed_local_inputs=current(o),next_exact_test=R[ri[o]]['next_exact_test'],guards=R[ri[o]]['guards'],all_original_literal_source_discovery_predicates_retained=True,full_parent_closed=False,automatic_promotions=0)for o in ords],automatic_promotions=0))
units=[('sameWglobalquadraticmodel-and-ambient-interface',14,4),('actualcomplementaryisogeny-primekernels',10,5),('CM11closedfieldresolutioncenters',9,5),('CM15jointtorus-sixfoldreopening',12,8),('CM19uniformfamilymonodromy',11,0),('actualCMiteratedNygaard',8,4),('momentEndparalleltransport',9,7),('globalPoincareformaljets',10,5),('originalocticReesgraph',9,7),('literalcubicanticanonicalmodel',6,2),('currentpeerreceivercomparisons',2,0)]
total=sum(x[1]for x in units);paper=sum(x[2]for x in units);assert paper/total>=.4
save('effort-ledger-v1.json',dict(schema='Theory413GeometryEffort-v1',unit='Retrospective estimated substantive research/implementation units, not wall-clock time or artifact count',planned_total=100,planned_paper_execution=42,actual_estimated_total=total,actual_estimated_paper_implementation=paper,paper_fraction=paper/total,rows=[dict(family=n,substantive_units=a,paper_execution_units=b)for n,a,b in units],excluded=['reading and pinning','administration and serialization','routing and duplicate consumer joins','unchanged replay','other agents construction credit'],estimate_not_time_tracking=True,new_native_operations=0,new_registered_services=0,new_Lean_proofs=0,programs='Reproducible private research executables; no callable/native service registration',automatic_promotions=0))
save('trajectory-export-v1.json',dict(schema='Theory413GeometryTypedTrajectories-v1',baseline='68e71f243d6690684fee9d886e5c0594790f048a',families=[dict(family=k,question=f['remaining'],proposal=f['result'],probe=f['evidence'],feedback=f['falsifier'],whole_lineage_group=('cm_iterated'if k in['a5','c11']else k),companion_independence_weight=0 if f['peer_only']or k=='c11'else 1)for k,f in F.items()],training=False,reinforcement_readiness=False,root_equal_budget_evaluation_required=True,automatic_promotions=0))
save('search-execution-v1.json',dict(schema='Theory413GeometrySearchFeedback-v1',prospective=pin(D/'prospective-freeze-v1.json'),queries=[pin(p)for p in sorted(D.glob('*-search-v1.json'))],decisions=[dict(family=k,proposal=f['result'],probe=f['evidence'],feedback=f['remaining'])for k,f in F.items()],orthogonal_route='JointCMtorus reopens4exceptionalsupportsonX15×J5withoutCM3; literalnonCIsurfaceproducesexplicitnodalanticanonicalquartic withoutnewH4claim.',automatic_promotions=0))
save('resolved-consumer-reference-digests-v1.json',dict(schema='Theory413GeometryResolvedConsumerReferences-v1',refs=[dict(path=p,json_pointer=ptr,resolved_payload_sha256=sha)for(p,ptr),sha in sorted(checked.items())],routing_execution_credit=0,automatic_promotions=0))
print(dict(source_consumers=len(srows),discovery_consumers=len(drows),new_questions=len(questions),effort=total,paper=paper))
