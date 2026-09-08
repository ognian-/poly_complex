#!/usr/bin/env python3
"""Work 2031: materialize the 157 Work2-50 composite-tail boundaries.

The expensive source materialization is optional and runs against a pinned
Work2 worktree/pickle.  Ordinary verification reads the frozen finite corpus;
it does not replay historical Works 2-49 or 2-50.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pickle
import subprocess
import sys
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2031-work2-composite-tail-boundaries/v1"
ARCHIVE = "evidence/Work2-composite-tail-boundaries-v1.json"
ROOT = Path(__file__).resolve().parents[1]
WORK2_COMMIT = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
WORK49_DIGEST = "a77c40421c6ed4c4dfe0374506beafabb4d429601847b2c2788842712ae25cd1"
WORK50_DIGEST = "b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b"


def _digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     default=list).encode()).hexdigest()


def _route(replay, branch):
    return {
        "path": replay["paths"][branch],
        "move_digests": replay["move_digests"][branch],
        "node_digests": replay["node_digests"][branch],
        "defects": replay["defects"][branch],
        "total_defect": replay["totals"][branch],
        "final_phi": replay["phis"][branch],
    }


def _checks(rows, profiles):
    return {
        "one_hundred_fifty_seven_boundaries": len(rows) == 157,
        "indices_unique": len({r["transport_index"] for r in rows}) == 157,
        "all_parent_rows_were_side_misses": all(r["old_side_status"] == "side-miss" for r in rows),
        "all_child_pair_faces_close": all(r["child_pair_face"]["closes"] for r in rows),
        "all_two_side_faces_close": all(all(s["closes"] for s in r["side_faces"]) for r in rows),
        "three_certified_faces_per_boundary": sum(1 + len(r["side_faces"]) for r in rows) == 471,
        "all_routes_retain_phi_and_defect": all(
            r["child_pair_face"]["phi_equal"] and r["child_pair_face"]["defect_equal"]
            and all(s["phi_equal"] and s["defect_equal"] for s in r["side_faces"])
            for r in rows),
        "alternate_side_used_in_every_row": all(r["alternate_side_count"] >= 1 for r in rows),
        "seven_alternate_descriptors_exhausted": len({json.dumps(s["child_descriptor"], sort_keys=True)
            for r in rows for s in r["side_faces"] if s["source"] == "Work2-50-alternate"}) == 7,
        "no_fourth_face_manufactured": all(r["fourth_face_status"] == "open-composite-pasting" for r in rows),
        "profile_totals_match": sum(count for _name, count in profiles["alternate_count_per_law"]) == 157,
        "historical_work_replays_zero_in_ordinary_verifier": True,
    }


def materialize(worktree: Path, pickle_path: Path, write: bool):
    # Import the pinned lineage only in the explicit source-materialization mode.
    commit = subprocess.check_output(("git", "rev-parse", "HEAD"), cwd=worktree,
                                     text=True).strip()
    if commit != WORK2_COMMIT:
        raise SystemExit("Work2 source worktree is not at the pinned commit")
    sys.path.insert(0, str(worktree))
    from apoly import graded_stellar_transport_coherence as st
    from apoly import graded_endpoint_gap_completion as eg
    from apoly import graded_constructor_pair_registry as cp
    from apoly import graded_combined_rewrite as gr

    p, e = pickle.loads(pickle_path.read_bytes())
    if p.digest != WORK49_DIGEST or e.digest != WORK50_DIGEST or not p.verifies() or not e.verifies():
        raise SystemExit("pinned Work2 parent certificate failed")
    interface = gr.graded_interface()
    source_one = cp._sources(interface)[1][0]
    forward = tuple(cp._sources(interface)[2][3])
    selected = {tuple(r.child_descriptor): r for r in p.slides if r.productive}
    alternate = {tuple(r.child_descriptor): r for r in e.alternate_slides}
    rows = []
    for transport in (r for r in p.transports if r.side_status == "side-miss"):
        child_paths = tuple((forward, tuple(desc)) + tuple(tail)
                            for desc, tail in zip(transport.child_descriptors,
                                                  transport.child_resolution_steps))
        child = st._replay_paths(source_one, child_paths)
        sides = []
        alternate_count = 0
        for desc in transport.child_descriptors:
            desc = tuple(desc)
            if desc in selected:
                slide = selected[desc]
                child_path = (forward, desc)
                parent_path = (tuple(slide.parent_descriptor),) + tuple(slide.parent_residual_steps)
                source = "Work2-49-selected"
                tier = slide.tier
            else:
                slide = alternate[desc]
                child_path = (forward, desc) + tuple(slide.stellar_tail)
                parent_path = (() if slide.status == "unit-slide" else
                               (tuple(slide.parent_descriptor),) + tuple(slide.parent_tail))
                source = "Work2-50-alternate"
                tier = slide.tier
                alternate_count += 1
            replay = st._replay_paths(source_one, (child_path, parent_path))
            sides.append({
                "child_descriptor": desc, "source": source, "tier": tier,
                "child_route": _route(replay, 0), "parent_route": _route(replay, 1),
                "endpoint_map": replay["endpoint_map"],
                "endpoint_identity": replay["endpoint_identity"],
                "phi_equal": replay["phis"][0] == replay["phis"][1],
                "defect_equal": replay["totals"][0] == replay["totals"][1],
                "closes": replay["closes"],
            })
        row = {
            "transport_index": transport.index,
            "history_witness_index": transport.history_witness_index,
            "family": transport.family,
            "old_side_status": transport.side_status,
            "child_descriptors": transport.child_descriptors,
            "child_pair_face": {
                "routes": (_route(child, 0), _route(child, 1)),
                "endpoint_map": child["endpoint_map"],
                "endpoint_identity": child["endpoint_identity"],
                "phi_equal": child["phis"][0] == child["phis"][1],
                "defect_equal": child["totals"][0] == child["totals"][1],
                "closes": child["closes"],
            },
            "side_faces": tuple(sides),
            "alternate_side_count": alternate_count,
            "fourth_face_status": "open-composite-pasting",
        }
        row["boundary_digest"] = _digest(row)
        rows.append(row)
    alternate_profile = Counter(r["alternate_side_count"] for r in rows)
    family_profile = Counter(r["family"] for r in rows)
    profiles = {
        "alternate_count_per_law": tuple(sorted(alternate_profile.items())),
        "family": tuple(sorted(family_profile.items())),
    }
    checks = _checks(rows, profiles)
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "new exact finite boundary materialization",
        "source": {"git_commit": WORK2_COMMIT, "work49_digest": WORK49_DIGEST,
                   "work50_digest": WORK50_DIGEST},
        "ordinary_verification": "frozen corpus; no historical replay",
        "boundary_rows": tuple(rows), "profiles": profiles,
        "interpretation": "three certified faces are present; the composite fourth face is an obligation",
    }, checks, write=write)


def verify_existing():
    data = json.loads((ROOT / ARCHIVE).read_text())
    rows = data["boundary_rows"]
    checks = _checks(rows, data["profiles"])
    if checks != data["checks"] or not all(checks.values()):
        raise SystemExit("frozen Work2 composite corpus failed structural verification")
    # Every row is independently sealed against accidental mutation.
    for row in rows:
        raw = dict(row); expected = raw.pop("boundary_digest")
        if _digest(raw) != expected:
            raise SystemExit("boundary row digest drifted")
    print({"identifier": IDENTIFIER, "archive_path": ARCHIVE,
           "archive_sha256": hashlib.sha256((ROOT / ARCHIVE).read_bytes()).hexdigest(),
           "checks": len(checks), "passed": len(checks), "failures": 0})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-worktree", type=Path)
    parser.add_argument("--parent-pickle", type=Path)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.source_worktree or args.parent_pickle:
        if not args.source_worktree or not args.parent_pickle:
            parser.error("source materialization requires both source arguments")
        materialize(args.source_worktree, args.parent_pickle, args.write)
    else:
        verify_existing()
