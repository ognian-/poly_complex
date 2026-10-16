"""Fresh current422 operational schema audit; never applies root/global changes."""
from pathlib import Path
from hashlib import sha256
import ast,copy,gzip,importlib.util,json,sys
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
P='campaign-code/theory422/';CACHE={}
def read(p):
 if p not in CACHE:
  b=(R/p).read_bytes();CACHE[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return CACHE[p]
def pin(p):
 p=str(p.relative_to(R))if isinstance(p,Path)else p;b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,why):
 if not ok:raise ValueError(why)
def load(ref):need(pin(ref['path'])==ref,'Changed pin '+ref['path']);return read(ref['path'])
def put(name,x):
 p=D/name;b=(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\n').encode();need(len(b)<100_000_000,'Size');need(not p.exists()or p.read_bytes()==b,'Immutable review output')
 if not p.exists():p.write_bytes(b)
 return pin(p)
def module(p,name):
 spec=importlib.util.spec_from_file_location(name,R/p);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
sys.path[:0]=[str(R/P/'publication-prep'),str(R/P/'publication-engineering')]
rolespath=P+'root/input-versions-v1.json';roles=read(rolespath)['inputs'];selected=load(roles['selected_records']);contractpath=P+'root/publication-contract-v1.json';contract=read(contractpath)
localpath=P+'review-publication/local-binding-review-v1.json';local=read(localpath);scope=read(P+'root/execution-scope-v1.json');need(local['selected_records']==roles['selected_records'],'Current selected review differs');need(selected['record_count']==len(selected['records'])==89,'Current record count')
decision=load(contract['root_publication_decisions']);operative_local_ref=decision['local_binding_independent_review'];operative_local=load(operative_local_ref)
bind=read(P+'review-publication/binding-schema-review-v1.json');need(bind['exact_pending_pairs']==2272 and bind['exact_completed_prefix']==158 and bind['hostile_rejections']==8,'Prior exact operational binding audit')
bridgepath=P+'publication-engineering/review_count_view_v2.py';bridge=module(bridgepath,'current422_review_count');view,projection=bridge.review_count_view(operative_local,operative_local_ref,scope['operative_binding_view'],roles['selected_records'],read,pin);need(view['old_completed_inputs']==view['total_completed_inputs']==158 and view['pending_bindings']==2272,'Count bridge')
helperpath=P+'publication-prep/publication_evidence_v2.py';helper=module(helperpath,'current422_evidence');adoption=helper.load_adoption(read,pin);runtime=helper.runtime_publication_view(read,pin,adoption);servicebridge=helper.service_contract_bridge(read,pin,adoption,runtime,adoption['roles']['root_contracts']);need(runtime['inherited_service_count']==298 and runtime['new_services']==5 and runtime['total_services']==303 and runtime['view_is_execution_receipt']is False,'Runtime derived view boundary')
need(adoption['runtime_role_map']==pin(P+'runtime/publication-role-map-v3.json'),'Current role mapv3');need(load(adoption['roles']['runtime'])['current_test_partition']=={'CHECKED-INSTANCE':13,'REJECTED':30,'REJECTED-SUPPLIED-LOWER-OPERATIONS':1},'Current44 outcomes')
trajectorypath=P+'publication-prep/trajectory_schema_v1.py';trajectory=module(trajectorypath,'current422_trajectory_schema');qualified=load(adoption['roles']['evaluation']);trajectorycheck=trajectory.validate(qualified,read,pin);need(trajectorycheck['historical_runtime_version']==1 and trajectorycheck['current_runtime_version']==2 and trajectorycheck['current_version_trajectory_execution']is False,'Historical trajectory must not be silently rerun')
rawmanifest=P+'trajectory/manifest-v1.json';pubmanifest=P+'trajectory/publication-manifest-v1.json';need(rawmanifest!=pubmanifest and (R/pubmanifest).is_file(),'Distinct actual publication trajectory manifest required');raw=read(rawmanifest);published=read(pubmanifest)
# The runtime seal predates root publication and must still pin the raw manifest.
seal=read(P+'runtime/seal-v2.json')
def pins(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():yield {k:x[k]for k in ('path','bytes','sha256')}
  for v in x.values():yield from pins(v)
 elif isinstance(x,list):
  for v in x:yield from pins(v)
raw_refs=[r for r in pins(seal)if r['path']==rawmanifest];need(raw_refs and all(r==pin(rawmanifest)for r in raw_refs),'Raw trajectory manifest overwritten or not sealed')
need(pin(rawmanifest)!=pin(pubmanifest),'Publication manifest collided with raw manifest')
metadata_path=P+'publication-prep/callable_metadata_qualification_v1.py';metadata=module(metadata_path,'current422_metadata');registry_path='atlas-deltas/theory422/checked-source-services-v1.json';registry=read(registry_path)['services'];sid={r['id']for r in registry};qualification=read(P+'root/callable-metadata-qualification-v1.json');mcheck=metadata.validate(selected['records'],sid,roles['selected_records'],read,pin)
need(mcheck['nonregistered_candidate_declarations']==6 and len({r['record_id']for r in qualification['allowed_declarations']})==5,'Six metadata occurrences on five rows');need(all(type(r['declaration_index'])is int for r in qualification['allowed_declarations']),'Occurrence identity missing')
hostiles=[]
for name,mutate in [('duplicate-occurrence',lambda q:q['allowed_declarations'].append(copy.deepcopy(q['allowed_declarations'][0]))),('wrong-occurrence',lambda q:q['allowed_declarations'][0].update(declaration_index=999)),('native-metadata',lambda q:q['allowed_declarations'][0]['declaration'].update(native_composable=True))]:
 bad=copy.deepcopy(qualification);mutate(bad)
 def fixture_read(p):return bad if p==P+'root/callable-metadata-qualification-v1.json'else read(p)
 try:metadata.validate(selected['records'],sid,roles['selected_records'],fixture_read,pin)
 except ValueError as e:hostiles.append(dict(name=name,rejected=True,reason=str(e)))
 else:raise ValueError('Metadata hostile accepted '+name)
closure=P+'publication-engineering/finish_campaign_v8.py';closureinputs=P+'publication-engineering/prepare_closure_inputs_v6.py';tree=ast.parse((R/closure).read_text());names={'need','zero','pin','public_review_counts','checked_pin_tree'};nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in names];need({n.name for n in nodes}==names,'Exact closure functions absent');ns=dict(R=R,PLANNED={},sha256=sha256);exec(compile(ast.Module(body=nodes,type_ignores=[]),closure,'exec'),ns)
need("trajectory/publication-manifest-v1.json"in(R/closure).read_text(),'Closure points to wrong trajectory manifest');inputtree=ast.parse((R/closureinputs).read_text());need(any(isinstance(n,ast.ImportFrom)and n.module=='finish_campaign_v8'and {'public_review_counts','checked_pin_tree'}<={a.name for a in n.names}for n in inputtree.body),'Serializer not using operative closure checks')
packet=read(P+'review-continuity/advisory-packet-v2.json');independent=read(P+'review-continuity-independent/assembly-review-v1.json');counts=independent['counts'];need(counts['contexts']==5353 and counts['source_identities']==179 and counts['source_pairs']==1237 and counts['discovery_identities']==1132 and counts['discovery_pairs']==6373 and counts['successor_tests']==89,'Actual continuity final counts')
sources=load(packet['source_followups']);source_rows=load(packet['source_consumer_probes'])['rows'];discovery=load(packet['new_discovery_handoff'])['questions']
need(len(sources['source_actions'])+len(sources['additional_source_followups'])==179,'Actual source identity arrays')
need(len(source_rows)==len({(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in source_rows})==1237 and len({(r['source_kind'],r['source_id'])for r in source_rows})==179,'Actual source identity/consumer counts')
need(len(discovery)==len({q['id']for q in discovery})==1132 and sum(len(q['tests'])for q in discovery)==6373 and all(len(q['tests'])==len(set(q['tests']))for q in discovery),'Actual discovery identity/consumer arrays')
from compact_questions_v1 import context_inventory
contexts=context_inventory(scope);need(len(contexts['contexts'])==5353,'Actual resolved context occurrences')
portfolio=load(packet['successor_test_portfolio']);successorpath='planning/after-theory422/scope-v1.json';successor=read(successorpath);need(successor['successor_campaign']==423 and successor['successor_opened']is False and successor['goal_complete']is False,'Successor must be actual unopened423');need(len(portfolio['tests'])==89 and portfolio['successor_campaign']==423 and portfolio['successor_opened']is False,'Complete89 successor portfolio')
need(successor['counts']==successor['actual_final_successor_counts'],'Actual successor header equality')
for key,value in dict(tests=89,pending_pairs=2272,completed_input_pairs=158,all_historical_pairs=2430,contexts=5353,active_sources=179,source_consumer_pairs=1237,discovery_groups=1132,discovery_consumer_pairs=6373).items():need(successor['counts'][key]==value,'Stale actual successor header '+key)
need(successor['current_input_authority_qualification']['counts_derived_from_actual_arrays']is True and successor['current_input_authority_qualification']['expected_growth_constants_used']is False and 'historical_theory422_opening_headers'in successor,'Current versus historical header boundary')
refs=[pin(p)for p in [rolespath,contractpath,localpath,P+'review-publication/binding-schema-review-v1.json',bridgepath,helperpath,trajectorypath,rawmanifest,pubmanifest,metadata_path,P+'root/callable-metadata-qualification-v1.json',registry_path,closure,closureinputs,P+'review-continuity/advisory-packet-v2.json',P+'review-continuity-independent/assembly-review-v1.json',successorpath]]+[roles['selected_records'],adoption['runtime_role_map'],pin(P+'root/publication-evidence-adoption-v1.json'),packet['successor_test_portfolio']]
refs += [contract['root_publication_decisions'],operative_local_ref,packet['source_followups'],packet['source_consumer_probes'],packet['new_discovery_handoff'],scope['complete_inputs']['historical_contexts']]
for ref in refs:need(pin(ref['path'])==ref,'Final input changed '+ref['path'])
result=dict(schema='Theory422IndependentClosureSchemaReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,exact_local_binding_review=pin(localpath),root_selected_local_binding_review=operative_local_ref,binding_schema_review=pin(P+'review-publication/binding-schema-review-v1.json'),selected_records=roles['selected_records'],opening_operative_view=scope['operative_binding_view'],exact_pending_pairs=2272,exact_completed_prefix=158,exact_historical_pairs=2430,whole_binding_closures=0,whole_parent_closures=0,all_contexts=5353,actual_final_counts=counts,actual_successor_campaign=423,successor_opened=False,successor_tests=89,runtime_publication_view=runtime,exact_service_bridge=servicebridge,trajectory_schema_check=trajectorycheck,raw_trajectory_manifest_preserved=True,distinct_publication_manifest=True,current_runtime_role_map_version=3,current_runtime_calls=44,historical_trajectory_episodes=30,current_trajectory_reexecution=False,callable_metadata_check=mcheck,callable_metadata_hostiles=hostiles,metadata_occurrences=6,metadata_rows=5,exact_inputs=refs,implementation=pin(Path(__file__)),scope='Independent exact operational schema/partition/role adapter validation. No public invocation, apply operation, mathematics promotion, native change, current trajectory replay or aggregate closure is inferred. Actual public execution is separately reviewed.',substantive_research_effort=0,protected_paper_to_execution_effort=0)
ns['checked_pin_tree'](result);ref=put('closure-schema-review-v1.json',result);print(json.dumps(dict(status='PASS-ADVISORY',review=ref,actual_final_counts=counts),sort_keys=True))
