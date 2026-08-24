#!/usr/bin/env python3
"""Work-99 gate for the versioned post-Audit-4 campaign contract."""

from __future__ import annotations

from dataclasses import FrozenInstanceError, replace
import hashlib
import itertools
import json
import math
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import boundary_fibration as bf  # noqa: E402
from apoly import geometric_normalization as gn  # noqa: E402
from apoly import post_audit4_contracts as pc  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp114 accepts no arguments")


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


def reseal_baseline(value: pc.FrozenAudit4Baseline) -> pc.FrozenAudit4Baseline:
    return replace(value, baseline_digest=pc._sha256(value.canonical_payload))


def reseal_universe(value: pc.CandidateUniverse) -> pc.CandidateUniverse:
    return replace(value, universe_digest=pc._sha256(value.canonical_payload))


def reseal_contract(
    value: pc.PostAudit4CampaignContract,
) -> pc.PostAudit4CampaignContract:
    return replace(value, contract_digest=pc._sha256(value.canonical_payload))


print("Experiment 114 -- post-Audit-4 Work-99 contract gate")

contract = pc.build_post_audit4_contract()
baseline = contract.baseline
universe = contract.universe


section("A. Frozen Audit-4 boundary and version namespace")

check("A1 the complete Work-99 campaign contract verifies", contract.verifies())
check("A2 the frozen Audit-4 baseline independently verifies", baseline.verifies())
check("A3 the reviewed baseline commit and presentation are exact",
      baseline.commit == "e573d89"
      and baseline.accepted_presentation == "M_total/Work85/v1")
check("A4 the Work-84 semantic candidate digest remains frozen",
      baseline.work84_candidate_digest
      == "3d303ba9ac4120c63d3aed3f9f33902147dbda2c834a55d0c96ac872e965f481")
check("A5 the Work-85 empty-horizontal digest remains frozen",
      baseline.work85_horizontal_digest
      == "321c8f59cce8f0b7821d79a3f61868e813235aea83efc069c7d9b4bcc7d95b5d")
check("A6 the Work-85 total-presentation digest remains frozen",
      baseline.work85_total_digest
      == "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8")
check("A7 the successor family uses a distinct versioned namespace",
      contract.successor_presentation_family
      == "M_total/post-audit4/tetra-zero/v2"
      and contract.successor_presentation_family != contract.frozen_presentation)
check("A8 every immutable Audit-4 artifact verifies byte-for-byte",
      all(row.verifies(ROOT) for row in baseline.artifacts
          if row.mode is pc.FreezeMode.EXACT))
check("A9 ancestry surfaces retain their exact frozen prefixes",
      all(row.verifies(ROOT) for row in baseline.artifacts
          if row.mode is pc.FreezeMode.PREFIX))
check("A10 the frozen artifact registry has no duplicate path",
      len({row.path for row in baseline.artifacts}) == len(baseline.artifacts) == 15)

k0 = gn.all_zero_tetra_macroball()
g_empty = am.G(())
k0_carrier = bf.canonical_fibre_carrier(k0)
g_empty_carrier = bf.canonical_fibre_carrier(g_empty)
check("A11 K0 and G(empty) retain distinct exact macroball digests",
      k0.canonical_digest() == baseline.k0_macroball_digest
      and g_empty.canonical_digest() == baseline.g_empty_macroball_digest
      and baseline.k0_macroball_digest != baseline.g_empty_macroball_digest)
check("A12 the endpoint label words are exactly 0000 and 0011",
      tuple(vertex.label.kind.value for vertex in k0.semantic.vertices)
      == ("zero", "zero", "zero", "zero")
      and tuple(vertex.label.kind.value for vertex in g_empty.semantic.vertices)
      == ("zero", "zero", "one", "one"))
check("A13 both endpoint carriers certify independently",
      k0_carrier.verifies() and g_empty_carrier.verifies())
check("A14 their combinatorial carrier snapshot is literally equal",
      k0_carrier.carrier == g_empty_carrier.carrier
      and k0_carrier.carrier.digest == baseline.common_carrier_digest)
check("A15 the old separating incidence profiles remain unequal",
      baseline.k0_constant_incidence_profile == (12, 0, 0)
      and baseline.g_empty_constant_incidence_profile == (6, 6, 0))


section("B. Two independent finite-universe enumerations")

check("B1 the candidate universe verifies", universe.verifies())

# Independent state enumerator: scan the sixteen binary integers rather than
# using the production cartesian-product helper.
independent_bits = tuple(
    tuple((mask >> shift) & 1 for shift in (3, 2, 1, 0))
    for mask in range(16)
    if mask.bit_count() <= 2
)
production_bits = tuple(row.bits for row in universe.states)
check("B2 the integer-mask state enumerator agrees exactly",
      independent_bits == production_bits)
check("B3 the closed Phi-zero binary tetra state census has size eleven",
      len(production_bits) == 1 + 4 + math.comb(4, 2) == 11)
check("B4 every state identifier is a canonical literal bit word",
      tuple(row.identifier for row in universe.states)
      == tuple(f"T0/v1/{''.join(map(str, bits))}" for bits in independent_bits))
check("B5 every state replays its exact macroball constructor",
      all(row.verifies() and row.macroball_digest
          == pc.tetra_macroball(row.bits).canonical_digest()
          for row in universe.states))
check("B6 the source state is exact K0",
      pc.tetra_macroball(pc.K0_BITS) == k0
      and universe.source_state_identifier == "T0/v1/0000")
check("B7 the target state is exact G(empty)",
      pc.tetra_macroball(pc.G_EMPTY_BITS) == g_empty
      and universe.target_state_identifier == "T0/v1/0011")

# Independent edge enumerator: scan all ordered state pairs and impose the
# one-bit/weight orientation directly.
independent_edges = tuple(
    (left, right)
    for left in independent_bits
    for right in independent_bits
    if sum(a != b for a, b in zip(left, right)) == 1
    and sum(left) + 1 == sum(right)
)
production_edges = tuple((row.lower_bits, row.upper_bits) for row in universe.generators)
check("B8 the ordered-pair edge enumerator agrees exactly",
      tuple(sorted(independent_edges)) == production_edges)
check("B9 the Hamming graph has exactly sixteen reversible edges",
      len(production_edges) == 4 + 4 * 3 == 16)
check("B10 generator identifiers are unique and canonical",
      len({row.identifier for row in universe.generators}) == 16
      and tuple(row.identifier for row in universe.generators)
      == tuple(sorted(row.identifier for row in universe.generators)))
check("B11 every generator changes one semantic label and three incidences",
      all(row.changed_semantic_vertices == 1
          and row.changed_face_incidences == 3 for row in universe.generators))
check("B12 every generator inspects exactly the fixed closed tetrahedron",
      all(row.inspected_semantic_vertices == 4
          and row.inspected_macrofaces == 4
          and row.inverse_closed for row in universe.generators))
check("B13 every generator passes its purely syntactic Work-99 contract",
      all(row.verifies() for row in universe.generators))


section("C. Exact power set and frozen minimality order")

check("C1 the candidate-presentation universe is exactly 2^16",
      universe.presentation_count == 2 ** len(universe.generators) == 65536)
check("C2 minimality is cardinality then lexicographic generator IDs",
      universe.minimality_order
      == ("generator-cardinality", "lexicographic-generator-identifiers"))

mask_stream = pc.iter_presentations_by_mask(universe)
combination_stream = pc.iter_presentations_by_combinations(universe)
stream_hash = hashlib.sha256()
stream_count = 0
first = None
last = None
previous_rank = None
rank_monotone = True
streams_equal = True
mask_or = 0
mask_xor = 0
size_histogram = [0] * 17
for left, right in itertools.zip_longest(mask_stream, combination_stream):
    if left is None or right is None or left.canonical_payload != right.canonical_payload:
        streams_equal = False
        break
    if first is None:
        first = left
    last = left
    if previous_rank is not None and previous_rank > left.rank_key:
        rank_monotone = False
    previous_rank = left.rank_key
    stream_hash.update(json.dumps(
        (left.mask, left.generator_identifiers),
        separators=(",", ":"),
    ).encode("ascii"))
    stream_count += 1
    mask_or |= left.mask
    mask_xor ^= left.mask
    size_histogram[left.generator_count] += 1

check("C3 mask sorting and combination generation give the same full stream",
      streams_equal and stream_count == 65536)
check("C4 the complete stream is monotone in the frozen rank order", rank_monotone)
check("C5 the first candidate is the empty presentation",
      first is not None and first.mask == 0 and first.generator_identifiers == ())
check("C6 the last candidate is the full presentation",
      last is not None and last.mask == 65535 and last.generator_count == 16)
check("C7 the size histogram is the exact row of binomial coefficients",
      tuple(size_histogram) == tuple(math.comb(16, size) for size in range(17)))
check("C8 the aggregate mask OR visits every generator bit",
      mask_or == 65535)
check("C9 the aggregate mask XOR has the expected even-coverage value",
      mask_xor == 0)
check("C10 the independently streamed universe digest is frozen",
      stream_hash.hexdigest()
      == "d197e8539cd3502071785db4a6c9446d2a78276c7448f32ab5b9090511173639",
      stream_hash.hexdigest())

empty = pc.candidate_from_mask(0, universe)
full = pc.candidate_from_mask(65535, universe)
singleton = pc.candidate_from_mask(1, universe)
check("C11 representative empty/singleton/full candidates verify",
      empty.verifies(universe) and singleton.verifies(universe) and full.verifies(universe))
check("C12 candidate IDs retain the version family and four-digit masks",
      empty.identifier.endswith("candidate-0000")
      and full.identifier.endswith("candidate-ffff"))
check("C13 invalid and non-integral masks are rejected",
      rejects(lambda: pc.candidate_from_mask(-1, universe), ValueError, "sixteen-bit")
      and rejects(lambda: pc.candidate_from_mask(65536, universe), ValueError, "sixteen-bit")
      and rejects(lambda: pc.candidate_from_mask(True, universe), ValueError, "sixteen-bit"))


section("D. Proof debts and campaign dependency graph")

check("D1 Work 99 leaves exactly four downstream universe obligations",
      len(universe.downstream_obligations) == 4)
check("D2 semantic and carrier classification are assigned to Work 100",
      all(row.startswith("Work100") for row in universe.downstream_obligations[:2]))
check("D3 exhaustive connectivity and minimum proofs are assigned to Work 101",
      all(row.startswith("Work101") for row in universe.downstream_obligations[2:]))
check("D4 Work 99 explicitly accepts no generator yet",
      universe.nonclaims[0]
      == "Work99 accepts no generator as semantically or geometrically sound")
check("D5 the universe has no all-finite-locality quantifier",
      "does not quantify over all finite local schema presentations"
      in universe.nonclaims[1])
check("D6 K0 repair is not universal kernel completeness",
      "not by itself prove universal normalization or kernel completeness"
      in universe.nonclaims[2])
check("D7 all ten stages use Work-plus-fifteen experiment numbering",
      tuple((row.work, row.experiment) for row in contract.stages)
      == tuple((work, work + 15) for work in range(99, 109)))
check("D8 the Work dependency graph is forward and closed",
      all(dependency < row.work for row in contract.stages
          for dependency in row.dependencies)
      and set(contract.stages[-1].dependencies) == set(range(99, 108)))
check("D9 every stage has unique artifacts and its own Work log last",
      all(row.verifies() for row in contract.stages)
      and len({path for row in contract.stages for path in row.artifacts})
      == sum(len(row.artifacts) for row in contract.stages))
check("D10 no abandoned work2 lineage enters the campaign manifest",
      not any("work2" in path for row in contract.stages for path in row.artifacts))
check("D11 theory and ledger ancestry use separate versioned extensions",
      contract.lineage_surfaces[:4] == (
          "theory-1.md (frozen ancestry)",
          "theory-2.md (versioned extension)",
          "theorem-ledger.json (frozen ancestry)",
          "theorem-ledger-2.json (versioned extension)",
      ))


section("E. Fully resealed adversarial mutations")

bad_total = replace(baseline, work85_total_digest="0" * 64)
check("E1 resealing cannot change the frozen Work-85 presentation",
      not reseal_baseline(bad_total).verifies())
bad_profile = replace(baseline, k0_constant_incidence_profile=(6, 6, 0))
check("E2 resealing cannot merge the old endpoint profiles",
      not reseal_baseline(bad_profile).verifies())
bad_artifacts = replace(baseline, artifacts=baseline.artifacts[:-1])
check("E3 resealing cannot omit a frozen ancestry artifact",
      not reseal_baseline(bad_artifacts).verifies())

bad_state = replace(universe.states[0], hamming_weight=1)
bad_state_universe = replace(universe, states=(bad_state,) + universe.states[1:])
check("E4 resealing cannot forge a state weight",
      not reseal_universe(bad_state_universe).verifies())
bad_generator = replace(universe.generators[0], changed_face_incidences=2)
bad_generator_universe = replace(
    universe, generators=(bad_generator,) + universe.generators[1:]
)
check("E5 resealing cannot forge generator locality",
      not reseal_universe(bad_generator_universe).verifies())
check("E6 resealing cannot delete one generator and shrink the power set",
      not reseal_universe(replace(
          universe,
          generators=universe.generators[:-1],
          presentation_count=2 ** 15,
      )).verifies())
check("E7 resealing cannot redirect the target away from G(empty)",
      not reseal_universe(replace(
          universe, target_state_identifier=universe.states[-1].identifier
      )).verifies())
check("E8 resealing cannot reverse the declared minimality order",
      not reseal_universe(replace(
          universe, minimality_order=tuple(reversed(universe.minimality_order))
      )).verifies())
check("E9 resealing cannot discharge a Work-100 obligation in Work 99",
      not reseal_universe(replace(
          universe, downstream_obligations=universe.downstream_obligations[1:]
      )).verifies())
check("E10 resealing cannot erase the all-locality nonclaim",
      not reseal_universe(replace(
          universe, nonclaims=universe.nonclaims[:1] + universe.nonclaims[2:]
      )).verifies())

bad_stage = replace(contract.stages[1], dependencies=())
check("E11 resealing cannot remove the Work-100 dependency on Work 99",
      not reseal_contract(replace(
          contract, stages=(contract.stages[0], bad_stage) + contract.stages[2:]
      )).verifies())
check("E12 resealing cannot reuse the frozen presentation as the successor",
      not reseal_contract(replace(
          contract, successor_presentation_family=contract.frozen_presentation
      )).verifies())
check("E13 resealing cannot route the lineage through work2 files",
      not reseal_contract(replace(
          contract,
          lineage_surfaces=contract.lineage_surfaces + ("work2-99.md",),
      )).verifies())
check("E14 frozen records reject ordinary mutation",
      rejects(lambda: setattr(universe, "presentation_count", 1), FrozenInstanceError))
check("E15 malformed tetra states are rejected before construction",
      rejects(lambda: pc.tetra_macroball((0, 0, 0, 1, 1)), ValueError, "four bits")
      and rejects(lambda: pc.tetra_macroball((1, 1, 1, 0)), ValueError, "weight"))


section("F. Exact contract commitments")

check("F1 the frozen baseline digest is exact",
      baseline.baseline_digest
      == "9734fa88100570df645cac14b1fe33969a5599178d8cfcc2a25c02617ef26317")
check("F2 the candidate-universe digest is exact",
      universe.universe_digest
      == "3af1dd8f79ee4b1e94cf65d958f4947cb81858414ced4c7d7b779d1e876f19ca")
check("F3 the complete campaign-contract digest is exact",
      contract.contract_digest
      == "a8c6eccdb7b48d21bacd48568c4c89941b84687b048f7a8760c34909448c40a3")


if PASS != 70:
    raise AssertionError(f"FAIL: expected exactly 70 checks, observed {PASS}")
print(f"\nSUMMARY: {PASS} PASS, 0 FAIL", flush=True)
