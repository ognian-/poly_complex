from pathlib import Path
import json,subprocess,datetime,hashlib,concurrent.futures
D=Path(__file__).parent
queries=['Theory294 Wplus Wminus 4h² signed marked reconstruction','Theory296 degree6 cyclic alpha phi0-[2] relative marked cycle','t416-root-marking-88','t416-geometry-33']
def run(q):
 cmd=['python','-B','apoly/policy_bound_search_416.py','run','--directory','../poly_complex-theory416-search-view','--','query',q,'--reviewed-only','--limit','4']
 p=subprocess.run(cmd,text=True,capture_output=True,env=__import__('os').environ|{'PYTHONDONTWRITEBYTECODE':'1'},timeout=180)
 try:out=json.loads(p.stdout)
 except ValueError:out=p.stdout
 return {'query':q,'argv':cmd,'returncode':p.returncode,'output':out,'stderr':p.stderr}
with concurrent.futures.ThreadPoolExecutor(max_workers=4)as e:rows=list(e.map(run,queries))
obj={'schema':'Theory417LiteralRetrievalProbe-v1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'proposal_sha256':hashlib.sha256((D/'proposal-freeze-v1.json').read_bytes()).hexdigest(),'rows':rows,'automatic_promotions':0,'retrieval_is_not_constructor':True,'bounded_top_k':4,'historical_body_verification':'Only prior403 exact-source records inherited; PDF extraction unavailable in this environment, no new source theorem verification credit.'}
(D/'literal-retrieval-v1.json').write_text(json.dumps(obj,indent=2)+'\n')
for r in rows:
 print(r['query'],r['returncode'],str(r['output'])[-600:])
