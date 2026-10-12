from pathlib import Path
import ast,datetime,hashlib,json,os,signal,subprocess,time
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,d):
 p=OUT/name
 assert not p.exists(),name
 p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')

def run(name,argv,timeout=45):
 start=datetime.datetime.now(datetime.timezone.utc).isoformat(); t=time.monotonic()
 p=subprocess.Popen(argv,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
 stopped=False
 try:stdout,stderr=p.communicate(timeout=timeout)
 except subprocess.TimeoutExpired:
  stopped=True;os.killpg(p.pid,signal.SIGKILL);stdout,stderr=p.communicate()
 for ext,data in [('stdout',stdout),('stderr',stderr)]:
  dest=OUT/(name+'.'+ext);assert not dest.exists();dest.write_bytes(data)
 d={'schema':'ActualCommandReceipt-v1','argv':argv,'cwd':'.','started_at_utc':start,'elapsed_seconds':time.monotonic()-t,'timeout_seconds':timeout,'exit_code':p.returncode,'resource_stop':stopped,'stdout':{'path':str((OUT/(name+'.stdout')).relative_to(ROOT)),'sha256':sha(OUT/(name+'.stdout'))},'stderr':{'path':str((OUT/(name+'.stderr')).relative_to(ROOT)),'sha256':sha(OUT/(name+'.stderr'))},'no_path_claim':False}
 save(name+'.receipt.json',d)
 print(json.dumps({'run':name,'exit_code':p.returncode,'resource_stop':stopped,'elapsed_seconds':round(d['elapsed_seconds'],3)}),flush=True)
 return d

if __name__=='__main__':
 questions=json.loads((OUT/'questions-v1.json').read_bytes())
 # Pin static repository Python imports before any search; imported modules may be a superset.
 config=json.loads((ROOT/'search-current.json').read_bytes())
 todo=[ROOT/'apoly/current_atlas_search_389.py',ROOT/'apoly/theory368_search.py',ROOT/'apoly/reviewed_frontier_qualified.py',ROOT/'apoly'/f"{config['backend']}.py"]
 seen=set(); edges=[]
 while todo:
  p=todo.pop()
  if p in seen or not p.exists():continue
  seen.add(p)
  for n in ast.walk(ast.parse(p.read_bytes())):
   names=[]
   if isinstance(n,ast.Import):names=[a.name for a in n.names]
   elif isinstance(n,ast.ImportFrom) and n.module:names=[n.module]
   for name in names:
    q=ROOT/'apoly'/(name.replace('.','/')+'.py')
    if q.is_file():edges.append({'from':str(p.relative_to(ROOT)),'to':str(q.relative_to(ROOT))});todo.append(q)
 save('execution-pins-v1.json',{'schema':'ExecutionPins-v1','before_actual_search':True,'method':'Static local Python import closure plus existing input-pins direct config references; dynamic reference closure not claimed. Search output carries runtime configuration/data pins.','files':[{'path':str(p.relative_to(ROOT)),'sha256':sha(p)} for p in sorted(seen)]+[{'path':str(Path(__file__).resolve().relative_to(ROOT)),'sha256':sha(Path(__file__))}],'recursive_import_edges':edges,'questions_sha256':sha(OUT/'questions-v1.json')})
 base=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py']
 for c in questions['clients']:
  name=c['client_id']
  run(name+'-ordinary',base+['query',c['ordinary_query'],'--reviewed-only','--limit','3'])
  run(name+'-sort',base+['grammar','--output-sort',c['target_sort_declaration'],'--limit','3'])
