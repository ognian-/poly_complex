#!/usr/bin/env python3
"""Bounded blind benchmark sentinel, written before probes; no corpus reads."""
import concurrent.futures, datetime, hashlib, json, os, subprocess, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
BASE='24bf27ac18db694a66bf528c7911f9c60059a505'
def stamp(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def dump(p,x): p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def pin(p):
 p=Path(p); b=(ROOT/p).read_bytes(); return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==BASE
cfg=json.loads((ROOT/'search-current.json').read_text())
registry=json.loads((ROOT/'benchmark-clients/manifest.json').read_text())
clients=[json.loads((ROOT/c['path']).read_text()) for c in registry['clients']]
paths=['AGENTS.md','benchmark-halo-protocol.md','search-current.json','search-manual.md','theory408-search-current-v2.json','benchmark-clients/manifest.json','benchmark-clients/manifest-v31.json','halo-deltas/theory408/manifest.json',cfg['entrypoint'],'apoly/theory368_search.py','campaign-code/theory361/run-python.sh',cfg['source_context_manifest'],cfg['data_dependency']['path'],cfg['runtime_revision']['path'],cfg['runtime_revision']['operational_contract']]
paths+=list(cfg['data'].values())+[c['path'] for c in registry['clients']]
paths +=[cfg[k]['path'] for k in ['current_written_atlas','current_written_grammar','current_written_coordinates']]
paths +=[cfg['reviewed_frontier'][k]['path'] for k in ['manifest','current_receiver_qualifications']]
paths +=[cfg['checked_source_services'][k]['path'] for k in ['manifest','admission','dispatcher']]
paths +=[cfg['native_composition_extension']['admission']['path']]
paths +=[p['path'] for p in cfg['reviewed_frontier']['operator_dependencies']]
for f in ['search-current.json','search-manual.md']:(OUT/('baseline-'+f)).write_bytes((ROOT/f).read_bytes())
dump(OUT/'client-specifications-v1.json',clients)
dump(OUT/'baseline-pins-v1.json',{'schema':'Theory409BlindBaselinePins-v1','frozen_at':stamp(),'baseline_commit':BASE,'files':[pin(p) for p in sorted(set(paths))],'source_visibility':'Baseline repository only. No corpus or primary-source text; no successor scope or Theory409 plans read.','automatic_promotions':0})
launcher=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','theory408-search-current-v2.json']
commands=[]
for c in clients:
 for o in c['hard_obligations']:
  commands.append({'id':o['id'].lower(),'client':c['client_id'],'kind':'exact-output-sort-declaration','expected_type':o['expected_type'],'argv':launcher+['grammar','--output-sort',o['expected_type'],'--limit','4']})
queries={
'classical-hodge':'primitive NS integral Hodge conic product',
'categorical-kahler':'same object off diagonal geometric response nonlinear',
'discrete-lie':'equivariant chain measurable boundary apartment globalization',
'condensed-perfectoid':'solid tensor limit Nygaard completion Galois',
'orthogonal-surprise':'Jones subfactor principal graph amenability'}
for c,q in queries.items():commands.append({'id':c+'-reviewed','client':c,'kind':'bounded-reviewed-query','question':q,'argv':launcher+['query',q,'--reviewed-only','--limit','4']})
suite={'schema':'Theory409BlindProspectiveSuite-v1','frozen_at':stamp(),'baseline_commit':BASE,'commands':commands,'bounds':{'grammar_limit':4,'reviewed_limit':4,'timeout_seconds':90,'max_parallel_commands':3,'native_checker_calls':0,'native_planning':False,'source_mirror_reads':0},'nonclaims':['Output declarations do not supply native producers.','A bounded query miss is not impossibility.','No whole target benchmark is closed by a scoped constructor.','This is a pre-frontier sentinel, not a conditioned reachability claim.'],'forbidden_reads':['next-campaign-after-theory408','planning/after-theory408','Theory409 campaign plans','corpus mirror and source suggestions'],'automatic_promotions':0}
dump(OUT/'prospective-suite-v1.json',suite)
dump(OUT/'prospective-seal-v1.json',{'sealed_at':stamp(),'pins':pin(OUT.relative_to(ROOT)/'baseline-pins-v1.json'),'suite':pin(OUT.relative_to(ROOT)/'prospective-suite-v1.json'),'runner':pin(Path(__file__).relative_to(ROOT))})
print('Prospective suite frozen',flush=True)
def run(c):
 started=stamp(); t=time.monotonic()
 try:
  p=subprocess.run(c['argv'],cwd=ROOT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),text=True,capture_output=True,timeout=90)
  stdout,stderr,code,status=p.stdout,p.stderr,p.returncode,'completed'
 except subprocess.TimeoutExpired as e:
  stdout=e.stdout or '';stderr=e.stderr or '';code=None;status='timeout'
  if isinstance(stdout,bytes):stdout=stdout.decode(errors='replace')
  if isinstance(stderr,bytes):stderr=stderr.decode(errors='replace')
 (OUT/(c['id']+'.stdout.json')).write_text(stdout)
 (OUT/(c['id']+'.stderr.txt')).write_text(stderr)
 r={'command':c,'started_at':started,'finished_at':stamp(),'wall_seconds':round(time.monotonic()-t,4),'returncode':code,'status':status,'stdout':pin(OUT.relative_to(ROOT)/(c['id']+'.stdout.json')),'stderr':pin(OUT.relative_to(ROOT)/(c['id']+'.stderr.txt'))}
 print(c['id'],code,status,flush=True);return r
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:results=list(ex.map(run,commands))
dump(OUT/'execution-v1.json',{'schema':'Theory409BlindExecution-v1','suite':pin(OUT.relative_to(ROOT)/'prospective-suite-v1.json'),'commands':results,'automatic_promotions':0})
print('Execution complete',flush=True)
