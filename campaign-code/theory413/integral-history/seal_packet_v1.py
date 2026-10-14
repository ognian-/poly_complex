from pathlib import Path
import json,gzip,hashlib,os
ROOT=Path.cwd();P=Path(__file__).resolve().parent.relative_to(ROOT)
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':os.path.relpath(p,ROOT),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def load(p):return json.loads(gzip.decompress(Path(p).read_bytes())if str(p).endswith('.gz')else Path(p).read_bytes())
def save(n,z):
 p=P/n;assert not p.exists(),p;p.write_text(json.dumps(z,ensure_ascii=False,indent=2)+'\n');return pin(p)
op=load('campaign-code/theory413/opening-continuity/integral-history-portfolio-v1.json');ci=op['complete_inputs'];records=load(P/'proposed-records-v1.json')['records'];assert[r['ordinal']for r in records]==op['ordinal_list']and len(records)==33
lit=load(P/'literal-facet-handoff-v1.json.gz')['rows'];assert [r['current_array_index']for r in lit]==op['literal_binding_obligations']['mandatory_literal_binding_indices'];ctx=load(ci['complete_context_inventory']['path'])['contexts']
for r in lit:
 for j in r['all_context_indices']:assert ctx[j]['commitment_id']==r['commitment_id']and ctx[j]['facet_id']==r['facet_id'],(r['current_array_index'],j)
 assert not r['pending_peer_pins']and not r['full_parent_closed']
disc=load(P/'discovery-consumer-probes-v1.json.gz')['rows'];pairs={(r['discovery_id'],r['consumer_test_ordinal'])for r in disc};want={(r['discovery_id'],r['consumer_test_ordinal'])for r in op['complete_current_discovery_consumers']};assert len(want)==1307 and want<=pairs and len(disc)==len(pairs)
source=load(P/'source-consumer-passes-v1.json');own=set(op['ordinal_list']);extra=set(source['historical_peer_only_producer_ordinals']);actualsrc=load(ci['source_consumer_probes']['path'])['rows'];desired={(s['source_kind'],str(s['source_id']),s['consumer_test_ordinal'])for s in actualsrc if s['consumer_test_ordinal']in own|extra};supplied={(s['source_kind'],str(s['source_id']),s['consumer_test_ordinal'])for s in source['rows']};assert desired==supplied
seen={};checked=0
historical=load(ci['predecessor_extra_peer_pin_reconciliation']['path'])
def checkpins(x):
 global checked
 if isinstance(x,dict):
  if set(x)=={'path','bytes','sha256'}:
   assert not Path(x['path']).is_absolute();s=x['path']
   if s not in seen:seen[s]=pin(s)
   assert x==seen[s],('pinmismatch',s,x,seen[s]);checked+=1
  else:
   for v in x.values():checkpins(v)
 elif isinstance(x,list):
  for v in x:checkpins(v)
for p in sorted(P.iterdir()):
 if p.is_file()and p.name.endswith(('.json','.json.gz'))and not p.name.startswith('search-'):checkpins(load(p))
fams=load(P/'mathematical-families-v1.json')['families'];outputs=sorted({str(P/f)for fam in fams for f in fam['files']if '/'not in f and f.endswith(('.json','.json.gz'))});mathchecks=[]
for f in outputs:
 d=load(f)
 if f.endswith('work2-next-primal-v1.json'):assert d['actual_first_wall_global']and len(d['all_sector_duals'])==81 and len(d['all80_secondary_gaps'])==80
 else:assert d['status']=='PASS',f
 mathchecks.append(pin(f))
for p in P.glob('*.py'):compile(p.read_text(),str(p),'exec')
eff=load(P/'effort-v1.json');assert eff['source_implementation_fraction']>=.25 and eff['actual_estimated_paper_implementation_units']>=42
coverage=load(P/'coverage-validation-v1.json');primarysrc=sum(r['consumer_test_ordinal']in own for r in source['rows']);srcpeer=len(source['rows'])-primarysrc
validation=save('validation-v1.json',{'schema':'Theory413IntegralHistoryValidation-v1','status':'PASS','record_count':33,'mandatory_literal_rows':len(lit),'mandatory_discovery_pairs':len(want),'historical_peer_extra_discovery_pairs':len(disc)-len(want),'all_discovery_pairs':len(disc),'primary_source_consumer_rows':primarysrc,'historical_peer_extra_source_rows':srcpeer,'all_source_consumer_rows':len(source['rows']),'exact_pin_occurrences_checked':checked,'distinct_exact_pins_checked':len(seen),'mathematical_saved_output_checks':mathchecks,'all_python_sources_compile':True,'source_implementation_fraction':eff['source_implementation_fraction'],'all_artifacts_lt100MB':True,'formal_kernel_proof':False,'new_native_ports':0,'whole_parent_closures':0,'automatic_promotions':0})
roles={
'records':'proposed-records-v1.json','proof':'derivations-v1.md','per_test_passes':'per-test-passes-v1.json','literal_owned_and_watched':'literal-facet-handoff-v1.json.gz','literal_variants':'literal-variant-passes-v1.json.gz','source_consumers':'source-consumer-passes-v1.json','discovery_consumers':'discovery-consumer-probes-v1.json.gz','new_questions':'new-question-proposals-v1.json','new_source_followups':'new-source-followups-v1.json','additional_source_proposal':'additional-source-proposal-v1.json','source_reads':'source-read-windows-v1.json.gz','source_effort_qualification':'source-execution-attribution-v1.json','successor_tests':'successor-tests-v1.json','mathematical_families':'mathematical-families-v1.json','effort':'effort-v1.json','current_producers':'current-producer-comparisons-v1.json','coverage_validation':'coverage-validation-v1.json','validation':'validation-v1.json','candidate_services':'candidate-service-proposals-v1.json','question_proposal_probe_feedback':'question-proposal-probe-feedback-v1.json','search_config_snapshot':'search-current-snapshot-v1.json','search_manual_snapshot':'search-manual-snapshot-v1.md','precedence_and_AS3_qualification':'precedence-and-current-qualifications-v1.json','digital_original_GEM_join':'digital-original-GEM-join-v1.json'}
artifacts=[pin(p)for p in sorted(P.iterdir())if p.is_file()and p.name not in ['seal-v1.json','advisory-packet-v1.json']];assert all(a['bytes']<100000000 for a in artifacts)
seal=save('seal-v1.json',{'schema':'Theory413IntegralHistorySeal-v1','status':'SEALED-ADVISORY','baseline_commit':'68e71f243d6690684fee9d886e5c0594790f048a','artifacts':artifacts,'all_paths_repository_relative':True,'automatic_promotions':0})
packet=save('advisory-packet-v1.json',{'schema':'Theory413IntegralHistoryAdvisoryPacket-v1','status':'PASS-SEALED-ADVISORY','role':'integral-history','version':1,'baseline_commit':'68e71f243d6690684fee9d886e5c0594790f048a','assigned_ordinals':op['ordinal_list'],'opening_role':pin('campaign-code/theory413/opening-continuity/integral-history-portfolio-v1.json'),'artifact_roles':{k:pin(P/v)for k,v in roles.items()},'seal':seal,'records':pin(P/'proposed-records-v1.json'),'proof':pin(P/'derivations-v1.md'),'coverage':coverage,'required_vs_extra_counts':{'required_discovery_pairs':len(want),'historical_peer_extra_discovery_pairs':len(disc)-len(want),'primary_source_consumer_rows':primarysrc,'historical_peer_extra_source_rows':srcpeer,'extras_are_not_new_current_consumers':True},'pending_mandatory_peer_pins':[],'separate_runtime_late_join':{'ordinal':87,'expected_directory':'campaign-code/theory413/runtime','root_continuity_append_required_when_frozen':True,'no_execution_or_closure_claim_here':True},'mathematical_authority':'Written receiver-local proofs, exact computational evidence, two separately callable bounded candidate checkers. No formal kernel proof/native composition/full literal closure.','source_effort':eff,'recurrent_lane_roles':{'blind_halo':'Fresh root-frozen blind packet consumed; original continuousGEM and digitalatomicity questions kept distinct.','exact_source_and_atlas_adapter':'Fresh assigned primary role, sequential source reads and actual current publiccard queries followed frozen questions; originalsource mechanism implementation46/120estimatedunits.','orthogonal_surprise':'Compact p-adic cylinder normalstate and exact no-injective-return obstruction; actualocticReesbasechange torsion.','trajectory':'Fresh root/runtime lane consumes pinned changedvalid and hostile candidates; this packet supplies no ranking/promotion authority.'},'root_adjudicated':False,'root_adoption_required':True,'new_whole_binding_closures':0,'new_native_ports':0,'automatic_promotions':0})
print(json.dumps({'packet':packet,'seal':seal,'pins':checked,'distinct_pins':len(seen),'primary_source':primarysrc,'peer_source':srcpeer}))
