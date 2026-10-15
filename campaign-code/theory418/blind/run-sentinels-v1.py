from pathlib import Path
import concurrent.futures, datetime, hashlib, json, os, shlex, subprocess, time
ROOT=Path('/home/ogi-agent/github/poly_complex')
OUT=ROOT/'campaign-code/theory418/blind'
CLIENTS=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']
QUESTIONS=[
 ('Which published reviewed rows address coefficient-correct Chow passage and global algebraic cycle realization, and do any establish the complete same-object benchmark receiver?', 'Chow cycle class comparison'),
 ('Which published reviewed rows address off-diagonal response and native categorical geometry while retaining same-carrier and nonlinear-naturalness guards?', 'off diagonal response categorical'),
 ('Which published reviewed rows address equivariant chain comparison and building globalization without dropping stabilizers, measurability or rigidity hypotheses?', 'equivariant chain building boundary'),
 ('Which published reviewed rows address finite-free comparison, solid coefficient transport and tensor-limit exchange under a named perfectoid receiver?', 'finite free solid tensor limit perfectoid')]
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def pin(p):
 p=Path(p); b=p.read_bytes()
 try:n=str(p.relative_to(ROOT))
 except ValueError:n=str(p)
 return {'path':n,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2,sort_keys=True);f.write('\n')
def freeze():
 paths=['AGENTS.md','benchmark-halo-protocol.md','search-current.json','search-manual.md','theory417-search-current-v1.json','theory417-search-manual-v1.md','benchmark-clients/manifest-v31.json','apoly/policy_bound_search_417.py','apoly/current_atlas_search_417.py','campaign-code/theory418/root/baseline-observation-v1.json','atlas-deltas/theory417/atlas/manifest.json','atlas-deltas/theory417/grammar-manifest.json','theory417-coordinate-delta.json','atlas-deltas/theory368/atlas/manifest.json','atlas-deltas/theory368/grammar-manifest.json']
 paths += ['benchmark-clients/'+c+'-v31.json' for c in CLIENTS]
 pins=[]
 for n in paths:
  p=ROOT/n; pins.append(pin(p))
  if n in ['search-current.json','search-manual.md','theory417-search-current-v1.json','theory417-search-manual-v1.md'] or n.startswith('benchmark-clients/'):
   target=OUT/'snapshots'/n.replace('/','__')
   with target.open('xb') as f:f.write(p.read_bytes())
 view=ROOT.parent/'poly_complex-theory417-search-view/.policy-search-view.json'
 pins.append(pin(view))
 rows=[]
 for c,(q,query) in zip(CLIENTS,QUESTIONS):
  spec=json.loads((ROOT/'benchmark-clients'/f'{c}-v31.json').read_text())
  command=['python3','-B','apoly/policy_bound_search_417.py','run','--directory','../poly_complex-theory417-search-view','--','query',query,'--reviewed-only','--limit','3']
  rows.append({'client_id':c,'question_id':'t418-blind-'+c,'prospective_question':q,'hypothesis':'Published reviewed visibility may expose a scoped result; native benchmark discharge requires a separate same-receiver certificate.', 'query':query,'argv':command,'shell_command':shlex.join(command),'limit':3,'client_spec':pin(ROOT/'benchmark-clients'/f'{c}-v31.json'),'obligations':spec['hard_obligations'],'guards':spec['type_guards'],'hostile_controls':spec['hostile_controls'],'forbidden_relaxations':spec['forbidden_relaxations'],'normalized_residuals':spec['normalized_residuals'],'falsifier':'A returned fully typed same-receiver construction plus named discharge certificate would refute the unchanged-open assessment; lexical similarity alone cannot.'})
 ledger={'schema':'Theory418BlindProspectiveLedger-v1','baseline_commit':'29ea7331d07a737bbf9f784f8464263b10a11704','frozen_utc':utc(),'automatic_promotions':0,'corpus_reads':0,'query_probe_budget_max':8,'planned_query_count':4,'search_mode':'reviewed-only lexical retrieval, limit3 per client; no execution or native reachability proof','query_outputs_seen_at_freeze':0,'pins':pins,'rows':rows,'blindness':{'current_campaign_scope_read':False,'current_goal_opening_read':False,'successor_recommendations_read':False,'corpus_sources_read':False,'baseline_observation_read':True,'published_predecessor_manual_read':True,'incidental_published_manual_corpus_command_examples_seen':True,'manual_corpus_commands_executed':0},'bounds':'This is current reviewed visibility only. No top-k miss is a global absence claim. No frontier conclusions or literature suggestions are supplied.'}
 write(OUT/'prospective-ledger-v1.json',ledger)
 write(OUT/'prospective-seal-v1.json',{'schema':'Theory418BlindProspectiveSeal-v1','sealed_utc':utc(),'ledger':pin(OUT/'prospective-ledger-v1.json'),'automatic_promotions':0,'query_outputs_seen':0})
 print(json.dumps({'stage':'prospective-frozen','ledger':pin(OUT/'prospective-ledger-v1.json')}),flush=True)
 return ledger
def run(row):
 started=utc(); t=time.monotonic(); c=row['client_id']
 try:
  r=subprocess.run(row['argv'],cwd=ROOT,capture_output=True,timeout=180,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
  stdout,stderr,code=r.stdout,r.stderr,r.returncode
 except subprocess.TimeoutExpired as e:
  stdout,stderr,code=e.stdout or b'',e.stderr or b'',124
 stdout_path=OUT/'runs'/f'{c}.stdout.json'; stderr_path=OUT/'runs'/f'{c}.stderr.txt'
 with stdout_path.open('xb') as f:f.write(stdout)
 with stderr_path.open('xb') as f:f.write(stderr)
 receipt={'schema':'Theory418BlindQueryExecution-v1','question_id':row['question_id'],'client_id':c,'argv':row['argv'],'shell_command':row['shell_command'],'cwd':str(ROOT),'started_utc':started,'finished_utc':utc(),'duration_seconds':round(time.monotonic()-t,3),'returncode':code,'stdout':pin(stdout_path),'stderr':pin(stderr_path),'prospective_ledger':pin(OUT/'prospective-ledger-v1.json'),'automatic_promotions':0}
 write(OUT/'runs'/f'{c}.receipt.json',receipt)
 print(json.dumps({'stage':'query-finished','client_id':c,'returncode':code,'duration_seconds':receipt['duration_seconds'],'stdout_bytes':len(stdout),'stderr_bytes':len(stderr)}),flush=True)
 return receipt
if __name__=='__main__':
 ledger=freeze()
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
  receipts=list(ex.map(run,ledger['rows']))
 write(OUT/'execution-index-v1.json',{'schema':'Theory418BlindExecutionIndex-v1','actual_query_probe_invocations':len(receipts),'query_probe_budget_max':8,'automatic_promotions':0,'corpus_reads':0,'receipts':receipts})
