from pathlib import Path
import tempfile,shutil,sys,json,runpy,contextlib,io
P=Path(__file__).resolve().parent;S=P/'supplement'
def semantic(a):
 if isinstance(a,dict):return {k:semantic(v)for k,v in a.items()if k not in ['elapsed_seconds','producer_sha256']}
 if isinstance(a,list):return list(map(semantic,a))
 return a
with tempfile.TemporaryDirectory(prefix='octic-plane-sectors-')as tmp:
 tmp=Path(tmp);producer='partition_arithmetic_v1.py';out='partition-arithmetic-output-v1.json';shutil.copyfile(S/producer,tmp/producer)
 with contextlib.redirect_stdout(io.StringIO()):runpy.run_path(str(tmp/producer),run_name="__main__")
 assert semantic(json.loads((tmp/out).read_text()))==semantic(json.loads((S/out).read_text()))
 print(json.dumps({'schema':'Theory442PortablePlaneSectorVerification-v1','status':'PASS','automatic_promotions':0,'mathematical_payload_equal':True}))
