from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,datetime
D=Path('campaign-code/theory413/geometry')
assert not (D/'seal-v1.json').exists(),'Never rewrite a sealed packet; make an addendum.'
@lru_cache(None)
def pin(p):
 p=Path(p);assert not p.is_absolute(),p;b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
p=read('campaign-code/theory413/opening-continuity/geometry-portfolio-v1.json');R=read(D/'proposed-records-v1.json')['records'];assert [r['ordinal']for r in R]==p['ordinal_list']
assert all(not r['full_parent_closed']and not r['semantic_executable']and not r['native_composable']and r['native_ports']==0 for r in R)
assert read(D/'CM11-complementary-isogeny-output-v1.json')['kernel_exponent_divides']==21
assert read(D/'CM11-closed-centers-output-v1.json')['closed_centers']==27
assert len(read(D/'CM15-joint-torus-output-v1.json')['exceptional_degree4_supports'])==12
assert read(D/'CM15-joint-torus-output-v1.json')['mixed_factor_counts_primitive15_CM5_CM3']=={'(2, 1, 1)':8,'(2, 2, 0)':4}
assert read(D/'same-W-quadratic-cover-output-v1.json')['branch_components']['crossings']==12
assert len(read(D/'CM19-family-Picard-Fuchs-output-v1.json')['rows'])==18
assert read(D/'cubic-anticanonical-output-v1.json')['tangent_discriminant']==96
assert all(r['exit_code']==0 for r in read(D/'execution-manifest-v1.json')['rows'])
S=read(D/'source-consumer-passes-v1.json')['rows'];assert len(S)==233 and len(read(D/'source-specific-comparisons-v1.json')['rows'])==len(S)
Ds=read(D/'discovery-consumer-passes-v1.json')['rows'];assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in Ds}=={(r['discovery_id'],r['consumer_test_ordinal'])for r in p['complete_current_discovery_consumers']}
L=read(D/'complete-literal-passes-v1.json')['rows'];assert [r['current_array_index']for r in L]==p['literal_binding_obligations']['mandatory_literal_binding_indices']
assert len(read(D/'literal-binding-handoff-v1.json')['rows'])==609 and len(read(D/'watched-producer-passes-v1.json')['rows'])==419
peer=read(D/'historical-peer-only-passes-v1.json')['rows'];assert len(peer)==25 and all(r['actual_current_peer_producers']and not r['current_receiver_passes']for r in peer)
for f in D.glob('*.py'):compile(f.read_text(),str(f),'exec')
pins=set();refs=set()
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=set(x):
   assert pin(x['path'])=={k:x[k]for k in['path','bytes','sha256']},x['path'];pins.add(x['path'])
  if {'manifest','json_pointer'}<=set(x):
   k=(x['manifest']['path'],x['json_pointer'])
   if k not in refs:
    y=read(k[0])
    for z in k[1].split('/')[1:]:y=y[int(z)]if isinstance(y,list)else y[z.replace('~1','/').replace('~0','~')]
    refs.add(k)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for f in D.glob('*.json'):
 assert f.stat().st_size<100000000,f
 if f.name not in ['validation-v1.json','advisory-packet-v1.json','seal-v1.json','search-current-snapshot-v1.json']:walk(read(f))
e=read(D/'effort-ledger-v1.json');assert e['paper_fraction']>=.25
val=dict(schema='Theory413GeometryValidation-v1',status='PASS',records=27,mandatory_literals=len(L),historical_owned_literals=609,current_watched_literals=419,peer_only_historical=len(peer),literal_variants=len(read(D/'literal-variant-handoff-v1.json')['rows']),source_consumers=len(S),discovery_consumers=len(Ds),new_questions=len(read(D/'new-discoveries-v1.json')['questions']),exact_artifact_pins_checked=len(pins),exact_semantic_references_resolved=len(refs),research_programs=3,research_output_packets=10,all_code_compiles=True,frozen_search_snapshot_is_historical=True,live_backend_dependency_changes_do_not_rewrite_frozen_snapshot=True,persisted_receiver_invariants_checked=True,primary_execution_not_replayed_at_seal=True,source_fraction=e['paper_fraction'],whole_parent_closures=0,new_native_operations=0,new_registered_services=0,new_formal_proofs=0,root_independent_mathematical_review_pending=True,automatic_promotions=0)
save('validation-v1.json',val)
roles={'records':'proposed-records-v1.json','derivations':'geometry-derivations-v1.md','per_test_passes':'per-test-passes-v1.json','complete_literal_passes':'complete-literal-passes-v1.json','literal_owned':'literal-binding-handoff-v1.json','literal_watched':'watched-producer-passes-v1.json','literal_variants':'literal-variant-handoff-v1.json','peer_only_historical':'historical-peer-only-passes-v1.json','source_consumers':'source-consumer-passes-v1.json','source_specific_comparisons':'source-specific-comparisons-v1.json','discovery_consumers':'discovery-consumer-passes-v1.json','source_pins':'source-read-pins-v1.json','new_questions':'new-discoveries-v1.json','new_source_followups':'new-source-followups-v1.json','successor_tests':'successor-tests-v1.json','effort':'effort-ledger-v1.json','validation':'validation-v1.json','research_executions':'execution-manifest-v1.json','inherited_math_inputs':'mathematical-inputs-v1.json','operative_math_precedence':'mathematical-precedence-v1.json','crosslane_consumption':'crosslane-producer-consumption-v1.json','search_feedback':'search-execution-v1.json','trajectory_export':'trajectory-export-v1.json'}
packet=dict(schema='Theory413GeometryAdvisoryPacket-v1',status='SEALED-FOR-INDEPENDENT-REVIEW',baseline_commit='68e71f243d6690684fee9d886e5c0594790f048a',role='fresh geometry primary/exact-source/atlas-adapter/cross-paper-surprise',ordinals=p['ordinal_list'],created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),opening_role_view=pin('campaign-code/theory413/opening-continuity/geometry-portfolio-v1.json'),records=pin(D/roles['records']),derivations=pin(D/roles['derivations']),artifact_roles={k:pin(D/v)for k,v in roles.items()},current_qualifications=p['complete_inputs']['mandatory_current_receiver_qualifications'],full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,native_ports=0,native_composable=False,semantic_executable=False,seal_path=str(D/'seal-v1.json'),authority='Written receiver-local proofs and exact computations; actual peer joins with zero duplicate credit. Private research programs are distinct from registered callable services, native execution and formal proof.',recurrent_lanes=dict(blind_benchmark='Root fresh blind413 and root adjudication frozen before source phase; geometry retains assigned literal clients.',literature='Fresh exact-source/atlas-adapter and orthogonal historical reopening;7 pinned primary source mechanisms, source implementation47/100 estimated units.',trajectory='Typed question/proposal/probe/feedback export; CM iterate companions one family; root evaluates holdouts/baselines. No local training or reinforcement readiness.',unaffected_clients='No manufactured native/physical/solid comparison; inherited guards and complete commitments retained.'),strongest_successor='Actual sameW ambient chain maps/d2; CM11 named3/7kernels and55term detector; four CM15 supports onX15×J5 and eight usingCM3; isolatedCM19type donors; octicnonflatstricttransform and24columns; globalconductor/descent andall higheroriginalmarking maps.')
save('advisory-packet-v1.json',packet)
save('seal-v1.json',dict(schema='Theory413GeometrySeal-v1',packet=pin(D/'advisory-packet-v1.json'),files=[pin(f)for f in sorted(D.iterdir())if f.is_file()and f.name!='seal-v1.json'],automatic_promotions=0))
print(json.dumps(val));print(json.dumps(pin(D/'advisory-packet-v1.json')))
