from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,sys,datetime
D=Path('campaign-code/theory433/geometry')
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
@lru_cache(None)
def pin(p):
 p=str(p);b=Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
 p=D/n;b=(json.dumps(x,indent=2)+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b)
def ref(p,q):return dict(manifest=pin(str(p)),json_pointer=q,full_record_preserved=True)
checked={}
def resolve(r):
 p=r['manifest'];assert pin(p['path'])=={k:p[k]for k in ['path','bytes','sha256']},p['path'];x=read(p['path'])
 for b in r['json_pointer'].split('/')[1:]:
  b=b.replace('~1','/').replace('~0','~');x=x[int(b)]if isinstance(x,list)else x[b]
 checked[(p['path'],r['json_pointer'])]=hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest();return x
def checkpins(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=set(x):assert pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']},x['path']
  else:
   for z in x.values():checkpins(z)
 elif isinstance(x,list):
  for z in x:checkpins(z)
vpath='campaign-code/theory433/opening-engineering/projection-v1/geometry-view-v1.json';v=read(vpath);ords=v['ordinals'];checkpins(v['current_complete_inputs']);checkpins(v['completed_scoped_operands'])
def walkrefs(x):
 if isinstance(x,dict):
  if 'manifest'in x and 'json_pointer'in x:resolve(x)
  else:
   for z in x.values():walkrefs(z)
 elif isinstance(x,list):
  for z in x:walkrefs(z)
walkrefs(v)
alltests=read('campaign-code/theory432/geometry/materialized-all-tests-v1.json.gz');save('materialized-all-tests-v1.json.gz',alltests);tests=[t for t in alltests if t['ordinal']in ords];assert len(tests)==26
save('materialized-tests-v1.json.gz',tests)
old=read('campaign-code/theory432/geometry/family-results-v1.json');M=old['test_families'];F={}
from family_specs_v1 import S
for k,(statement,remaining,guard,falsifier,files,source)in S.items():
 F[k]=dict(actual_receiver=statement,original_receiver='Exact original predicates in materialized tests and current literal/source/discovery/discussion bindings; changed receiver does not close them.',id='t433-geometry-'+k,statement=statement,construction=statement,remaining_operand=remaining,next_exact_test=remaining,guards=[guard],falsifier=falsifier,evidence=[pin(str(D/x))for x in files],proof=pin(str(D/'geometry-derivations-v1.md')),authority_class='written-proof-and-exact-computation-advisory',source_execution=source,full_parent_closed=False,original_full_predicate_closed=False,root_adjudicated=False,automatic_promotions=0,native_ports=0,native_composable=False,separately_callable_checker=bool(files),independent_execution_credit=0 if k=='prym'else 1)
actual_receivers={k:r['statement'] for k,r in F.items()}
for k,r in F.items():
 r['actual_receiver']=actual_receivers[k]
 r['original_receiver']=dict(full_original_tests=[dict(ordinal=t['ordinal'],test=t['test'],exact_test=ref(D/'materialized-all-tests-v1.json.gz','/'+str(i)))for i,t in enumerate(alltests)if k in M.get(str(t['ordinal']),[])],changed_receiver_does_not_close_original=True)
F['prym']['evidence']=[pin('campaign-code/theory432/root/q8-deck-output-v1.json')]
F['cm15']['evidence']=[pin('campaign-code/theory432/root/cm15-graph-output-v1.json'),pin('campaign-code/theory432/root/cm15-graph-derivation-v1.md')]
F['cm15']['independent_execution_credit']=0
F['moment-homotopy']['independent_execution_credit']=0
F['moment-homotopy']['shared_mathematical_family']='moment'
F['octic']['evidence']+=[pin('campaign-code/theory432/root/pham-cycle-validation-v1.json')]
for k in ['support','prym','cm15','octic','moment-homotopy']: F[k]['independent_execution_credit']=0
F['support']['shared_mathematical_family']='conic'
peerfile=D/'root-peer-inputs-v1.json'
if peerfile.exists():
 for k,r in read(peerfile).items():
  F[k]['statement']=r['statement']; F[k]['construction']=r['statement']; F[k]['actual_receiver']=r['statement']; F[k]['evidence'] += [pin(p) for p in r['evidence']]

peer={k:dict(x)for k,x in old['peer_comparisons'].items()if k in['c11','pd']}
peer['pd']['result']='Current exact scalar obstruction valuation62 does not identify a geometricJ7 lattice or finitePD/Nygaard/solid map. Completed431 analytic horizontal detector stays complete; it supplies none of these missing maps.'
peer['pd']['independent_execution_credit']=0
peer['c11']['result']='New433 y-coordinate rational-subfield symbols descend after multiplication by11 to constants on the characteristic0 product. This is not the original finite-characteristic crystallineC11 receiver or its ordered integral target map.'
peer['c11']['evidence']=[pin(str(D/'cm11-y-language-output-v1.json'))]
peer['c11']['independent_execution_credit']=0
save('family-results-v1.json',dict(schema='Theory433GeometryDistinctFamilies-v1',families=F,peer_comparisons=peer,test_families=M,mathematical_families=len(F),automatic_promotions=0))
def fr(k):return ref(D/'family-results-v1.json',('/families/'if k in F else'/peer_comparisons/')+k)
records=[dict(**r,family_id=k,consumer_test_ordinals=[int(o)for o,ks in M.items()if k in ks],lane='geometry',semantic_executable=False,root_adoption_required=True)for k,r in F.items()]
save('proposed-records-v1.json',dict(schema='Theory433GeometryDistinctProposedRecords-v1',records=records,forced_historical_wrappers=[],automatic_promotions=0,root_adjudicated=False))
# Every old interface retains its full exact hypotheses and receives the applicable changed producer.
oldsem=read('campaign-code/theory432/geometry/interface-family-comparisons-v1.json')['rows']
assign={
'same-nonzero-object-global-deformation':['conductor-resolution','theta'],
'categorical-Floer-realization':['moment','moment-homotopy'],
'CM11-ordered-target-and-regulator':['cm11'],
'CM15-common-surface-and-Weil-input':['cm15'],
'CM19-outside-census-proper-seed':['cm19'],
'inverse-equations-and-compatible-Hodge-transport':['support','conic','prym','octic'],
'genus2-rigidified-stack-descent':['theta','conductor-resolution'],
'Rees-nearby-integral-family':['cubic','filtered-crystal'],
'finite-Nygaard-to-derived-solid':['filtered-crystal'],
'prime-to-p-Milnor-versus-smooth-crystal':['filtered-crystal'],
'cubic329-new-class-versus-bounded-plane-limit':['cubic'],
'Fermat-SNC-compact-integral-marking':['support','conic','prym','octic'],
'integral-retained-splitting-and-descent':['theta','conductor-resolution','prym'],
'Hermitian-Chow-numerical-and-target':['support','mixed'],
'Kummer-collar-versus-compact-cycle':['prym','conic'],
'geometric-Haar-retained-detail':['prym','theta'],
'Nielsen-contact-metric-and-integral-gauge':['prym'],
'integral-period-choice-entropy':['prym'],
'poly-power-cup-and-coefficient-variance':['filtered-crystal','moment'],
'CM7-Rees-proper-comparison':['filtered-crystal'],
'higher-integral-chain-and-Postnikov':['moment','mixed'],
'prism-seams-full-tensor':['mixed','moment'],
'EML-Fold-operation-language':['moment'],
'ordered-group-building-higher-maps':['moment','mixed'],
'discrete-Lie-full-building-coefficients':['moment','mixed'],
'physical-forcing-domain-and-adjoint':['moment-homotopy'],
'source46-exact-hypothesis-scope':['theta','octic','cm19','cm11'],
'typed-search-actions-and-verification-lifecycle':['theta','octic'],
'Work2-original-phase-families':['theta','octic','prym']}
sem=[]
for i,r in enumerate(oldsem):
 ks=assign.get(r['interface_family'],[])
 msg=' '.join(F[k]['statement']+' Remaining exact producer: '+F[k]['remaining_operand']+' Guard: '+F[k]['guards'][0] for k in ks)
 if not ks:msg='The changed geometry operands contain no receiver map satisfying the following original interface hypotheses: '+str(r['exact_original_hypotheses'])+'. The full original test remains pending. The previous receiver-local comparison remains applicable and is preserved below; no independent mathematical execution is credited for this propagation.'
 sem.append(dict(interface_family=r['interface_family'],current_receiver_comparison=msg,exact_original_hypotheses=r['exact_original_hypotheses'],prior_comparison=ref('campaign-code/theory432/geometry/interface-family-comparisons-v1.json',f'/rows/{i}'),prior_comparison_text=r['current_receiver_comparison'],new_family_results=[fr(k)for k in ks],completed_operand_qualifications=r['completed_operand_qualifications'],independent_execution_credit=0,full_parent_closed=False,automatic_promotions=0))
save('interface-family-comparisons-v1.json',dict(rows=sem,automatic_promotions=0));si={r['interface_family']:i for i,r in enumerate(sem)}
overlay=read('campaign-code/theory425/review-continuity-semantic/all2272-literal-applicability-overlay-v3.json')['rows'];oi={x['facet_id']:x for x in overlay};literal=[]
for x in v['literal_obligations']:
 b=resolve(x['current_binding']);resolve(x['current_routing']);q=resolve(x['exact_original_question']);c=resolve(x['exact_original_completion']);fam=oi[x['facet_id']]['interface_family'];ks=list(dict.fromkeys(k for o in x['selected_producer_ordinals']for k in M[str(o)]))
 literal.append(dict(**x,exact_original_question_text=q,exact_original_completion_text=c,current_receiver_interface_family=fam,current_family_comparison=ref(D/'interface-family-comparisons-v1.json',f'/rows/{si[fam]}'),current_geometry_family_operands=[fr(k)for k in ks],current_qualified_producer_precedence=b.get('current_operative_qualification'),full_original_predicate_executed=False,full_original_predicate_closed=False,independent_execution_credit=0))
save('literal-binding-passes-v1.json.gz',dict(rows=literal,automatic_promotions=0,root_adjudicated=False))
per=[]
for i,t in enumerate(tests):
 o=t['ordinal'];ks=M[str(o)];cur=next(x for x in v['tests']if x['ordinal']==o)
 per.append(dict(ordinal=o,exact_full_test=ref(D/'materialized-tests-v1.json.gz',f'/{i}'),full_original_question=t['test'],family_ids=ks,family_results=[fr(k)for k in ks],current_proposed_statement=' '.join(F[k]['statement']if k in F else peer[k]['result']for k in ks),specific_remaining_producers=[F[k]['remaining_operand']if k in F else peer[k]['remaining']for k in ks],specific_falsifiers=[F[k]['falsifier']for k in ks if k in F],historical_missing_registered_producer_text=t['missing_registered_producer'],historical_missing_is_not_current_status=True,current_opening_summary=cur,completed_input=t.get('current_completed_scoped_input'),all_current_qualifications_preserved=True,whole_original_predicate_closed=False,independent_execution_credit=0))
save('per-test-passes-v1.json.gz',dict(rows=per,automatic_promotions=0))
for name,key in [('source-consumer-passes','current_source_consumers'),('discovery-consumer-passes','current_discovery_consumers'),('discussion-consumer-passes','current_discussion_consumers')]:
 rows=[]
 for x in v[key]:
  r=resolve(x['current']);o=x['consumer_test_ordinal']
  if 'exact_source'in x:resolve(x['exact_source'])
  if 'exact_question'in x:resolve(x['exact_question'])
  rows.append(dict(**x,full_current_consumer_text=r,current_family_results=[fr(k)for k in M[str(o)]],receiver_local_remaining_producers=[F[k]['remaining_operand']if k in F else peer[k]['remaining']for k in M[str(o)]],full_original_predicate_closed=False,source_execution_credit=0,independent_execution_credit=0))
 save(name+'-v1.json.gz',dict(rows=rows,automatic_promotions=0,root_adjudicated=False))
# Preserve all46 original source action hypotheses. Their literal full actions remain pending.
s46=read('campaign-code/theory432/geometry/original46-applicability-v1.json')['rows'];srows=[]
s46map={'G0':['cubic'],'G1':['support','conic'],'G2':['cubic','theta'],'G3':['filtered-crystal'],'G4':['cm15'],'G5':['moment','moment-homotopy'],'G6':['support','prym'],'G7':['cubic','filtered-crystal'],'G8':['theta','conductor-resolution'],'G9':['mixed','support'],'G10':['support','conic'],'G11':['cm19'],'I0':['moment'],'I2':['filtered-crystal'],'I3':['filtered-crystal','moment'],'I7':['moment'],'I8':['filtered-crystal'],'I9':['filtered-crystal'],'I16':['moment'],'I17':['moment'],'I19':['moment'],'I20':['prym']}
for i,r in enumerate(s46):
 srows.append(dict(**{k:v for k,v in r.items()if k not in ['current_comparison']},current433_geometry_scope=ref(D/'family-results-v1.json','/families'),current_comparison=(' '.join(F[k]['statement']+' Exact remaining original producer: '+F[k]['remaining_operand']+' Guard: '+F[k]['guards'][0]for k in s46map[r['id']])if r['id']in s46map else 'No changed geometry producer has the receiver hypotheses required by '+str(r['literal_source_hypotheses'])+'. The exact original source action and its assigned lane remain pending; '+str(r['registered_producer_obligation'])),prior432_application=ref('campaign-code/theory432/geometry/original46-applicability-v1.json',f'/rows/{i}')))
save('original46-applicability-v1.json',dict(rows=srows,source_actions=46,automatic_promotions=0))
completed=read(v['completed_scoped_operands']['path']);save('completed-input-precedence-v1.json',dict(full_original=v['completed_scoped_operands'],rows=completed['rows'],new_execution_credit=0,stale_missing_prose_not_reasserted=True,all_broader_originals_remain_open=True,automatic_promotions=0))

shared=[t for t in alltests if t['ordinal']in[79,88]]
save('shared-octic-support-tests-v1.json',dict(tests=shared,passes=[dict(ordinal=t['ordinal'],full_test=t,results=[fr(k)for k in (['octic']if t['ordinal']==79 else['support','conic','prym','octic'])],full_original_predicate_closed=False)for t in shared],automatic_promotions=0))
extension=read('campaign-code/theory430/root/accepted-prospective-extension-v1.json')
supplement=[dict(consumer_test_ordinal=o,question_id=extension['rows'][0]['id'],full_question=extension['rows'][0],current_family_results=[fr('cm15'),fr('prym')],current_receiver_comparison=F['cm15']['statement'],remaining_operand=F['cm15']['remaining_operand'],completion_status='pending-broader-question',independent_execution_credit=0,automatic_promotions=0)for o in [17,68]]
save('CM15-supplement-consumer-passes-v1.json',dict(rows=supplement,exact_extension=pin('campaign-code/theory430/root/accepted-prospective-extension-v1.json'),all_other_consumers_retained=extension['rows'][0]['tests'],new_direction_created=False,inherited_once=True,automatic_promotions=0))
qual=v['current_complete_inputs']['current_qualifications'];checkpins(qual)
coverage=dict(schema='Theory433GeometryCompleteAdvisoryCoverage-v1',status='PASS-REFERENCE-AND-INTERFACE-COVERAGE',tests=len(tests),ordinals=ords,shared_tests=[79,88],distinct_mathematical_families=len(F),independent_geometry_families=len(F)-5,literal_bindings=len(literal),source_consumers=len(v['current_source_consumers']),discovery_consumers=len(v['current_discovery_consumers']),current_discussion_consumers=len(v['current_discussion_consumers']),accepted_CM15_supplement_consumers=[17,68],active_pending_discovery_questions=v['discovery_lifecycle_counts']['active_pending_questions'],completed_question_lifecycle=v['discovery_lifecycle_counts'],source46_actions=len(srows),interface_families=len(sem),completed_operands=len(completed['rows']),current_qualifications=len(read(qual['path'])['qualifications']),current_qualification_manifest=qual,all_original_predicates_preserved=True,new_broad_parent_closures=0,reference_count=len(checked),resolved_references=[dict(path=p,json_pointer=q,body_sha256=h)for(p,q),h in checked.items()],opening_view=pin(vpath),complete_literal_variants=v['current_complete_inputs']['complete_literal_variants'],current_qualification_precedence=v['current_guard_precedence'],root_adjudicated=False,automatic_promotions=0)
assert len(tests)==26 and len(completed['rows'])==260
save('continuity-coverage-v1.json',coverage)
print(json.dumps({k:coverage[k]for k in ['tests','literal_bindings','source_consumers','discovery_consumers','current_discussion_consumers','completed_operands','reference_count']}))
