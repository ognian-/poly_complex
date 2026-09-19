#!/usr/bin/env python3
"""Generate native TL4/TL6 noncrossing clients and affine action tables."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from theory204_common import ROOT, finalize_panel, seal, write_json

LEAN = ROOT / "env-lean/EnvLean/FiniteTLClients.lean"


def noncrossing_matchings(n):
    def rec(points):
        if not points:
            return [()]
        first, results = points[0], []
        for index in range(1, len(points), 2):
            second = points[index]
            for inside in rec(points[1:index]):
                for outside in rec(points[index+1:]):
                    results.append(((first, second),) + inside + outside)
        return results
    answer = []
    for pairs in rec(tuple(range(2*n))):
        partner = [None]*(2*n)
        for left, right in pairs:
            partner[left], partner[right] = right, left
        answer.append(tuple(partner))
    return sorted(answer)


def reconnect(partner, left, right):
    a, b = partner[left], right
    def swap(value):
        return b if value == a else a if value == b else value
    return tuple(swap(partner[swap(value)]) for value in range(len(partner)))


def tables(matchings):
    count = len(matchings[0]); lookup = {row: index for index, row in enumerate(matchings)}
    result = []
    for basis, partner in enumerate(matchings):
        row = []
        for generator in range(count):
            right = (generator + 1) % count
            target = reconnect(partner, generator, right)
            if target not in lookup:
                raise AssertionError((basis, generator, target))
            row.append((partner[generator] == right, lookup[target]))
        result.append(row)
    return result


def basis_name(size, index):
    return f"TL{size}Basis.b{index}"


def emit_basis(size, matchings, action):
    basis = f"TL{size}Basis"; point_count = size
    constructors = "\n  | ".join(f"b{i}" for i in range(len(matchings)))
    rows = []
    rows.append(f"inductive {basis} where\n  | {constructors}\n  deriving DecidableEq, Repr\n")
    elements = ", ".join(f"{basis_name(size, i)}" for i in range(len(matchings)))
    rows.append(f"instance : Fintype {basis} where\n")
    rows.append(f"  elems := {{{elements}}}\n")
    rows.append("  complete := by intro basis; cases basis <;> simp\n")
    rows.append(f"def partner{size} : {basis} → Fin {point_count} → Fin {point_count}\n")
    for index, partner in enumerate(matchings):
        rows.append(f"  | .b{index} => ![{', '.join(map(str, partner))}]\n")
    rows.append(f"\nnoncomputable def matching{size} (basis : {basis}) : Matching (Fin {point_count}) where\n")
    rows.append(f"  partner := Equiv.ofBijective (partner{size} basis) (by cases basis <;> decide)\n")
    rows.append(f"  noFixed := by intro point; cases basis <;> fin_cases point <;> decide\n")
    rows.append(f"  involutive := by intro point; cases basis <;> fin_cases point <;> decide\n\n")
    rows.append(f"def next{size} : Fin {point_count} → Fin {point_count} := ![{', '.join(str((i+1)%point_count) for i in range(point_count))}]\n\n")
    rows.append(f"def step{size} (generator : Fin {point_count}) : {basis} → Bool × {basis}\n")
    for b, row in enumerate(action):
        cells = ", ".join(f"({str(loop).lower()}, {basis_name(size, target)})" for loop, target in row)
        rows.append(f"  | .b{b} => ![{cells}] generator\n")
    rows.append("\n")
    return "".join(rows)


def build(write=False):
    tl4, tl6 = noncrossing_matchings(2), noncrossing_matchings(3)
    action4, action6 = tables(tl4), tables(tl6)
    rotation6 = []
    lookup6 = {row: i for i, row in enumerate(tl6)}
    for partner in tl6:
        rotated = [None]*6
        for point in range(6):
            rotated[(point+1)%6] = (partner[point]+1)%6
        rotation6.append(lookup6[tuple(rotated)])
    header = """import EnvLean.AnnularTLRotation
import EnvLean.AnnularTLNoncrossing
import Mathlib.Tactic

set_option linter.style.header false

/-!
# Native finite Temperley--Lieb clients

The Catalan bases are actual perfect matchings.  The finite action tables are
linked back to generic reconnection pointwise, and all affine quadratic,
neighbor, distant, and rotation laws below are kernel-decided finite theorems.
-/

namespace EnvLean.FiniteTLClients

open EnvLean.PerfectMatching
open EnvLean.AnnularTLAction

"""
    body = emit_basis(4, tl4, action4) + "\n" + emit_basis(6, tl6, action6)
    body += """
theorem tl4_card : Fintype.card TL4Basis = 2 := by decide
theorem tl6_card : Fintype.card TL6Basis = 5 := by decide

theorem matching4_noncrossing (basis : TL4Basis) :
    EnvLean.AnnularTLNoncrossing.Noncrossing (matching4 basis) := by
  intro first second
  cases basis <;> fin_cases first <;> fin_cases second <;>
    simp [EnvLean.AnnularTLNoncrossing.ChordsCross, matching4, partner4]

theorem matching6_noncrossing (basis : TL6Basis) :
    EnvLean.AnnularTLNoncrossing.Noncrossing (matching6 basis) := by
  intro first second
  cases basis <;> fin_cases first <;> fin_cases second <;>
    simp [EnvLean.AnnularTLNoncrossing.ChordsCross, matching6, partner6]

noncomputable def crossing4 : Matching (Fin 4) where
  partner := Equiv.ofBijective ![2, 3, 0, 1] (by decide)
  noFixed := by intro point; fin_cases point <;> decide
  involutive := by intro point; fin_cases point <;> decide

theorem crossing4_not_noncrossing :
    ¬ EnvLean.AnnularTLNoncrossing.Noncrossing crossing4 := by
  intro noncrossing
  exact noncrossing 0 1 (by
    simp [EnvLean.AnnularTLNoncrossing.ChordsCross, crossing4])

theorem step4_loop_correct (generator : Fin 4) (basis : TL4Basis) :
    (step4 generator basis).1 = decide (partner4 basis generator = next4 generator) := by
  fin_cases generator <;> cases basis <;> decide

theorem step6_loop_correct (generator : Fin 6) (basis : TL6Basis) :
    (step6 generator basis).1 = decide (partner6 basis generator = next6 generator) := by
  fin_cases generator <;> cases basis <;> decide

theorem step4_reconnect_correct (generator : Fin 4) (basis : TL4Basis) (point : Fin 4) :
    partner4 (step4 generator basis).2 point =
      ((matching4 basis).reconnect generator (next4 generator)).partner point := by
  fin_cases generator <;> cases basis <;> fin_cases point <;> decide

theorem step6_reconnect_correct (generator : Fin 6) (basis : TL6Basis) (point : Fin 6) :
    partner6 (step6 generator basis).2 point =
      ((matching6 basis).reconnect generator (next6 generator)).partner point := by
  fin_cases generator <;> cases basis <;> fin_cases point <;> decide

def run6 : List (Fin 6) → Nat × TL6Basis → Nat × TL6Basis
  | [], state => state
  | generator :: rest, (loops, basis) =>
      let result := step6 generator basis
      run6 rest (loops + if result.1 then 1 else 0, result.2)

theorem affine_quadratic (generator : Fin 6) (basis : TL6Basis) :
    let first := step6 generator basis
    let second := step6 generator first.2
    second.2 = first.2 ∧ second.1 = true := by
  fin_cases generator <;> cases basis <;> decide

theorem affine_neighbor (generator : Fin 6) (basis : TL6Basis) :
    run6 [generator, next6 generator, generator] (0, basis) =
      run6 [generator] (0, basis) := by
  fin_cases generator <;> cases basis <;> decide

def cyclicAdjacent6 (left right : Fin 6) : Bool :=
  right = next6 left || left = next6 right

theorem affine_distant (left right : Fin 6) (basis : TL6Basis)
    (distant : left ≠ right ∧ cyclicAdjacent6 left right = false) :
    run6 [left, right] (0, basis) = run6 [right, left] (0, basis) := by
  fin_cases left <;> fin_cases right <;> cases basis <;> simp_all [cyclicAdjacent6, next6, run6, step6]

"""
    body += "def rotate6 : TL6Basis → TL6Basis\n" + "".join(
        f"  | .b{i} => .b{target}\n" for i, target in enumerate(rotation6)) + "\n"
    body += """
def iterateRotate6 : Nat → TL6Basis → TL6Basis
  | 0 => id
  | steps + 1 => fun basis => rotate6 (iterateRotate6 steps basis)

theorem rotate6_period (basis : TL6Basis) : iterateRotate6 6 basis = basis := by
  cases basis <;> decide

theorem rotate6_generator_covariance (generator : Fin 6) (basis : TL6Basis) :
    (step6 generator basis).1 = (step6 (next6 generator) (rotate6 basis)).1 ∧
      rotate6 (step6 generator basis).2 =
        (step6 (next6 generator) (rotate6 basis)).2 := by
  fin_cases generator <;> cases basis <;> decide

/-- Scalar closure forgets the Catalan state; its noninjectivity is the exact
trace/cotrace information loss used as a fold guard. -/
def closureLoops6 (_basis : TL6Basis) : Nat := 3

theorem closureLoops6_not_injective : ¬ Function.Injective closureLoops6 := by
  intro injective
  have equality : TL6Basis.b0 = TL6Basis.b1 := injective rfl
  cases equality

end EnvLean.FiniteTLClients
"""
    source = header + body
    packet = seal({"schema": "Theory204-finite-TL-data-v1",
        "tl4_matchings": tl4, "tl6_matchings": tl6,
        "tl4_action": action4, "tl6_affine_action": action6,
        "tl6_rotation": rotation6, "counts": {"TL4": len(tl4), "TL6": len(tl6)}})
    checks = {"tl4_catalan_two": len(tl4) == 2, "tl6_catalan_five": len(tl6) == 5,
        "all_tl4_targets_closed": all(target < 2 for row in action4 for _loop, target in row),
        "all_tl6_targets_closed": all(target < 5 for row in action6 for _loop, target in row),
        "rotation_permutation": sorted(rotation6) == list(range(5)),
        "rotation_order_six": all((lambda b: [b := rotation6[b] for _ in range(6)] and b == i)(i) for i in range(5))}
    panel = finalize_panel({"schema": "Theory204-finite-TL-generation-panel-v1",
                            "data_digest": packet["digest"], "lean_lines": len(source.splitlines())}, checks)
    if write:
        LEAN.write_text(source)
        write_json(ROOT / "theory204-finite-tl-data.json", packet)
        write_json(ROOT / "theory204-finite-tl-generation-panel.json", panel)
    return panel


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))

if __name__ == "__main__": main()
