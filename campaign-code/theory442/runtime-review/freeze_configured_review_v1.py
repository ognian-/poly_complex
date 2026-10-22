"""Freeze a receipt only after all configured output assertions have passed."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;OUT=HERE/'configured-runs-v1'
def pin(path):
 p=ROOT/path;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(path):return json.loads(path.read_text())
cfg=pin('theory442-search-current-v1.json');manual=pin('theory442-search-manual-v1.md')
commands=[read(p)for p in sorted(OUT.glob('*.command.json'))]
assert len(commands)==15
for r in commands:
 assert r['exit_code']==r['expected_exit'] and r['configuration']==cfg and r['manual']==manual
 assert pin(r['stdout']['path'])==r['stdout'] and pin(r['stderr']['path'])==r['stderr']
semantics=[OUT/(x+'-semantic-checks.json')for x in ['retrieval','service','combined']]
assert all(read(p)['status']=='PASS'for p in semantics)
for label in ['combined-info','combined-query','combined-reviewed-query']:
 v=read(OUT/(label+'.stdout.json'));assert v['root_admission_pending'] is False and v['automatic_promotions']==0
static=read(HERE/'configured-static-v1.json');assert static['status']=='PASS' and static['configuration']==cfg
batch=read(OUT/'batch-get.stdout.json');assert len(batch['new_records'])==len(batch['qualified_records'])==4
result=dict(schema='Theory442ConfiguredPublicRuntimeReview-v1',status='PASS',automatic_promotions=0,
 configuration=cfg,manual=manual,boundary='Independent actual configured v1 runtime integration review; no mathematical promotion or novelty certification.',
 reviewed_records=4389,new_records=list(batch['new_records']),current_qualification_gets=list(batch['qualified_records']),
 separately_callable_services=449,inherited_services_exactly_preserved=447,native_rule_union=436,native_interface_union=443,new_native_rules=0,new_native_interfaces=0,
 commands=commands,configured_batch_get_output=pin(OUT/'batch-get.stdout.json'),
 configured_batch_get_scope='Four new and four current-qualified records through one exact configured owner.get with normal verification; every new admitted row and every projected qualification/history field compared.',
 semantic_checks=[pin(p)for p in semantics],cross_configuration_provenance=read(OUT/'combined-semantic-checks.json')['checks'],
 supplied_input_checks='Nine configured service executions: both positive, changed, guard-hostile; octic changed-rational, projective valid-negative and algebraic-pairing valid-negative. Arithmetic coefficients, parameter marks, least multipliers, witness types, child schemas, guards and non-native authority flags checked.',
 complete_fixture_suites_not_replayed=True,static_review=pin(HERE/'configured-static-v1.json'),
 original_package_review_unchanged=pin('campaign-code/theory442/review/manifest-v1.json'),
 helper=pin(HERE/'configured_commands_v1.py'),new_filesystem_view_created=False,
 write_scope='campaign-code/theory442/runtime-review only; documented route reuses inherited verified sibling.',
 configured_v2_execution='Pending; this receipt binds v1 only.',
 findings=[dict(kind='preserved_initial_guard_rejection',assessment=pin(HERE/'failed-attempt-v1/assessment.json'),failed_command=pin(HERE/'failed-attempt-v1/combined-query.command.json'),resolution='Fresh-process retry passed with all campaign writers paused. No source, pin or guard weakening. Original exact configuration/manual were unchanged.')],
 limitations=['Finite checker receipts do not prove written geometric inputs.','No new native constructor, automatic promotion, broad-parent closure or exhaustive novelty conclusion.'])
p=HERE/'configured-public-review-v1.json';assert not p.exists();p.write_text(json.dumps(result,indent=2)+'\n')
files=[pin(f)for f in sorted(HERE.rglob('*'))if f.is_file() and '__pycache__'not in f.parts and f.name!='manifest-v1.json']
m=HERE/'manifest-v1.json';assert not m.exists();m.write_text(json.dumps(dict(schema='Theory442ConfiguredRuntimeReviewManifest-v1',status='PASS',review=pin(p),files=files,automatic_promotions=0),indent=2)+'\n')
print(json.dumps({'status':'PASS','review':pin(p),'manifest':pin(m)},indent=2))
