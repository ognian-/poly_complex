#!/usr/bin/env python3
"""Read-only goal evidence audit; writes only this advisory directory."""
import json, hashlib, subprocess, gzip
from pathlib import Path
ROOT=Path.cwd(); OUT=ROOT/'campaign-code/theory375/review-chain'
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p):
 p=ROOT/p; b=p.read_bytes(); return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
 b=(ROOT/p).read_bytes(); return {'path':p,'bytes':len(b),'sha256':sha(b)}
def git(*args): return subprocess.check_output(['git',*args],cwd=ROOT)
def refs(d):
 if isinstance(d,dict):
  if isinstance(d.get('path'),str) and isinstance(d.get('sha256'),str): yield d
  for v in d.values(): yield from refs(v)
 elif isinstance(d,list):
  for v in d: yield from refs(v)
seen={}; errors=[]; campaigns=[]
current_ledger=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes().splitlines(keepends=True)
for n in (372,373,374):
 baseline=read(f'theory{n}-baseline.json'); validation=read(f'theory{n}-validation-v1.json'); closure=read(f'theory{n}-closure-v1.json'); clean=read(f'campaign-code/theory{n}/actual-clean-closure-v1.json')
 manifests=[f'theory{n}-baseline.json',f'theory{n}-validation-v1.json',f'theory{n}-closure-v1.json',f'campaign-code/theory{n}/actual-clean-closure-v1.json',f'halo-deltas/theory{n}/manifest.json',validation['source_context']['path'],validation['trajectory']['path']]
 checked=[]
 for source in manifests:
  for r in refs(read(source)):
   p=r['path']
   if p.startswith('/') or not (ROOT/p).exists():
    errors.append({'campaign':n,'source':source,'reference':r,'failure':'missing or external direct goal-facing reference'}); continue
   actual=seen.setdefault(p,pin(p))
   prefix_mode=p=='discovery-frontier/commitments-v1.jsonl' and source==f'theory{n}-baseline.json'
   if prefix_mode:
    b=git('show',f"{baseline['repository_commit']}:{p}"); actual={'path':p,'bytes':len(b),'sha256':sha(b),'version':baseline['repository_commit']}
   ok=actual['sha256']==r['sha256'] and ('bytes' not in r or actual['bytes']==r['bytes'])
   checked.append({'source':source,'reference':r,'match':ok,'comparison':'historical immutable ledger prefix' if prefix_mode else 'current immutable artifact'})
   if not ok:errors.append({'campaign':n,'source':source,'reference':r,'actual':actual,'failure':'pin mismatch'})
 synthesis=clean['synthesis_commit']; committed_synthesis=git('show',f'{synthesis}:theory{n}-synthesis-v1.md')
 assert committed_synthesis==(ROOT/f'theory{n}-synthesis-v1.md').read_bytes()
 clean_checkpoint=git('log','--format=%H','-1','--',f'campaign-code/theory{n}/actual-clean-closure-v1.json').decode().strip()
 nextbase=read(f'theory{n+1}-baseline.json')['repository_commit']; assert clean_checkpoint==nextbase
 assert subprocess.run(['git','merge-base','--is-ancestor',synthesis,clean_checkpoint],cwd=ROOT).returncode==0
 assert subprocess.run(['git','merge-base','--is-ancestor',clean_checkpoint,'HEAD'],cwd=ROOT).returncode==0
 historical_ledger=git('show',f"{baseline['repository_commit']}:discovery-frontier/commitments-v1.jsonl")
 baseline_prefix=baseline['ledger_prefix']; assert len(historical_ledger)==baseline_prefix['bytes'] and sha(historical_ledger)==baseline_prefix['sha256']
 assert b''.join(current_ledger[:baseline['opening_event_count']])==historical_ledger
 opening_scope=baseline.get('complete_inherited_scope'); before=read(opening_scope['path']); successor_pin=clean.get('complete_successor',clean.get('successor')); after=read(successor_pin['path']); bp={q['commitment_id']:q for q in before['questions']}; ap={q['commitment_id']:q for q in after['questions']}; assert set(bp)==set(ap) and len(bp)==63
 unchanged=0; prefix=0; changed=[]
 for cid,b in bp.items():
  a=ap[cid]
  for k,v in b.items():
   if a.get(k)==v: unchanged+=1
   elif isinstance(v,list) and isinstance(a.get(k),list) and a[k][:len(v)]==v: prefix+=1
   else: changed.append({'commitment_id':cid,'field':k,'old_sha256':sha(json.dumps(v,sort_keys=True).encode()),'new_sha256':sha(json.dumps(a.get(k),sort_keys=True).encode())})
  for k in ('question','completion_test','next_action','original_registered_next_action'):
   assert a.get(k)==b.get(k),(n,cid,k)
  assert a['status']==b['status'] and a['status'] in ('pending','partial','blocked')
 assert not changed,(n,changed[:5])
 coverage=read(validation['full_coverage']['path']); rows=coverage['rows']; unique={(r['commitment_id'],r['facet_id']) for r in rows}; assert len(unique)==len(rows)==validation['opening_bindings']
 ov=read(validation['conservation'][0]['path'] if isinstance(validation['conservation'],list) else validation['conservation']['path']); assert ov['ledger_prefix_preserved'] and ov['all_context_prefixes_preserved']
 assert validation['automatic_promotions']==0 and validation['native_rules']==427 and validation['native_interfaces']==439 and validation['new_native_ports']==0 and validation['hard_gates_open']==15
 traj=read(f'campaign-code/theory{n}/integral-history/trajectory-evaluation-v1.json')
 halo=read(f'halo-deltas/theory{n}/manifest.json');assert len(halo['clients'])==4 and halo['hard_gates_closed']==0
 phases=validation['semantic_phase_commits']; order=phases+[synthesis,clean_checkpoint]
 for a,b in zip(order,order[1:]): assert subprocess.run(['git','merge-base','--is-ancestor',a,b],cwd=ROOT).returncode==0
 recipes=(f'campaign-code/theory{n}/review-publication/'+('documented-recipes-v1.json' if n==372 else 'current-cli-recipes-v2.json' if n==373 else 'manual-runtime-receipt-v1.json'))
 campaigns.append({'campaign':n,'validation':pin(f'theory{n}-validation-v1.json'),'synthesis':pin(f'theory{n}-synthesis-v1.md'),'clean_receipt':pin(f'campaign-code/theory{n}/actual-clean-closure-v1.json'),'actual_clean_checkpoint':clean_checkpoint,'synthesis_commit':synthesis,'next_baseline_commit':nextbase,'ordered_semantic_commits':order,'direct_goal_facing_pin_checks':checked,'parent_field_conservation':{'parents':len(bp),'unchanged_fields':unchanged,'append_only_list_fields':prefix,'changed_fields':changed},'unique_actual_coverage_pairs':len(unique),'manual_execution_evidence':pin(recipes),'trajectory_evaluation':pin(f'campaign-code/theory{n}/integral-history/trajectory-evaluation-v1.json'),'whole_scope_counts':{k:validation[k] for k in ('opening_facets','opening_bindings','opening_contexts','successor_facets','successor_bindings','successor_contexts')},'new_scoped':validation['scoped_records'],'new_pending':validation['pending_new'],'hard_gates_open':15,'native_rules':427,'native_interfaces':439,'automatic_promotions':0})
report={'schema':'Theory372To374IndependentCommittedChainAudit-v2','advisory_only':True,'root_adjudicated':False,'status':'PASS' if not errors else 'FAIL','method':'Inspect committed goal-facing artifacts, exact pins, actual coverage pairs, every inherited parent field, original completion tests and Git ancestry. No mathematical old checks replayed. Historical cleanliness is a recorded actual observation, not reconstructible from Git alone.','goal_snapshot':pin('theory372-375-goal-v1.json'),'campaigns':campaigns,'distinct_direct_pins_checked':len(seen),'errors':errors,'goal_completion_authorized':False,'pending_for_four_campaign_goal':['Theory375 final root admission and validation','Theory375 complete successor and original-context conservation','Theory375 synthesis/semantic commits and actual clean checkpoint','Four-campaign chain synthesis and final clean Git observation']}
(OUT/'committed-predecessor-chain-audit-v2.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':report['status'],'campaigns':len(campaigns),'direct_pins':len(seen),'errors':len(errors),'parent_fields':[(r['campaign'],r['parent_field_conservation']) for r in campaigns]},indent=2))
