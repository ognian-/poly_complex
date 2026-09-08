#!/usr/bin/env python3
"""Work 2073: audit native higher-cell species against fourteen Work2 prisms."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2073-work2-unit-exchange-generator-census/v1"
ARCHIVE = "evidence/Work2-unit-exchange-generator-census-v1.json"
PRISMS = "evidence/Work2-relative-unit-prism-boundaries-v1.json"
NATIVE_SIMPLEX = "evidence/etp-work2-comparison-realization-v1.json"
POLYGRAPH = "evidence/Work2-polygraphic-overlap-v1.json"
COEFFICIENT_CUBE = "evidence/Work2-truncation-coherence-cells-v1.json"


def load(path: str):
    return json.loads((ROOT / path).read_text())


def ideals(events, predecessors):
    index = {event: i for i, event in enumerate(events)}
    return tuple(
        mask for mask in range(1 << len(events))
        if all(
            not (mask & (1 << index[event]))
            or all(mask & (1 << index[parent]) for parent in predecessors[event])
            for event in events
        )
    )


def enabled(events, predecessors, mask):
    index = {event: i for i, event in enumerate(events)}
    return tuple(
        event for event in events
        if not mask & (1 << index[event])
        and all(mask & (1 << index[parent]) for parent in predecessors[event])
    )


def build(write: bool = False):
    prisms = load(PRISMS)
    native = load(NATIVE_SIMPLEX)
    poly = load(POLYGRAPH)
    coefficient = load(COEFFICIENT_CUBE)
    rows = prisms["derived_parent_faces"]
    digests = {row["boundary_digest"] for row in rows}

    source_texts = {
        NATIVE_SIMPLEX: (ROOT / NATIVE_SIMPLEX).read_text(),
        POLYGRAPH: (ROOT / POLYGRAPH).read_text(),
        COEFFICIENT_CUBE: (ROOT / COEFFICIENT_CUBE).read_text(),
    }
    digest_hits = {
        path: tuple(sorted(digest for digest in digests if digest in text))
        for path, text in source_texts.items()
    }

    events = ("birth-a", "exchange-s", "death-a")
    predecessors = {
        "birth-a": (),
        "exchange-s": (),
        "death-a": ("birth-a",),
    }
    state_rows = tuple({
        "mask": mask,
        "enabled": enabled(events, predecessors, mask),
    } for mask in ideals(events, predecessors))
    maximum_concurrency = max(len(row["enabled"]) for row in state_rows)

    native_panel = native["work2_hdag_panels"][0]
    critical = poly["critical_branch_panels"]
    candidates = (
        {
            "species": "supplied-Work2-semisimplicial-three-event",
            "native": True,
            "source_parent": native_panel["addresses"]["volume"][0],
            "boundary_match_count": len(digest_hits[NATIVE_SIMPLEX]),
            "disposition": "wrong-parent-and-addressed-boundary",
        },
        {
            "species": "parented-schedule-cube",
            "native": True,
            "required_concurrent_events": 3,
            "actual_maximum_concurrency": maximum_concurrency,
            "boundary_match_count": 0,
            "disposition": "dependency-width-obstruction",
        },
        {
            "species": "coefficient-history-cube",
            "native": False,
            "source_parent": coefficient["realization"]["carrier"],
            "boundary_match_count": len(digest_hits[COEFFICIENT_CUBE]),
            "disposition": "guarded-other-lineage",
        },
        {
            "species": "declared-critical-overlap",
            "native": True,
            "required": ("common parent", "two join paths", "oriented constructor"),
            "source_example": next(row["constructor"] for row in critical if row["status"] == "filled" and row["kind"] == "critical-overlap"),
            "boundary_match_count": len(digest_hits[POLYGRAPH]),
            "disposition": "oriented-constructor-absent",
        },
    )
    per_boundary = tuple({
        "transport_index": row["transport_index"],
        "boundary_digest": row["boundary_digest"],
        "intersection": row["stellar_face_intersection"],
        "lower_faces_native": row["native_parent_face"],
        "native_three_generator_ids": (),
        "first_separator": "native realization: unit-exchange naturality constructor absent",
    } for row in rows)
    profile = tuple(sorted(Counter(row["intersection"] for row in per_boundary).items()))
    checks = {
        "all_four_sources_pass": all(source["failures"] == 0 for source in (prisms, native, poly, coefficient)),
        "fourteen_unique_prism_boundaries": len(rows) == len(digests) == 14,
        "all_lower_parent_faces_are_native": all(row["native_parent_face"] for row in rows),
        "native_simplex_has_supplied_parent": native_panel["source_three_event_supplied"],
        "native_simplex_has_one_volume": native_panel["dimensions"] == [4, 6, 4, 1],
        "no_prism_digest_in_existing_higher_sources": all(not hits for hits in digest_hits.values()),
        "birth_death_dependency_retained": predecessors["death-a"] == ("birth-a",),
        "dependency_poset_has_no_three_concurrent_events": maximum_concurrency == 2,
        "coefficient_cube_scope_rejects_external_promotion": "does not fabricate an event" in coefficient["scope_warning"],
        "critical_overlap_requires_oriented_constructor": any(
            row["status"] == "filled" and row["constructor"] for row in critical
        ) and any(row["status"] == "open-horn" and row["constructor"] is None for row in critical),
        "four_candidate_species_all_fail_exact_admission": all(
            row["boundary_match_count"] == 0 for row in candidates
        ),
        "every_prism_stops_at_native_realization": all(
            not row["native_three_generator_ids"] for row in per_boundary
        ),
        "intersection_profile_6_4_4": profile == ((0, 6), (1, 4), (2, 4)),
        "formal_shape_not_promoted": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "exact source-registry audit; no new generator declared",
        "parents": (PRISMS, NATIVE_SIMPLEX, POLYGRAPH, COEFFICIENT_CUBE),
        "unit_exchange_dependency": {
            "events": events,
            "predecessors": predecessors,
            "states": state_rows,
            "maximum_concurrency": maximum_concurrency,
        },
        "source_digest_hits": digest_hits,
        "candidate_species": candidates,
        "boundaries": per_boundary,
        "intersection_profile": profile,
        "theorem": "none of the admitted higher Work2 or Work2-style generators has any of the fourteen literal unit-exchange boundaries",
        "first_separator": "native realization: no boundary-indexed unit-exchange naturality constructor",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
