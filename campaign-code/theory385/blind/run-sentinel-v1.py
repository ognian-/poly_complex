#!/usr/bin/env python3
import concurrent.futures,datetime,hashlib,json,pathlib,subprocess,time
ROOT=pathlib.Path(__file__).resolve().parents[3]
OUT=ROOT/'campaign-code/theory385/blind'
def pin(p):
 p=pathlib.Path(p);raw=(ROOT/p).read_bytes();return {'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
def save(name,x):
 (OUT/name).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def stamp():return datetime.datetime.now(datetime.timezone.utc).isoformat()
config=json.load(open(ROOT/'search-current.json')); baseline=json.load(open(ROOT/'theory385-baseline.json'))
paths=['theory385-baseline.json','AGENTS.md','benchmark-halo-protocol.md','search-manual.md','search-current.json','theory384-search-current-v1.json','theory384-search-manual-v1.md','apoly/current_atlas_search.py','apoly/reviewed_frontier_search.py','apoly/theory368_search.py','campaign-code/theory361/run-python.sh','benchmark-clients/manifest-v31.json','halo-deltas/theory384/manifest.json']
paths += [f'benchmark-clients/{c}-v31.json' for c in ['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']]
paths += list(config['data'].values())
paths += [config[k]['path'] for k in ['current_written_atlas','current_written_grammar','current_written_coordinates']]
paths += [config['reviewed_frontier']['manifest']['path'],config['checked_source_services']['manifest']['path']]
pins=[pin(p) for p in paths]
for k in ['current_search','current_manual','current_policy','written_atlas','written_grammar','coordinates','checked_services']:
 assert pin(baseline[k]['path'])==baseline[k], k
save('input-pins-v1.json',{'schema':'Theory385BlindInputPins-v1','created_utc':stamp(),'repository_commit':baseline['repository_commit'],'baseline_selected_pins_verified':True,'pins':pins,'automatic_promotions':0})
for p in ['search-current.json','search-manual.md','benchmark-clients/manifest-v31.json']:
 (OUT/'frozen'/pathlib.Path(p).name).write_bytes((ROOT/p).read_bytes())
questions=json.load(open(OUT/'prospective-questions-v1.json'))
def query(q):
 argv=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','--config','theory384-search-current-v1.json','query',q['query'],'--reviewed-only','--limit',str(questions['query_limit'])]
 start=stamp();t=time.monotonic();r=subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=120)
 name=f"queries/{q['client']}-output-v1.json";err=f"queries/{q['client']}-stderr-v1.txt"
 (OUT/name).write_bytes(r.stdout);(OUT/err).write_bytes(r.stderr)
 return {'client':q['client'],'question':q['question'],'query':q['query'],'argv':argv,'started_utc':start,'finished_utc':stamp(),'elapsed_seconds':time.monotonic()-t,'exit_code':r.returncode,'stdout':pin(OUT.relative_to(ROOT)/name),'stderr':pin(OUT.relative_to(ROOT)/err)}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:results=list(pool.map(query,questions['queries']))
assert all(pin(p['path'])==p for p in pins)
save('actual-queries-v1.json',{'schema':'Theory385BlindActualQueries-v1','prospective_questions':pin(OUT.relative_to(ROOT)/'prospective-questions-v1.json'),'inputs':pin(OUT.relative_to(ROOT)/'input-pins-v1.json'),'input_pins_stable_after_queries':True,'queries':results,'automatic_promotions':0})
for q in results:
 x=json.load(open(ROOT/q['stdout']['path']));r=x['result']['reviewed_frontier'];print(json.dumps({'client':q['client'],'exit':q['exit_code'],'elapsed_seconds':q['elapsed_seconds'],'eligible':r['eligible_records'],'matches':[m['id'] for m in r['matches']],'native_checker_calls':r['native_checker_calls']}))
