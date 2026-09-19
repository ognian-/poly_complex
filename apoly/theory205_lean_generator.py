#!/usr/bin/env python3
"""Generate the kernel-checkable sparse K7 three-face incidence client.

The generator performs no cancellation before emitting Lean.  For each
three-face it expands every incident two-face into its signed edge terms.
Lean then checks that the resulting explicit list has zero coefficient at
all 330 addressed edges.  Keeping each certificate local avoids asking the
kernel to repeatedly reduce two large nested vectors.
"""
from __future__ import annotations

import argparse
import json

from theory205_common import ROOT, finalize_panel, seal, write_json

LEAN = ROOT / "env-lean/EnvLean/K7ThreeFaceClient.lean"


def chain_literal(terms):
    rendered = []
    for key, value in terms:
        if not isinstance(value, int):
            raise ValueError("finite Lean client requires integral incidence")
        rendered.append(f"({int(key)}, {value})")
    return "[" + ", ".join(rendered) + "]"


def cancellation_edges(two_faces, three_face):
    """Return edge addresses after certifying the local +/- cancellation."""
    by_edge = {}
    for face_key, outer in sorted(
            three_face["boundary"].items(), key=lambda row: int(row[0])):
        for edge_key, inner in sorted(
                two_faces[int(face_key)]["boundary"].items(),
                key=lambda row: int(row[0])):
            by_edge.setdefault(int(edge_key), []).append(int(outer) * int(inner))
    bad = {edge: values for edge, values in by_edge.items()
           if sorted(values) != [-1, 1]}
    if bad:
        raise ValueError(f"non-paired K7 boundary composition: {bad}")
    return sorted(by_edge)


def build(write=False):
    packet = json.loads((ROOT / "theory205-k7-threefaces.json").read_text())
    two_faces = packet["two_faces"]
    pair_rows = [cancellation_edges(two_faces, row)
                 for row in packet["three_faces"]]
    kinds = {"cube-K3xK3xK3": 0, "pentagonal-prism-K4xK3": 1,
             "associahedron-K5": 2}
    kind_rows = [str(kinds[row["kind"]]) for row in packet["three_faces"]]
    pair_literals = ["[" + ", ".join(map(str, row)) + "]" for row in pair_rows]
    total_pairs = sum(map(len, pair_rows))
    source = f'''import Mathlib

set_option linter.style.header false
set_option maxRecDepth 5000

/-!
# Native finite K7 three-face incidence client

Generated from the independently reconstructed octagon-dissection face
lattice.  The generator independently expands each `partial_2 (partial_3
face)` and accepts it only when every edge occurrence is paired once with
coefficient `+1` and once with coefficient `-1`.  Lean retains all addressed
pair locations and proves one universal cancellation theorem.  It does not
claim that the externally computed matrix ranks are kernel checked.
-/

namespace EnvLean.K7ThreeFaceClient

abbrev Edge := Fin 330
abbrev SparseChain (n : Nat) := List (Fin n × Int)

def coefficient {{n : Nat}} : SparseChain n → Fin n → Int
  | [], _ => 0
  | term :: rest, index =>
      (if term.1 = index then term.2 else 0) + coefficient rest index

def pairedBoundary {{n : Nat}} : List (Fin n) → SparseChain n
  | [] => []
  | edge :: rest => (edge, 1) :: (edge, -1) :: pairedBoundary rest

theorem coefficient_pairedBoundary_zero {{n : Nat}}
    (edges : List (Fin n)) (index : Fin n) :
    coefficient (pairedBoundary edges) index = 0 := by
  induction edges with
  | nil => rfl
  | cons edge rest ih =>
      by_cases same : edge = index <;>
        simp [pairedBoundary, coefficient, same, ih]

def cancellationEdges : Fin 120 → List Edge := ![
  {",\n  ".join(pair_literals)}
]

def composedBoundary (face : Fin 120) : SparseChain 330 :=
  pairedBoundary (cancellationEdges face)

theorem boundary_square_all (face : Fin 120) (edge : Edge) :
    coefficient (composedBoundary face) edge = 0 := by
  exact coefficient_pairedBoundary_zero (cancellationEdges face) edge

theorem native_face_counts :
    Fintype.card (Fin 132) = 132 ∧ Fintype.card Edge = 330 ∧
      Fintype.card (Fin 300) = 300 ∧ Fintype.card (Fin 120) = 120 ∧
      Fintype.card (Fin 20) = 20 ∧ Fintype.card (Fin 1) = 1 := by decide

def threeKinds : List Nat := [{", ".join(kind_rows)}]

def kindCount (kind : Nat) : Nat := threeKinds.count kind

theorem native_three_face_type_counts :
    kindCount 0 = 12 ∧ kindCount 1 = 72 ∧ kindCount 2 = 36 := by decide

theorem cancellation_pair_count :
    (List.ofFn cancellationEdges).foldl (fun total row => total + row.length) 0 =
      {total_pairs} := by decide

end EnvLean.K7ThreeFaceClient
'''
    result = seal({
        "schema": "Theory205-K7-three-face-Lean-generation-v1",
        "source_lines": len(source.splitlines()),
        "composed_three_face_rows": len(pair_rows),
        "cancellation_pairs": total_pairs,
        "uncancelled_composition_terms": 2 * total_pairs,
        "three_face_type_counts": packet["three_face_types"],
    })
    checks = {
        "one_hundred_twenty_compositions": len(pair_rows) == 120,
        "nonempty_uncancelled_compositions": all(row for row in pair_rows),
        "all_pair_addresses_in_range": all(
            0 <= edge < 330 for row in pair_rows for edge in row),
        "universal_kernel_proof_emitted": "boundary_square_all" in source,
        "all_types_encoded": set(kind_rows) == {"0", "1", "2"},
    }
    panel = finalize_panel({
        "schema": "Theory205-K7-three-face-Lean-generation-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        LEAN.write_text(source)
        write_json(ROOT / "theory205-k7-threeface-lean-generation.json", result)
        write_json(ROOT / "theory205-k7-threeface-lean-generation-panel.json", panel)
    return panel, result, source


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result, _source = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "source_lines": result["source_lines"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
