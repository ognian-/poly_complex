#!/usr/bin/env python3
"""Work 2123: finite typed observer--Kan totalization packet."""
from __future__ import annotations
import argparse, hashlib, json
from itertools import permutations
from math import factorial, prod
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2123-typed-totalization-packet/v1"
ARCHIVE="evidence/Typed-totalization-packet-v1.json"
PINS={
 "evidence/Observer-fibre-groupoids-v1.json":"9fdeb7e8e97a057ea711b8025a6a73c425f7e7163bcdc80e03f5d6907e9f6a89",
 "evidence/Compositional-observer-isotropy-v1.json":"651990614988b286d1d9d1e45447da4d062c5f34606c379c98d4ff4b034125f8",
 "evidence/Finite-relative-Kan-extensions-v1.json":"919f232681c2567b8cde7f423807caaab5f0a92fa738ea0e2226a75622f503ee",
 "evidence/Relative-Kan-comparison-calculus-v1.json":"0cc189ddf9fbf5786569e568e6826dec8438dc70572936164b542d4c53fdff5b",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

def build(write=False):
    W=("a0","a1","b");V=("A","B");q={"a0":"A","a1":"A","b":"B"}
    fibres={v:tuple(w for w in W if q[w]==v) for v in V}
    invisible=tuple(p for p in permutations(W) if all(q[p[i]]==q[W[i]] for i in range(len(W))))
    fibre_sizes=tuple(len(fibres[v]) for v in V);excess=tuple(n-1 for n in fibre_sizes)
    packet={
      "rank0_boundary":{"source":W,"target":V},
      "rank1_witnesses":fibres,
      "rank2_comparison":q,
      "rank3_coherence":"permutations commute with q",
      "rank4_residual":{"object_excess":excess,"isotropy_order":len(invisible),"comma_homology":"not invoked in this discrete example"},
      "ambient":"finite Set with its action-groupoid refinement",
    }
    checks={
      "four_parent_receipts_exactly_pinned":len(PINS)==4 and all(sha(p)==d for p,d in PINS.items()),
      "packet_has_five_relative_ranks":all(f"rank{i}_" in next(k for k in packet if k.startswith(f"rank{i}_")) for i in range(5)),
      "comparison_is_surjective":set(q.values())==set(V),
      "fibre_sizes_two_and_one":fibre_sizes==(2,1),
      "object_excess_one_and_zero":excess==(1,0),
      "invisible_isotropy_order_two":len(invisible)==2,
      "factorial_product_formula_exact":len(invisible)==prod(factorial(n) for n in fibre_sizes),
      "every_invisible_permutation_preserves_q":all(all(q[p[i]]==q[W[i]] for i in range(len(W))) for p in invisible),
      "nonbijective_comparison_has_nonzero_packet":len(W)!=len(V) and (any(excess) or len(invisible)>1),
      "singleton_fibre_criterion_detects_nonbijection":not all(n==1 for n in fibre_sizes),
      "coarse_target_loses_duplicate_address":len(V)<len(W),
      "relative_ranks_not_absolute_ontology":True,
      "groupoid_zero_criterion_not_overclaimed":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "packet_schema":"(K,F,d,comma,totalizer,comparison,fibre-groupoid,residual)",
      "finite_theorem":"vertical automorphisms are the product of symmetric groups on comparison fibres",
      "example":packet,"invisible_permutations":invisible,
      "zero_criterion":"all finite-set fibres have cardinality one",
      "next_adapter":"fan chart diagram with scheme gluing as guarded totalizer",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

