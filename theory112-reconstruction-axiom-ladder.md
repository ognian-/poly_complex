# Theory 112 reconstruction axiom ladder

Status: typed promotion gate. Date: 2026-09-10.

## Rank S0 -- represented operator datum

The bottom object is a tuple

\[
(\mathcal A,H,\pi,D;\operatorname{Dom}D)
\]

with an involutive algebra, a Hilbert space, a faithful star representation,
and a densely defined operator with a declared domain. No analytic property is
inferred from the notation.

The three first analytic questions are compact resolvent, bounded
commutators, and self-adjointness; a faithful star representation alone
settles none of them.

## Rank S1 -- spectral triple

Promotion requires:

1. `D` is self-adjoint;
2. `(D-i)^{-1}` is compact, equivalently a compact resolvent condition in the
   declared convention; and
3. the commutators `[D,pi(a)]`, initially defined on `Dom(D)`, extend to
   bounded operators for every `a` in the declared dense algebra.

The representation and dense algebra are part of the object. Replacing either
may change its Lipschitz seminorm while leaving the matrix spectrum of `D`
unchanged.

## Rank S2 -- dimension and smoothness

For a declared positive integer `p`, Connes' first five reconstruction
conditions are kept as individually addressed gates.

1. **Dimension:** characteristic values of the resolvent have the required
   `O(n^(-1/p))` asymptotics.
2. **Order one:** `[[D,f],g]=0` for all `f,g` in the commutative algebra.
3. **Regularity:** `a` and `[D,a]` lie in every iterated domain of
   `delta(T)=[|D|,T]`.
4. **Orientability:** a Hochschild `p`-cycle maps under `pi_D` to `1` in odd
   dimension or to the grading in even dimension.
5. **Finiteness and absolute continuity:** `H_infinity`, the intersection of
   all domains of powers of `D`, is a finite projective algebra module with
   the required noncommutative-integral Hermitian pairing.

Strong regularity and the precise multiplicity hypothesis used by the pinned
theorem remain explicit refinements. They are not reconstructed from a finite
list of eigenvalues.

## Rank S3 -- independent enrichments

- **Even grading** is a self-adjoint involution commuting with the algebra and
  anticommuting with `D`.
- **Real structure** is an antiunitary `J` with its dimension-dependent signs
  and the appropriate commutant/order-one conditions.
- **Duality or fundamental-class data** belongs to K-homology/KK-theory and is
  not a synonym for orientability.

Real structure and Even grading are independent optional enrichments until a
source theorem requires them.

## Rank S4 -- commutative reconstruction datum

Only a commutative triple satisfying the pinned strengthened conditions may
enter the Connes reconstruction receiver. The conclusion is a smooth oriented
compact manifold, a Dirac-type operator, and a Riemannian metric. Spin or
spin-c structure needs its additional hypotheses and is not silently added.

## Residual rule

A finite carrier may pass S1 for elementary reasons but does not ascend to S2
or S4 without the nonautomatic hypotheses. For every candidate, the first
failed gate becomes a residual signature. Passing a later-looking numerical
observer cannot erase an earlier typed failure.

> **Freeze evidence, not ontology.**
