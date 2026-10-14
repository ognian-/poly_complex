#!/usr/bin/env python3
"""Read-only four-campaign audit. Stdout is a receipt, never a repository write.

Run `audit` after the Theory402 documentary closure has been committed and
pushed. Capture stdout outside the repository first: a shell redirection into
an untracked repository file would correctly make the clean-tree gate fail.
After copying that receipt into this directory, committing and pushing it,
run `verify-documentary --prior <repo-relative-receipt.json>`. The latter
requires the only intervening tree change to be that receipt. It observes a
new clean pushed commit; it does not retroactively alter the earlier receipt.
Neither mode changes pointers, aliases, atlas, goal state, commits or remotes.
"""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
import gzip
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[3]
HERE='campaign-code/theory399-402/synthesis-review/'
CAMPAIGNS=[399,400,401,402]
BASELINE='84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd'
GOAL='theory399-402-goal-v1.json'
SUCCESSOR='planning/after-theory402/scope-v1.json'
VERIFIER='campaign-code/theory402/publication-engineering/finish_campaign_v10.py'
CAP=100_000_000

def need(ok,message):
 if not ok:raise ValueError(message)

def zero(d,label):
 need(type(d.get('automatic_promotions'))is int and d['automatic_promotions']==0,label+': promotion boundary')

class Repo:
 def __init__(self,root=ROOT):self.root=Path(root).resolve();self.cache={}
 def path(self,p):
  need(type(p)is str and p and not Path(p).is_absolute() and '..'not in Path(p).parts,'Unsafe evidence path')
  q=self.root/p;need(q.resolve().is_relative_to(self.root),'Escaping evidence path')
  need(not any(x.is_symlink()for x in (q,*q.parents)if x.is_relative_to(self.root)),'Symlinked evidence')
  return q
 def git(self,*args,raw=False):
  out=subprocess.check_output(['git',*args],cwd=self.root,stderr=subprocess.PIPE,timeout=60)
  return out if raw else out.decode().strip()
 def read(self,p):
  b=self.path(p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 def pin(self,p):
  if p in self.cache:return self.cache[p]
  b=self.path(p).read_bytes();need(len(b)<CAP,'Artifact exceeds100MB: '+p)
  need(self.git('show','HEAD:'+p,raw=True)==b,'Evidence differs from committed HEAD: '+p)
  out=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest());self.cache[p]=out;return out
 def checked(self,ref):
  need(type(ref)is dict and {'path','bytes','sha256'}<=ref.keys(),'Malformed pin')
  need(type(ref['bytes'])is int and type(ref['sha256'])is str and re.fullmatch('[0-9a-f]{64}',ref['sha256']),'Malformed pin fields')
  actual=self.pin(ref['path']);need(all(actual[k]==ref[k]for k in actual),'Changed pin: '+ref['path']);return actual
 def pinned(self,ref):self.checked(ref);return self.read(ref['path'])
 def tree(self,x):
  if isinstance(x,dict):
   if {'path','bytes','sha256'}<=x.keys():self.checked(x)
   else:
    for v in x.values():self.tree(v)
  elif isinstance(x,list):
   for v in x:self.tree(v)
 def clean(self):return not self.git('status','--porcelain','--untracked-files=all')
 def ancestor(self,a,b):
  need(all(type(x)is str and re.fullmatch('[0-9a-f]{40}',x)for x in (a,b)),'Malformed commit')
  rc=subprocess.run(['git','merge-base','--is-ancestor',a,b],cwd=self.root,timeout=60).returncode
  need(rc in (0,1),'Git ancestry failed');return rc==0
 def remote(self):
  branch=self.git('symbolic-ref','--quiet','--short','HEAD');remote=self.git('config','--get','branch.'+branch+'.remote');merge=self.git('config','--get','branch.'+branch+'.merge')
  need(remote not in ('','.') and merge.startswith('refs/heads/'),'A real tracked remote is required')
  lines=self.git('ls-remote','--exit-code',remote,merge).splitlines();need(len(lines)==1 and lines[0].split()[1]==merge,'Ambiguous remote ref')
  return dict(head=self.git('rev-parse','HEAD'),upstream_head=self.git('rev-parse','@{upstream}'),remote_head=lines[0].split()[0],remote=remote,remote_branch=merge)

def assert_counts(rows,continuity,portfolio,discovery,source):
 """Pure numerical/authority gate; counts do not establish mathematics."""
 need([r['campaign']for r in rows]==CAMPAIGNS,'Campaign sequence differs')
 need([r['records']for r in rows]==[75]*4,'Expected75 scoped records per campaign')
 need([r['library']for r in rows]==[1729,1804,1879,1954],'Library progression differs')
 need([r['scoped_library']for r in rows]==[1484,1559,1634,1709],'Scoped library progression differs')
 need([r['services']for r in rows]==[205,210,212,213],'Service progression differs')
 need([r['new_services']for r in rows]==[5,5,2,1],'Service increments differ')
 need([r['local_closures']for r in rows]==[0,0,29,3],'Local closure progression differs')
 for r in rows:
  need(all(type(r[k])is int for k in ('campaign','records','library','scoped_library','services','new_services','local_closures','parents','contexts','tests','native_rules','native_interfaces','union_rules','union_interfaces','new_native_rules','new_native_interfaces','training_ESS')),'Campaign count must be an integer, not a boolean')
  need(r['parents']==63 and r['contexts']==5307 and r['tests']==75,'Parent/context/test conservation differs')
  need((r['native_rules'],r['native_interfaces'],r['union_rules'],r['union_interfaces'])==(427,439,430,440),'Native authority changed')
  need(r['new_native_rules']==r['new_native_interfaces']==r['training_ESS']==0,'New native/training authority')
  need(type(r['paper_effort'])is str and Fraction(r['paper_effort'])>=Fraction(1,4),'Paper-to-execution budget below25percent')
 expected=dict(active_contexts=5125,bindings=2256,completed_contexts=182,completed_inputs=128,facets=549,historical_contexts=5307,parents=63,total_tests=75,literal_source_actions=46,supplemental_sources=40)
 need(all(type(portfolio[k])is int and portfolio[k]==v for k,v in expected.items()),'Successor count partition differs')
 need(portfolio['active_contexts']+portfolio['completed_contexts']==portfolio['historical_contexts'],'Context partition fails')
 need(type(continuity['new_whole_binding_closures'])is int and continuity['new_whole_binding_closures']==3 and type(continuity['independent_binding_experiment_claims'])is int and continuity['independent_binding_experiment_claims']==0,'Continuity authority changed')
 need(discovery==dict(groups=305,consumer_pairs=1663),'Discovery conservation count differs')
 need(source==dict(literal=46,supplemental=40,consumer_pairs=255),'Source conservation count differs')
 return dict(library_before=1654,library_after=1954,new_scoped_records=300,scoped_records_after=1709,historical_question_records=245,services_before=200,services_after=213,new_services=13,exact_local_binding_closures=32,pending_bindings=2256,completed_bindings=128,pending_facets=549,parents_pending=63,historical_contexts=5307,pending_contexts=5125,completed_contexts=182,successor_tests=75,discovery_groups=305,discovery_consumer_pairs=1663,literal_sources=46,supplemental_sources=40,source_consumer_pairs=255,new_native_rules=0,new_native_interfaces=0,automatic_promotions=0,independent_binding_experiment_claims=0,training_ESS=0)

def campaign(repo,c,objective,head):
 paths=dict(baseline=f'theory{c}-baseline.json',validation=f'theory{c}-validation-v1.json',closure=f'theory{c}-closure-v1.json',actual=f'campaign-code/theory{c}/actual-clean-closure-v1.json',executed=f'campaign-code/theory{c}/executed-scope-v1.json',successor=f'planning/after-theory{c}/scope-v1.json')
 refs={k:repo.pin(p)for k,p in paths.items()};b,v,cl,a,ex,s=(repo.read(paths[k])for k in paths)
 for label,d in (('baseline',b),('validation',v),('closure',cl),('actual',a),('executed',ex),('successor',s)):zero(d,f'Theory{c} '+label)
 g=repo.pinned(b['goal'])['goal'];need(g['status']=='active' and g['objective']==objective,'Different goal receipt')
 need(b['campaign']==a['campaign']==ex['campaign_index']==c,'Campaign identity differs')
 repo.tree(v);repo.tree(cl);repo.tree(ex['closure_evidence'])
 need(v['status']=='PASS-WITH-EXPLICIT-GUARDS' and not v['goal_complete'] and v['enclosing_goal_still_active'],'Validation/goal boundary')
 need(v['baseline']==refs['baseline'] and v['baseline_commit']==b['repository_commit'],'Baseline pin mismatch')
 need(a['clean_tree'] and a['status_porcelain']=='' and a['next_campaign_unopened'] and not a['goal_complete'],'Invalid actual clean receipt')
 need(a['validation']==cl['validation']==refs['validation'] and a['closure']==refs['closure'],'Closure pin mismatch')
 need(a['complete_successor']==cl['full_successor']==v['successor']==refs['successor'],'Successor pin mismatch')
 need(ex['closure_evidence']['successor_scope']==[refs['successor']],'Executed successor pin differs')
 official=repo.pinned(v['official_closure']);scheduled=repo.pinned(v['official_successor'])
 need(official['status']==scheduled['status']=='PASS' and scheduled['campaign_executed']is False and scheduled['all_pending_in_scope']is True,'Official closure/successor failed')
 need(len(set(official['pending']))==len(official['pending'])==official['attempted']==63,'Original parent coverage differs')
 need(set(official['pending'])=={q['commitment_id']for q in s['questions']},'Successor dropped a parent')
 need(s['successor_campaign']==c+1 and s['successor_opened']is False and s['root_finalization_pending']is False and s['complete_successor_freeze_pending']is False,'Successor not frozen unopened')
 repo.tree(s['complete_current_inputs']);need(s['complete_current_inputs']['portfolio']==v['successor_test_portfolio'],'Successor portfolio differs')
 if c<402:
  bo=repo.read(f'campaign-code/theory{c+1}/root/baseline-observation-v1.json');f=repo.pinned(bo['predecessor_final_verification']);nb=repo.read(f'theory{c+1}-baseline.json')
  need(f['status']=='PASS' and f['campaign']==c and f['successor_campaign']==c+1,'Historical final readiness differs')
  for k in ('campaign_scope_achieved','clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor'):need(f[k]is True,'Historical final condition absent:'+k)
  need(f['head']==f['upstream_head']==f['remote_head']==nb['repository_commit']==bo['repository_commit'],'Historical live remote/next baseline mismatch')
  need(f['actual_clean_receipt']==refs['actual'] and f['validation']==refs['validation'] and f['complete_successor']==refs['successor'],'Historical final evidence mismatch')
  documentary=f['head'];refs['historical_final']=repo.checked(bo['predecessor_final_verification'])
 else:documentary=head
 need(repo.ancestor(b['repository_commit'],a['synthesis_commit']) and repo.ancestor(a['synthesis_commit'],documentary) and repo.ancestor(documentary,head),'Campaign ancestry failed')
 need(repo.git('show',documentary+':'+paths['actual'],raw=True)==repo.path(paths['actual']).read_bytes(),'Actual receipt absent at documentary commit')
 return dict(campaign=c,baseline=b['repository_commit'],synthesis_commit=a['synthesis_commit'],documentary_commit=documentary,evidence=refs,records=v['scoped_records'],library=v['current_library'],scoped_library=v['current_scoped'],services=v['checked_services_total'],new_services=v['new_checked_services'],local_closures=v['new_whole_binding_closures'],parents=v['parents'],contexts=v['successor_contexts'],tests=v['successor_tests'],native_rules=v['native_rules'],native_interfaces=v['native_interfaces'],union_rules=v['current_entrypoint_rule_union'],union_interfaces=v['current_entrypoint_interface_union'],new_native_rules=v['new_native_rules'],new_native_interfaces=v['new_native_interfaces'],training_ESS=v['training_ESS'],paper_effort=v['paper_execution_fraction'])

def collect(repo):
 need(repo.clean(),'Working tree must be clean; capture stdout outside the repository')
 head=repo.git('rev-parse','HEAD');definition=repo.read(GOAL);zero(definition,'goal definition')
 need(definition['campaigns']==CAMPAIGNS and definition['baseline']==BASELINE and definition['goal_status_at_opening']=='active','Different authorized goal')
 initial_validation=repo.read('theory398-validation-v1.json');repo.pin('theory398-validation-v1.json')
 need((initial_validation['current_library'],initial_validation['current_scoped'],initial_validation['current_pending'],initial_validation['checked_services_total'])==(1654,1409,245,200),'Initial published library/service counts differ')
 pointer=repo.read('research-frontier-current.json');zero(pointer,'frontier pointer')
 need(pointer['authorized_campaigns']==CAMPAIGNS and pointer['requested_campaign_count']==4,'Different authorized campaign count')
 need(pointer['active_campaign']==402 and pointer['active_campaign_status']=='actual-clean-closed' and pointer['campaign_scope_achieved']is True,'Theory402 not actually closed')
 need(pointer['next_campaign_opened']is False and pointer['pending_discussion_supplements']==[] and pointer['next_scope_refresh_required']is False,'Successor incomplete/open or unabsorbed leads')
 need(pointer['goal_complete']is False and pointer['enclosing_goal_still_active']is True,'Goal already closed or authority changed')
 rows=[campaign(repo,c,definition['objective'],head)for c in CAMPAIGNS]
 prior=BASELINE
 for r in rows:need(r['baseline']==prior,'Consecutive campaign baseline mismatch');prior=r['documentary_commit']
 v=repo.read('theory402-validation-v1.json');s=repo.read(SUCCESSOR)
 for key,p in (('commitment_scope',SUCCESSOR),('current_validation','theory402-validation-v1.json'),('active_execution_scope','campaign-code/theory402/executed-scope-v1.json'),('actual_clean_closure','campaign-code/theory402/actual-clean-closure-v1.json')):need(pointer[key]==repo.pin(p),'Current pointer differs: '+key)
 forbidden=['theory403-baseline.json','theory403-scoped-math-publication-v1.json','theory403-closure-v1.json','campaign-code/theory403/execution-scope-v1.json','campaign-code/theory403/executed-scope-v1.json','campaign-code/theory403/actual-clean-closure-v1.json']
 need(not any(repo.path(p).exists()for p in forbidden),'Theory403 execution artifacts exist')
 for a,p in (('search-current.json','theory402-search-current-v1.json'),('search-manual.md','theory402-search-manual-v1.md')):need(repo.path(a).read_bytes()==repo.path(p).read_bytes(),'Current alias differs:'+a)
 cfg=repo.read('theory402-search-current-v1.json');fm=repo.pinned(cfg['reviewed_frontier']['manifest']);allrecords=[];scoped=questions=0
 for library in fm['libraries']:
  item=repo.pinned(library['records']);allrecords.extend(item['records']);scoped+=item['mathematical_results'];questions+=item['pending_questions']
 ids=[r['id']for r in allrecords];need(len(ids)==len(set(ids))==1954,'Actual search libraries not1954 unique records')
 need((scoped,questions)==(1709,245),'Actual scoped/question library counts differ')
 registry=repo.read('atlas-deltas/theory402/checked-source-services-v1.json');need(len(registry['services'])==213 and registry['root_adjudicated']is True and registry['root_admission_pending']is False,'Actual service registry not213 admitted services');zero(registry,'registry')
 need(len({r['id']for r in registry['services']})==213,'Duplicate service identifiers')
 portfolio=repo.pinned(v['successor_test_portfolio']);need(portfolio['root_adjudicated']is True and portfolio['root_adoption_required']is False and portfolio['successor_opened']is False and len(portfolio['tests'])==75,'Portfolio not authoritatively frozen')
 continuity_path='campaign-code/theory402/review-continuity/advisory-packet-v1.json';continuity=repo.read(continuity_path);repo.tree(continuity)
 dh=repo.pinned(portfolio['new_discovery_handoff']);qs=dh['questions'];need(len({q['id']for q in qs})==len(qs),'Duplicate discovery groups');need(all(q['mandatory_successor_consumers']is True and not q['whole_parent_closed'] for q in qs),'Discovery authority changed')
 need(all(type(q['tests'])is list and all(type(t)is int and 1<=t<=75 for t in q['tests']) and len(q['tests'])==len(set(q['tests'])) for q in qs),'Invalid or repeated discovery consumer')
 discovery=dict(groups=len(qs),consumer_pairs=sum(len(q['tests'])for q in qs));source_doc=repo.pinned(portfolio['source_followups']);source_counts=continuity['source_counts']
 source_probes=repo.pinned(portfolio['source_consumer_probes']);zero(source_probes,'source consumer probes');source_pairs=[(r['source_kind'],r['source_id'],r['consumer_test_ordinal']) for r in source_probes['rows']]
 need(len(source_pairs)==len(set(source_pairs)) and all(type(t)is int and 1<=t<=75 for _,_,t in source_pairs),'Invalid or repeated source consumer')
 need(len(source_pairs)==source_counts['inherited_consumer_pairs']+source_counts['new_consumer_pairs'],'Source consumer advisory disagrees with actual pairs')
 source=dict(literal=len(source_doc['source_actions']),supplemental=len(source_doc['additional_source_followups']),consumer_pairs=len(source_pairs))
 totals=assert_counts(rows,continuity,portfolio['counts'],discovery,source)
 need(v['bindings']==2256 and v['facets']==549 and v['completed_inputs']==128,'Validation final binding partition differs')
 verifier=repo.checked(v['closure_implementation']);need(verifier['path']==VERIFIER,'Current verifier requires an explicitly reviewed helper revision')
 run=subprocess.run([sys.executable,'-B',str(repo.path(VERIFIER)),'verify-final'],cwd=repo.root,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),capture_output=True,text=True,timeout=60)
 need(run.returncode==0,'Current402 final verifier failed: '+run.stderr[-2000:]);current=json.loads(run.stdout)
 need(current['status']=='PASS' and current['campaign']==402 and current['campaign_scope_achieved']is True and current['goal_complete']is False and current['eligible_for_tool_goal_completion']is False,'Per-campaign authority boundary differs')
 remote=repo.remote();need(remote['head']==remote['upstream_head']==remote['remote_head']==head==current['head'] and current['remote_head']==remote['remote_head'],'Clean HEAD/upstream/live remote inequality')
 need(repo.clean() and repo.git('rev-parse','HEAD')==head,'Repository changed during audit')
 evidence=dict(goal=repo.pin(GOAL),implementation=repo.pin(HERE+Path(__file__).name),pointer=repo.pin('research-frontier-current.json'),successor=repo.pin(SUCCESSOR),continuity=repo.pin(continuity_path),portfolio=repo.checked(v['successor_test_portfolio']),current_search=repo.pin('theory402-search-current-v1.json'),current_manual=repo.pin('theory402-search-manual-v1.md'),checked_services=repo.pin('atlas-deltas/theory402/checked-source-services-v1.json'))
 return dict(schema='Theory399402CompletionAudit-v1',status='PASS-CLEAN-COMPLETION-OBSERVED',observed_utc=datetime.now(timezone.utc).isoformat(),campaigns=rows,totals=totals,evidence=evidence,current_campaign_readiness=current,observed_clean_commit=head,remote=remote,successor_campaign=403,successor_opened=False,goal_scope_achieved=True,goal_complete=False,eligible_for_tool_goal_completion=False,root_must_check_live_goal_before_completion=True,automatic_promotions=0,repository_writes=0,tool_goal_mutations=0,mathematical_replays=0,authority='Documentary and current-state verification.300 scoped records,2256 current binding associations and1663 discovery links are not independent mathematical families. No new native rules/interfaces or learned gain. This receipt observes the named clean pushed commit; its later storage/commit is not covered by that observation.',receipt_commit_status='Not inferred. If this stdout is added to the repository, commit and push it, then verify-documentary with its exact path.')

def verify_documentary(repo,prior_path):
 need(prior_path.startswith(HERE) and prior_path.endswith('.json'),'Prior receipt must be a JSON file in the owned audit directory')
 ref=repo.pin(prior_path);old=repo.read(prior_path)
 need(old.get('schema')=='Theory399402CompletionAudit-v1' and old.get('status')=='PASS-CLEAN-COMPLETION-OBSERVED' and old.get('goal_complete')is False and old.get('repository_writes')==0,'Invalid prior observation')
 zero(old,'prior observation')
 need(old.get('goal_scope_achieved')is True and old.get('eligible_for_tool_goal_completion')is False and old.get('successor_campaign')==403 and old.get('successor_opened')is False,'Prior authority/successor boundary differs')
 need(all(type(old.get(k))is int and old[k]==0 for k in ('repository_writes','tool_goal_mutations','mathematical_replays')),'Prior mutation/replay counts differ')
 need(type(old.get('campaigns'))is list and [r.get('campaign')for r in old['campaigns']]==CAMPAIGNS,'Prior campaign sequence is incomplete')
 previous_remote=old['remote'];previous_current=old['current_campaign_readiness']
 need(old['observed_clean_commit']==previous_remote['head']==previous_remote['upstream_head']==previous_remote['remote_head']==previous_current['head']==previous_current['upstream_head']==previous_current['remote_head'],'Prior remote/commit observations disagree')
 need(previous_current['status']=='PASS' and previous_current['campaign']==402 and previous_current['clean_tree']is True and previous_current['campaign_scope_achieved']is True and previous_current['goal_complete']is False and previous_current['eligible_for_tool_goal_completion']is False,'Prior current-campaign readiness invalid')
 current=collect(repo);before=old['observed_clean_commit'];head=current['observed_clean_commit']
 need(repo.ancestor(before,head) and before!=head,'Receipt must have a later documentary commit')
 changes=repo.git('diff','--name-status','--no-renames','-z',before,head,raw=True)
 need(changes==b'A\0'+prior_path.encode()+b'\0','Intervening changes are not exactly one newly added prior receipt')
 need(repo.git('ls-tree','--name-only',before,'--',prior_path)=='','Prior receipt already existed at the earlier observation')
 need(old['evidence']==current['evidence'] and old['totals']==current['totals'],'Campaign dependencies changed after observation')
 for a,b in zip(old['campaigns'],current['campaigns']):need({k:v for k,v in a.items()if k!='documentary_commit'}=={k:v for k,v in b.items()if k!='documentary_commit'},'Campaign evidence changed after receipt')
 current.update(status='PASS-DOCUMENTARY-RECEIPT-COMMITTED-AND-PUSHED',prior_observation=ref,prior_observed_clean_commit=before,documentary_receipt_commit=head,documentary_changes_only=True,eligible_for_tool_goal_completion=True,receipt_commit_status='The prior receipt is committed and pushed at the newly observed HEAD. This stdout is another observation; persisting it would itself require a later check. Root must separately confirm the live goal before closing it.')
 return current

def main(argv=None):
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('mode',choices=('missing','audit','verify-documentary'),nargs='?',default='missing');ap.add_argument('--prior');a=ap.parse_args(argv);repo=Repo()
 try:
  need(a.mode=='verify-documentary' or a.prior is None,'--prior only with verify-documentary')
  if a.mode=='missing':
   paths=[GOAL,SUCCESSOR,'theory402-validation-v1.json','theory402-closure-v1.json','campaign-code/theory402/actual-clean-closure-v1.json']
   out=dict(schema='Theory399402CompletionAuditMissing-v1',status='GUIDANCE-NOT-VALIDATION',missing=[p for p in paths if not repo.path(p).is_file()],automatic_promotions=0,goal_complete=False,repository_writes=0,tool_goal_mutations=0,eligible_for_tool_goal_completion=False)
  elif a.mode=='audit':out=collect(repo)
  else:need(a.prior is not None,'--prior is required');out=verify_documentary(repo,a.prior)
  print(json.dumps(out,sort_keys=True,indent=2,ensure_ascii=False));return 0
 except (ValueError,KeyError,FileNotFoundError,OSError,subprocess.SubprocessError,json.JSONDecodeError)as e:
  print(json.dumps(dict(status='BLOCKED',reason=str(e),goal_complete=False,eligible_for_tool_goal_completion=False,automatic_promotions=0,repository_writes=0,tool_goal_mutations=0)),file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
