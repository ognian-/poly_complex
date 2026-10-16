from pathlib import Path
import datetime,hashlib,json,os,signal,subprocess,time
O=Path(__file__).resolve().parent
R=O.parents[2]
plan=json.loads((O/'prospective-plan-v1.json').read_text())
assert hashlib.sha256((O/'prospective-plan-v1.json').read_bytes()).hexdigest()==(O/'prospective-plan-sha256.txt').read_text().split()[0]
for pin in plan['pins']:
    assert hashlib.sha256((R/pin['path']).read_bytes()).hexdigest()==pin['sha256'],pin
runs=O/'runs';runs.mkdir(exist_ok=True)
for probe in plan['probes']:
    base=runs/probe['id']
    assert not base.with_suffix('.receipt.json').exists()
    start=datetime.datetime.now(datetime.timezone.utc).isoformat(); t=time.monotonic()
    process=subprocess.Popen(probe['argv'],cwd=R,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
    timed_out=False
    try:out,err=process.communicate(timeout=probe['timeout_seconds'])
    except subprocess.TimeoutExpired:
        timed_out=True;os.killpg(process.pid,signal.SIGTERM)
        try:out,err=process.communicate(timeout=3)
        except subprocess.TimeoutExpired:os.killpg(process.pid,signal.SIGKILL);out,err=process.communicate()
    elapsed=time.monotonic()-t
    base.with_suffix('.stdout.json').write_bytes(out)
    base.with_suffix('.stderr.txt').write_bytes(err)
    receipt={'schema':'Theory421BlindHaloProbeReceipt-v1','probe_id':probe['id'],'argv':probe['argv'],'cwd':str(R),'stdin':None,'start_utc':start,'elapsed_seconds':elapsed,'timeout_seconds':probe['timeout_seconds'],'timed_out':timed_out,'exit_code':process.returncode,'stdout':{'path':str(base.with_suffix('.stdout.json').relative_to(R)),'sha256':hashlib.sha256(out).hexdigest(),'bytes':len(out)},'stderr':{'path':str(base.with_suffix('.stderr.txt').relative_to(R)),'sha256':hashlib.sha256(err).hexdigest(),'bytes':len(err)},'native_checker_calls':0,'automatic_promotions':0}
    base.with_suffix('.receipt.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'id':probe['id'],'exit_code':process.returncode,'timed_out':timed_out,'elapsed_seconds':elapsed,'stdout_bytes':len(out),'stderr':err.decode()[:1200]}),flush=True)
