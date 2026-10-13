#!/usr/bin/env python3
"""Actual current closure-schema compatibility and hostile pure controls."""
from pathlib import Path
from hashlib import sha256
import ast,copy,importlib.util,json,subprocess,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2];D='campaign-code/theory396/';E=D+'publication-engineering/'
helper=HERE/'closure-prep-v1/current_receipt_views_v1.py';spec=importlib.util.spec_from_file_location('receipt_views',helper);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def read(path):return json.loads((ROOT/path).read_bytes())
def pin(path):
 raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
checks=[]
def test(name,fn,reject=False):
 try:fn()
 except(ValueError,KeyError,AssertionError)as e:
  if not reject:raise
  checks.append(dict(name=name,status='PASS',result='REJECTED',reason=str(e)));return
 if reject:raise AssertionError('Hostile accepted '+name)
 checks.append(dict(name=name,status='PASS',result='ACCEPTED'))
r=read(D+'runtime-review/advisory-packet-v2.json');native=read(D+'trajectory-policy/current-native-count-review-v1.json');rows=read(r['proposed_service_registry']['path'])['services']
t=read(D+'trajectory-policy/evaluation-v1.json');model=read(D+'trajectory-policy/model-card-v1.json');suite=read(t['frozen_suite']['path']);ref=pin(D+'trajectory-policy/evaluation-v1.json')
test('actual-current-runtime-count-view',lambda:m.current_runtime_counts(r,native,rows,rows))
test('actual-current-trajectory-view',lambda:m.current_trajectory_check(t,model,suite,ref))
def runtime_mut(which,change):
 a,b,c,d=[copy.deepcopy(x)for x in (r,native,rows,rows)];selected={'runtime':a,'native':b,'proposed':c,'admitted':d}[which];change(selected);return m.current_runtime_counts(a,b,c,d)
for name,which,change in [
 ('runtime-failed','runtime',lambda x:x.update(status='FAIL')),
 ('runtime-authority','runtime',lambda x:x.update(public_admission_performed=True)),
 ('registry-count','runtime',lambda x:x.update(proposed_service_count=196)),
 ('wrong-native-namespace','native',lambda x:x.update(schema='generic')),
 ('native-addition','native',lambda x:x.update(new_native_rules=1)),
 ('native-boolean-count','native',lambda x:x.update(current_entrypoint_rule_union=True)),
 ('changed-admitted-row','admitted',lambda x:x[0].update(id='changed')),
 ('duplicate-proposed-id','proposed',lambda x:x[-1].update(id=x[-2]['id']))]:
 test(name,lambda which=which,change=change:runtime_mut(which,change),True)
def trajectory_mut(which,change):
 a,b,c,d=copy.deepcopy((t,model,suite,ref));selected={'evaluation':a,'model':b,'suite':c,'pin':d}[which];change(selected);return m.current_trajectory_check(a,b,c,d)
for name,which,change in [
 ('stale-model-evaluation','pin',lambda x:x.update(sha256='0'*64)),
 ('unreviewed-training','evaluation',lambda x:x.update(training_performed=True)),
 ('unreviewed-RL','model',lambda x:x.update(reinforcement_learning=True)),
 ('unreviewed-return-conditioning','model',lambda x:x.update(return_conditioning=True)),
 ('nonzero-training-ESS','evaluation',lambda x:x.update(training_effective_sample_size=1)),
 ('boolean-training-ESS','evaluation',lambda x:x.update(training_effective_sample_size=False)),
 ('changed-case-sequence','suite',lambda x:x['cases'].reverse()),
 ('dropped-case','suite',lambda x:x['cases'].pop()),
 ('wrong-case-budget','suite',lambda x:x['cases'][0].update(checker_budget=0)),
 ('budget-exceeded','evaluation',lambda x:x['policy_results']['semantic-idf']['outcomes'][0].update(checker_calls=2)),
 ('changed-budget-arithmetic','evaluation',lambda x:x['policy_results']['semantic-idf'].update(actual_checker_calls=11)),
 ('changed-partial-count','evaluation',lambda x:x['policy_results']['semantic-idf']['terminal_classes'].update(**{'useful-partial':4})),
 ('changed-companion-count','evaluation',lambda x:x.update(raw_episode_rows=43)),
 ('hidden-query-exposure','evaluation',lambda x:x['leakage_audit'].update(query_design_knows_research=False)),
 ('unseen-generalization-promotion','evaluation',lambda x:x['temporal_holdout'].update(genuine_unseen_generalization=True)),
 ('ranking-gain-promotion','evaluation',lambda x:x.update(ranking_gain_claimed=True)),
]:test(name,lambda which=which,change=change:trajectory_mut(which,change),True)
oldpath='campaign-code/theory396/closure-prep/finish_campaign_v5.py';newpath=E+'closure-prep-v1/finish_campaign_v6.py'
oldtree=ast.parse((ROOT/oldpath).read_text());newtree=ast.parse((ROOT/newpath).read_text());oldfunc={n.name:ast.dump(n)for n in oldtree.body if isinstance(n,ast.FunctionDef)};newfunc={n.name:ast.dump(n)for n in newtree.body if isinstance(n,ast.FunctionDef)}
# validate has explicit current receipt views and paths; every other gate function is exact.
test('all-other-closure-gates-preserved',lambda:m.need(set(oldfunc)==set(newfunc)and all(oldfunc[k]==newfunc[k]for k in oldfunc if k!='validate'),'Unrelated closure gate changed'))
help_run=subprocess.run([sys.executable,str(ROOT/newpath),'--help'],capture_output=True,text=True)
test('closure-import-and-cli-no-mutation',lambda:m.need(help_run.returncode==0 and 'verify-final'in help_run.stdout,'Closure CLI failed'))
report=dict(schema='Theory396CurrentClosureSchemaControls-v1',status='PASS',automatic_promotions=0,controls=checks,control_count=len(checks),actual_runtime_counts=m.current_runtime_counts(r,native,rows,rows),actual_trajectory_counts=m.current_trajectory_check(t,model,suite,ref),actual_evidence=[pin(D+'runtime-review/advisory-packet-v2.json'),pin(D+'trajectory-policy/current-native-count-review-v1.json'),ref,pin(D+'trajectory-policy/model-card-v1.json'),pin(t['frozen_suite']['path'])],implementations=[pin(oldpath),pin(newpath),pin(str(helper.relative_to(ROOT)))],publication_and_closure_mutations=0,limit='Pure schema/count/authority gates and unchanged function comparison; full final validation still requires actual publication, independent public review and official commitment checks.')
data=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();out=HERE/'closure-overlay-controls-v1.json'
if out.exists():assert out.read_bytes()==data
else:out.write_bytes(data)
print(json.dumps(dict(status='PASS',controls=len(checks),runtime=report['actual_runtime_counts'],trajectory=report['actual_trajectory_counts'])))
