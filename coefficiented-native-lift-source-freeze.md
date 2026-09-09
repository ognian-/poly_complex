# Source and laboratory freeze for coefficiented native lifting

Status: frozen at Work 2150.

## 1. Cellular coefficients

The source interface is a finite family of modules or chain complexes on the
cells of a complex, with restriction or extension maps following the declared
variance.  Cellular sheaves and cellular cosheaves are not interchanged.  The
computable finite model and derived-pushforward motivation are taken from
[Curry, *Sheaves, Cosheaves and Applications*](https://arxiv.org/abs/1303.3255).

The campaign uses total complexes of finite double complexes.  A spectral
sequence page is an observer of a filtered total complex, not an automatic
collapse theorem.  Pointwise Kan conventions remain those frozen in Theory
100.

## 2. Quotient stacks and inertia

A stacky toric carrier must include a stacky fan or an explicit quotient
groupoid.  The foundational source is
[Borisov--Chen--Smith](https://arxiv.org/abs/math/0309229).  For a quotient
stack `[X/G]`, inertia is computed from actual stabilizers of points in the
action groupoid, following the quotient-stack interface in the
[Stacks Project, Tag 06PA](https://stacks.math.columbia.edu/tag/06PA).

The finite quotient group `N_sigma/L_sigma` from Theory 100 remains a lattice
index unless an explicit action identifies it with a point stabilizer.

## 3. Cellular resolutions and Morse reduction

The Taylor carrier is interpreted as a cellular free resolution in the sense
of [Bayer--Sturmfels](https://arxiv.org/abs/alg-geom/9711023).  Reductions may
use discrete algebraic Morse matchings only when they are acyclic and preserve
the multidegree labels, following
[Batzies--Welker](https://doi.org/10.1515/crll.2002.012).  Critical cells alone
are not enough: inclusion, projection, and chain homotopy data are retained.

## 4. Cotangent and Fitting interfaces

For composable ring maps the cotangent carrier uses the distinguished
transitivity triangle recorded by the
[Stacks Project, Tag 08QR](https://stacks.math.columbia.edu/tag/08QR).
Fitting rank strata use minors of an explicitly presented finite module and
their base-change interface from
[Tag 0CZ3](https://stacks.math.columbia.edu/tag/0CZ3).  A displayed Jacobian
is called the cotangent complex only under an explicit presentation/lci
hypothesis.

## 5. Frozen finite fixtures

- Bare subdivision nerve: `C1=Z^2 -> C0=Z^3` with columns
  `(-1,1,0)` and `(-1,0,1)`, hence rational homology `(1,0)`.
- Coefficiented exceptional orbit complex:
  `C2=Z -> C1=Z -> C0=Z^2`, with `d2=0` and `d1=(1,-1)`, hence
  `(H0,H1,H2)=(Z,0,Z)`.
- Quotient action: `mu_2` acts on `A1` by `x -> -x`; zero has stabilizer
  `mu_2`, while a nonzero generic point does not.
- Work2 boundary module: fourteen addressed free generators with identity
  relative boundary matrix.
- BGP outside arrow: a rank-one map from dimension two to dimension one,
  with kernel dimension one and cokernel zero.
- Taylor laboratory: the five nonedges of the `C5` cycle and all 31 nonempty
  subsets.
- Rectangular exponent laboratory: `[[1,0,1],[0,1,1]]`, of rank two with a
  rank-one integral kernel.

These fixtures define cheap exact tests.  They are not a completeness claim
for constructible sheaves, toric stacks, cellular resolutions, cotangent
complexes, or native lift problems.
