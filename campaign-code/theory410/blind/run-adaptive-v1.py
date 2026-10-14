from pathlib import Path
import json,hashlib,subprocess,time,datetime,concurrent.futures
ROOT=Path.cwd();OUT=ROOT/'campaign-code/theory410/blind'
def stamp():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write(name,obj):
 with (OUT/name).open('x') as f:json.dump(obj,f,sort_keys=True,indent=2);f.write('\n')
def pin(path):
 b=(ROOT/path).read_bytes();return {'path':path,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
qs=[('classical-hodge-current','t409-inverse-conic-integral-product-equations'),('classical-hodge-period-current','t409-original-integral-polarized-cup-comparison'),('categorical-kahler-current','t409-geometry-20'),('discrete-lie-current','t409-integral-history-25'),('condensed-perfectoid-current','t409-analytic-27-solid-witt-pro-system-completed-tensor-defect'),('orthogonal-surprise-current','t409-geometry-50')]
base=json.load(open('campaign-code/theory409/root/marking/changed-signed-full-request-v1.json'))
target=json.load(open('campaign-code/theory409/root/marking/retained-target0-F1-request-v1.json'))
request={**base,'integral134_coordinates':[3*x-2*y for x,y in zip(target['integral134_coordinates'],base['integral134_coordinates'])]}
write('changed-composite-hodge-request-v1.json',request)
write('wrong-marking-hodge-request-v1.json',{**request,'source_marking':'Theory408-actual-integral-Kunneth134-wrong'})
wrongints=json.loads(json.dumps(request));wrongints['integral134_coordinates'][0]=True;write('boolean-coordinate-hodge-request-v1.json',wrongints)
cfg='campaign-code/theory410/blind/baseline-search-current.json';jobs=[]
for name,q in qs:jobs.append({'id':name,'kind':'adaptive-exact-current-reviewed','query':q,'command':['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config',cfg,'query',q,'--reviewed-only','--limit','1']})
for name in ['changed-composite','wrong-marking','boolean-coordinate']:
 jobs.append({'id':name+'-service','kind':'separately-callable-checker','service':'t409-full-integral-hodge40-cycle-equations','input':pin('campaign-code/theory410/blind/'+name+'-hodge-request-v1.json'),'command':['python3','-B','apoly/checked_source_service_qualified.py','--config',cfg,'execute','t409-full-integral-hodge40-cycle-equations','--input','campaign-code/theory410/blind/'+name+'-hodge-request-v1.json']})
write('adaptive-suite-v1.json',{'schema':'Theory410BlindAdaptiveSuite-v1','frozen_utc':stamp(),'reason':'Broad top4 misses current receiver records in four standing-client queries. Baseline manual explicitly identifies current full integral Hodge service and distinguishes historical index-four domain. Current addresses use matching baseline record families; this is adaptive retrieval, not independent held-out evaluation.','jobs':jobs,'changed_input_construction':'3 times retained target0-F1 minus 2 times signed baseline full request; exact integral linear combination on same marking.','input_sources':[pin('campaign-code/theory409/root/marking/changed-signed-full-request-v1.json'),pin('campaign-code/theory409/root/marking/retained-target0-F1-request-v1.json')],'checker_proposal':'The current fixed-marking constructor should construct the signed integral combination. Wrong marking and bool-as-integer should reject. These probes do not test general algebraicity, family transport or native composition.','native_executions':0,'automatic_promotions':0})
write('adaptive-seal-v1.json',{'frozen_utc':stamp(),'pins':[pin('campaign-code/theory410/blind/'+n) for n in ['adaptive-suite-v1.json','run-adaptive-v1.py','changed-composite-hodge-request-v1.json','wrong-marking-hodge-request-v1.json','boolean-coordinate-hodge-request-v1.json']]})
def run(j):
 t=time.monotonic();start=stamp();p=subprocess.run(j['command'],text=True,capture_output=True,timeout=90)
 for suffix,b in [('stdout.json',p.stdout),('stderr.txt',p.stderr)]:
  with (OUT/(j['id']+'.'+suffix)).open('x') as f:f.write(b)
 return {'id':j['id'],'started_utc':start,'elapsed_seconds':round(time.monotonic()-t,3),'command':j['command'],'exit_code':p.returncode,'stdout':pin('campaign-code/theory410/blind/'+j['id']+'.stdout.json'),'stderr':pin('campaign-code/theory410/blind/'+j['id']+'.stderr.txt')}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:receipts=list(pool.map(run,jobs))
write('adaptive-execution-v1.json',{'created_utc':stamp(),'executions':receipts,'automatic_promotions':0})
for r in receipts:print(r['id'],r['exit_code'])
