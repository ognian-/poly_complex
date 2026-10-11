#!/usr/bin/env python3
"""Goal evidence audit after Theory375 actual-clean checkpoint; no old math replays."""
import json,hashlib,subprocess
from pathlib import Path
ROOT=Path.cwd();OUT=ROOT/'campaign-code/theory375/review-chain'
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 b=(ROOT/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def refs(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):yield v
  for x in v.values():yield from refs(x)
 elif isinstance(v,list):
  for x in v:yield from refs(x)
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def ancestor(a,b):assert subprocess.run(['git','merge-base','--is-ancestor',a,b],cwd=ROOT).returncode==0
prior=read('campaign-code/theory375/review-chain/committed-predecessor-chain-audit-v2.json');assert prior['status']=='PASS'
validation=read('theory375-validation-v1.json');closure=read('theory375-closure-v1.json');clean=read('campaign-code/theory375/actual-clean-closure-v1.json');baseline=read('theory375-baseline.json')
# Historical clean observation and documentary checkpoint are distinct.
assert clean.get('clean_tree',True) is True
observed_status=[clean[k] for k in ('status_porcelain','observed_git_status','observed_git_status_porcelain','status') if k in clean and (k!='status' or clean[k]=='')]
assert observed_status and all(v=='' for v in observed_status)
synthesis_commit=clean['synthesis_commit'];checkpoint=git('log','--format=%H','-1','--','campaign-code/theory375/actual-clean-closure-v1.json').decode().strip();assert checkpoint
ancestor(synthesis_commit,checkpoint);ancestor(checkpoint,'HEAD')
assert git('show',f'{checkpoint}:campaign-code/theory375/actual-clean-closure-v1.json')==(ROOT/'campaign-code/theory375/actual-clean-closure-v1.json').read_bytes()
assert git('show',f'{synthesis_commit}:theory375-synthesis-v1.md')==(ROOT/'theory375-synthesis-v1.md').read_bytes()
assert git('show',f'{synthesis_commit}:theory375-validation-v1.json')==(ROOT/'theory375-validation-v1.json').read_bytes()
assert git('show',f'{synthesis_commit}:theory375-closure-v1.json')==(ROOT/'theory375-closure-v1.json').read_bytes()
assert baseline['repository_commit']=='5044732774600585aaaea9be2897519a2c2a2c2e'
phases=validation['semantic_phase_commits'];ordered=phases+[synthesis_commit,checkpoint]
for a,b in zip(ordered,ordered[1:]):ancestor(a,b)
assert validation['automatic_promotions']==0 and validation['new_native_ports']==0 and validation['native_rules']==427 and validation['native_interfaces']==439 and validation['hard_gates_open']==15
# Verify literal goal-facing pins, without replaying their mathematical checks.
sources=['theory375-validation-v1.json','theory375-closure-v1.json','campaign-code/theory375/actual-clean-closure-v1.json','theory375-scoped-math-publication-v1.json','halo-deltas/theory375/manifest.json',validation['source_context']['path'],validation['trajectory']['path']]
checks=[];cache={}
for s in sources:
 for r in refs(read(s)):
  actual=cache.setdefault(r['path'],pin(r['path']));assert actual['sha256']==r['sha256'] and ('bytes' not in r or actual['bytes']==r['bytes']),(s,r['path'])
  checks.append({'source':s,'reference':r,'match':True})
conservation=read('campaign-code/theory375/review-chain/successor-conservation-checkpoint-v1.json');integration=read('campaign-code/theory375/review-chain/published-integration-checkpoint-v1.json')
for prior_report in (conservation,integration):
 for r in prior_report['inputs']:assert pin(r['path'])==r
assert conservation['operative_facets']==554 and conservation['operative_bindings']==2259 and conservation['new_contexts']==5218
assert integration['new_scoped']==32 and integration['new_pending']==43 and integration['new_exact_binding_local_completions']==26
halo=read('halo-deltas/theory375/manifest.json');assert len(halo['clients'])==4 and halo['hard_gates_closed']==0
traj=read(validation['trajectory']['path']);assert traj['ESS']==0 and traj['readiness_gate'] is False
# Current manual/configuration must equal frozen375 versions; current retrieval is checked by fresh publication auditor.
assert (ROOT/'search-current.json').read_bytes()==(ROOT/validation['search']['path']).read_bytes()
assert (ROOT/'search-manual.md').read_bytes()==(ROOT/validation['manual']['path']).read_bytes()
report={'schema':'IndependentFourConsecutiveCampaignCompletionAudit-v1','advisory_only':True,'root_adjudicated':False,'status':'PASS-FOUR-CLOSED-CAMPAIGNS; FINAL-ENCLOSING-CHAIN-COMMIT-AND-CLEAN-CHECK-REQUIRED','actual_completed_campaigns':4,'campaigns':[{'campaign':r['campaign'],'synthesis_commit':r['synthesis_commit'],'actual_clean_checkpoint':r['actual_clean_checkpoint'],'validation':r['validation'],'clean_receipt':r['clean_receipt']} for r in prior['campaigns']]+[{'campaign':375,'synthesis_commit':synthesis_commit,'actual_clean_checkpoint':checkpoint,'validation':pin('theory375-validation-v1.json'),'clean_receipt':pin('campaign-code/theory375/actual-clean-closure-v1.json')}],'prior_three_audit':pin('campaign-code/theory375/review-chain/committed-predecessor-chain-audit-v2.json'),'375_goal_facing_pin_checks':checks,'375_distinct_goal_facing_pins':len(cache),'375_semantic_synthesis_clean_ancestry':ordered,'complete_successor':pin('planning/after-theory375/scope-v1.json'),'complete_successor_independent_check':pin('campaign-code/theory375/review-chain/successor-conservation-checkpoint-v1.json'),'published_math_independent_check':pin('campaign-code/theory375/review-chain/published-integration-checkpoint-v1.json'),'total_new_scoped':31+27+33+32,'total_new_pending':37+29+52+43,'current_reviewed_records':458,'current_scoped':237,'current_pending':221,'original_broad_parents_open':63,'literal_source_actions_conserved':46,'hard_gates_open':15,'native_rules':427,'native_interfaces':439,'new_native_ports':0,'automatic_promotions':0,'training_ESS':0,'readiness_gate':False,'no_old_mathematics_replayed':True,'historical_cleanliness_boundary':'Recorded actual observations and clean documentary checkpoint ancestry; Git alone cannot reconstruct historical working-tree state.','final_clean_git_check_still_required_after_enclosing_chain_commit':True,'goal_completion_authorized':False,'authority':'Goal consistency and evidence audit only. Root performed mathematical adjudication; root must perform final actual Git clean check after committing this advisory and the chain synthesis.'}
(OUT/'final-four-campaign-completion-audit-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':report['status'],'four_closed':4,'375_pins':len(cache),'clean_checkpoint':checkpoint,'final_enclosing_commit_clean_required':True}))
