#!/usr/bin/env python3
"""Work-101 gate for exhaustive connectivity and minimal selection."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import minimal_generator_search as mg  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402
from apoly import tetra_generator_validation as tv  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp116 accepts no arguments")


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"FAIL: {label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def reseal_census(value: mg.ExhaustiveConnectivityCensus):
    return replace(value, census_digest=mg._sha256(value.canonical_payload))


def reseal_classification(value: mg.CandidatePresentationClassification):
    return replace(value, classification_digest=mg._sha256(value.canonical_payload))


def reseal_frontier(value: mg.MinimalSuccessFrontier):
    return replace(value, frontier_digest=mg._sha256(value.canonical_payload))


print("Experiment 116 -- Work-101 exhaustive minimal-generator search")

# Replay the predecessor before allocating the complete Work-101 census.  The
# order is load-bearing on memory-constrained runners because exp115 itself
# performs a nested fresh-cache exp114 replay.
with tempfile.TemporaryDirectory(prefix="apoly-exp116-predecessor-") as cache:
    predecessor_environment = os.environ.copy()
    predecessor_environment["PYTHONPYCACHEPREFIX"] = cache
    predecessor_environment["PYTHONDONTWRITEBYTECODE"] = "1"
    predecessor_environment["PYTHONHASHSEED"] = "0"
    predecessor = subprocess.run(
        [sys.executable, str(ROOT / "experiments/exp115_tetra_generator_validation.py")],
        cwd=ROOT,
        env=predecessor_environment,
        text=True,
        capture_output=True,
        check=False,
    )

report = mg.build_minimal_generator_search()
census = report.census
frontier = report.frontier
universe = pc.build_candidate_universe()
atomic = tv.build_atomic_generator_validation()


section("A. Exact full-universe classification")

check("A1 the complete Work-101 report verifies", report.verifies())
check("A2 the Work-100 atomic report remains exact",
      report.work100_report_digest == atomic.report_digest
      == mg.WORK100_REPORT_DIGEST)
check("A3 the Work-100 production source byte pin remains exact",
      report.work100_source_sha256 == mg.WORK100_SOURCE_SHA256)
check("A4 the complete exhaustive census verifies", census.verifies())
check("A5 every one of 65,536 candidates is semantically sound",
      report.candidate_count == census.semantic_sound_count == 65536)
check("A6 every one of 65,536 candidates is certified-carrier sound",
      report.candidate_count == census.carrier_sound_count == 65536)
check("A7 the connectivity partition is exact and total",
      census.connected_count == 35082
      and census.disconnected_count == 30454
      and census.connected_count + census.disconnected_count == 65536)
check("A8 the complete success-by-cardinality histogram is exact",
      census.connected_size_histogram == (
          0, 0, 2, 28, 185, 760, 2160, 4464, 6851,
          7810, 6508, 3912, 1720, 546, 119, 16, 1,
      ))
check("A9 the connected bitset stores exactly one bit per candidate",
      len(bytes.fromhex(census.connected_bitset_hex)) == 8192)
check("A10 the complete reachable table stores exactly one row per mask",
      len(census.reachable_state_bitsets) == 65536)


section("B. Third independent connectivity enumerator")

# This enumerator derives the graph only from state bit words, scans every
# selected edge repeatedly to fixed point, and never calls the production BFS
# or union-find helpers.
independent_edges = tuple(
    (left_index, right_index)
    for left_index, left in enumerate(universe.states)
    for right_index, right in enumerate(universe.states)
    if left_index < right_index
    and sum(a != b for a, b in zip(left.bits, right.bits)) == 1
)
state_lookup = {row.identifier: index for index, row in enumerate(universe.states)}
source_index = state_lookup[universe.source_state_identifier]
target_index = state_lookup[universe.target_state_identifier]
independent_reachable = []
independent_success = bytearray(8192)
independent_histogram = Counter()
for mask in range(65536):
    reachable = 1 << source_index
    previous = -1
    while previous != reachable:
        previous = reachable
        for edge_index, (left, right) in enumerate(independent_edges):
            if mask & (1 << edge_index):
                if reachable & (1 << left):
                    reachable |= 1 << right
                if reachable & (1 << right):
                    reachable |= 1 << left
    independent_reachable.append(reachable)
    if reachable & (1 << target_index):
        independent_success[mask // 8] |= 1 << (mask % 8)
        independent_histogram[mask.bit_count()] += 1

check("B1 the independently derived graph has the same sixteen ordered edges",
      independent_edges == mg._edge_indices(universe))
check("B2 fixed-point propagation matches every BFS reachable component",
      tuple(independent_reachable) == census.reachable_state_bitsets)
check("B3 fixed-point propagation matches the complete connected bitset",
      bytes(independent_success).hex() == census.connected_bitset_hex)
check("B4 the independently counted success total is 35,082",
      sum(independent_histogram.values()) == 35082)
check("B5 the independent cardinality histogram matches every bin",
      tuple(independent_histogram[index] for index in range(17))
      == census.connected_size_histogram)
check("B6 the production BFS and union-find equality flag is proved",
      census.bfs_union_find_agree)
check("B7 the exact reachable-table digest is frozen",
      census.reachable_table_digest
      == "80aa7f9398e751e7e5207f6a5040564a40a83a1bc9d0678b09bec43e744702ba")
check("B8 the exact connected-bitset digest is frozen",
      census.connected_bitset_digest
      == "91bef992a6d7eded048ed026a333fb5613405072b0470bb2d5703e15c0d7a02c")
check("B9 the complete path-or-cut classification stream is frozen",
      census.classification_stream_digest
      == "7ce403dd10d99ef1ff2aeb0e704ffafaafe45e1eff6a2bc8b6172a5b956ba2ee")
check("B10 the complete census digest is frozen",
      census.census_digest
      == "c4eb163889f41f76ad7cab836dba305148d767001ab199e6a806055245246b7e")


section("C. Representative exact path and cut certificates")

samples = {
    mask: mg.classify_candidate_presentation(mask, census)
    for mask in (0, 1, 17, 130, 65535)
}
check("C1 all five representative classifications independently verify",
      all(row.verifies() for row in samples.values()))
check("C2 the empty presentation has an exact source-component cut",
      samples[0].connectivity_status is mg.ConnectivityStatus.DISCONNECTED
      and samples[0].cut_witness is not None
      and samples[0].cut_witness.reachable_state_identifiers
      == (universe.source_state_identifier,))
check("C3 a singleton remains disconnected with no selected cut edge",
      samples[1].connectivity_status is mg.ConnectivityStatus.DISCONNECTED
      and samples[1].cut_witness is not None
      and samples[1].cut_witness.selected_crossing_generators == ())
check("C4 mask 0x0011 has the exact first two-step path",
      samples[17].path_witness is not None
      and samples[17].path_witness.state_identifiers == (
          "T0/v1/0000", "T0/v1/0001", "T0/v1/0011",
      )
      and samples[17].path_witness.generator_identifiers == (
          "H0/v1/0000--0001", "H0/v1/0001--0011",
      ))
check("C5 mask 0x0082 has the exact second two-step path",
      samples[130].path_witness is not None
      and samples[130].path_witness.state_identifiers == (
          "T0/v1/0000", "T0/v1/0010", "T0/v1/0011",
      )
      and samples[130].path_witness.generator_identifiers == (
          "H0/v1/0000--0010", "H0/v1/0010--0011",
      ))
check("C6 the full presentation uses the canonical lexicographic shortest path",
      samples[65535].path_witness is not None
      and samples[65535].path_witness.path_digest
      == samples[17].path_witness.path_digest)
check("C7 representative classification commitments are exact",
      tuple(samples[mask].classification_digest for mask in samples) == (
          "efd4c2daffce28054a3ec2034b79db8e0ce121e321f9436dc35d7752c62952db",
          "413e481e82f12ebee6455aecb78f3b0051f5a8b48e33ad87e7ee96e9e24f609a",
          "b07bdc083903d1a1598e6a8bf6fa3f5be26dbe8e440f70f58b516a1ff3e148ba",
          "3e0b1adf75b5786a119aeb14c83085df460ce3e80dae26b1c342e33d84c99427",
          "52d613a3dac197d6a610d06cf31739925c87e3d266f2f0537d50ee3235bb4e6c",
      ))
check("C8 invalid masks fail before classification",
      rejects(lambda: mg.classify_candidate_presentation(-1, census), ValueError, "mask")
      and rejects(lambda: mg.classify_candidate_presentation(65536, census), ValueError, "mask"))


section("D. Complete cardinality-minimal frontier")

check("D1 the minimal-success frontier independently verifies",
      frontier.verifies(census))
check("D2 endpoint Hamming distance gives a two-step lower bound",
      frontier.endpoint_hamming_distance == 2
      and frontier.maximum_bit_change_per_generator == 1
      and frontier.derived_generator_lower_bound == 2)
check("D3 all zero- and one-generator candidates are retained as failures",
      len(frontier.lower_rank_failure_masks) == 1 + 16 == 17
      and all(not census.reachable_state_bitsets[mask] & (1 << target_index)
              for mask in frontier.lower_rank_failure_masks))
check("D4 the smallest successful generator cardinality is exactly two",
      frontier.minimum_successful_generator_count == 2)
check("D5 the complete co-minimal success set contains exactly two masks",
      frontier.co_minimal_success_masks == (0x0011, 0x0082))
check("D6 both co-minimal rows retain exact verified path certificates",
      len(frontier.co_minimal_classifications) == 2
      and all(row.verifies()
              and row.connectivity_status is mg.ConnectivityStatus.CONNECTED
              and row.candidate.generator_count == 2
              for row in frontier.co_minimal_classifications))
check("D7 lexicographic selection happens only after complete retention",
      frontier.selected_mask == 0x0011
      and frontier.selected_classification == frontier.co_minimal_classifications[0]
      and "only after retaining every" in frontier.selection_rule)
check("D8 the selected presentation has exactly the intended generator pair",
      report.selected_for_work102.generator_identifiers == (
          "H0/v1/0000--0001", "H0/v1/0001--0011",
      ))
check("D9 the exact frontier digest is frozen",
      frontier.frontier_digest
      == "711d71c1a7f2a127057cb62d77da714cc8081c88588f07c946fff924606d624f")
check("D10 the exact Work-101 report digest is frozen",
      report.report_digest
      == "10cb5387f80680224cf6df2e7b081dd2d9acce03c934b259d6a0d08ee8671425")


section("E. Scope and obligation accounting")

check("E1 both remaining Work-99 obligations are now discharged",
      report.work99_obligations_discharged
      == universe.downstream_obligations[2:])
check("E2 selection repairs only the named certified endpoint witness",
      "repairs only the certified K0-to-G(empty) witness" in report.nonclaims[0])
check("E3 finite-universe minimality is not all-locality minimality",
      "not nonexistence or minimality among all finite local presentations"
      in report.nonclaims[1])
check("E4 Work 101 does not silently construct a computad",
      "does not yet construct the versioned computad" in report.nonclaims[2])
check("E5 one repaired pair proves no global downstream property",
      all(word in report.nonclaims[3]
          for word in ("universal normalization", "injectivity", "coherence", "FDT")))


section("F. Fully resealed adversarial mutations")

mutated_rows = list(census.reachable_state_bitsets)
mutated_rows[0] |= 1 << target_index
bad_rows = tuple(mutated_rows)
bad_census = replace(
    census,
    reachable_state_bitsets=bad_rows,
    reachable_table_digest=mg._sha256(bad_rows),
)
check("F1 resealing cannot forge one reachable component",
      not reseal_census(bad_census).verifies())

bad_bytes = bytearray.fromhex(census.connected_bitset_hex)
bad_bytes[0] ^= 1
bad_hex = bytes(bad_bytes).hex()
check("F2 resealing cannot flip one connectivity verdict bit",
      not reseal_census(replace(
          census,
          connected_bitset_hex=bad_hex,
          connected_bitset_digest=hashlib.sha256(bytes(bad_bytes)).hexdigest(),
      )).verifies())
check("F3 resealing cannot alter the connected/disconnected census",
      not reseal_census(replace(
          census, connected_count=35083, disconnected_count=30453
      )).verifies())
check("F4 resealing cannot alter one histogram bin",
      not reseal_census(replace(
          census,
          connected_size_histogram=(0, 0, 1) + census.connected_size_histogram[3:],
      )).verifies())
check("F5 resealing cannot claim the independent algorithms disagree",
      not reseal_census(replace(
          census, bfs_union_find_agree=False
      )).verifies())
check("F6 resealing cannot substitute a foreign classification stream",
      not reseal_census(replace(
          census, classification_stream_digest="0" * 64
      )).verifies())

check("F7 resealing cannot lower the Hamming-derived minimum",
      not reseal_frontier(replace(
          frontier, derived_generator_lower_bound=1
      )).verifies(census))
check("F8 resealing cannot omit the second co-minimal success",
      not reseal_frontier(replace(
          frontier,
          co_minimal_success_masks=frontier.co_minimal_success_masks[:1],
          co_minimal_classifications=frontier.co_minimal_classifications[:1],
      )).verifies(census))
check("F9 resealing cannot select the second row as lexicographically first",
      not reseal_frontier(replace(
          frontier,
          selected_mask=0x0082,
          selected_classification=frontier.co_minimal_classifications[1],
      )).verifies(census))
check("F10 resealing cannot omit a lower-rank failure",
      not reseal_frontier(replace(
          frontier, lower_rank_failure_masks=frontier.lower_rank_failure_masks[:-1]
      )).verifies(census))

selected = frontier.selected_classification
path = selected.path_witness
assert path is not None
bad_path = replace(path, state_identifiers=tuple(reversed(path.state_identifiers)))
bad_path = replace(bad_path, path_digest=mg._sha256(bad_path.canonical_payload))
bad_classification = reseal_classification(replace(
    selected, path_witness=bad_path
))
bad_minimal_rows = (bad_classification,) + frontier.co_minimal_classifications[1:]
bad_frontier = reseal_frontier(replace(
    frontier,
    co_minimal_classifications=bad_minimal_rows,
    selected_classification=bad_classification,
))
check("F11 resealing cannot reverse the selected path endpoints",
      not bad_frontier.verifies(census))

section("G. Fresh predecessor replay")

check("G1 exp115 replays in a fresh external cache",
      predecessor.returncode == 0
      and predecessor.stdout.rstrip().endswith("SUMMARY: 62 PASS, 0 FAIL"),
      predecessor.stderr[-500:])
check("G2 the nested predecessor replay also includes exact exp114 success",
      "F1 exp114 replays in a fresh external cache" in predecessor.stdout
      and "FAIL:" not in predecessor.stdout
      and not predecessor.stderr)


if PASS != 56:
    raise AssertionError(f"FAIL: expected exactly 56 checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
