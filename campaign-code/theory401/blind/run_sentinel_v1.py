"""Fresh bounded probes against the frozen opening configuration."""
from pathlib import Path
import concurrent.futures
import datetime
import hashlib
import json
import os
import signal
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent

def pin(path):
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())

def put(name, value):
    target = OUT / name
    assert not target.exists(), target
    target.write_text(json.dumps(value, indent=2) + "\n")

frozen = json.loads((OUT / "question-freeze-v1.json").read_text())
for artifact in frozen["baseline_pins"]:
    assert pin(ROOT / artifact["path"]) == artifact
launch = ["./campaign-code/theory361/run-python.sh", "apoly/current_atlas_search_389.py",
          "--config", str((OUT / "search-current-opening.json").relative_to(ROOT))]
jobs = [(c["client_id"] + "-reviewed", launch + ["query", c["query"], "--reviewed-only", "--limit", "3"])
        for c in frozen["clients"]]
jobs += [("current-info", launch + ["info"]),
         ("native-euler-interface", launch + ["interfaces", "--given", "campaign-code/theory389/root/native-probes/positive-given-v1.json", "--output-sort", "DirichletInterval388"])]
jobs += [("type-" + o["id"], launch + ["grammar", "--output-sort", o["expected_type"], "--limit", "4"])
         for c in frozen["clients"] for o in c["original_hard_obligations"]]
put("probe-plan-v1.json", dict(schema="Theory401BlindProbePlan-v1", created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    question_freeze=pin(OUT / "question-freeze-v1.json"), jobs=[dict(name=n, argv=a) for n, a in jobs],
    per_command_wall_budget_seconds=180, max_concurrent_processes=4, automatic_promotions=0))

def run(job):
    name, argv = job
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    timer = time.monotonic()
    process = subprocess.Popen(argv, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), start_new_session=True)
    timed_out = False
    try:
        stdout, stderr = process.communicate(timeout=180)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(process.pid, signal.SIGKILL)
        stdout, stderr = process.communicate()
    for suffix, blob in [("stdout.json", stdout), ("stderr.txt", stderr)]:
        target = OUT / f"{name}-{suffix}"
        assert not target.exists()
        target.write_bytes(blob)
    row = dict(name=name, argv=argv, cwd=str(ROOT), started_utc=start,
               elapsed_seconds=round(time.monotonic()-timer, 6), wall_budget_seconds=180,
               exit_code=process.returncode, timed_out=timed_out,
               stdout=pin(OUT / f"{name}-stdout.json"), stderr=pin(OUT / f"{name}-stderr.txt"),
               PYTHONDONTWRITEBYTECODE="1", no_absence_inference=True)
    put(f"{name}-command.json", row)
    return row

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(run, jobs))
put("commands-v1.json", results)
print(json.dumps([{k:r[k] for k in ["name", "exit_code", "timed_out", "elapsed_seconds"]} for r in results], indent=2))
