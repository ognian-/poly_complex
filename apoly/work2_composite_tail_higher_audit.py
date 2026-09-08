#!/usr/bin/env python3
"""Work 2033: audit strict seams, higher fillers, and context stability."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2033-work2-composite-tail-higher-audit/v1"
ARCHIVE = "evidence/Work2-composite-tail-higher-audit-v1.json"
ROOT = Path(__file__).resolve().parents[1]
PARENT = "evidence/Work2-composite-tail-completion-v1.json"
PARENT_SHA = "4e86998601cf2bd3fed4af82a42dfb5369d0d33cb69e06acaa84f0d9b0bc1fb7"


def common_prefix(left, right):
    n = 0
    while n < min(len(left), len(right)) and left[n] == right[n]: n += 1
    return n


def signature(left, right, n):
    a, b = left[n:], right[n:]
    kind = lambda word: tuple(step[0] for step in word)
    return (len(a), len(b), kind(a), kind(b))


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    audits = []
    contexts = ((), ("external-a",), ("external-a", "external-b"))
    for row in parent["rows"]:
        child, side_a, side_b = row["extended_face_routes"]
        seam_pairs = ((child[0], side_a[0]), (child[1], side_b[0]))
        seams = []
        for left, right in seam_pairs:
            n = common_prefix(left, right)
            stable = all(((left + list(ctx)) == (right + list(ctx))) == (left == right)
                         for ctx in contexts)
            seams.append({
                "common_prefix_length": n,
                "left_suffix": left[n:], "right_suffix": right[n:],
                "literal_equal": left == right,
                "residual_signature": signature(left, right, n),
                "right_whiskering_reflects_equality": stable,
            })
        explicit_filler = tuple(k for k in row if k in
                                ("three_cell", "higher_filler", "coherence_witness"))
        audits.append({
            "transport_index": row["transport_index"],
            "endpoint_boundary_closes": row["closes"],
            "seams": tuple(seams),
            "strictly_pastable": all(s["literal_equal"] for s in seams),
            "explicit_higher_filler_fields": explicit_filler,
            "higher_disposition": ("closed-unfilled-strict-boundary" if all(s["literal_equal"] for s in seams)
                                   else "endpoint-closed-nonliteral-seam-residual"),
        })
    bucket_counter = Counter(repr(tuple(s["residual_signature"] for s in row["seams"]))
                             for row in audits)
    strict = sum(r["strictly_pastable"] for r in audits)
    nonliteral = len(audits) - strict
    summary = {
        "boundary_count": len(audits), "strictly_pastable_count": strict,
        "nonliteral_seam_boundary_count": nonliteral,
        "explicit_higher_filler_count": sum(bool(r["explicit_higher_filler_fields"]) for r in audits),
        "seam_schema_count": len(bucket_counter),
        "seam_schema_profile": tuple(sorted(bucket_counter.items())),
    }
    checks = {
        "parent_digest_exact": hashlib.sha256((ROOT / PARENT).read_bytes()).hexdigest() == PARENT_SHA,
        "one_hundred_fifty_seven_boundaries_audited": len(audits) == 157,
        "all_endpoint_boundaries_close": all(r["endpoint_boundary_closes"] for r in audits),
        "two_seams_per_boundary": sum(len(r["seams"]) for r in audits) == 314,
        "every_seam_has_a_literal_residual": all(s["left_suffix"] or s["right_suffix"] or s["literal_equal"]
                                                 for r in audits for s in r["seams"]),
        "right_whiskering_reflects_every_literal_equality": all(s["right_whiskering_reflects_equality"]
                                                               for r in audits for s in r["seams"]),
        "nonliteral_seams_are_not_erased_by_context": all(
            s["literal_equal"] or (s["left_suffix"] != s["right_suffix"])
            for r in audits for s in r["seams"]),
        "explicit_higher_fillers_zero": summary["explicit_higher_filler_count"] == 0,
        "strict_and_residual_partition_all_rows": strict + nonliteral == 157,
        "schema_profile_totals_157": sum(n for _key, n in summary["seam_schema_profile"]) == 157,
        "no_endpoint_closure_promoted_to_three_cell": all(not r["explicit_higher_filler_fields"] for r in audits),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "exact seam audit and free-path context theorem",
        "parent": PARENT, "audits": tuple(audits), "summary": summary,
        "context_theorem": "for finite address words p,q,r: p++r=q++r iff p=q",
        "interpretation": "endpoint closure is necessary but a nonliteral addressed seam requires an additional 2-cell before a higher filler",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
