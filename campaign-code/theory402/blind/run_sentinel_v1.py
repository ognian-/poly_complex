"""Run freshly frozen Theory402 probes; prior runner read for engineering only."""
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
    raw = path.read_bytes()
    return dict(path=path.relative_to(ROOT).as_posix(), bytes=len(raw),
                sha256=hashlib.sha256(raw).hexdigest())


def put(name, value):
    path = OUT / name
    assert not path.exists(), path
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def run(job):
    name, argv = job
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    timer = time.monotonic()
    process = subprocess.Popen(argv, cwd=ROOT, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, start_new_session=True,
                               env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    timed_out = False
    try:
        stdout, stderr = process.communicate(timeout=180)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(process.pid, signal.SIGKILL)
        stdout, stderr = process.communicate()
    for suffix, data in [("stdout.json", stdout), ("stderr.txt", stderr)]:
        path = OUT / f"{name}-{suffix}"
        assert not path.exists(), path
        path.write_bytes(data)
    row = dict(name=name, argv=argv, cwd=".", started_utc=started,
               elapsed_seconds=round(time.monotonic() - timer, 6),
               wall_budget_seconds=180, timed_out=timed_out,
               exit_code=process.returncode,
               stdout=pin(OUT / f"{name}-stdout.json"),
               stderr=pin(OUT / f"{name}-stderr.txt"),
               automatic_promotions=0, no_absence_inference=True)
    put(f"{name}-command.json", row)
    return row


def main():
    frozen = json.loads((OUT / "question-freeze-v1.json").read_text())
    for artifact in frozen["input_pins"] + frozen["snapshots"]:
        assert pin(ROOT / artifact["path"]) == artifact, artifact["path"]
    launch = ["./campaign-code/theory361/run-python.sh", "apoly/current_atlas_search_389.py",
              "--config", (OUT / "search-current-opening.json").relative_to(ROOT).as_posix()]
    jobs = [(c["client_id"] + "-reviewed", launch + ["query", c["retrieval_query"],
             "--reviewed-only", "--limit", "4"]) for c in frozen["clients"]]
    jobs += [("current-info", launch + ["info"]),
             ("native-euler-interface", launch + ["interfaces", "--given",
              "campaign-code/theory389/root/native-probes/positive-given-v1.json",
              "--output-sort", "DirichletInterval388"])]
    jobs += [("type-" + o["id"], launch + ["grammar", "--output-sort", o["expected_type"],
              "--limit", "4"]) for c in frozen["clients"] for o in c["obligations"]]
    put("probe-plan-v1.json", dict(schema="Theory402BlindProbePlan-v1",
        created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        question_seal=pin(OUT / "questions-seal-v1.json"),
        runner=pin(Path(__file__)), jobs=[dict(name=n, argv=a) for n, a in jobs],
        max_concurrent_processes=4, per_command_wall_budget_seconds=180,
        engineering_visibility=pin(OUT / "engineering-visibility-v1.json"),
        automatic_promotions=0))
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(run, jobs))
    put("commands-v1.json", results)
    print(json.dumps([{k:r[k] for k in ["name", "exit_code", "timed_out", "elapsed_seconds"]}
                      for r in results], indent=2))


if __name__ == "__main__":
    main()
