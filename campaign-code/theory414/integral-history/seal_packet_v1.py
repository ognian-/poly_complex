from pathlib import Path
import json,gzip,hashlib,os
ROOT=Path.cwd();D=Path(__file__).resolve().parent.relative_to(ROOT)
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':os.path.relpath(p.resolve(),ROOT),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def load(p):return json.loads(gzip.decompress(Path(p).read_bytes())if str(p).endswith('.gz')else Path(p).read_bytes())
def save(n,z):
 p=D/n;assert not p.exists(),p;p.write_text(json.dumps(z,ensure_ascii=False,indent=2)+'\n');return pin(p)
opfile='campaign-code/theory414/root/opening/integral-history-portfolio-v1.json';op=load(opfile);ci=op['complete_inputs'];records=load(D/'proposed-records-v1.json')['records'];assert[r['ordinal']for r in records]==op['ordinal_list']and len(records)==33
lit=load(D/'literal-facet-handoff-v1.json.gz')['rows'];assert[r['current_array_index']for r in lit]==op['literal_binding_obligations']['mandatory_literal_binding_indices'];ctx=load(ci['complete_context_inventory']['path'])['contexts']
for r in lit:
 for j in r['all_context_indices']:assert ctx[j]['commitment_id']==r['commitment_id']and ctx[j]['facet_id']==r['facet_id']
 assert not r['pending_peer_pins']and not r['full_parent_closed']
disc=load(D/'discovery-consumer-probes-v1.json.gz')['rows'];pairs={(r['discovery_id'],r['consumer_test_ordinal'])for r in disc};want={(r['discovery_id'],r['consumer_test_ordinal'])for r in op['complete_current_discovery_consumers']};assert want<=pairs and len(disc)==len(pairs)
src=load(D/'source-consumer-passes-v1.json');own=set(op['ordinal_list']);extra=set(src['historical_peer_only_producer_ordinals']);desired={(s['source_kind'],str(s['source_id']),s['consumer_test_ordinal'])for s in load(ci['source_consumer_probes']['path'])['rows']if s['consumer_test_ordinal']in own|extra};assert desired=={(s['source_kind'],str(s['source_id']),s['consumer_test_ordinal'])for s in src['rows']}
seen={};checked=0
def checkpins(x):
 global checked
 if isinstance(x,dict):
  if set(x)=={'path','bytes','sha256'}:
   s=x['path'];assert not Path(s).is_absolute()
   if s not in seen:seen[s]=pin(s)
   assert x==seen[s],('pinmismatch',s);checked+=1
  else:
   for v in x.values():checkpins(v)
 elif isinstance(x,list):
  for v in x:checkpins(v)
for p in sorted(D.iterdir()):
 if p.is_file()and p.name.endswith(('.json','.json.gz'))and not p.name.startswith('search-'):checkpins(load(p))
math=[]
for f in ['work2-next-dual-v1.json','work2-wall-qualification-v1.json','work2-multiparameter-v1.json','compact-currents-v1.json','six-characteristic-caps-v1.json','q8-coherent-truncation-v1.json.gz','signed-higher-strands-v1.json.gz','physical-nonpolynomial-v1.json','building-transport-v1.json','multiplication-bar-v1.json','sampler-law-validation-v1.json','common-gem-source-v1.json','octic-strict-transform-v1.json','octic-a7-resolution-v1.json','public-cli-validation-v1.json']:
 z=load(D/f)
 if f=='work2-next-dual-v1.json':assert z['actual_first_wall_global']and len(z['all_sector_duals'])==81 and len(z['all80_secondary_gaps'])==80
 else:assert z['status']=='PASS',(f,z.get('status'))
 math.append(pin(D/f))
signed=load(D/'signed-higher-strands-v1.json.gz');assert[r['internal_degree']for r in signed['rows']]==[14,15]
for r in signed['rows']:
 for h in r['homology']:assert h['free_rank']==0 and not h['torsion']
for p in D.glob('*.py'):compile(p.read_text(),str(p),'exec')
eff=load(D/'effort-v1.json');assert eff['actual_estimated_paper_implementation_units']>=50 and eff['source_implementation_fraction']>=.25
coverage=load(D/'coverage-validation-v1.json');primsrc=sum(r['consumer_test_ordinal']in own for r in src['rows']);peersrc=len(src['rows'])-primsrc
save('validation-v1.json',{'schema':'Theory414IntegralHistoryValidation-v1','status':'PASS','records':33,'mandatory_literal_rows':len(lit),'mandatory_discovery_pairs':len(want),'historical_peer_extra_discovery_pairs':len(disc)-len(want),'source_consumer_rows':len(src['rows']),'primary_source_consumer_rows':primsrc,'peer_extra_source_consumer_rows':peersrc,'exact_pin_occurrences_checked':checked,'distinct_exact_pins_checked':len(seen),'mathematical_output_checks':math,'all_python_sources_compile':True,'source_implementation_fraction':eff['source_implementation_fraction'],'all_artifacts_lt100MB':True,'formal_kernel_proof':False,'whole_parent_closures':0,'new_native_ports':0,'automatic_promotions':0})
roles={'records':'proposed-records-v1.json','proof':'derivations-v1.md','per_test_passes':'per-test-passes-v1.json','literal_owned_and_watched':'literal-facet-handoff-v1.json.gz','literal_variants':'literal-variant-passes-v1.json.gz','source_consumers':'source-consumer-passes-v1.json','discovery_consumers':'discovery-consumer-probes-v1.json.gz','new_questions':'new-question-proposals-v1.json','new_source_followups':'new-source-followups-v1.json','additional_source_proposal':'additional-source-proposal-v1.json','source_reads':'exact-source-reads-v1.json','source_effort_qualification':'source-execution-attribution-v1.json','successor_tests':'successor-tests-v1.json','mathematical_families':'mathematical-families-v1.json','effort':'effort-v1.json','current_producers':'current-producer-comparisons-v1.json','coverage_validation':'coverage-validation-v1.json','validation':'validation-v1.json','candidate_services':'candidate-service-proposals-v1.json','question_proposal_probe_feedback':'question-proposal-probe-feedback-v1.json','search_config_snapshot':'search-current-snapshot-v1.json','search_manual_snapshot':'search-manual-snapshot-v1.md','current_qualifications':'precedence-and-current-qualifications-v1.json','current_peer_comparisons':'peer-receiver-comparisons-v1.json','signed_result_qualification':'signed-result-qualification-v1.json','common_continuous_GEM_source':'common-gem-source-v1.json'}
artifacts=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name not in ['seal-v1.json','advisory-packet-v1.json']];assert all(a['bytes']<100000000 for a in artifacts)
seal=save('seal-v1.json',{'schema':'Theory414IntegralHistorySeal-v1','status':'SEALED-ADVISORY','baseline_commit':'9056be6c15796728de44d4b54763416ec1ea1f48','artifacts':artifacts,'automatic_promotions':0})
packet=save('advisory-packet-v1.json',{'schema':'Theory414IntegralHistoryAdvisoryPacket-v1','status':'PASS-SEALED-ADVISORY','role':'integral-history','baseline_commit':'9056be6c15796728de44d4b54763416ec1ea1f48','assigned_ordinals':op['ordinal_list'],'opening_role':pin(opfile),'artifact_roles':{k:pin(D/v)for k,v in roles.items()},'seal':seal,'records':pin(D/'proposed-records-v1.json'),'proof':pin(D/'derivations-v1.md'),'coverage':coverage,'required_vs_extra_counts':{'required_discovery_pairs':len(want),'historical_peer_extra_discovery_pairs':len(disc)-len(want),'primary_source_consumer_rows':primsrc,'historical_peer_extra_source_rows':peersrc,'extras_not_new_current_consumers':True},'pending_mandatory_peer_pins':[],'mathematical_authority':'Written receiver-local proofs, exact computations, two separately callable bounded candidate checkers. Root alone adopts. No formal kernel proof, native composition, or full parent closure.','source_effort':eff,'recurrent_lane_roles':{'blind_halo':'Root fresh blind frozen/adopted before corpus pass. Historical connected-macro-path question recovered395 all-finite-arity result, then executed on new actual multiplication receiver.','exact_source_and_atlas_adapter':'Fresh assigned readers, exact pinned primary windows, actual current public atlas/card searches,58/110 estimated implementation units.','orthogonal_surprise':'Strict augmented Q8 action versus nonsplit section; actual metric non-Hermitian guard; full strongly continuous building obstruction; historical all-arity recovery.','trajectory':'Root/runtime owns trajectory evaluation; this packet supplies changedvalid and hostile service examples, no ranking or promotion authority.'},'root_adjudicated':False,'root_adoption_required':True,'new_whole_binding_closures':0,'new_native_ports':0,'automatic_promotions':0})
print(json.dumps({'packet':packet,'pins':checked,'distinct_pins':len(seen),'literal':len(lit),'discovery':len(disc),'source':len(src['rows'])}))
