"""Campaign-local pre-checkpoint validation at the pinned baseline.

Do not replay as a historical trust ritual; later commits change its Git context.
"""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'apoly'))
from atlas_delta_adapter import digest_value
from theory349_services import verify,DEPENDENCY_SHA

def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def check(row):assert pin(row['path'])['sha256']==row['sha256'],row['path']
verify();base=read('theory349-baseline.json');pub=read('theory349-publication.json');spec=read('theory349-publication-spec.json')
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==base['commit']
for row in base['sources']:check(row)
for row in base['pins']:
 if row['path'] in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):
  old=subprocess.check_output(['git','show',base['commit']+':'+row['path']],cwd=R);assert sha256(old).hexdigest()==row['sha256']
 else:check(row)
assert (R/'theory349-baseline-search-current.json').read_bytes()==subprocess.check_output(['git','show',base['commit']+':search-current.json'],cwd=R)
assert (R/'theory349-baseline-search-manual.md').read_bytes()==subprocess.check_output(['git','show',base['commit']+':search-manual.md'],cwd=R)
assert (R/'search-current.json').read_bytes()==(R/'theory349-search-current.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory349-search-manual.md').read_bytes()
assert read('search-current.json')['data']==pub['current']
assert read('search-current.json')['backend']=='theory349_live_search_current'
check(pub['specification']);check(pub['publisher']);check(spec['main_review'])
atlas=read(pub['current']['atlas']);assert atlas['parent_manifest']==base['data']['atlas'];assert atlas['parent_manifest_sha256']==pin(base['data']['atlas'])['sha256']
for col,d in atlas['deltas'].items():
 assert pin(d['path'])['sha256']==d['file_sha256']
 rows=[json.loads(s) for s in (R/d['path']).read_text().splitlines()]
 assert len(rows)==d['record_count']==pub['new_counts'][col]
 c=atlas['collections'][col];assert c['parent_length']+c['delta_length']==c['target_length']==pub['global_counts'][col]
 for i,row in enumerate(rows):
  assert row['ordinal']==c['parent_length']+i and row['collection']==col
  payload=row['payload'];assert payload.get('automatic_promotions',0)==0
  if 'evidence' in payload:check(payload['evidence'])
gram=read(pub['current']['grammar']);assert gram['parent_manifest']==base['data']['grammar'];assert gram['parent_manifest_sha256']==pin(base['data']['grammar'])['sha256'];assert pin(gram['delta_path'])['sha256']==gram['delta_sha256']
grows=[json.loads(s) for s in (R/gram['delta_path']).read_text().splitlines()];assert len(grows)==gram['delta_length']==4;assert gram['target_length']==45572
for row,schema in zip(grows,spec['schemas']):
 x=row['payload'];assert x['executor']==schema['executor'] and x['input_sorts']==schema['inputs'] and x['output_sort']==schema['output'];check(x['receipt']);assert x['automatic_promotions']==0
coord=read(pub['current']['coordinates']);assert coord['parent_manifest']==pin(base['data']['coordinates']);assert coord['target_count']==1339 and coord['new_count']==10 and pin(coord['jsonl'])['sha256']==coord['jsonl_sha256']
rows=[json.loads(s) for s in (R/coord['jsonl']).read_text().splitlines()];assert rows==coord['records']
for row in rows:
 assert row['semantic_hash']==digest_value({k:v for k,v in row.items() if k!='semantic_hash'});assert row['raw_value_hash']==digest_value(row['values'])
 assert row['shape_hash']==digest_value(row['shape']);assert row['shape']==[len(a['labels']) for a in row['axes']]
 assert row['automatic_promotions']==0;check({k:v for k,v in row['provenance'].items() if k in ('path','sha256')});check(row['provenance']['adjudication'])
for row in atlas['top_level_overlay']['phase_grouped_work_records']['records']:
 check({k:v for k,v in row.items() if k in ('path','sha256')});check(row['evidence']);w=read(row['evidence']['path']);check(w['source']);check(w['main_review'])
assert len(atlas['top_level_overlay']['phase_grouped_work_records']['records'])==9
archive=read('theory349-initial-publication/archive-receipt.json')
for row in archive['mapping']:assert pin(row['archive_path'])['sha256']==row['sha256']
for p,d in archive['source_snapshots'].items():assert pin('theory349-initial-publication/'+p)['sha256']==d
assert pin('theory349-initial-publication/theory349-publication-spec.json')['sha256']==archive['original_specification_sha256']
assert pin('theory349-initial-publication/theory349-main-integration.md')['sha256']==archive['original_main_review_sha256']
probes=read('theory349-native-probes.json');assert len(probes['executions'])==13 and probes['rules']==368 and probes['interfaces']==380 and len(probes['hostile_rejections'])==4 and probes['inherited_forcing_chart_rejected']
for e in probes['executions']:
 assert e['envelope']['translation']['status']=='bound' and e['result']['status']=='constructed' and e['checker_budget']==1
# Explicit frozen baseline packets and final binding are both retained.
bind=read('theory349-recurrent-lanes-root-binding.json');check(bind['runtime_manifest']);check(bind['native_probes']);assert bind['training_enabled'] is False
halo=read('theory349-conditioned-halo.json')
assert len(halo['clients'])==4 and sum(len(c['hard_obligations']) for c in halo['clients'])==15
for c in halo['clients']:
 assert c['spec_file_sha256']==pin(c['spec_path'])['sha256'];n=c['no_change_receipt'];assert n['hard_discharges']==0 and n['spec_digest_before']==n['spec_digest_after'] and n['residual_digest_before']==n['residual_digest_after']
policy=read('theory349-policy-lane.json');assert policy['execution']['actual_receive_packet_calls']==112 and policy['execution']['native_companion_modes']==13 and policy['execution']['hostile_guard_cases']==19
assert not policy['readiness_gate']['supervised_training_run'] and policy['effective_sample_size']
recipes=read('theory349-search-recipes.json');assert recipes['status']!='in progress after concrete cache failure', 'CLI agent has not finalized recipes'
review=read('theory349-runtime-review.json');assert review['automatic_promotions']==0
changed=subprocess.check_output(['git','status','--porcelain=v1','-z','--untracked-files=all'],cwd=R).split(b'\0')
files=[s[3:].decode() for s in changed if s];sizes=[(p,(R/p).stat().st_size) for p in files if (R/p).is_file()]
assert all(n<100_000_000 for _,n in sizes);assert not list((R/'apoly/__pycache__').glob('*349*.pyc'))
assert not subprocess.check_output(['git','diff','--cached','--name-only'],cwd=R).strip()
roadmap=(R/'global-relation-complex-roadmap.md').read_bytes();oldroadmap=subprocess.check_output(['git','show',base['commit']+':global-relation-complex-roadmap.md'],cwd=R);assert roadmap.startswith(oldroadmap)
receipt=dict(schema='Theory349FinalValidation-v1',automatic_promotions=0,status='mathematics/publication/runtime/search validated; Git commits pending read-only .git',baseline_commit=base['commit'],runtime_manifest=pin('theory349-runtime-dependencies.json'),runtime_digest=DEPENDENCY_SHA,
 checks=dict(mathematical_tests=29,native_modes_constructed=13,scope_hostiles_rejected=4,inherited_forcing_chart_rejected=True,independent_review=pin('theory349-independent-review.json'),final_runtime_review=pin('theory349-runtime-review.json'),recipes=pin('theory349-search-recipes.json'),current_manual_config_byte_equal=True,immutable_source_pins=len(base['sources']),append_only_publisher_semantic_reconstruction='PASS at final publication; no repeated historical replay',delta_and_coordinate_hashes='PASS',baseline_mutable_documents_recoverable_at_pinned_commit=True,standing_clients=4,standing_open_gates=15,policy_actual_receiver_calls=112,training_enabled=False,formal_authority=False,all_changed_files_under_100MB=True,largest_changed_file=max(sizes,key=lambda x:x[1]),changed_file_count=len(files),old_roadmap_exact_prefix=True),
 publication=pub,manual=pin('theory349-search-manual.md'),configuration=pin('theory349-search-current.json'),root_binding=pin('theory349-recurrent-lanes-root-binding.json'),
 git=dict(commits_created=0,staged_files=0,blocker='Environment explicitly marks .git read-only; actual checkpoint failed creating .git/index.lock with Read-only file system; user restoration requested and no reply yet',goal_complete=False),
 recurrent_lanes={'blind_halo':'fresh frozen pass','conditioned_halo':'four unchanged clients; no deep attack trigger','corpus':'fresh exact-source/adapter/historical/orthogonal reading; read-only and bounded lexical queries','independent':'mathematical and runtime reviews','trajectory':'deterministic equal-budget baselines,112calls,conservative ESS1; training gates closed','formalization':'intentionally deferred; no usable Lean toolchain; no formal claim'})
(R/'theory349-validation.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print('PASS final349 validation; commit checkpoint remains blocked by read-only Git')
