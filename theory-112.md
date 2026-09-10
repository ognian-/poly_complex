# Theory 112 -- spectral linking and relative receiver geometry

Status: scoped unified theory. Date: 2026-09-10. Works 2735--2798.

## Theorem 112.A -- finite incidence has a native spectral realization

For a finite weighted graph, represent `C^V` on faithful vertex anchors and
one doubled endpoint block per edge.  On the edge `u--v` of length `ell`, use
the off-diagonal Dirac block `ell^-1 sigma_x`.  Then

\[
L_D(f)=\max_{uv}\frac{|f(u)-f(v)|}{\ell_{uv}},               \tag{112.1}
\]

and the pure-state Connes distance is weighted shortest-path distance,
including infinity between components.  This is proved for all graphs and
audited exhaustively through five labelled vertices.

The doubled incidence flag is forced by a no-go theorem: no endpoint-
symmetric scalar action of `C^{\{u,v\}}` on one unoriented edge is a unital
star-homomorphism.  Metric flag Dirac and cellular Hodge--Dirac are distinct.
Shortest-path fold, compression, Schur resistance, and Feshbach reduction are
four different fold receivers, and a seven-field residual packet records
their losses.

These finite triples do not satisfy positive-dimensional reconstruction by
automaticity.  In particular, faithful anchors obstruct the zero-dimensional
orientation cycle, and spectrum alone does not reconstruct incidence or
metric.

## Theorem 112.B -- spectral linking is a strict ladder

A star-isomorphism implemented by a unitary intertwining `D` preserves the
Lipschitz seminorm and Connes metric exactly.  A differentiable imprimitivity
module with connection transports an unbounded class; its bounded-
commutator gate is the connection defect

\[
\delta_\nabla(b)x=\nabla(bx)-b\nabla x.                      \tag{112.2}
\]

The standard `M_n(A)`--`A` module realizes this as entrywise commutators.
However, constant internal matrices commute with `I_n tensor D`, producing
infinite distances between distinguishable internal states.  Hence

\[
\boxed{\text{unbounded Morita transport}\not\Rightarrow
       \text{full metric equivalence}.}                      \tag{112.3}
\]

Theory 111's positive nonunitary flow also has the first spectral residual

\[
D_s-D_s^*=s[h,D]+O(s^2).                                    \tag{112.4}
\]

Changing the Hilbert metric repairs self-adjointness but changes the concrete
fibre functor.  Conjecture 5.8 consequently remains open at a jointly faithful
all-Hilbert spectral/fibre-functor comparison or common linking completion;
bare Morita, KK, or cyclic equivalence is insufficient.

## Theorem 112.C -- JLO is the variance-correct cyclic receiver

Hochschild and Connes-`B` chains move covariantly, JLO cochains
contravariantly.  Their evaluation pairing is the adapter.  On one weighted
edge every positive even JLO component is

\[
e^{-\ell^{-2}}\frac{(-1)^k\ell^{-2k}}{(2k)!}
(a_0(u)-a_0(v))\prod_{i=1}^{2k}(a_i(v)-a_i(u)).               \tag{112.5}
\]

The graph `K_0` pairing is `1+out(v)-in(v)`.  Length controls metric geometry
but not this index; chirality controls the index but not the metric.  Since
`C^V` is finite etale, its positive Kahler differentials and Hochschild
homology vanish even when `[D,a]` does not.  Represented spectral forms and
the polynomial factorial-HKR calculus are therefore connected through
pairing, not identified.

Along a regular theta-summable path,

\[
\partial_s\operatorname{Ch}(D_s)=(b+B)\Psi(D_s,\dot D_s).    \tag{112.6}
\]

This makes JLO transgression a relative fold: the cyclic class survives while
the primitive records metric/heat information lost by the quotient.

## Theorem 112.D -- a genuine infinite stratum closes

On `ell^2(Z)`, with Laurent shifts and
`D_alpha e_n=(n+alpha)e_n`, every operator has the common `H^1` domain and
compact infinite-rank resolvent.  Moreover,

\[
[D_\alpha,U^k]=kU^k,
\quad
\operatorname{Tr}e^{-tD_\alpha^2}\le1+\sqrt{\pi/t},
\quad
p\text{-summable}\Longleftrightarrow p>1.                   \tag{112.7}
\]

The Connes metric is circle arc length.  On a gap stratum
`alpha in [delta,1-delta]`, every resolvent response jet is explicit and
Fourier cutoffs converge in operator norm at order zero and trace norm at
positive order.  Yet compressed shifts have a permanent rank-one
multiplicativity defect, so a spectral cutoff is not a spectral triple over
the same algebra.  JLO is constant within the stratum; an integral wall has
spectral flow one.

## Theorem 112.E -- stronger adjacent receivers recover three frozen losses

The next `n=14` choice row is

\[
\pi_2\Omega^6(S^6\vee S^7\vee S^7)=(\mathbb Z/2)^3.         \tag{112.8}
\]

Its fourteen labelled copies are a regular `C14` module with three
coinvariants and no positive group homology.  Complex KU kills its
`eta,eta,eta^2` generators, while real KO retains them; the real spectral
structure is therefore a strictly stronger candidate observer.

The walking adjoint equivalence supplies unit, counit, and triangle fillers
for all fourteen MateUX shells.  They are native in the declared `AdjUX`
2-category, not historical Work2.  The remaining Work2 problem is one
boundary-preserving pseudofunctor into the native/unbounded receiver.

For

\[
R_\lambda=k[x,y]/(x^2,y^2,\lambda xy),                       \tag{112.9}
\]

the special fibre is lci of length four and nonzero fibres are non-lci of
length three with an infinite cotangent/Tor tail.  Every bounded star-
representation with self-adjoint coordinates kills the nilradical and sees
only the same reduced point.  Derived amplitude and spectral reduction are
therefore complementary, irreducible fields.

## Theorem 112.F -- reflection recognizes relative receivers

Twenty-three new grammar productions extend the recursive grammar to 1,651
rules.  Eight prospectively frozen queries produce 19,968 retained routes.
After heuristic scores are erased, native reconstruction promotes five
guarded schemas, leaves completion and MateUX realization as open residuals,
and rejects the Work 872 Horn eigenvalue-triple homonym.

Lean proves the bounded algebraic spine.  A standard-library clean room
reconstructs the exact matrix, cyclic, modular, truncation, singular, grammar,
route, receipt, and commit invariants without campaign imports.

## Unified consequence -- the relative receiver principle

The strongest common structure is now

\[
\boxed{
X\xrightarrow{F}Y
\quad\leadsto\quad
(Y,\operatorname{Rel}_F(X)),
}                                                            \tag{112.10}
\]

where the second component records exactly what `F` forgets.  In this
campaign it appears as:

```text
incidence -> metric spectrum         : incidence/Hodge residual
Morita -> unbounded spectral data    : connection defect
unbounded KK -> Connes metric        : Lipschitz kernel
spectral path -> cyclic class        : JLO transgression
complex KU -> real KO                : eta-torsion residual
C-star reduction -> derived scheme   : nilpotent/cotangent/Tor amplitude
walking adjunction -> historical UX  : realization pseudofunctor residual.
```

This is the spectral realization of object-per-relative-dimension.  Fold
specifies the forgetting map; ETP stores its operations and defects; EML
supplies guarded local analytic jets; factorization supplies squared
operator/heat and singular strata; Work2 stores whether the required higher
witness exists; the poly complex supplies incidence and geometric locality.
The lineages become more useful together without being collapsed into one
ontology.

> **Freeze evidence, not ontology.**
