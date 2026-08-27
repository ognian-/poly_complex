import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Kernel-pair Cech comparison cells

A map `q : A → S` supplies a kernel-pair edge whenever two points have the
same image.  Three points in one fiber supply a literal 2-simplex.  Its long
edge compares the composite of the two short edges with the direct edge.

The theorem below is deliberately local: it constructs and uniquely
determines the 2-cell filling a compatible inner horn.  It does not assert
that such cells were already present in any source complex.
-/

namespace EnvLean.CechComparisonCells

variable {A S : Type*}

@[ext]
structure KernelPair (q : A → S) where
  left : A
  right : A
  same : q left = q right

@[ext]
structure Cech2 (q : A → S) where
  a0 : A
  a1 : A
  a2 : A
  same01 : q a0 = q a1
  same12 : q a1 = q a2

def d0 {q : A → S} (cell : Cech2 q) : KernelPair q :=
  ⟨cell.a1, cell.a2, cell.same12⟩

def directEdge {q : A → S} (cell : Cech2 q) : KernelPair q :=
  ⟨cell.a0, cell.a2, cell.same01.trans cell.same12⟩

def d2 {q : A → S} (cell : Cech2 q) : KernelPair q :=
  ⟨cell.a0, cell.a1, cell.same01⟩

/-- Two kernel-pair edges with a shared middle vertex determine a Cech
2-simplex. -/
def fillInnerHorn {q : A → S} (left right : KernelPair q)
    (compatible : left.right = right.left) : Cech2 q where
  a0 := left.left
  a1 := left.right
  a2 := right.right
  same01 := left.same
  same12 := (congrArg q compatible).trans right.same

theorem fillInnerHorn_faces {q : A → S} (left right : KernelPair q)
    (compatible : left.right = right.left) :
    d2 (fillInnerHorn left right compatible) = left ∧
      d0 (fillInnerHorn left right compatible) = right := by
  constructor
  · rfl
  · apply KernelPair.ext
    · exact compatible
    · rfl

/-- The compatible inner horn has only one filler with those two faces. -/
theorem innerHorn_unique {q : A → S} (left right : KernelPair q)
    (compatible : left.right = right.left) (cell : Cech2 q)
    (leftFace : d2 cell = left) (rightFace : d0 cell = right) :
    cell = fillInnerHorn left right compatible := by
  apply Cech2.ext
  · exact congrArg KernelPair.left leftFace
  · exact congrArg KernelPair.right leftFace
  · exact congrArg KernelPair.right rightFace

end EnvLean.CechComparisonCells
