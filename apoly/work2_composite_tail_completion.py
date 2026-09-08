#!/usr/bin/env python3
"""Work 2032: simultaneous endpoint completion for 157 composite tails."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import pickle
import subprocess
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2032-work2-composite-tail-completion/v1"
ARCHIVE = "evidence/Work2-composite-tail-completion-v1.json"
ROOT = Path(__file__).resolve().parents[1]
WORK2_COMMIT = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
WORK49_DIGEST = "a77c40421c6ed4c4dfe0374506beafabb4d429601847b2c2788842712ae25cd1"
WORK50_DIGEST = "b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b"

ST = EG = CP = GR = None
PARENT = ENDPOINT = SOURCE = FORWARD = SELECTED = ALTERNATE = None


def _digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     default=list).encode()).hexdigest()


def _paths(transport):
    child = tuple((FORWARD, tuple(desc)) + tuple(tail)
                  for desc, tail in zip(transport.child_descriptors,
                                        transport.child_resolution_steps))
    sides = []
    for desc in transport.child_descriptors:
        desc = tuple(desc)
        if desc in SELECTED:
            row = SELECTED[desc]
            sides.append(((FORWARD, desc),
                          (tuple(row.parent_descriptor),) + tuple(row.parent_residual_steps),
                          "selected"))
        else:
            row = ALTERNATE[desc]
            parent = (() if row.status == "unit-slide" else
                      (tuple(row.parent_descriptor),) + tuple(row.parent_tail))
            sides.append(((FORWARD, desc) + tuple(row.stellar_tail), parent, "alternate"))
    return child, tuple(sides)


def _k_meeting(level_sets):
    tables = []
    for levels in level_sets:
        per_depth = []
        for level in levels:
            table = defaultdict(list)
            for row in level:
                table[row[4][-1]].append(row)
            per_depth.append(table)
        tables.append(per_depth)
    candidates = []
    for depths in itertools.product(*(range(len(t)) for t in tables)):
        common = set(tables[0][depths[0]])
        for i in range(1, len(tables)):
            common &= set(tables[i][depths[i]])
        for key in common:
            candidates.append((sum(depths), max(depths), depths, repr(key), key))
    exact_compared = 0
    for _total, _maximum, depths, _repr_key, key in sorted(candidates):
        buckets = [tables[i][depths[i]][key] for i in range(len(tables))]
        for rows in itertools.product(*buckets):
            exact_compared += 1
            if all(ST._endpoint_match(SOURCE, rows[0][1], rows[0][2], rows[0][3],
                                      row[1], row[2], row[3]) is not None
                   for row in rows[1:]):
                return {"depths": depths, "rows": rows,
                        "candidate_buckets": len(candidates),
                        "exact_compared": exact_compared}
    return None


def _one(transport):
    child_paths, side_paths = _paths(transport)
    child_replay = ST._replay_paths(SOURCE, child_paths)
    side_replays = tuple(ST._replay_paths(SOURCE, pair[:2]) for pair in side_paths)
    if not child_replay["closes"] or not all(r["closes"] for r in side_replays):
        raise RuntimeError("an inherited face drifted")
    replays = (child_replay,) + side_replays
    representative_paths = (child_paths[0], side_paths[0][0], side_paths[1][0])
    support = set()
    for path in child_paths + tuple(p for pair in side_paths for p in pair[:2]):
        support.update(EG._path_old_support(SOURCE, path))
    generated_profile = []
    selected_equal = all(ST._endpoint_match(
        SOURCE, replays[0]["finals"][0], replays[0]["phis"][0], replays[0]["totals"][0],
        replay["finals"][0], replay["phis"][0], replay["totals"][0]) is not None
        for replay in replays[1:])
    meeting = None; tier = "bounded-miss"; allowed = ()
    for current_tier, current_allowed in EG._support_tiers(SOURCE, support):
        for bound in range(3):
            level_sets = []
            explored = []
            for replay in replays:
                levels, visits = EG._continuation_levels(
                    SOURCE, replay["finals"][0], replay["phis"][0],
                    replay["totals"][0], current_allowed, bound)
                level_sets.append(levels); explored.append(visits)
            meeting = _k_meeting(level_sets)
            generated_profile.append((current_tier, bound, tuple(explored),
                                      0 if meeting is None else meeting["candidate_buckets"],
                                      0 if meeting is None else meeting["exact_compared"]))
            if meeting is not None:
                tier = current_tier; allowed = current_allowed
                break
        if meeting is not None:
            break
    if meeting is None:
        return {"transport_index": transport.index,
                "history_witness_index": transport.history_witness_index,
                "family": transport.family, "selected_sinks_equal": selected_equal,
                "tier": tier, "depth_triple": (-1, -1, -1),
                "connector_steps": ((), (), ()),
                "generated_profile": tuple(generated_profile), "closes": False,
                "six_route_replay": False, "common_exact_sink": False,
                "derived_parent_boundary_closes": False,
                "derived_parent_phi_equal": False, "derived_parent_defect_equal": False,
                "seam_word_equalities": (False, False),
                "status": "bounded-three-way-miss"}
    continuation = tuple(row[0] for row in meeting["rows"])
    mapped = []
    extended_pairs = []
    for replay, pair, steps in zip(replays,
                                   (child_paths,) + tuple(p[:2] for p in side_paths),
                                   continuation):
        transported = EG._transport_steps(
            SOURCE, replay["finals"][0], replay["finals"][1],
            replay["phis"][0], replay["phis"][1], steps)
        mapped.append(transported)
        extended = (pair[0] + tuple(steps), pair[1] + transported)
        check = ST._replay_paths(SOURCE, extended)
        if not check["closes"]:
            raise RuntimeError("a continuation failed face whiskering")
        extended_pairs.append((extended, check))
    common = all(ST._endpoint_match(
        SOURCE, extended_pairs[0][1]["finals"][0], extended_pairs[0][1]["phis"][0],
        extended_pairs[0][1]["totals"][0], pair[1]["finals"][0],
        pair[1]["phis"][0], pair[1]["totals"][0]) is not None
        for pair in extended_pairs[1:])
    parent_routes = (extended_pairs[1][0][1], extended_pairs[2][0][1])
    parent_replay = ST._replay_paths(SOURCE, parent_routes)
    seam_equalities = (
        extended_pairs[0][0][0] == extended_pairs[1][0][0],
        extended_pairs[0][0][1] == extended_pairs[2][0][0],
    )
    result = {
        "transport_index": transport.index,
        "history_witness_index": transport.history_witness_index,
        "family": transport.family, "selected_sinks_equal": selected_equal,
        "tier": tier, "allowed_old": allowed,
        "depth_triple": tuple(len(s) for s in continuation),
        "connector_steps": continuation,
        "transported_connector_steps": tuple(mapped),
        "extended_face_routes": tuple(pair[0] for pair in extended_pairs),
        "generated_profile": tuple(generated_profile),
        "candidate_buckets": meeting["candidate_buckets"],
        "exact_compared": meeting["exact_compared"],
        "six_route_replay": all(pair[1]["closes"] for pair in extended_pairs),
        "common_exact_sink": common,
        "derived_parent_routes": parent_routes,
        "derived_parent_endpoint_map": parent_replay["endpoint_map"],
        "derived_parent_phi_equal": parent_replay["phis"][0] == parent_replay["phis"][1],
        "derived_parent_defect_equal": parent_replay["totals"][0] == parent_replay["totals"][1],
        "derived_parent_boundary_closes": parent_replay["closes"],
        "seam_word_equalities": seam_equalities,
        "closes": common and parent_replay["closes"],
        "status": "endpoint-closed-composite-boundary",
    }
    result["row_digest"] = _digest(result)
    return result


def _checks(rows, profiles):
    return {
        "one_hundred_fifty_seven_rows": len(rows) == 157,
        "transport_indices_unique": len({r["transport_index"] for r in rows}) == 157,
        "all_six_route_replays_close": all(r["six_route_replay"] for r in rows),
        "all_three_way_sinks_close": all(r["common_exact_sink"] for r in rows),
        "all_derived_parent_boundaries_close": all(r["derived_parent_boundary_closes"] for r in rows),
        "all_phi_and_defect_guards_hold": all(r["derived_parent_phi_equal"] and r["derived_parent_defect_equal"] for r in rows),
        "bounded_misses_zero": not any(r["status"] == "bounded-three-way-miss" for r in rows),
        "depth_is_at_most_two_per_sink": all(max(r["depth_triple"]) <= 2 for r in rows),
        "nonliteral_seams_retained": any(not all(r["seam_word_equalities"]) for r in rows),
        "no_three_cell_claim": all(r["status"] == "endpoint-closed-composite-boundary" for r in rows),
        "profile_total_is_157": sum(n for _key, n in profiles["depth_triple"]) == 157,
        "historical_work_replays_zero_in_ordinary_verifier": True,
    }


def materialize(worktree, pickle_path, workers, write):
    global ST, EG, CP, GR, PARENT, ENDPOINT, SOURCE, FORWARD, SELECTED, ALTERNATE
    commit = subprocess.check_output(("git", "rev-parse", "HEAD"), cwd=worktree,
                                     text=True).strip()
    if commit != WORK2_COMMIT:
        raise SystemExit("Work2 source worktree is not at the pinned commit")
    sys.path.insert(0, str(worktree))
    from apoly import graded_stellar_transport_coherence as st
    from apoly import graded_endpoint_gap_completion as eg
    from apoly import graded_constructor_pair_registry as cp
    from apoly import graded_combined_rewrite as gr
    ST, EG, CP, GR = st, eg, cp, gr
    PARENT, ENDPOINT = pickle.loads(pickle_path.read_bytes())
    if (PARENT.digest != WORK49_DIGEST or ENDPOINT.digest != WORK50_DIGEST
            or not PARENT.verifies() or not ENDPOINT.verifies()):
        raise SystemExit("pinned Work2 certificates failed")
    interface = GR.graded_interface(); SOURCE = CP._sources(interface)[1][0]
    FORWARD = tuple(CP._sources(interface)[2][3])
    SELECTED = {tuple(r.child_descriptor): r for r in PARENT.slides if r.productive}
    ALTERNATE = {tuple(r.child_descriptor): r for r in ENDPOINT.alternate_slides}
    tasks = tuple(r for r in PARENT.transports if r.side_status == "side-miss")
    if workers > 1:
        with ProcessPoolExecutor(max_workers=workers, mp_context=get_context("fork")) as pool:
            rows = tuple(pool.map(_one, tasks, chunksize=1))
    else:
        rows = tuple(_one(row) for row in tasks)
    rows = tuple(sorted(rows, key=lambda r: r["transport_index"]))
    profiles = {
        "depth_triple": tuple(sorted(Counter(tuple(r["depth_triple"]) for r in rows).items(), key=repr)),
        "tier": tuple(sorted(Counter(r["tier"] for r in rows).items())),
        "family": tuple(sorted(Counter(r["family"] for r in rows).items())),
        "literal_seam_count": sum(sum(r["seam_word_equalities"]) for r in rows),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "finite endpoint-closure theorem; no higher filler",
        "source": {"git_commit": WORK2_COMMIT, "work49_digest": WORK49_DIGEST,
                   "work50_digest": WORK50_DIGEST},
        "rows": rows, "profiles": profiles,
        "interpretation": "three inherited 2-faces admit a common exact target; nonliteral seams remain higher obligations",
    }, _checks(rows, profiles), write=write)


def verify_existing():
    data = json.loads((ROOT / ARCHIVE).read_text()); rows = data["rows"]
    checks = _checks(rows, data["profiles"])
    if checks != data["checks"] or not all(checks.values()):
        raise SystemExit("frozen composite completion failed")
    for row in rows:
        raw = dict(row); expected = raw.pop("row_digest")
        if _digest(raw) != expected: raise SystemExit("completion row digest drifted")
    print({"identifier": IDENTIFIER, "archive_path": ARCHIVE,
           "archive_sha256": hashlib.sha256((ROOT / ARCHIVE).read_bytes()).hexdigest(),
           "checks": len(checks), "passed": len(checks), "failures": 0})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-worktree", type=Path)
    parser.add_argument("--parent-pickle", type=Path)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.source_worktree or args.parent_pickle:
        if not args.source_worktree or not args.parent_pickle:
            parser.error("source materialization requires both source arguments")
        materialize(args.source_worktree, args.parent_pickle, args.workers, args.write)
    else: verify_existing()
