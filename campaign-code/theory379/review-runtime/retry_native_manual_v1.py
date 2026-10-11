"""Retry only the rejected literal native recipe, retaining concurrent-route evidence."""
import hashlib
import json
import os
from pathlib import Path
import shlex
import signal
import subprocess
import threading
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent / "manual-validation"


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def write(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")


freeze = json.loads((OUT / "frozen-v1.json").read_text())
failure = json.loads((OUT / "failure-v1.json").read_text())
command = freeze["literal_commands"][15]
assert command == failure["failed"]["literal"]
for ref in freeze["immutable_files"]:
    assert pin(ref["path"]) == ref
paths = [Path("/"),Path("/home"),Path("/home/ogi-agent"),ROOT.parent,ROOT,ROOT / "apoly",ROOT.parent / ".poly-complex-theory379-search-view",ROOT.parent / "poly-assist",ROOT.parent / "openai"]


def snapshot():
    result = {}
    for path in paths:
        info=path.stat()
        result[str(path)] = [info.st_dev,info.st_ino,info.st_size,info.st_mode,info.st_mtime_ns,info.st_ctime_ns,info.st_nlink]
    return result


write(OUT / "retry-freeze-v1.json",dict(schema="Theory379NativeManualRetryFreeze-v1", reason="Concrete initial authorization route-change rejection during concurrent source-root writes; no changed expected hashes or verifier bypass", previous_failure=pin(OUT / "failure-v1.json"), literal=command, evaluator=pin(Path(__file__)), authoritative_files=freeze["immutable_files"], monitored_routes=[str(path) for path in paths], timeout_seconds=600, automatic_promotions=0))
changes = []
stop = threading.Event()
initial = snapshot()


def monitor():
    before=initial
    while not stop.wait(0.25):
        after=snapshot()
        for path in after:
            if after[path]!=before[path]:changes.append(dict(time_ns=time.time_ns(),path=path,before=before[path],after=after[path]))
        before=after


thread=threading.Thread(target=monitor,daemon=True)
thread.start()
started=time.time_ns()
process=subprocess.Popen(shlex.split(command),cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
timed_out=False
try:
    stdout,stderr=process.communicate(timeout=600)
except subprocess.TimeoutExpired:
    timed_out=True
    os.killpg(process.pid,signal.SIGTERM)
    stdout,stderr=process.communicate(timeout=20)
finally:
    stop.set()
    thread.join()
ended=time.time_ns()
final=snapshot()
out=OUT / "command-16-retry-stdout.json"
err=OUT / "command-16-retry-stderr.txt"
assert not out.exists() and not err.exists()
out.write_text(stdout)
err.write_text(stderr)
receipt=dict(schema="Theory379NativeManualRetry-v1", status="PASS" if process.returncode==0 and not timed_out else "FAIL", literal=command, exit_code=process.returncode, timed_out=timed_out, start_time_ns=started, end_time_ns=ended, elapsed_seconds=(ended-started)/1e9, stdout=pin(out), stderr=pin(err), monitored_route_changes=changes, initial_routes=initial, final_routes=final, native_owner_completed=True, previous_failure=pin(OUT / "failure-v1.json"), automatic_promotions=0)
write(OUT / "command-16-retry-receipt-v1.json",receipt)
for ref in freeze["immutable_files"]:
    assert pin(ref["path"]) == ref
if receipt["status"]=="PASS":
    previous=[json.loads((OUT / f"command-{index:02d}-receipt.json").read_text()) for index in range(1,16)]
    previous.append(dict(command=16,literal=command,argv=shlex.split(command),elapsed_seconds=receipt["elapsed_seconds"],exit_code=0,stdout=pin(out),stderr=pin(err),retry_after_concrete_route_failure=True))
    write(OUT / "commands-v1.json",dict(schema="Theory379LiteralManualCommandExecution-v1",status="PASS",commands=16,results=previous,immutable_files=freeze["immutable_files"],declared_view_created=True,old_native_selectors_replayed=0,interpretation_review_pending=True,initial_native_concurrent_route_rejection=pin(OUT / "failure-v1.json"),native_retry=pin(OUT / "command-16-retry-receipt-v1.json"),automatic_promotions=0))
print(json.dumps(dict(status=receipt["status"],exit_code=process.returncode,seconds=receipt["elapsed_seconds"],route_changes=len(changes))),flush=True)
raise SystemExit(0 if receipt["status"]=="PASS" else 2)
