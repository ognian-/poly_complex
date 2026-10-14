"""Actual public entrypoint preflight for one explicit candidate configuration."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import gzip,json,subprocess,time
R=Path(__file__).resolve().parents[4];D=Path(__file__).resolve().parent
C=str((D/'theory410-search-current-v3.json').relative_to(R))

def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 cfgpin=pin(C);out=D/'candidate-v3-probes';out.mkdir(exist_ok=True)
 cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config',C]
 calls=[('info',cmd+['info'],0),('exact-query',cmd+['query','t410-discussion-source-execution-and-retrieval','--reviewed-only','--limit','1'],0)]
 for mode in ['bm25','current-weighted']:
  calls.append(('ranker-'+mode,['python3','-B','campaign-code/theory401/search-relevance/current_field_ranker_v1.py','--config',C,'--mode',mode,'--question','conic elliptic integral Betti marking','--limit','4'],0))
 for row in json.loads((R/'campaign-code/theory410/review-TV-history/public-validation-prep/plan-v2.json').read_bytes())['native_cases']:
  command=list(row['command']);command[command.index('--config')+1]=C
  calls.append(('native-'+row['case_class'],command,row['expected_returncode']))
 calls.append(('service-discovery',['python3','-B','apoly/checked_source_service_qualified.py','--config',C,'list'],0))
 def invoke(item):
  name,command,expected=item;rp=out/(name+'-receipt-v1.json')
  assert not rp.exists(),'Existing candidate preflight receipt'
  start=time.monotonic();process=subprocess.run(command,cwd=R,capture_output=True,timeout=300)
  outputs={}
  for role,data in [('stdout',process.stdout),('stderr',process.stderr)]:
   p=out/(name+'-'+role+'.gz');assert not p.exists();p.write_bytes(gzip.compress(data,mtime=0));outputs[role]=pin(p)
  result=dict(name=name,command=command,returncode=process.returncode,expected_returncode=expected,passed=process.returncode==expected,configuration=cfgpin,wall_seconds=time.monotonic()-start,**outputs)
  rp.write_text(json.dumps(result,indent=2)+'\n');print(name,process.returncode,flush=True);return result
 with ThreadPoolExecutor(max_workers=2)as pool:results=list(pool.map(invoke,calls))
 assert pin(C)==cfgpin and all(r['passed']for r in results)
 report=dict(schema='Theory410CandidatePublicRoutePreflight-v1',status='PASS',automatic_promotions=0,new_research_credit=False,configuration=cfgpin,implementation=pin(__file__),calls=results,service_execution_calls=0,scope='Actual top entrypoint info and exact query, both documented optional ranker modes, four inherited native routing cases and full checked-service discovery; no old mathematical result re-adjudicated.')
 (out/'review-v1.json').write_text(json.dumps(report,indent=2)+'\n')
 print('PASS9 candidate public route probes')
if __name__=='__main__':main()
