#!/usr/bin/env python3
"""New Theory376 blind questions, frozen before bounded current CLI probes."""
import concurrent.futures, hashlib, json, pathlib, subprocess, time
from datetime import datetime, timezone
R=pathlib.Path(__file__).resolve().parents[3]
O=pathlib.Path(__file__).resolve().parent
BASE='0aaa59e885b83b812ab45ec901e9e44bdf51937e'
def utc(): return datetime.now(timezone.utc).isoformat()
def pin(p):
 p=str(p); b=(R/p).read_bytes(); return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def save(p,d):
 p=O/p
 with p.open('x') as f: json.dump(d,f,sort_keys=True,indent=2); f.write('\n')
cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','--config','theory375-search-current-v1.json']
questions={
'classical-hodge': 'proper rational Chow correspondences cycle class filtered comparison same smooth projective variety full Hodge span',
'categorical-kahler': 'off diagonal full response natural nonlinear moment identity geometric arrow same categorical carrier',
'discrete-lie': 'lattice equivariant incidence boundary measurability apartment overlap opposition global rigidity stabilizers',
'condensed-perfectoid': 'finite free comparison solid coefficients completed tensor infinite limit effective descent perfectoid tower',
}
sourcepaths=['AGENTS.md','benchmark-halo-protocol.md','search-manual.md','search-current.json','theory375-search-current-v1.json','theory375-search-manual-v1.md','theory368-search-manual-v3.md','benchmark-clients/manifest.json','benchmark-clients/manifest-v31.json','atlas-deltas/theory375/atlas/manifest.json','atlas-deltas/theory375/grammar-manifest.json','atlas-deltas/theory375/reviewed-frontier-manifest-v1.json','theory375-coordinate-delta.json','apoly/current_atlas_search.py','apoly/reviewed_frontier_search.py','apoly/theory368_search.py','campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh']
manifest=json.loads((R/'benchmark-clients/manifest.json').read_text())
specs=[]; probes=[]
save('given-empty-v1.json',[])
for c in manifest['clients']:
 d=json.loads((R/c['path']).read_text()); sourcepaths.append(c['path']); specs.append(d)
 probes.append({'id':c['client_id']+'--written','client_id':c['client_id'],'mode':'reviewed-only','question':questions[c['client_id']], 'hypothesis':'The pinned reviewed atlas may expose a producer or a strict residual reduction for one of the literal hard obligations.', 'falsifier':'Returned records lack a literal guarded output for the original target, or retain a missing receiver operand.', 'argv':cmd+['query',questions[c['client_id']],'--reviewed-only','--limit','4']})
 for h in d['hard_obligations']:
  probes.append({'id':c['client_id']+'--'+h['expected_type'],'client_id':c['client_id'],'mode':'native-interface-catalogue-no-inputs','question':'Does the installed native interface registry declare a producer of '+h['expected_type']+' with binding from supplied literal operands?', 'obligation':h,'argv':cmd+['interfaces','--output-sort',h['expected_type'],'--given',str((O/'given-empty-v1.json').relative_to(R)),'--limit','16']})
probes.append({'id':'current-info','mode':'current-version','argv':cmd+['info']})
for p in probes: (O/p['id']).mkdir()
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(); assert head==BASE,head
pins=[pin(p) for p in sourcepaths]
save('question-manifest-v1.json',{'schema':'Theory376BlindQuestions-v1','frozen_utc':utc(),'baseline_commit':head,'blind_exposure':'Only current operational docs/code, baseline and standing client specifications; prior blind Python read solely as engineering reference. No Theory376 scope or campaign conclusions, successor planning or corpus.', 'source_pins':pins,'clients':[{k:d[k] for k in ['client_id','spec_version','digest','hard_obligations','normalized_residuals','type_guards','forbidden_relaxations','hostile_controls','initial_interfaces','target_interface']} for d in specs],'probes':probes,'bounds':{'reviewed_queries':4,'reviewed_display_limit':4,'native_interface_queries':15,'native_display_limit':16,'native_given':[],'catalogue':False,'native_execution_requested':False,'native_checker_budget':0,'timeout_seconds_per_cli':180,'concurrent_subprocesses':4},'nonclaims':['No path search or native construction is requested: empty literal input set permits only interface visibility.', 'Reviewed records are not native executors.', 'No universal nonexistence or hard-gate discharge follows from retrieval.'],'automatic_promotions':0})
def run(p):
 start=utc(); t=time.monotonic()
 try:
  r=subprocess.run(p['argv'],cwd=R,capture_output=True,timeout=180); code=r.returncode; out=r.stdout; err=r.stderr
 except subprocess.TimeoutExpired as e: code=124; out=e.stdout or b''; err=e.stderr or b''
 (O/p['id']/'stdout.json').write_bytes(out); (O/p['id']/'stderr.txt').write_bytes(err)
 receipt={'id':p['id'],'start_utc':start,'end_utc':utc(),'elapsed_seconds':time.monotonic()-t,'returncode':code,'argv':p['argv'],'stdout':pin(str((O/p['id']/'stdout.json').relative_to(R))),'stderr':pin(str((O/p['id']/'stderr.txt').relative_to(R)))}
 save(p['id']+'/receipt-v1.json',receipt)
 return receipt
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: runs=list(pool.map(run,probes))
after=[pin(p) for p in sourcepaths]
save('execution-manifest-v1.json',{'schema':'Theory376BlindActualExecution-v1','completed_utc':utc(),'question_pin':pin(str((O/'question-manifest-v1.json').relative_to(R))),'runs':runs,'pins_after':after,'pins_unchanged':pins==after,'automatic_promotions':0})
print(json.dumps({'runs':len(runs),'exit_codes':[r['returncode'] for r in runs],'pins_unchanged':pins==after}))
