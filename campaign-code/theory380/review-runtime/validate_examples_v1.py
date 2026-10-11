"""Execute literal advertised examples of only the nine newly admitted services."""
import concurrent.futures
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
OUT=HERE/"public-installation"
CONFIG="campaign-code/theory380/root/checked-service-test-config-v1.json"
def pin(path):
    path=Path(path);path=path if path.is_absolute()else ROOT/path;raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
config_pin=pin(CONFIG);config=json.loads((ROOT/CONFIG).read_text())
registry_pin=config["checked_source_services"]["manifest"];registry=json.loads((ROOT/registry_pin["path"]).read_text())
ids={r["id"]for r in json.loads((HERE/"case-freeze-v1.json").read_text())["families"]}
jobs=[dict(service=r["id"],label=r["id"]+"--advertised-"+kind,input=r[kind+"_example"])
      for r in registry["services"]if r["id"]in ids for kind in ("positive","changed")]
def execute(job):
    assert pin(job["input"]["path"])==job["input"]
    argv=[sys.executable,"apoly/checked_source_service.py","--config",CONFIG,"execute",job["service"],"--input",job["input"]["path"]]
    started=time.monotonic();response=subprocess.run(argv,cwd=ROOT,text=True,capture_output=True,timeout=200)
    op=OUT/(job["label"]+"-stdout.json");ep=OUT/(job["label"]+"-stderr.txt")
    assert not op.exists()and not ep.exists();op.write_text(response.stdout);ep.write_text(response.stderr)
    assert response.returncode==0,(job["label"],response.stderr)
    result=json.loads(response.stdout);assert result["status"]in ("checked","checked-partial"),(job["label"],result)
    assert result["automatic_promotions"]==0 and not result["atlas_mutated"]and not result["native_source_port"]
    if job["service"]=="fixed-bit-rational-Gamma" and job["label"].endswith("changed"):
        assert len(result["output"]["component_intervals"])==512
    return dict(job,status=result["status"],child_status=result["output"]["status"],seconds=time.monotonic()-started,stdout=pin(op),stderr=pin(ep))
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:results=list(pool.map(execute,jobs))
assert pin(CONFIG)==config_pin and pin(registry_pin["path"])==registry_pin
out=dict(schema="Theory380AdvertisedExampleRuntimeReview-v1",status="PASS",config=config_pin,registry=registry_pin,invocations=len(results),old_service_invocations=0,
    actual_512_component_Gamma_example=True,results=results,automatic_promotions=0,native_source_ports_added=0)
path=OUT/"advertised-examples-v1.json";assert not path.exists();path.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
print(json.dumps(dict(status="PASS",invocations=len(results))))
