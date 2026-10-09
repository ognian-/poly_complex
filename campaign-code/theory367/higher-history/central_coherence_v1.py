"""Actual central-cover deformation retract and derived nonformality witness.

Every map is over the Laurent ring Z[T±1,Y±1]. Coefficients act on the
left, and row vectors multiply the boundary matrices on the right.
"""
import json
from pathlib import Path
import sympy as S

OUT = Path(__file__).resolve().parent
T, Y = S.symbols("T Y")
a, b = Y - 1, T - 1


def zero(M):
    return all(S.cancel(x) == 0 for x in M)


def enc(M):
    return [[str(S.factor(v)) for v in row] for row in M.tolist()]


def main():
    C = [None, S.Matrix([[a], [0], [b]]),
         S.Matrix([[0, a, 0], [b, T, -a], [0, b, 0]]),
         S.Matrix([[b, 0, -a]])]
    w = S.Matrix([[-b, a]])
    D = [None, S.Matrix([[a], [b]]), S.Matrix.vstack(a * w / T, b * w / T),
         S.Matrix([[b, -a]])]
    ranks = [1, 3, 3, 1]
    reduced_ranks = [1, 2, 2, 1]
    inclusion = [S.eye(1), S.Matrix([[1, 0, 0], [0, 0, 1]]),
                 S.Matrix([[1, -a / T, 0], [0, -b / T, 1]]), S.eye(1)]
    projection = [S.eye(1), S.Matrix([[1, 0], [-b / T, a / T], [0, 1]]),
                  S.Matrix([[1, 0], [0, 0], [0, 1]]), S.eye(1)]
    homotopy = [S.zeros(1, 3), S.Matrix([[0, 0, 0], [0, 1 / T, 0], [0, 0, 0]]),
                S.zeros(3, 1), S.zeros(1, 0)]
    for n in range(1, 4):
        assert zero(C[n] * projection[n - 1] - projection[n] * D[n])
        assert zero(D[n] * inclusion[n - 1] - inclusion[n] * C[n])
    for n in range(4):
        assert zero(inclusion[n] * projection[n] - S.eye(reduced_ranks[n]))
        dh = homotopy[n] * C[n + 1] if n < 3 else S.zeros(ranks[n])
        hd = C[n] * homotopy[n - 1] if n > 0 else S.zeros(ranks[n])
        assert zero(S.eye(ranks[n]) - projection[n] * inclusion[n] - dh - hd)
    for n in (2, 3):
        assert zero(D[n] * D[n - 1])
    augmented_C = [None] + [m.subs({T: 1, Y: 1}) for m in C[1:]]
    augmented_D = [None] + [m.subs({T: 1, Y: 1}) for m in D[1:]]
    hC = [ranks[n] - (augmented_C[n].rank() if n else 0)
          - (augmented_C[n + 1].rank() if n < 3 else 0) for n in range(4)]
    hD = [reduced_ranks[n] - (augmented_D[n].rank() if n else 0)
          - (augmented_D[n + 1].rank() if n < 3 else 0) for n in range(4)]
    assert hC == hD == [1, 2, 2, 1]
    # A free model for the purported split object Z ⊕ Z[1] is the direct
    #sum of the two-variable Koszul complex and its homological suspension.
    split_derived_augmentation = [1, 3, 3, 1]
    assert split_derived_augmentation != hC
    out = {"schema": "Theory367CentralCoverDerivedCoherence-v1", "automatic_promotions": 0,
           "ring": "Z[T±1,Y±1]", "side": "left coefficients; row boundary convention",
           "actual_source_basis": {"C1": ["y", "z", "t"], "C2": ["[y,z]", "tzyt^-1y^-1", "[t,z]"]},
           "original_boundaries": [enc(m) for m in C[1:]],
           "reduced_boundaries": [enc(m) for m in D[1:]],
           "reduced_basis": {"C1": ["y", "t"], "C2": ["r0-(Y-1)r1/T", "r2-(T-1)r1/T"]},
           "inclusion": [enc(m) for m in inclusion], "projection": [enc(m) for m in projection],
           "homotopy": [enc(m) for m in homotopy],
           "all_full_Laurent_chain_and_deformation_retract_equations": True,
           "actual_C_homology_over_Laurent": ["Z", "Z", "0", "0"],
           "derived_augmentation_actual_H": hC,
           "derived_augmentation_if_split_Z_plus_Z_shift1_H": split_derived_augmentation,
           "nonformal_over_Laurent_ring": True,
           "nonformal_reason": "Derived tensor with augmentation preserves isomorphisms. The free actual model has ranks1,2,2,1 after augmentation; a free split Koszul model has1,3,3,1.",
           "ordinary_native_pi1_faithfulness_obstruction": "Original3-skeleton of T4 has π1=Z4. Every Heis→π1(original) homomorphism kills z=[x,y], so no continuous original-target map is faithful on the Heis group.",
           "Euler_class_detector": "The actual augmented middle relation disk has coefficient1 on the central edge; derived coherence remembers this cancellation even after central holonomy is1.",
           "nonclaims": ["all possible enriched/derived higher receivers obstructed", "native third/fourth attachment added", "standing building map", "formal Lean proof of topology"]}
    (OUT / "central-coherence-receipt-v1.json").write_text(json.dumps(out, indent=2) + "\n")
    print("full Laurent deformation retract PASS; derived augmentation1,2,2,1 differs from split1,3,3,1")


if __name__ == "__main__":
    main()
