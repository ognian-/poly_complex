from common420_v1 import *
from byte_cache_v1 import get
import tempfile,concurrent.futures,subprocess,os
def main():
 with tempfile.TemporaryDirectory(prefix='t420-runtime-probe-')as tmp:
  tmp=Path(tmp);cache=tmp/'cache';raw=(ROOT/'campaign-code/theory420/geometry/hyperelliptic_cech_service_v1.py').read_bytes();digest=sha256(raw).hexdigest()
  with concurrent.futures.ThreadPoolExecutor(max_workers=8)as pool:res=list(pool.map(lambda _:get(raw,digest,cache),range(16)))
  assert all(x[0]==raw for x in res)and sum(not x[1]for x in res)==1
  os.chmod(cache/digest,0o644);(cache/digest).write_bytes(b'corrupt')
  try:get(raw,digest,cache)
  except ValueError:corrupt=True
  else:corrupt=False
  assert corrupt
  watched=tmp/'watched';watched.write_bytes(b'A');before=sha256(watched.read_bytes()).hexdigest();watched.write_bytes(b'B');watched.write_bytes(b'A');after=sha256(watched.read_bytes()).hexdigest();assert before==after
  def worker(value,declare=True):
   repo=tmp/('repo'+str(value)+str(declare));repo.mkdir();helper=repo/'nested.py';helper.write_text('VALUE='+str(value)+'\n')
   entry=repo/'entry.py';entry.write_text("import importlib.util,sys\ndef compute():\n s=importlib.util.spec_from_file_location('shared_receiver','nested.py');m=importlib.util.module_from_spec(s);sys.modules['shared_receiver']=m;s.loader.exec_module(m)\n return dict(status='PASS',value=m.VALUE,automatic_promotions=0)\n")
   deps=[{'snapshot_path':'entry.py'}]+([{'snapshot_path':'nested.py'}]if declare else[])
   spec=tmp/(repo.name+'.json');spec.write_text(json.dumps(dict(dependencies=deps,entrypoint='entry.py',function='compute',call_style='kwargs',output_schema='ScopedImportProbe-v1',forbidden_live_roots=[str(ROOT)])))
   req=tmp/(repo.name+'req.json');req.write_text('{}')
   cmd=['bash',str(ROOT/'campaign-code/theory361/run-python.sh'),'-I','-B',str(D/'worker_v1.py'),str(spec),str(req)]
   z=subprocess.run(cmd,cwd=repo,capture_output=True,text=True,timeout=30);return dict(value=value,declared=declare,code=z.returncode,output=json.loads(z.stdout))
  with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:isolated=list(pool.map(worker,[7,11]))
  assert [x['output']['value']for x in isolated]==[7,11]
  missing=worker(13,False);assert missing['code']==2 and 'undeclared local file'in missing['output']['reason']
  result=dict(schema='Theory420ScopedImportConcurrentByteCacheProbe-v1',status='PASS',concurrent_byte_calls=16,atomic_writers=sum(not x[1]for x in res),cache_hits=sum(x[1]for x in res),all_bytes_identical=True,corruption_rejected=corrupt,concurrent_same_module_name=isolated,undeclared_nested_read=missing,ABA=dict(before=before,after=after,intermediate='B',detected_by_endpoint_hashes=False),scope='Dependency byte cache only; every caller verifies live original and executed bytes and every checker invocation computes in a fresh isolated process. No shared result cache, external package sandbox or atomic multi-file/history proof.',automatic_promotions=0)
  put('import-cache-probe-v1.json',result)
 print('PASS concurrent byte cache, isolated nested imports, explicit ABA counterexample')
if __name__=='__main__':main()
