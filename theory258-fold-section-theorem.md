# Correcting a graded fold section by its kernel homotopy

Let `q:C→D` be a degreewise surjective chain map of bounded finite-dimensional
complexes over Q. Let `i:K→C` denote its kernel inclusion. Choose a graded
section `s` of q, not assumed to commute with differentials. Suppose the actual
kernel has a contraction `h`, so `d_K h+h d_K=1_K`.

The failure `e=d_C s-s d_D` lies in K because q is a chain map and qs=1.
Write `e=i e_K`. Then

    d_K e_K + e_K d_D = 0.

Define

    s' = s - i h e_K.

The identity above gives

    d_C s' - s' d_D
      = i(e_K - d_K h e_K + h e_K d_D) = 0,

and `q s'=1_D` because qi=0. Thus s' is an actual chain-map section, not
merely a degreewise splitting or a matching dimension profile.

Let `P=1_C-s'q`. Since qP=0, there is a unique map `rP:C→K` with `i rP=P`.
It is a chain map because P and i are chain maps and i is injective. Therefore

    H = i h rP,
    d_C H + H d_C = i(d_K h+h d_K)rP = P.

This constructs a chain-homotopy inverse to q. The choice of s and h is not
canonical. For the normalized contraction used by the implementation, `h²=0`;
the additional identities `qH=0`, `Hs'=0`, and `H²=0` follow and are checked
on actual matrices.

Conversely, if q has a chain-homotopy inverse, it induces isomorphisms in
homology. The long exact sequence of `0→K→C→D→0` then gives `H*(K)=0`.
Over Q, Gaussian elimination constructs a contraction of every bounded
acyclic finite-dimensional complex. Thus, in precisely this category, kernel
acyclicity characterizes when the supplied surjective fold is a homotopy
equivalence. The implementation constructs the witnesses, rather than inferring
them from a source flag.

## Why the native witness is stronger than a rank check

The signed and edge-reordered factor-coordinate star has a nonzero graded
section defect. The kernel homotopy cancels it, producing explicit corrected
section and homotopy matrices. This is a composition of the signed-fold and
rational-contraction receivers. Its actual inputs, defects and identities are
retained in the constructor receipt; the ordinary old publication is unchanged.

If the kernel has nonzero rational homology, its cycle representatives are a
scoped obstruction for this particular fold. If only integral torsion survives,
rationalization can erase it: `Z --2→ Z` contracts over Q with homotopy 1/2
but not over Z. Neither real-valued ranks, observer vanishing, nor a registered
higher cell supplies the missing contraction in a different category.

This is established finite homological algebra made into a supplied-input
atlas mechanism. It does not claim a new general theorem of homological
algebra, a topological cell-like approximation, or a native Chow/solid filler.
Its new project contribution is the executable correction and its exact
composition/provenance boundary. `automatic_promotions=0`.

The selective Lean file `env-lean/EnvLean/Theory258SectionCorrection.lean`
checks two abstract noncommutative-ring identities used in the section repair,
with `propext` as its only printed axiom dependency. It suppresses the
heterogeneous domains and degree indices. It does **not** formalize the entire
typed chain-complex theorem, long exact sequence, Gaussian elimination, or the
implementation's matrix postconditions. Those remain the displayed mathematical
argument and exact computational checks, respectively.
