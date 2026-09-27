# Theory288 independent variance check: equations (7) and (21)

Reviewer: blind/search agent, not the solid author. Scope is only the
ordinary algebraic variance and exact-sequence claims in sections2–4 and7
of `theory288-solid.md`; this is not a review of its later conormal
nonvanishing construction. No native module or source theorem was replaced
by a finite model. `automatic_promotions = 0`.

Equation (7) is correct. For LEFT modules, `a↦a c^n` is left-linear. Its
pushout along the left-linear map `a↦chi(a)lambda` is the stated quotient
of `H⊕A` by `(chi(a)lambda,-a c^n)`. Injectivity of right multiplication
proves the copy of H injects. The quotient map to `A/Ac^n` is surjective
and has exactly that copy as its kernel. The relation sign identifies
`[(0,c^n)]=[(lambda,0)]`, agreeing with the chosen positive Ext generator.

For the direct nonsplitting proof, a lift of `[1]` is
`[(h,1+b c^n)]`. Multiplication by c^n on the LEFT gives

    [(0,c^n+c^n b c^n)]
      = [(0,(1+c^n b)c^n)]
      = [(chi(1+c^n b)lambda,0)]
      = [(lambda,0)].

This explicitly keeps the required product order. In B_n, `c^n[1]=0`,
so a nonzero lambda obstructs a section. For lambda=0, the quotient is
`H⊕B_n` and splits. The author paragraph's scalar simplification is valid,
although the factor used in the displayed relation is `1+c^n b`, not
`1+b c^n`; both have augmentation1. The opposite proof uses left
multiplication on the free RIGHT module and the stated reversed relations.

Likewise `Hom_A(A,A)≅A` as a right module via `f↦f(1)`. Precomposing
`f_b(a)=ab` by `R_(c^n)` gives `a↦a c^n b`, so the differential is
LEFT multiplication `b↦c^n b`, not right multiplication. Its cokernel is
the right module `A/c^n A`, as in (9). Both regularity assumptions are
used in their correct sides, and finite-free biduality carries no solid
or completion comparison by itself.

For (21), apply Tor with the fixed right module H to the exact LEFT-module
sequence `0→K_n→B_n→H→0`. The relevant exact segment is

    Tor_2(H,B_n) → Tor_2(H,H) → Tor_1(H,K_n)
       → Tor_1(H,B_n) → Tor_1(H,H).

The first term is zero by the length-one free resolution. The fourth term
is H. The last arrow is the left-H-linear map `lambda↦lambda[c^n]` into
`I/I²`; for n>=2 it is zero because `c^n∈I²`. Therefore the middle segment
is exactly `0→Tor_2(H,H)→Tor_1(H,K_n)→H→0`. No flatness of H, vanishing
of `Tor_2(H,H)`, or nonvanishing of `[c]` is inferred. At n=1 the zero-map
step need not hold, so the n>=2 guard is indispensable. Reversing module
sides requires `K_n^right=I/c^nA` and reversed Tor inputs, as stated.

Conclusion: these ordinary algebraic claims pass this independent
receiver-local review. The remaining native-category and completion guards
are unchanged. No automatic promotion or benchmark discharge follows.
