"""Stage explicit root-admitted433 publication, then optionally install exact bytes.
No mathematical decision is synthesized. Legacy physical-ledger helpers are never
imported. Search aliases are a separate explicit activation after public review.
"""
from common_v1 import *
from campaign_config_v3 import *
import argparse,sys
from fractions import Fraction
from historical_qualifications_v3 import validate_historical_qualifications
sys.path.insert(0,str(ROOT/'apoly'))
from federated_atlas import manifest_chain,canonical as atlas_canonical
from theory253_global_index import grammar_chain

def content_pin(path,raw):return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def validate_admission(s,path):
 a=s.read(path)
 need(a.get('schema')=='Theory433CompactPublicationAdmission-v1'and a.get('adjudicated_by')=='root'and a.get('root_adjudicated')is True and a.get('automatic_promotions')==0,'Explicit root publication admission required')
 need(a['implementation']==pin(OWN+'publish_admitted_v3.py'),'Publication implementation changed')
 need(a['reviewed_search_frontend']['path']=='apoly/reviewed_frontier_qualified_433.py'and a['combined_search_frontend']['path']=='apoly/current_atlas_search_qualified_433.py','Explicit admitted433 retrieval frontends required')
 required=['selected_records','receiver_qualifications','service_receiver_qualifications','new_service_contracts','mathematical_adjudication','continuity_assembly','effort','trajectory','halo','source_context','manual_input','local_debt_lifecycle','receiver_field_policy','reviewed_search_frontend','combined_search_frontend']
 for k in required:
  need(type(a.get(k))is dict and {'path','bytes','sha256'}<=set(a[k]),'Missing exact admission role: '+k)
  s.observe(a[k])
 for p in a['independent_reviews']:s.observe(p)
 need(a['independent_reviews']and a['new_native_rules']==a['new_native_interfaces']==a['new_whole_binding_closures']==0,'Separate workflow required for native or whole-binding closures')
 return a

def stage(admission_path,version):
 require_calibrated()
 s=Store();a=validate_admission(s,admission_path);admission=pin(admission_path);selected=s.checked(a['selected_records']);records=selected['records'];need(selected.get('root_adjudicated')is True,'Selection not root admitted')
 need(len(records)==EXPECTED['records'] and len({r['id']for r in records})==EXPECTED['records'],'Complete exact current catalogue required');N=len(records);SCOPED=sum(r['record_kind']=='scoped-result'for r in records);PENDING=N-SCOPED
 need(all(r.get('root_adjudicated')is True and r.get('record_kind')in ['scoped-result','pending-question']and not r.get('full_parent_closed')and not r.get('semantic_executable')and r.get('native_ports')==0 and r.get('automatic_promotions')==0 for r in records),'Selected record authority boundary differs')
 assembly=s.checked(a['continuity_assembly']);need(assembly.get('status')=='COMPLETE-ADVISORY-ROOT-ADMISSION-REQUIRED'and not assembly['blockers'],'Incomplete continuity assembly')
 assembly_inputs=s.checked(assembly['input_manifest']);need(assembly_inputs['root_selection']==a['selected_records'],'Assembly uses different selected records')
 scope=s.checked(assembly_inputs['opening_scope']);baseline=s.checked(scope['current_search_configuration']);manual_base=scope['current_manual']
 q=s.checked(a['receiver_qualifications']);need(q.get('root_adjudicated')is True and q.get('adjudicated_by')=='root'and q.get('automatic_promotions')==0,'Receiver qualifications not admitted')
 oldq=s.checked(baseline['reviewed_frontier']['current_receiver_qualifications']);need({r['record_id']for r in oldq['qualifications']}<={r['record_id']for r in q['qualifications']},'Historical qualification IDs dropped')
 need({r['id']for r in records}<={r['record_id']for r in q['qualifications']},'Current record qualifications absent')
 effort=s.checked(a['effort']);need(effort.get('status')=='PASS'and Fraction(str(effort['protected_implementation_units']))/Fraction(str(effort['total_substantive_units']))>=Fraction(1,4),'Protected paper-to-execution effort not satisfied')
 for r in records:
  need(r.get('parents')and set(r['parents'])<=set(scope['carried_commitment_ids']),'Unknown current parent')
  for p in r['evidence']:s.observe(p)
 out={};destpins={}
 def put(path,value,raw=False):
  need(path not in out,'Duplicate output destination');b=value if raw else canonical(value);need(type(b)is bytes and len(b)<CAP,'Oversize output');out[path]=b;destpins[path]=content_pin(path,b);return destpins[path]
 def read(p):return parse(out[p])if p in out else s.read(p)
 def dep(p):return destpins[p]if p in destpins else pin(p)
 record_ref=put('atlas-deltas/theory433/reviewed-records-v1.json',dict(schema='ReviewedFrontierRecords-v1',records=records,mathematical_results=SCOPED,pending_questions=PENDING,canonical_family_clusters=selected['canonical_family_clusters'],mathematical_family_clusters=selected['mathematical_family_clusters'],software_family_clusters=selected['software_family_clusters'],automatic_promotions=0))
 mathadm=put(D+'root/scoped-math-publication-admission-v1.json',dict(schema='ReviewedFrontierAdmission-v1',root_decision=admission,adjudicated_by='root',status='ADMITTED-SCOPED-WITH-GUARDS',automatic_promotions=0,root_mathematics=a['mathematical_adjudication'],scope_execution_complete=False,decisions=[dict(id=r['id'],record_sha256=sha256(json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(),authority_class=r['authority_class'],original_parent_closed=False)for r in records]))
 oldlib=baseline['reviewed_frontier']['manifest'];lib=copy.deepcopy(s.checked(oldlib));lib['previous_manifest']=oldlib;lib['libraries'].append(dict(campaign='Theory433',admission=mathadm,records=record_ref));library=put('atlas-deltas/theory433/reviewed-frontier-manifest-v1.json',lib)
 oldregistry=s.checked(baseline['checked_source_services']['manifest']);oldservices=oldregistry['services'];newservices=s.checked(a['new_service_contracts'])['services'];need(len(oldservices)==baseline['checked_source_services']['services'],'Inherited service count changed');S=len(newservices);TOTAL=len(oldservices)+S;need(S==EXPECTED_NEW_SERVICES,'Actual new service count differs from calibrated433 count')
 services=oldservices+newservices;need(len({x['id']for x in services})==TOTAL,'Duplicate checked service')
 for service in newservices:
  need(not service.get('native_source_port')and not service.get('native_composable')and service.get('automatic_promotions')==0,'New service claims native authority')
  for p in [service['implementation'],*service['dependencies'],*service['evidence']]:s.observe(p)
 sq=s.checked(a['service_receiver_qualifications']);need(sq.get('adjudicated_by')=='root'and sq.get('automatic_promotions')==0,'Service qualifications not root admitted')
 validate_historical_qualifications(s,sq,services,admitted=True)
 registry=copy.deepcopy(oldregistry);registry.update(schema='CheckedSourceServiceRegistry-v2',services=services,previous_registry=baseline['checked_source_services']['manifest'],new_services=S,inherited_services=len(oldservices),current_authority_decision=admission,current_admission_status='ADMITTED-CHECKED-INSTANCES',root_admission_pending=False,root_adjudicated=True,runtime_review_only=False,public_admission_performed=True,receiver_qualifications=a['service_receiver_qualifications'],required_qualification_service_ids=[r['service_id']for r in sq['qualifications']],automatic_promotions=0)
 registry_ref=put('atlas-deltas/theory433/checked-source-services-v1.json',registry)
 serviceadm=put(D+'root/checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',status='ADMITTED-CHECKED-INSTANCES',registry=registry_ref,runtime_validation=a['runtime_review'],new_native_ports=0,automatic_promotions=0,decisions=[dict(id=r['id'],record_sha256=sha256(json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(),authority=r.get('authority'),root_admission=True)for r in services]))
 # Delta conventions are the unchanged424 publication format, with explicit432 parent.
 parentatlas='atlas-deltas/theory432/atlas/manifest.json';chain,base=manifest_chain(ROOT,parentatlas);target=parse(base.read_bytes());cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
 for entry in chain:
  m=entry['data']
  for col in cols:
   need(len(target[col])==m['collections'][col]['parent_length'],'Atlas parent length')
   raw=(ROOT/m['deltas'][col]['path']).read_bytes();need(sha256(raw).hexdigest()==m['deltas'][col]['file_sha256'],'Atlas delta changed')
   for line in raw.splitlines():
    item=parse(line);need(item['collection']==col and item['ordinal']==len(target[col]),'Atlas ordinal changed');target[col].append(item['payload'])
   need(len(target[col])==m['collections'][col]['target_length'],'Atlas target length')
  target=dict(m['top_level_overlay'],**{c:target[c]for c in cols})
 digest=lambda x:sha256(atlas_canonical(x).encode('ascii')).hexdigest();old=chain[-1]['data'];need(digest(target)==old['target_semantic_digest'],'Atlas parent semantic digest')
 parent_ids={}
 for cid in scope['carried_commitment_ids']:
  matches=sorted(r['id']for r in target['nodes']if'question'in r['id']and r['id'].endswith('-'+cid));need(matches,'Missing atlas parent '+cid);parent_ids[cid]=matches[0]
 add={c:[]for c in cols}
 for r in records:
  add['nodes'].append(dict(r,name=r['statement'],lineage='theory433',carrier=record_ref['path'],root_admission=mathadm,executor=None))
  for cid in sorted(set(r['parents'])):add['edges'].append(dict(id='t433-rel-'+r['id']+'-'+cid,source=r['id'],target=parent_ids[cid],kind='enriches-pending-receiver',strength='scoped-written'if r['record_kind']=='scoped-result'else'pending-written',guards=r['guards'],parent_commitment_id=cid,semantic_executable=False,automatic_promotions=0,evidence=record_ref,full_parent_closed=False,open_frontier=True))
  add['proof_routes'].append(dict(id='t433-route-'+r['id'],name=r['statement'],carrier=record_ref['path'],authority_class=r['authority_class'],evidence=r['evidence'],root_admission=mathadm,semantic_executable=False,automatic_promotions=0,full_parent_closed=False,construction_defined=r['record_kind']=='scoped-result',callable_services=r.get('callable_services',[])))
  add['residual_signatures'].append(dict(id='t433-residual-'+r['id'],parent_ids=r['parents'],question=r['remaining_operand'],guards=r['guards'],status='pending',automatic_promotions=0,evidence=record_ref,semantic_executable=False))
 meta={};deltas={}
 for col in cols:
  n=len(target[col]);target[col].extend(add[col]);need(len({r['id']for r in target[col]})==len(target[col]),'Atlas ID collision')
  path='atlas-deltas/theory433/atlas/'+col+'.jsonl';raw=b''.join((atlas_canonical(dict(collection=col,ordinal=n+i,payload=r))+'\n').encode('ascii')for i,r in enumerate(add[col]));p=put(path,raw,True);meta[col]=dict(parent_length=n,delta_length=len(add[col]),target_length=len(target[col]),target_collection_digest=digest(target[col]));deltas[col]=dict(path=path,file_sha256=p['sha256'],record_count=len(add[col]))
 target.update(active_search='theory433-search-current-v1.json',reviewed_mathematical_extension=dict(manifest=library,authority_boundary='Root-admitted guarded written mathematics and separately callable checks; no new native Source rules or whole-parent closure.'),current_campaign_native_additions=dict(admission=None,new_native_rules=0,new_native_interfaces=0,component_dispatch=True,source_owner_replaced=False,automatic_promotions=0),new_counts={c:len(add[c])for c in cols},global_counts={c:len(target[c])for c in cols})
 atlas=put('atlas-deltas/theory433/atlas/manifest.json',dict(format_version=2,parent_manifest=parentatlas,parent_manifest_sha256=pin(parentatlas)['sha256'],parent_semantic_digest=old['target_semantic_digest'],target_semantic_digest=digest(target),collections=meta,deltas=deltas,top_level_overlay={k:v for k,v in target.items()if k not in cols}))
 pg='atlas-deltas/theory432/grammar-manifest.json';og,_=grammar_chain(ROOT,pg);gm=s.read(pg);written=[dict(id='t433-written-'+r['id'],name='Theory433['+r['record_kind']+':'+r['id']+']',record_kind=r['record_kind'],arity=1,input_sorts=['WrittenReceiverSpecification390'],output_sort='ScopedWrittenResult390'if r['record_kind']=='scoped-result'else'PendingWrittenQuestion390',receiver_record_id=r['id'],guards=r['guards'],authority_class=r['authority_class'],semantic_executable=False,native_binding=None,evidence=record_ref,callable_services=r.get('callable_services',[]),automatic_promotions=0)for r in records]
 need(len({r['id']for r in og+written})==len(og)+N,'Grammar ID collision');gpath='atlas-deltas/theory433/grammar.jsonl';gp=put(gpath,b''.join((atlas_canonical(dict(ordinal=len(og)+i,payload=r))+'\n').encode('ascii')for i,r in enumerate(written)),True)
 grammar=put('atlas-deltas/theory433/grammar-manifest.json',dict(format_version=2,kind='grammar-delta',parent_manifest=pg,parent_manifest_sha256=pin(pg)['sha256'],parent_length=len(og),parent_target_digest=gm['target_digest'],delta_length=N,delta_path=gpath,delta_sha256=gp['sha256'],target_length=len(og)+N,target_digest=digest(og+written)))
 put('theory433-mechanism-contracts-v1.json',dict(schema='ReviewedWrittenMechanismDelta-v1',parent_inventory=pin('theory432-mechanism-contracts-v1.json'),contracts=written,root_admission=mathadm,native_rule_declarations=[],native_interface_declarations=[],new_native_rules=0,new_native_interfaces=0,new_written_contracts=N,new_scoped_written_contracts=SCOPED,new_pending_question_contracts=PENDING,automatic_promotions=0,semantic_executable=False))
 byid={r['id']:r for r in records};coords=[]
 for label,ident,values in a['coordinates']:
  need(ident in byid,'Unknown coordinate producer');r=byid[ident];coords.append(dict(id='t433-coordinate-'+label,name=label,coordinate_type='Scoped exact invariants and guarded parameters',carrier=ident,coefficient='See exact receiver guards',axes=[dict(name='named_invariant',labels=list(values))],values=values,exact=True,evidence=r['evidence'],guards=r['guards'],authority=r['authority_class'],semantic_executable=False,automatic_promotions=0))
 need(len({r['id']for r in coords})==len(coords),'Coordinate ID collision');cr=put('theory433-coordinate-delta.jsonl',b''.join((atlas_canonical(r)+'\n').encode('ascii')for r in coords),True);pc=s.read('theory432-coordinate-delta.json');coordinate=put('theory433-coordinate-delta.json',dict(schema='CoordinateRegistryAppendDelta-v1',parent_manifest=pin('theory432-coordinate-delta.json'),parent_delta=pc['jsonl'],parent_delta_sha256=pc['jsonl_sha256'],parent_count=pc['target_count'],new_count=len(coords),target_count=pc['target_count']+len(coords),jsonl=cr['path'],jsonl_sha256=cr['sha256'],digest=digest(coords),records=coords,main_adjudicated=True,automatic_promotions=0))
 source=s.checked(a['source_context']);halo=s.checked(a['halo']);trajectory=s.checked(a['trajectory']);need(halo.get('root_adjudicated')is True and source.get('root_adjudicated')is True,'Root source/halo admission required');need(set(halo['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'},'Missing halo client');need(halo['hard_gates_closed']==0,'Separate gate admission required')
 src=put('theory433-source-context-manifest-v1.json',dict(source,previous_source_context=baseline['current_source_context_manifest'],continuity=assembly['outputs'],paper_execution_effort_evidence=a['effort'],mathematical_adjudication=a['mathematical_adjudication'],mirrors_read_only=True,automatic_promotions=0));halo_ref=put('halo-deltas/theory433/manifest.json',halo)
 traj=put(D+'trajectory/root-publication-manifest-v1.json',dict(schema='Theory433TrajectoryPublication-v1',actual_evaluation=a['trajectory'],root_admission=admission,automatic_promotions=0,training=False,readiness_gate=False,effective_sample_size_authority=a['trajectory']))
 input_versions=put(D+'root/input-versions-v1.json',dict(schema='Theory433RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs=dict(selected_records=a['selected_records'],successor_portfolio=assembly['outputs']['successor-test-portfolio'],local_debt_lifecycle=a['local_debt_lifecycle'],reviewed_mathematics=admission,record_assembly=admission,residual_handoff=assembly['outputs']['complete-binding-supplement'],residual_decisions=assembly_inputs['root_qualification']),input_formats=dict(successor_portfolio='Theory433ReferencedSuccessorPortfolio-v1; explicit materialize_successor_v1.py',residual_handoff='Theory433CompleteBindingSupplement-v1; exact original predicate/current-producer references',residual_decisions='Root433 semantic qualifications plus selected-record remaining_operand; not legacy424 residual row schema',reviewed_mathematics='Theory433CompactPublicationAdmission-v1',record_assembly='Theory433CompactPublicationAdmission-v1'),legacy_consumers_automatically_compatible=False))
 cfg=copy.deepcopy(baseline);cfg.update(schema='Theory433CurrentSearch-v1',documentation_revision='theory433-v1',immutable_configuration='theory433-search-current-v1.json',immutable_manual='theory433-search-manual-v1.md',manual='theory433-search-manual-v1.md',status='Theory433 reviewed mathematical extension; campaign closure is separate.',previous_documentation_configuration=scope['current_search_configuration'],documentation_change=str(N)+' distinct guarded written records and '+str(S)+' separately callable services; all89 test handoffs retained separately; unchanged436/443 native component union.',current_written_atlas=atlas,current_written_grammar=grammar,current_written_coordinates=coordinate,root_publication_admission=admission,root_input_versions=input_versions,local_debt_lifecycle=a['local_debt_lifecycle'],current_documentation_ancestry=dict(configuration=scope['current_search_configuration'],manual=manual_base,publication_report='theory433-scoped-math-publication-v1.json',scope_closure_recorded_separately=True))
 for key in ['current_receiver_field_policy','current_source_adapter_addendum','current_source_context_addendum','current_work_evidence_addendum']:
  if key in cfg:cfg['historical_theory432_'+key]=cfg.pop(key)
 cfg['default_info_query_operator']=a['combined_search_frontend'];cfg['entrypoint_scope']='Native417 component routing retained. With the admitted433 frontends, info/query use reviewed_frontier.combined_entrypoint; native417 info/query refuse the changed reviewed-frontier contract.';cfg['current_receiver_field_policy']=a['receiver_field_policy'];cfg['current_source_context_manifest']=src;cfg['current_written_work_evidence_manifest']='theory433-work-evidence-manifest-v1.json'
 cfg['reviewed_frontier']['combined_entrypoint']=a['combined_search_frontend']['path'];cfg['reviewed_frontier']['combined_operator']=a['combined_search_frontend'];cfg['reviewed_frontier']['returned_metadata_policy']='Explicit nonempty admitted current actual/original receiver fields project independently; each replaced historical field remains available. Missing fields retain their historical value without inference.'
 cfg['reviewed_frontier']['entrypoint']=a['reviewed_search_frontend']['path'];cfg['reviewed_frontier']['operator_dependencies']=[a['reviewed_search_frontend'] if p['path'] in ['apoly/reviewed_frontier_qualified.py','apoly/reviewed_frontier_qualified_426.py','apoly/reviewed_frontier_qualified_427.py','apoly/reviewed_frontier_qualified_428.py','apoly/reviewed_frontier_qualified_433.py'] else a['combined_search_frontend'] if p['path'] in ['apoly/current_atlas_search_qualified.py','apoly/current_atlas_search_qualified_426.py','apoly/current_atlas_search_qualified_427.py','apoly/current_atlas_search_qualified_428.py','apoly/current_atlas_search_qualified_433.py'] else p for p in cfg['reviewed_frontier']['operator_dependencies']];cfg['reviewed_frontier']['manifest']=library;cfg['reviewed_frontier']['current_receiver_qualifications']=a['receiver_qualifications'];cfg['reviewed_frontier']['required_qualification_record_ids']=[r['record_id']for r in q['qualifications']]
 need(baseline['checked_source_services']['entrypoint']=='apoly/checked_source_service_context_429.py','Reviewed429 context dispatcher must be retained');cfg['checked_source_services']=copy.deepcopy(baseline['checked_source_services']);cfg['checked_source_services'].update(manifest=registry_ref,admission=serviceadm,services=TOTAL,native_ports=0,automatic_promotions=0,registry_version=2,mandatory_receiver_qualifications=True,status='Separately callable guarded checks with verbatim admitted contract guards; no native Source composition')
 cfg['recurrent_lanes']=dict(automatic_promotions=0,blind=scope['blind_halo']['path'],conditioned=halo_ref['path'],corpus=[p['path']for p in a['lane_advisories']],trajectory=traj['path'],closure_required=True)
 cfg['policy_bound_native_search']['prepare']='python3 '+cfg['policy_bound_native_search']['entrypoint']+' prepare --directory SIBLING_DIRECTORY --config theory433-search-current-v1.json'
 need(cfg['data']==baseline['data']and cfg['runtime_revision']==baseline['runtime_revision']and cfg['entrypoint']==baseline['entrypoint'],'Native baseline changed')
 cfgref=put('theory433-search-current-v1.json',cfg);total=sum(len(read(e['records']['path'])['records'])for e in lib['libraries']);scoped=sum(read(e['records']['path'])['mathematical_results']for e in lib['libraries']);pending=total-scoped
 text=(ROOT/a['manual_input']['path']).read_text()
 for k,v in dict(total=total,scoped=scoped,pending=pending,new_records=N,new_services=S,services=TOTAL).items():text=text.replace('{'+k+'}',str(v))
 need(all('{'+k+'}'not in text for k in ['total','scoped','pending','new_records','new_services','services']),'Unsubstituted current manual count placeholder')
 manual=put('theory433-search-manual-v1.md',text.encode(),True)
 pub=put('theory433-scoped-math-publication-v1.json',dict(schema='Theory433ScopedMathematicsPublication-v1',root_admission=mathadm,root_publication_admission=admission,records=record_ref,search_library=library,atlas=atlas,grammar=grammar,coordinates=coordinate,global_counts={c:len(target[c])for c in cols},new_counts={c:len(add[c])for c in cols},scoped_mathematical_records=SCOPED,pending_new_questions=PENDING,cumulative_reviewed_records=total,cumulative_scoped=scoped,cumulative_pending=pending,new_native_rules=0,new_native_interfaces=0,new_checked_services=S,total_checked_services=TOTAL,checked_service_registry=registry_ref,automatic_promotions=0))
 assigned=[rid for g in a['work_groups']for rid in g['record_ids']];need(sorted(assigned)==sorted(byid),'Work groups lose/duplicate records');works=[]
 for g in a['work_groups']:
  rs=[byid[rid]for rid in g['record_ids']];n=g['number'];ev=put(f'evidence/Theory433-work-{n}-v1.json',dict(schema='Theory433WorkEvidence-v1',work=n,title=g['title'],records=g['record_ids'],statements=[r['statement']for r in rs],remaining_operands=[r['remaining_operand']for r in rs],admission=admission,reviews=a['independent_reviews'],evidence=[p for r in rs for p in r['evidence']],automatic_promotions=0))
  text='# Work '+str(n)+': '+g['title']+'\n\n'+'\n\n'.join(r['statement']for r in rs)+'\n\nFull evidence and retained residuals: ['+ev['path']+']('+ev['path']+').\n';works.append(put(f'work-{n}.md',text.encode(),True))
 put('theory433-work-evidence-manifest-v1.json',dict(schema='AppendOnlyWorkEvidenceManifest-v1',parent=pin(baseline['current_written_work_evidence_manifest']),works=works,publication=pub,automatic_promotions=0))
 put('theory433-discovery-backlog-v1.json',dict(schema='Theory433PersistentDiscoveryBacklog-v1',previous_backlog=s.observe(scope['current_accepted_discovery_backlog']),current_root_selected_producers=a['selected_records'],complete_current_discovery_handoff=assembly['outputs']['complete-discovery-handoff'],current_source_followups=assembly['outputs']['source-followups'],current_source_consumer_probes=assembly['outputs']['source-consumer-probes'],current_root_successor_portfolio=assembly['outputs']['successor-test-portfolio'],original_complete_scope=assembly_inputs['opening_scope'],coverage=assembly['outputs']['complete-receiver-coverage'],automatic_promotions=0,complete_successor_freeze_pending=True))
 for role in ['roadmap_append','synthesis','successor_narrative']:
  need(type(a.get(role))is dict,'Missing documentary role: '+role);s.observe(a[role])
 put('theory433-synthesis-v1.md',(ROOT/a['synthesis']['path']).read_bytes(),True);put('next-campaign-after-theory433-v1.md',(ROOT/a['successor_narrative']['path']).read_bytes(),True)
 # The roadmap is an append-only mutable document with an exact expected prefix.
 roadmap='global-relation-complex-roadmap.md';need(a['roadmap_prefix']==pin(roadmap),'Roadmap prefix changed');put(roadmap,(ROOT/roadmap).read_bytes()+b'\n'+(ROOT/a['roadmap_append']['path']).read_bytes(),True)
 staged=[]
 for dest,b in out.items():
  sp=write_owned(OWN+f'publication-v{version}/'+dest,b,True);staged.append(dict(destination=dest,staged=sp,expected=destpins[dest],mutable=dest==roadmap,expected_previous=pin(dest)if dest==roadmap else None))
 s.finish();manifest=dict(schema='Theory433StagedPublication-v1',root_admission=admission,implementation=pin(OWN+'publish_admitted_v3.py'),inputs=list(s.pins.values()),outputs=staged,configuration=cfgref,manual=manual,publication=pub,automatic_promotions=0,aliases_activated=False,mathematics_admitted_by_root=True,closure_performed=False)
 return write_owned(OWN+f'publication-stage-v{version}.json',manifest)

def allowed_destinations(a):
 fixed={'atlas-deltas/theory433/'+p for p in ['reviewed-records-v1.json','reviewed-frontier-manifest-v1.json','checked-source-services-v1.json','atlas/manifest.json','grammar.jsonl','grammar-manifest.json']}
 fixed|={'atlas-deltas/theory433/atlas/'+p+'.jsonl' for p in ['nodes','edges','higher_cells','proof_routes','residual_signatures']}
 fixed|={D+'root/scoped-math-publication-admission-v1.json',D+'root/checked-service-admission-v1.json',D+'root/input-versions-v1.json',D+'trajectory/root-publication-manifest-v1.json','halo-deltas/theory433/manifest.json','global-relation-complex-roadmap.md'}
 fixed|={'theory433-'+p for p in ['mechanism-contracts-v1.json','coordinate-delta.jsonl','coordinate-delta.json','source-context-manifest-v1.json','search-current-v1.json','search-manual-v1.md','scoped-math-publication-v1.json','work-evidence-manifest-v1.json','discovery-backlog-v1.json','synthesis-v1.md']}
 fixed.add('next-campaign-after-theory433-v1.md')
 for g in a['work_groups']:
  need(type(g['number'])is int and g['number']>0,'Invalid admitted work number');fixed|={f"evidence/Theory433-work-{g['number']}-v1.json",f"work-{g['number']}.md"}
 return fixed

def install(stage_path,installation_admission,root_only=False):
 require_calibrated()
 need(root_only,'Root-only exact-byte install required');s=Store();m=s.read(stage_path)
 need(m.get('schema')=='Theory433StagedPublication-v1'and m.get('automatic_promotions')==0,'Invalid publication stage schema')
 ia=s.read(installation_admission)
 need(ia.get('schema')=='Theory433PublicationInstallationAdmission-v1'and ia.get('root_adjudicated')is True and ia.get('adjudicated_by')=='root'and ia.get('automatic_promotions')==0,'Explicit root installation admission required')
 need(ia.get('stage')==pin(stage_path)and ia.get('root_publication_admission')==m['root_admission']and ia.get('implementation')==pin(OWN+'publish_admitted_v3.py'),'Root installation digest binding differs')
 need(pin(m['root_admission']['path'])==m['root_admission'],'Root publication admission changed')
 a=validate_admission(s,m['root_admission']['path']);need(m['implementation']==pin(OWN+'publish_admitted_v3.py'),'Implementation changed')
 destinations=[r['destination']for r in m['outputs']]
 need(len(destinations)==len(set(destinations))and set(destinations)==allowed_destinations(a),'Stage output set differs from exact publication destinations')
 for row in m['outputs']:
  need(set(row)=={'destination','staged','expected','mutable','expected_previous'},'Unexpected staged output fields')
  need(row['mutable']is(row['destination']=='global-relation-complex-roadmap.md'),'Unexpected mutable output')
  need(row['expected_previous']==(a['roadmap_prefix']if row['mutable']else None),'Unexpected mutable prefix')
  need(row['staged']['path'].startswith(OWN+'publication-v')and row['staged']['path'].endswith('/'+row['destination']),'Staged address outside publication tree')
 for p in m['inputs']:s.observe(p)
 for row in m['outputs']:
  need(pin(row['staged']['path'])==row['staged'],'Staged bytes changed');target,_=location(row['destination']);raw=(ROOT/row['staged']['path']).read_bytes();need(content_pin(row['destination'],raw)==row['expected'],'Destination bytes differ')
  if target.exists():need(target.read_bytes()==raw or row['mutable']and pin(row['destination'])==row['expected_previous'],'Existing immutable output differs')
 s.finish()
 for row in m['outputs']:
  target,_=location(row['destination']);raw=(ROOT/row['staged']['path']).read_bytes();target.parent.mkdir(parents=True,exist_ok=True)
  if not target.exists():
   with target.open('xb')as f:f.write(raw)
  elif target.read_bytes()!=raw:
   need(row['mutable']and pin(row['destination'])==row['expected_previous'],'Mutable prefix changed');tmp=target.with_name('.'+target.name+'.theory433');need(not tmp.exists(),'Temporary path exists');tmp.write_bytes(raw);os.replace(tmp,target)
  need(pin(row['destination'])==row['expected'],'Installed bytes differ')
 return dict(status='INSTALLED-IMMUTABLE-PUBLICATION-ALIASES-NOT-ACTIVATED',publication=m['publication'],automatic_promotions=0)
if __name__=='__main__':
 p=argparse.ArgumentParser();sub=p.add_subparsers(dest='command',required=True);a=sub.add_parser('stage');a.add_argument('--admission',required=True);a.add_argument('--version',type=int,required=True);b=sub.add_parser('install');b.add_argument('--stage',required=True);b.add_argument('--root-only',action='store_true');b.add_argument('--installation-admission',required=True);x=p.parse_args();print(json.dumps(stage(x.admission,x.version)if x.command=='stage'else install(x.stage,x.installation_admission,x.root_only),indent=2))
