# The Dirac--cyclic bridge

Status: source-scoped finite theorem. Date: 2026-09-10.

## Source and definition

The formulation source is Alan Lai,
[*On Type II noncommutative geometry and the JLO character*](https://arxiv.org/abs/1003.4226v2),
`arXiv:1003.4226v2`; retrieved PDF SHA-256
`f9bfc9092bd6df46c88b9f462e1ad86a175cc353ce2f837118b01b4eff362a87`.
We use only its ordinary type-I specialization.  For an even theta-summable
spectral triple,

\[
\operatorname{Ch}_D^n(a_0,\ldots,a_n)=
\int_{\Delta_n}\operatorname{Tr}\!\left(
 \Gamma a_0e^{-t_0D^2}[D,a_1]e^{-t_1D^2}\cdots
 [D,a_n]e^{-t_nD^2}\right)dt,                 \tag{DC.1}
\]

where `sum t_i=1`, `t_i>=0`, and `vol(Delta_n)=1/n!`.  Odd components vanish
in the even case.  This is a cochain in entire cyclic cohomology, not a
Hochschild chain.  Finite-dimensional theta-summability is automatic and is
not evidence of metric dimension or reconstruction.

## Variance

For `beta:A->B`, Hochschild and negative-cyclic chains move covariantly by
`beta_*`, while cyclic cochains move contravariantly by `beta^*`.  The bridge
is the evaluation identity

\[
\langle\beta^*\phi,c\rangle=\langle\phi,\beta_*c\rangle.       \tag{DC.2}
\]

Both Hochschild `b` and Connes `B` are natural on chains; their duals act on
cochains.  This is the only arrow used to connect the earlier completed
negative-cyclic/HKR chain line to JLO.

## Finite edge formula and its losses

For a weighted edge `u--v` of length `ell`, every positive even component is
one edge-difference tensor:

\[
e^{-\ell^{-2}}\frac{(-1)^k\ell^{-2k}}{(2k)!}
(a_0(u)-a_0(v))\prod_{i=1}^{2k}(a_i(v)-a_i(u)).                \tag{DC.3}
\]

The degree-zero term also contains the faithful vertex anchors.  Direct sums
give the graph formula.  The associated `K_0` pairing is

\[
\operatorname{Index}(e_vF^+e_v)=1+\operatorname{out}(v)-
\operatorname{in}(v).                                        \tag{DC.4}
\]

Thus edge lengths affect the metric and heat-weighted representative but not
this index; chirality/orientation affects the index but not shortest-path
distance.  These are complementary semantic fields.

For `A=C^V`, Kahler differentials and positive Hochschild homology vanish
because the algebra is finite etale.  Yet `[D,a]` can be nonzero.  The graph
calculus is therefore a represented quotient of universal noncommutative
forms and does not become the factorial HKR/de Rham calculus of the polynomial
line.

## Orientability and transgression

The anchored finite graph triple fails zero-dimensional orientability as soon
as an edge exists: `Gamma` cannot equal `pi(a)` because an anchor and a
negative endpoint demand opposite values at the same vertex.  Without
anchors, such a zero-cycle exists precisely after a compatible bipartite
orientation.  Higher-dimensional orientation remains a separate Hochschild
cycle gate.

Along a regular theta-summable path `D_s`, JLO homotopy gives

\[
\frac d{ds}\operatorname{Ch}(D_s)=(b+B)\Psi(D_s,\dot D_s).    \tag{DC.5}
\]

The cochain representative changes under edge-length scaling while its index
pairing stays fixed.  The transgression is therefore a relative fold carrying
the metric information lost after passage to cyclic class.

## Cross-lineage adapters

- **Factorization:** an odd `Q` with `Q^2=W` needs a Hilbert completion,
  self-adjoint realization, and heat estimates before it has a JLO receiver.
- **ETP:** representation, operator, heat, trace, connection, and connection
  defect become a typed multi-operation packet; composition is guarded by the
  unbounded-product hypotheses.
- **EML:** `dE=e^x dx-y^{-1}dy` supplies a local symbol on a guarded domain;
  an EML macro does not automatically define a bounded spectral element.
- **object-per-dimension:** values occupy rank zero, represented one-forms
  `[D,a]` relative rank one, curvature rank two, and JLO degree records simplex
  arity without identifying arity and geometric dimension.
- **fold:** JLO transgression retains a cyclic certificate across a metric-
  changing relative fold.

These adapters preserve distinct receivers.  A matrix factorization does not
become a spectral triple, an EML jet does not become a bounded commutator, and
a finite graph commutator does not become a Kahler differential.

> **Freeze evidence, not ontology.**
