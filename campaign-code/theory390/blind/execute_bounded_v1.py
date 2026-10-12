from pathlib import Path
from datetime import datetime, timezone
import json, os, resource, subprocess, time
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
argv=['python3','campaign-code/theory390/blind/run_sentinel_v2.py','run']
def limits():
 resource.setrlimit(resource.RLIMIT_AS,(4294967296,4294967296))
 resource.setrlimit(resource.RLIMIT_CPU,(145,145))
start=time.monotonic()
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
try:
 p=subprocess.run(argv,cwd=ROOT,env=env,capture_output=True,text=True,timeout=150,preexec_fn=limits)
 receipt=dict(argv=argv,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,budget_stop=False)
except subprocess.TimeoutExpired as e:
 receipt=dict(argv=argv,returncode=None,stdout=(e.stdout or b'').decode(),stderr=(e.stderr or b'').decode(),budget_stop=True)
receipt.update(created_utc=datetime.now(timezone.utc).isoformat(),elapsed_seconds=time.monotonic()-start,wall_seconds=150,cpu_seconds=145,address_space_bytes=4294967296,threads=1,automatic_promotions=0)
path=OUT/'execution-trace-v1.json'; assert not path.exists(); path.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k not in ['stdout','stderr']},indent=2));print(receipt['stdout']);print(receipt['stderr'])
