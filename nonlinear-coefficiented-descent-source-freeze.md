# Source and laboratory freeze for nonlinear coefficiented descent

Status: frozen at Work 2184.

## 1. Constructible and exit-path coefficients

Finite cellular sheaves and cosheaves retain their opposite variance and
their explicit incidence maps, following the computational interface in
[Curry](https://arxiv.org/abs/1303.3255).  Exit-path descriptions are used
only for declared constructible stratified spaces; the source interfaces are
[Treumann](https://arxiv.org/abs/0708.0659) and
[Lejay](https://arxiv.org/abs/2102.12325).  Equality of a derived global
section complex is not promoted to equivalence of sheaves or stratified
spaces.

## 2. Formal deformation interface

A nilpotent dg Lie or `L-infinity` carrier consists of its graded modules,
differential, all used brackets, nilpotent base, Maurer--Cartan objects, and
gauge or higher groupoid.  The references are
[Manetti](https://arxiv.org/abs/math/0507284) for the dg-Lie deformation
calculus and [Getzler](https://arxiv.org/abs/math/0404003) for its nilpotent
higher-groupoid form.  The campaign tests tangent and obstruction spaces in
finite Artin rings; it does not claim an equivalence with arbitrary formal
moduli problems.

## 3. Quotient, root, and cotangent interfaces

Quotient stacks retain the action groupoid, as in the
[Stacks Project, Tag 04UI](https://stacks.math.columbia.edu/tag/04UI).
Cotangent-complex statements retain their presentation and transitivity
maps ([Tag 08SS](https://stacks.math.columbia.edu/tag/08SS)).  The root-chart
laboratory `x=s^n` is an explicit local quotient/logarithmic model.  Finite
inertia and its representation are not replaced by the stabilizer Lie
algebra, especially when the root order is invertible.

## 4. Multiplicative homotopy transfer

The Taylor carrier uses its differential graded algebra product, while
transfer is admitted only through an explicit contraction and the operations
actually computed.  The source interfaces are the Taylor DGA literature
([Ferraro--Alvarez](https://arxiv.org/abs/2507.06364)) and a direct proof of
Kadeishvili's homotopy transfer theorem
([arXiv:1905.10877](https://arxiv.org/abs/1905.10877)).  Strict equality of
two transferred structures is not presumed; higher equivalence and
contraction provenance stay visible.

## 5. Derived base change and EML

Derived coefficient change follows the Tor-independence comparison in the
[Stacks Project, Tag 065Y](https://stacks.math.columbia.edu/tag/065Y) and the
Tor-independent base-change theorem
([Tag 08IB](https://stacks.math.columbia.edu/tag/08IB)).  Ordinary tensor is
used only for flat coefficients.

The EML primitive remains `E(x,y)=exp(x)-log(y)` with uniform binary-tree
syntax, from [Odrzywolek](https://arxiv.org/abs/2603.21852).  This campaign
adds branch cocycles, local systems, jets, and finite Stokes/path observers;
it does not enlarge the paper's functional-completeness claim.

## 6. Frozen exact fixtures

- Constant interval sheaf cochain `Q^2 --(-1,1)-> Q` has cohomology `(1,0)`;
  the zero-restriction control has `(2,1)` despite equal stalk ranks.
- The exceptional orbit chain remains `Q -> Q -> Q^2` with boundaries zero
  and `(1,-1)^t`, and the bare `V` remains contractible.
- The central dg Lie laboratory has degree-one coordinates `(x,y)`, central
  degree-two bracket, and Maurer--Cartan equation `xy=0`.
- Over `F_5`, all 25 pairs are tangent vectors at the origin, but only nine
  lift through the quadratic Maurer--Cartan equation to order three.
- Of the four orientations of `1--2--3`, one makes vertex two a sink, one a
  source, and two are mixed; representation parameters do not change these
  components.
- Root orders two and six are tested rationally and modulo primes dividing
  the order.
- The two certified `C5` contractions, all 31 Taylor cells, and both sets of
  ten matched pairs remain fixed inputs.
- `[Z --2-> Z]` is the nonflat Tor control; rationalization is the flat
  control.
- The rectangular matrices retain Smith packets `(1,1)` and `(1,6)`.
- The EML branch fixture has deck shift `2*pi*i`, value monodromy one, and
  positive logarithmic derivative monodromy zero.

These sources and fixtures define admission interfaces and cheap exact
checks.  They are not a completeness claim for constructible sheaves, formal
moduli, quotient stacks, `A-infinity` transfer, derived base change, or EML
descent.

