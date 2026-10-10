"""Bounded profiler: no runtime callables wrapped or replaced; advisory only."""
from __future__ import annotations

import cProfile
from copy import deepcopy
from hashlib import sha256
import gzip
import json
import os
from pathlib import Path
import platform
import pstats
import resource
import sys
import time
import traceback
import signal
import threading
from collections import Counter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PLAN = HERE / "plan-v3.json"
PIN = HERE / "driver-pin-v3.json"
PHASES = []
FUNCTION_STATS = {}
OWNER = None


def wire(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=True, allow_nan=False) + "\n").encode()


def install(name, value):
    path = HERE / name
    data = wire(value)
    if path.exists() and path.read_bytes() != data:
        raise ValueError("append-only profile output collision: " + name)
    if not path.exists():
        path.write_bytes(data)


def memory():
    rss = None
    for line in Path("/proc/self/status").read_text().splitlines():
        if line.startswith("VmRSS:"):
            rss = int(line.split()[1])
    return {"rss_kib_at_boundary": rss,
            "process_maxrss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def event(value):
    with (HERE / "runtime-progress-v3.jsonl").open("ab") as stream:
        stream.write(wire(value))
        stream.flush()
    print(json.dumps(value, sort_keys=True), flush=True)


def phase(name, fn):
    profile = cProfile.Profile() if name == "family-seal-microprofile" else None
    before = memory(); wall = time.perf_counter(); cpu = time.process_time()
    event({"phase":name,"event":"start","memory":before,"cProfile":profile is not None})
    failure = None; stop = threading.Event(); samples = Counter(); main_id=threading.get_ident()
    def sample():
        while not stop.wait(0.1):
            frame=sys._current_frames().get(main_id); stack=[]
            while frame is not None:
                stack.append((frame.f_code.co_filename,frame.f_code.co_name,frame.f_lineno)); frame=frame.f_back
            samples[tuple(reversed(stack))]+=1
    sampler=threading.Thread(target=sample,daemon=True); sampler.start()
    def budget_stop(signum,frame):
        raise TimeoutError("Frozen phase budget exhausted: "+name)
    old=signal.signal(signal.SIGALRM,budget_stop)
    budget={"import":30,"cold-owner":420,"source-acquisition":120,"question-1":120,"question-2":120,"family-seal-microprofile":120,"poison-hostile":90,"close":30}[name]
    signal.alarm(budget)
    if profile is not None: profile.enable()
    try: return fn()
    except BaseException as error:
        failure={"class":type(error).__name__,"message":str(error)}; raise
    finally:
        if profile is not None: profile.disable()
        signal.alarm(0); signal.signal(signal.SIGALRM,old); stop.set(); sampler.join(timeout=1)
        record={"phase":name,"wall_seconds":time.perf_counter()-wall,"process_cpu_seconds":time.process_time()-cpu,"memory_before":before,"memory_after":memory(),"failure":failure,"budget_seconds":budget,"sampling_interval_seconds":0.1,"sample_count":sum(samples.values()),"sampled_stacks":[dict(stack=[list(x)for x in k],count=v)for k,v in samples.most_common()],"sampling_authority":"Wall-stack occupancy samples; not invocation counts, causal attribution or arbitrary asynchronous mutation detection."}
        PHASES.append(record)
        rows=[]
        if profile is not None:
            profile.dump_stats(str(HERE/(name+"-v3.prof")))
            for (filename,line,function),(primitive,total,self_time,cumulative,callers) in pstats.Stats(profile).stats.items():
                rows.append(dict(filename=filename,line=line,function=function,primitive_calls=primitive,total_calls=total,self_seconds=self_time,cumulative_seconds=cumulative))
        FUNCTION_STATS[name]=sorted(rows,key=lambda row:(-row["cumulative_seconds"],row["filename"],row["line"]))
        event({k:v for k,v in record.items()if k!="sampled_stacks"}|{"event":"end"})


def strip_elapsed(value, path=""):
    if isinstance(value, dict):
        result = {}
        ignored = []
        for key, item in value.items():
            pointer = path + "/" + str(key).replace("~", "~0").replace("/", "~1")
            if key in {"elapsed_seconds", "initialization_seconds"}:
                ignored.append(pointer)
            else:
                result[key], child = strip_elapsed(item, pointer)
                ignored.extend(child)
        return result, ignored
    if isinstance(value, list):
        result = []
        ignored = []
        for index, item in enumerate(value):
            new, child = strip_elapsed(item, path + "/" + str(index))
            result.append(new)
            ignored.extend(child)
        return result, ignored
    return value, []


def main():
    global OWNER
    plan = json.loads(PLAN.read_bytes())
    driver_pin = json.loads(PIN.read_bytes())
    if sha256(Path(__file__).read_bytes()).hexdigest() != driver_pin["driver_sha256"]:
        raise ValueError("changed frozen profiler driver")
    if sha256(PLAN.read_bytes()).hexdigest() != driver_pin["plan_sha256"]:
        raise ValueError("changed frozen profiler plan")
    if os.environ.get("THEORY368_PROFILE_OPENING_RELEASE") != plan["release_token"]:
        raise ValueError("root opening/output freeze release is required before backend import")
    for ref in plan["input_pins"]:
        if sha256((ROOT / ref["path"]).read_bytes()).hexdigest() != ref["sha256"]:
            raise ValueError("changed profiler input: " + ref["path"])
    if (HERE / "runtime-progress-v3.jsonl").exists():
        raise ValueError("profile already attempted; new reviewed output version required")
    result = {"schema": "Theory368BoundedVerifierProfile-v3", "authority": "advisory measured computational profile",
              "automatic_promotions": 0, "optimization_installed": True,
              "baseline_commit": plan["baseline_commit"], "plan_sha256": driver_pin["plan_sha256"],
              "driver_sha256": driver_pin["driver_sha256"], "python": sys.version,
              "executable": sys.executable, "platform": platform.platform(),
              "pid": os.getpid(), "cold_process_owner": True,
              "cache_coldness_claimed": False, "native_checker_budget": 0,
              "memory_measure": "Linux boundary VmRSS and process high-water ru_maxrss; no allocation tracing",
              "timing_limit": "One root-owned timed and stack-sampled owner; only one family seal is cProfile-instrumented. One new reviewed owner, full result comparison with frozen oldowner; no cachecoldness or universal speedup claim."}
    try:
        backend = phase("import", lambda: __import__("theory368_batch_planned_live_search"))
        OWNER = phase("cold-owner", lambda: backend.AtlasObjectBoundSearch())
        source = phase("source-acquisition", lambda: OWNER.source)
        result["owner"] = {"pin_count": len(OWNER._pins), "verification_mode": "metadata",
                           "native_rules": len(OWNER.native._rules),
                           "native_interfaces": len(OWNER.native._interfaces),
                           "metadata_rows": len(OWNER._eager.metadata.rows),
                           "reviewed_rows": len(OWNER._eager.reviewed.rows),
                           "metadata_features": len(OWNER._eager.metadata.features),
                           "metadata_posting_terms": len(OWNER._eager.metadata.postings),
                           "metadata_index_digest": source.family_portfolio._index_digest,
                           "family_map_digest": source.family_portfolio._map_digest,
                           "family_lookup_digest": source.family_portfolio._lookup_digest,
                           "policy_digest": source.family_portfolio._policy_digest,
                           "snapshot_statistics_before_queries": dict(OWNER._snapshot.statistics),
                           "eager_initialization_seconds": OWNER._eager.initialization_seconds,
                           "cache_report": OWNER._eager.global_index.atlas.cache_report()}
        install("live-owner-pins-v3.json", dict(OWNER._pins))
        canonical_hashes = []
        ignored_paths = []
        full_outputs = []
        for number, request in enumerate(plan["requests"], 1):
            output = phase("question-" + str(number),
                           lambda request=request: source.query(request["question"], limit=request["limit"]))
            raw = wire(output)
            compressed = gzip.compress(raw, mtime=0)
            name = "question-" + str(number) + "-result-v3.json.gz"
            path = HERE / name
            if path.exists():
                raise ValueError("append-only result collision: " + name)
            path.write_bytes(compressed)
            normalized, ignored = strip_elapsed(output)
            canonical_hashes.append(sha256(wire(normalized)).hexdigest())
            ignored_paths.append(ignored)
            full_outputs.append({"path": str(path.relative_to(ROOT)), "bytes": len(compressed),
                                 "sha256": sha256(compressed).hexdigest(),
                                 "uncompressed_bytes": len(raw), "uncompressed_sha256": sha256(raw).hexdigest(),
                                 "metadata_visibility": output["reviewed_metadata_families"]["visibility"],
                                 "eligible_pool_digest": output["reviewed_metadata_families"]["pool_digest"],
                                 "native_checker_calls_in_family_arm": output["reviewed_metadata_families"]["native_checker_calls"]})
            del output, normalized, raw, compressed
        result["full_results"] = full_outputs
        result["repeat_comparison"] = {"identical_requests": plan["requests"][0] == plan["requests"][1],
                                       "equal_after_explicit_elapsed_removal": len(set(canonical_hashes)) == 1,
                                       "normalized_sha256": canonical_hashes,
                                       "explicit_removed_pointers": ignored_paths,
                                       "full_outputs_preserved": True}
        baseline = json.loads((HERE / "runtime-result-v2.json").read_bytes())
        expected_hashes = baseline["repeat_comparison"]["normalized_sha256"]
        assert canonical_hashes == expected_hashes, "New fullSource differs beyond elapsed-only fields"
        oldpins = json.loads((HERE / "live-owner-pins-v2.json").read_bytes())
        assert all(OWNER._pins.get(key) == value for key,value in oldpins.items()), "Inherited fullpins not preserved"
        result["independent_frozen_baseline_comparison"] = dict(elapsed_only_result_equal=True,
             baseline_path="campaign-code/theory368/profile/runtime-result-v2.json",
             every_inherited_pin_preserved=True, old_pin_count=len(oldpins), new_pin_count=len(OWNER._pins),
             query_before_native_checker_budget=0, default_backend_changed=False)
        result["owner"]["snapshot_statistics_after_queries"] = dict(OWNER._snapshot.statistics)

        def poison_hostile():
            # This owner is disposable and has finished both normal queries.
            # Mutate only one in-memory row; restore before checking permanence.
            index = OWNER._eager.metadata
            ident = sorted(index.rows)[0]
            original = deepcopy(index.rows[ident])
            index.rows[ident]["text"] += " THEORY368_PROFILE_HOSTILE"
            first = None
            restored = None
            try:
                try:
                    OWNER.verify()
                except ValueError as error:
                    first = {"class": type(error).__name__, "message": str(error)}
            finally:
                index.rows[ident].clear()
                index.rows[ident].update(original)
            try:
                OWNER.verify()
            except ValueError as error:
                restored = {"class": type(error).__name__, "message": str(error)}
            receipt = {"mutation": "single in-memory metadata row text", "row_id": ident,
                       "first_rejection": first, "rejection_after_restoration": restored,
                       "restored_exact_row": index.rows[ident] == original,
                       "owner_permanently_failed": OWNER._failed,
                       "snapshot_permanently_poisoned": OWNER._snapshot._poisoned,
                       "full_question_calls_after_mutation": 0,
                       "hostile_coverage_limit": "One row mutation only; inherited posting/POLICY/callable controls remain requirements, not newly tested here"}
            if not (first and restored and receipt["restored_exact_row"]
                    and receipt["owner_permanently_failed"] and receipt["snapshot_permanently_poisoned"]):
                raise AssertionError("row tamper or permanent poison boundary failed")
            return receipt

        phase("family-seal-microprofile", source.family_portfolio.verify)
        result["hostile"] = phase("poison-hostile", poison_hostile)
        result["status"] = "completed"
    except BaseException as error:
        result["status"] = "failed-bounded-profile"
        result["error"] = {"class": type(error).__name__, "message": str(error),
                           "traceback": traceback.format_exc()}
        raise
    finally:
        if OWNER is not None:
            phase("close", OWNER.close)
            result["owner_closed"] = True
        result["phases"] = PHASES
        install("phase-stats-v3.json", {"schema": "Theory368CProfileByNamedPhase-v1",
                                      "phases": FUNCTION_STATS,
                                      "warning": "Cumulative times overlap nested functions; do not sum them across rows"})
        install("runtime-result-v3.json", result)


if __name__ == "__main__":
    main()
