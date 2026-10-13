from common_v1 import *
from concurrent.futures import ThreadPoolExecutor
import os
import signal
import subprocess
import time

questions=[
 ('classical-hodge','CM15 H1 rational surface Frobenius Chow cycle'),
 ('categorical-kahler','perfect kernel nonzero tau corrected HKR Ext'),
 ('discrete-lie','integral bar transgression building augmentation'),
 ('condensed-perfectoid','W3 Nygaard Roos completed tensor')]
freeze=dict(schema='Theory395CurrentSearchPilotFreeze-v1',phase='prepublication-current394-backend',questions=[dict(client=c,query=q,mode='reviewed-only',limit=3,budget_seconds=60)for c,q in questions],configuration=pin('theory394-search-current-v1.json'),manual=pin('search-manual.md'),entrypoint=pin('apoly/current_atlas_search_389.py'),wrapper=pin('apoly/policy_bound_search_393.py'),blind=pin('campaign-code/theory395/blind/seal-v1.json'),freeze_before_calls=True,automatic_promotions=0)
save('current-search-freeze-v1.json',freeze)
def run(row):
 client,query=row
 cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','theory394-search-current-v1.json','query',query,'--reviewed-only','--limit','3']
 start=time.monotonic();p=subprocess.Popen(cmd,cwd=R,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,start_new_session=True,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1'))
 timeout=False
 try:out,err=p.communicate(timeout=60)
 except subprocess.TimeoutExpired:
  timeout=True;os.killpg(p.pid,signal.SIGTERM)
  try:out,err=p.communicate(timeout=3)
  except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);out,err=p.communicate()
 stdout=D/'outputs'/('search-'+client+'-stdout-v1.json');stderr=D/'outputs'/('search-'+client+'-stderr-v1.txt');stdout.write_text(out);stderr.write_text(err)
 observed=None
 if p.returncode==0:
  z=json.loads(out);assert z['automatic_promotions']==0 and z['atlas_mutated'] is False
  observed=z['result']['reviewed_frontier']
 result=dict(client=client,command=cmd,returncode=p.returncode,timed_out=timeout,seconds=time.monotonic()-start,stdout=pin(stdout),stderr=pin(stderr),outcome='completed-current-reviewed-retrieval'if observed is not None else'bounded-runtime-stop'if timeout else'rejected-or-failed',new395_records_visible=False,mathematical_no_path_claim=False)
 print(client,result['outcome'],flush=True);return result
with ThreadPoolExecutor(max_workers=2)as pool:rows=list(pool.map(run,questions))
assert pin('theory394-search-current-v1.json')==freeze['configuration']
assert pin('apoly/current_atlas_search_389.py')==freeze['entrypoint']
save('current-search-pilot-v1.json',dict(schema='Theory395CurrentSearchPilot-v1',freeze=pin(D/'current-search-freeze-v1.json'),rows=rows,current_manual_scope='Reviewed written retrieval on explicit frozen394 configuration. Candidate395 contracts and records remain prepublication; this is not their public activation test.',source_owner_scope='Independent integral source23 evidence separately tested the exact authorized historical-policy view; it passed wrapper verification, then stopped during reviewed-library verification within65seconds. No completed Source-owner query or no-path claim is inferred.',automatic_promotions=0))
