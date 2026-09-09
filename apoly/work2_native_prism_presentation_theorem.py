#!/usr/bin/env python3
"""Work 2512: seal the native Work2 prism presentation theorem."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from relative_presentation_descent_common import emit

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/Work2-native-prism-incidence-v1.json": "c5a71c2a249ec3852eef9c74e1fdc5ea4b160e1f6f16ce8dc843c29c2d25505e",
    "evidence/Work2-native-prism-homology-v1.json": "6d77b383ecfa802b683989d0d7f7701a18972f1477d33c16d3ce32b213f733e7",
    "evidence/Work2-prism-dual-observers-v1.json": "44b4c5064b73ae920124ad923290e330159cb63279222b127e30c8ae73c03b27",
    "evidence/Work2-schedule-dimension-obstruction-v1.json": "8187aaf28a2ccfd084d6c8d26a37baa3b768fac8d52711e9ce777a4616634936",
    "evidence/Work2-actual-free-attachment-v1.json": "5257bac2bf03816857c14ac6cc06278106f3efb38310ce65cc7da0f3062aad87",
    "evidence/Work2-prism-context-strata-v1.json": "e0215527ad585b4415eeb4dd913d0339533b55b8f4a9f70761c1fb4b65753030",
}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parents = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    incidence = parents["evidence/Work2-native-prism-incidence-v1.json"]
    homology = parents["evidence/Work2-native-prism-homology-v1.json"]
    dual = parents["evidence/Work2-prism-dual-observers-v1.json"]
    schedule = parents["evidence/Work2-schedule-dimension-obstruction-v1.json"]
    attachment = parents["evidence/Work2-actual-free-attachment-v1.json"]
    contexts = parents["evidence/Work2-prism-context-strata-v1.json"]
    text = (ROOT / "work2-native-prism-presentation-theorem.md").read_text()
    checks = {
        "six_parent_receipts_pinned": all(sha(path) == digest for path, digest in PINS.items()),
        "six_parent_receipts_pass": all(row["failures"] == 0 for row in parents.values()),
        "native_incidence_counts_41_54_14": tuple(incidence["ranks"][key] for key in ("routes", "faces", "packet_cycles")) == (41, 54, 14),
        "integral_cycle_lattice_Z14": homology["chord_minor_determinant"] in (-1, 1),
        "registry_comparison_isomorphism": "isomorphically" in homology["comparison"],
        "fourteen_delta_observers": dual["pairing"] == [[int(i == j) for j in range(14)] for i in range(14)],
        "native_schedule_dimension_two": schedule["cubical_complex"]["cell_counts"][-1] == 0,
        "native_schedule_contractible": schedule["cubical_complex"]["homology_ranks"] == [1, 0, 0],
        "actual_boundary_shape_54_by_14": attachment["actual_relative_chain"]["face_rank"] == 54 and attachment["actual_relative_chain"]["filler_rank"] == 14,
        "free_attachment_kills_exact_cycle_lattice": attachment["homology"]["after_attachment_H1"] == attachment["homology"]["after_attachment_H2"] == 0,
        "finite_free_minimum_fourteen": "at least fourteen" in contexts["minimality"],
        "strata_do_not_reduce_rank": tuple(contexts["strata"][str(i)]["rank"] for i in range(3)) == (6, 4, 4),
        "theorem_states_provenance_boundary": "source-native" in text and "provenance distinction" in text,
        "theorem_does_not_ban_future_ontology": "noncubical naturality constructor" in text.replace("\n", " "),
    }
    return emit(2512, "Work2-native-prism-presentation-theorem", {
        "parents": tuple(PINS),
        "statement": {
            "native_fragment": "connected 41-route, 54-face incidence graph with H1=Z^14",
            "basis": "the fourteen UX packet cycles are an integral basis",
            "observers": "fourteen private-chord co-observers give the identity pairing",
            "source_separator": "the event schedule is a two-square disk and the frozen registry has no matching noncubical generator",
            "extension": "the actual 54-by-14 free boundary kills precisely H1 and collapses the filled realization to a tree",
            "minimality": "fourteen generators are necessary in the finite-free cellular class; one parameterized schema suffices syntactically",
        },
        "verdict": "native obstruction proved in the frozen source fragment; exact formal relative repair constructed with provenance retained",
        "future_frontier": "seek a semantically compelled noncubical unit--exchange naturality 3-constructor, not another untyped filler token",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
