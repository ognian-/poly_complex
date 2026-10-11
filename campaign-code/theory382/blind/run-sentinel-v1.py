from pathlib import Path
import json,subprocess,concurrent.futures,hashlib
ROOT=Path('/home/ogi-agent/github/poly_complex');OUT=Path('/tmp/theory382-blind')
questions=json.loads((OUT/'questions-before-proposals-v1.json').read_text())['questions']
def run(q):
 cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','--config','theory381-search-current-v1.json','query',q['question'],'--reviewed-only','--limit','6']
 p=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=90)
 name=q['id'].lower();(OUT/(name+'-stdout.json')).write_text(p.stdout);(OUT/(name+'-stderr.txt')).write_text(p.stderr)
 return {'question_id':q['id'],'client':q['client'],'argv':cmd,'exit_code':p.returncode,'stdout':name+'-stdout.json','stderr':name+'-stderr.txt'}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: runs=list(pool.map(run,questions))
cmd=['python3','apoly/checked_source_service.py','--config','theory381-search-current-v1.json','list'];p=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=90)
(OUT/'service-discovery-v1.json').write_text(p.stdout);(OUT/'service-discovery-stderr.txt').write_text(p.stderr)
runs.append({'probe':'service-inventory','argv':cmd,'exit_code':p.returncode,'stdout':'service-discovery-v1.json','stderr':'service-discovery-stderr.txt'})
(OUT/'execution-receipt-v1.json').write_text(json.dumps({'schema':'Theory382BlindExecutionReceipt-v1','runs':runs,'automatic_promotions':0,'native_selectors_replayed':False,'checked_services_executed':False},indent=2,sort_keys=True)+'\n')
print(json.dumps(runs,indent=2))
