import Mathlib

set_option linter.style.header false
set_option linter.checkUnivs false

/-!
# Virtual indexed release families

Pointwise release commutes with arbitrary reindexing, and a local right
inverse lifts pointwise to every index family.  These statements quantify over
the index type itself; they do not materialize its elements.
-/

namespace EnvLean.VirtualIndexedFamilies

open Function

variable {I J R S : Type*}

def mapFamily (q : R → S) (family : I → R) : I → S :=
  fun index => q (family index)

def reindex (equivalence : J ≃ I) (family : I → R) : J → R :=
  fun index => family (equivalence index)

theorem mapFamily_reindex (q : R → S) (equivalence : J ≃ I)
    (family : I → R) :
    mapFamily q (reindex equivalence family) =
      reindex equivalence (mapFamily q family) := by
  rfl

def mapSection (sigma : S → R) (family : I → S) : I → R :=
  fun index => sigma (family index)

theorem mapSection_rightInverse (q : R → S) (sigma : S → R)
    (localRightInverse : RightInverse sigma q) :
    RightInverse (mapSection (I := I) sigma) (mapFamily (I := I) q) := by
  intro family
  funext index
  exact localRightInverse (family index)

theorem tile_roundtrip (index tile : Nat) :
    (index / tile) * tile + index % tile = index := by
  simpa [Nat.mul_comm] using Nat.div_add_mod index tile

end EnvLean.VirtualIndexedFamilies
