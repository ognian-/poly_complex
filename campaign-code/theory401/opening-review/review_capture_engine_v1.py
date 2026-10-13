"""Actual400 capture and generated-engine review; no installation or opening."""
from pathlib import Path
from hashlib import sha256
import ast,copy,gzip,importlib.util,json,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
M='campaign-code/theory399-402/engineering/captures-v3/theory401/capture-manifest-v1.json'
INPUTS={}
def need(ok,why):
 if not ok:raise ValueError(why)
def pin(path):
 p=R/path;b=p.read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(ref):
 if type(ref)is str:ref=pin(ref)
 need(pin(ref['path'])==ref,'Changed exact input');INPUTS[ref['path']]=ref
 raw=(R/ref['path']).read_bytes();return json.loads(gzip.decompress(raw)if ref['path'].endswith('.gz')else raw)
manifest=read(M);need(manifest['campaign']==401 and manifest['automatic_promotions']==0 and manifest['authoritative_writes_performed']is False,'Unexpected capture authority')
need(manifest['repository_commit']=='b390ddedb4248a5260cd06f0736235ec9a4ff24b','Wrong actual predecessor baseline')
outputs=manifest['outputs'];need(len(outputs)==16,'Expected15 engine files plus one capture')
source={}
for destination,row in outputs.items():
 need(pin(row['preview']['path'])==row['preview'],'Changed staged file')
 need(row['destination_pin']==dict(row['preview'],path=destination),'Destination bytes differ')
 if destination.endswith('.py'):
  raw=(R/row['preview']['path']).read_bytes();ast.parse(raw);source[destination]=raw.decode()
need(len(source)==15,'Expected15 Python engine files')
c=read(outputs['campaign-code/theory401/prep/predecessor-capture-v1.json']['preview'])
need((c['campaign'],c['previous_campaign'],c['successor_campaign'])==(401,400,402),'Wrong succession')
expected=dict(additional_source_followups=29,bindings=2288,completed_inputs=96,contexts=5307,facets=555,inherited_clauses=75,mandatory_tests=75,parents=63,source_actions=46)
need(c['counts']==expected and c['first_work_number']==42203 and c['previous_checked_service_count']==210,'Actual counts/work start differ')
final=read(c['actual_predecessor_final_verification']);need(final['status']=='PASS'and final['head']==manifest['repository_commit']and final['head']==final['remote_head']==final['upstream_head']and final['clean_tree']is True,'Captured predecessor final verification not actual clean/pushed')
need(final['final_check_implementation']['path']=='campaign-code/theory400/publication-engineering/finish_campaign_v7.py','Wrong actual predecessor verifier')
pointer=read(c['predecessor_pointer']);cfg=read(c['current_search']);manual=pin(c['current_manual']['path'])
need(c['current_search']==pointer['operational_search']and c['current_search']['path']=='theory400-search-current-v1.json','Capture lost operative search')
need(manual==pointer['current_manual']and manual['path']=='theory400-search-manual-v1.md','Capture lost operative manual')
need('current_scope_qualification' not in pointer and 'current_search_deployment_repair' not in pointer, 'Unexpected stale qualification role')
frontier=read(cfg['reviewed_frontier']['manifest']);need(cfg['reviewed_frontier']['manifest']['path']=='atlas-deltas/theory400/reviewed-frontier-manifest-v1.json','Wrong operative search library')
need(frontier['libraries'][-1]['records']['path']=='atlas-deltas/theory400/reviewed-records-v1.json','Wrong current records')
qualification=read(cfg['reviewed_frontier']['current_receiver_qualifications']);need(cfg['reviewed_frontier']['current_receiver_qualifications']['path']=='campaign-code/theory400/root/reviewed-record-receiver-qualifications-v1.json','Wrong captured current qualifications')
need(len(qualification['qualifications'])==17,'Historical qualification inventory changed')
roles=read(c['inputs']['current_root_roles'])
need(roles['inputs']==c['predecessor_root_inputs'],'Captured current root roles differ')
selected=read(roles['inputs']['selected_records'])
need(roles['inputs']['selected_records']['path']=='campaign-code/theory400/root/selected-records-input-v2.json','Stale selected role')
math=read(roles['inputs']['reviewed_mathematics'])
need(math['root_derivations']['path']=='campaign-code/theory400/root/mathematical-adjudication-v2.md','Stale mathematical authority')
need(pin(math['root_derivations']['path'])==math['root_derivations'],'Changed current mathematical authority')
portfolio=read(c['inputs']['portfolio']);sources=read(c['inputs']['literal_and_supplemental_sources'])
need(len(selected['records'])==len(portfolio['tests'])==75,'Missing current selected result or test')
for row,test in zip(selected['records'],portfolio['tests'],strict=True):
 need(row['ordinal']==test['ordinal'] and row['id'] in test['consumes_record_ids'],'Current ordinal/result consumer mismatch')
 need(row['actual_receiver']==test['actual_receiver'] and row['guards']==test['current_qualified_guards'] and [row['remaining_operand']]==test['current_exact_residuals'] and row['next_exact_test']==test['next_exact_test'],'Current receiver/guard/residual/test mismatch')
old_sources=read(sources['inherited_exact_source_records'])
need(sources['source_actions']==old_sources['source_actions'] and len(sources['source_actions'])==46,'Literal source list changed')
need(sources['additional_source_followups'][:27]==old_sources['additional_source_followups'] and len(sources['additional_source_followups'])==29,'Supplemental source prefix changed')
discoveries=read(portfolio['new_discovery_handoff']);consumers=read(portfolio['source_consumer_probes'])
need(len(discoveries['questions'])==200,'Discovery group dropped')
codec=read(c['coverage_codec']);stored=c['inputs']['current_coverage'];need(codec['stored']==stored and codec['exact_decoded_bytes_preserved']is True,'Coverage codec pin differs')
raw=(R/stored['path']).read_bytes();decoded=gzip.decompress(raw);need(len(decoded)==codec['decoded_bytes']and sha256(decoded).hexdigest()==codec['decoded_sha256'],'Decoded coverage differs')
coverage=read(stored);original=read(c['opening_investigation_coverage'])
need(coverage['rows']==original['rows']and len(coverage['rows'])==2288,'Capture changed or dropped an exact pending investigation')
pairs=[(r['binding_index'],r['commitment_id'],r['facet_id'])for r in coverage['rows']]
need(len({(p,f)for i,p,f in pairs})==2288 and len({p for i,p,f in pairs})==63 and len({f for i,p,f in pairs})==555,'Captured literal pair inventory differs')
need(coverage['historical_contexts']==5307 and coverage['active_contexts']==5211 and coverage['completed_input_contexts']==96,'Captured context conservation differs')
del original,coverage,decoded
sys.path.insert(0,str(R/'campaign-code/theory399-402/engineering'))
spec=importlib.util.spec_from_file_location('actual401_transition',R/'campaign-code/theory399-402/engineering/transition_v3.py');engine=importlib.util.module_from_spec(spec);spec.loader.exec_module(engine)
regenerated=engine.engine(401);need({k:v.decode()for k,v in regenerated.items()}==source,'Actual generated engine differs from reviewed source adapters')
context=source['campaign-code/theory401/publication-prep/campaign_context_v1.py'];values={}
for node in ast.parse(context).body:
 if isinstance(node,ast.Assign)and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
  try:values[node.targets[0].id]=ast.literal_eval(node.value)
  except ValueError:pass
need(values['CAMPAIGN']==401 and values['PREVIOUS']==400,'Generated campaign constants wrong')
publisher=source['campaign-code/theory401/publication-prep/publish_scoped_math_v11.py'];serializer=source['campaign-code/theory401/publication-engineering/assemble_authorized_inputs_v1.py']
need("previous_frontier=previous_search['reviewed_frontier']['manifest']"in publisher and "lib=copy.deepcopy(read(previous_frontier['path']))"in publisher,'Publisher does not use captured actual frontier')
need("oldref=previous_search['reviewed_frontier']['current_receiver_qualifications']"in serializer and "oldref=p.previous_contract['reviewed_record_qualifications']"not in serializer,'Serializer lost operative current qualifications')
need('captures-v3/theory401/capture-manifest-v1.json'in serializer and "==(401,400,402)"in serializer,'Serializer capture/version mismatch')
guard=next(n.test for n in ast.parse(publisher).body if isinstance(n,ast.Assert)and'native_ports'in ast.unparse(n.test))
predicate=compile(ast.Expression(guard),'<actual401-native-port-guard>','eval')
need(eval(predicate,{},dict(records=[dict(automatic_promotions=0,full_parent_closed=False,semantic_executable=False,native_ports=0)]))is True,'Canonical zero rejected')
rejects=0
for value in [[],False,True,None,0.0,'0',[0],{},-1,1]:
 r=dict(automatic_promotions=0,full_parent_closed=False,semantic_executable=False,native_ports=value)
 need(eval(predicate,{},dict(records=[r]))is False,'Noninteger native-port encoding admitted');rejects+=1
need(eval(predicate,{},dict(records=[dict(automatic_promotions=0,full_parent_closed=False,semantic_executable=False)]))is False,'Missing native-port field admitted')
need("type(r.get('native_ports'))is int and r['native_ports']==0"in serializer,'Serializer does not enforce same typed zero')
for ref in INPUTS.values():need(pin(ref['path'])==ref,'Input changed during review')
report=dict(schema='Theory401OpeningCaptureEngineReview-v1',status='PASS-ADVISORY',automatic_promotions=0,implementation=pin(str(Path(__file__).relative_to(R))),capture_manifest=pin(M),baseline_commit=manifest['repository_commit'],counts=expected,first_work_number=42203,previous_services=210,python_engine_files=15,all_staged_pins_and_destinations_exact=True,generated_engine_reconstruction_exact=True,operative_search=c['current_search'],operative_manual=c['current_manual'],operative_frontier=cfg['reviewed_frontier']['manifest'],operative_qualifications=cfg['reviewed_frontier']['current_receiver_qualifications'],original_pending_rows_and_nonconsecutive_indices_exact=True,pending_pairs=2288,coverage_contexts=dict(historical=5307,active=5211,completed=96),native_port_guard=dict(accepted='strict integer0',rejected_encodings=rejects+1,empty_list_rejected=True,booleans_rejected=True,missing_field_rejected=True),inputs=list(INPUTS.values()),blind_or_literature_content_consumed=False,mathematical_research_credit=0,campaign_opened=False,authority_writes_performed=False,remaining=['Exact continuity routing','Current root prospective budget','Current root scope/baseline/goal evidence','Frozen blind packet and root adjudication','Root adoption and actual opening preview installation'])
p=D/'capture-engine-review-v1.json';need(not p.exists(),'Review already exists');p.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n');print(json.dumps(pin(str(p.relative_to(R)))));print('PASS actual401 capture and15 generated engines; integer0 only; no opening or authority writes')
