# Theory 22 — Wild Conductor Coherence

Status: promoted theory from Works 341–354. Date: 2026-08-29.

## 1. Wild Conductor Coherence Theorem

Let `f:X->Y` be a finite generically separable map of smooth projective
connected curves over an algebraically closed perfect field of characteristic
`p`, and let `U` be its maximal étale locus. For `ell != p`, put

```text
V = (f|_U)_* Q_ell.
```

At a branch point `y`, the lower inertia filtration gives

```text
a_y(V) = codim(V^I) + Swan_y(V)
       = sum_{r>=0} codim(V^(I_r)) / [I_0:I_r].
```

For the permutation representation of the cover, the conductor–discriminant
formula identifies this with the intrinsic ramification divisor:

```text
a_y(V) = sum_{x over y} delta_x = coeff_y(f_* R_f),
R_f    = divisor(Fitt_0(Omega_X/Y)).
```

Grothendieck–Ogg–Shafarevich and the invariant boundary stalks then give

```text
chi_c(U,V) = d chi_c(U,Q_ell) - sum_y Swan_y(V),

chi(X) = chi_c(U,V) + sum_y dim(V^(I_y))
       = d chi(Y) - sum_y a_y(V)
       = d chi(Y) - deg(R_f).
```

This is the **Wild Conductor Coherence Theorem**, identifier
`wild-conductor-coherence`.

Its content is not that the divisor, filtration, sheaf, fold, or proof cube
are identical. It is that one filtered defect is transported exactly between
them, with the loss at each adapter made explicit.

## 2. What wild ramification adds to the intrinsic divisor

Theory 21 found the different/Fitting divisor as the widest intrinsic curve
carrier. Theory 22 resolves its previously opaque wild excess:

```text
different = tame orbit defect + higher-filtration Swan defect.
```

For an Artin–Schreier local cover

```text
z^p-z=t^(-m),       gcd(m,p)=1,
```

the regular permutation representation has

```text
degree          p,
invariant rank  1,
tame defect     p-1,
Swan            m(p-1),
Artin=different (m+1)(p-1).
```

The campaign checks 26 separable filtration profiles and rejects inseparable
Frobenius rather than manufacturing sheets. Three pairs with equal ordinary
orbit data and unequal breaks show that cycle type cannot recover Swan.

The ramification divisor has therefore gained a genuine internal
decomposition. It remains the canonical scalar/divisor shadow, while the
filtration retains how that scalar is assembled.

## 3. A decorated permutation sheaf

The permutation pushforward on the declared finite basis is a genuine sheaf:
its restriction matrices compose and its branch stalk is the inertia-invariant
space. But ordinary restrictions see only `dim(V^I)`. Two complete ordinary
diagrams can be identical while their Swan conductors differ.

The wild object is consequently

```text
(ordinary permutation sheaf, boundary ramification filtration),
```

not either component alone. This is a concrete success of typed-complex
semantics: two adjacent carriers jointly express information that neither can
reconstruct from the other.

## 4. The local-to-global conservation law

Nineteen global curve rows, including positive-genus targets, satisfy the
same three-route identity:

```text
constructible pushforward Euler
 = GOS open Euler + invariant boundary stalks
 = degree * target Euler - Artin conductor
 = degree * target Euler - ramification degree
 = source Euler by Riemann–Hurwitz.
```

GOS supplies precisely the term missing from ordinary punctured topology.
This makes wild ramification a local correction that is conserved through
global sheaf descent rather than an exceptional afterthought.

Individual cohomology groups are not inferred from an Euler characteristic.

## 5. The Work2 topology line is the tame face

The eight surface right-Fox rows of Theory 21 reappear exactly when

```text
Swan=0.
```

In that face, punctured-surface monodromy, Fox homology, invariant branch
stalks, and the conductor correction agree. Nine wild rows require an extra
`K_0` conductor class. No chain complex is invented for that class because no
differential has been supplied.

Thus the fifty-work Work2 lineage is neither displaced nor stretched beyond
its topology. It embeds as the classical Swan-zero boundary of the richer
arithmetic theory. Higher inertia is the exact datum required to leave that
boundary.

## 6. Factorization becomes conductor induction

For a tower of finite separable local maps, the different satisfies

```text
delta_total = delta_g + e_g delta_h.
```

The conductor and Swan decompositions obey the corresponding asymmetric
degree weighting. Fourteen towers are exact, including ten wild towers. The
intermediate field remains meaningful block/factorization data even after the
total divisor has been flattened.

This strengthens the factorization lineage: algebraic factorization,
intermediate-cover blocks, and conductor induction are now connected by a
single typed transitivity adapter. Equality with a full wreath product is
still not automatic.

## 7. Wild base change has a different normalization geometry

For the bounded Artin–Schreier monomial pilot under `t=s^n`, the break is
read only after removing powers of `p`:

```text
m' = p-reduced(mn).
```

Across 96 panels, raw Swan scaling fails 30 times and raw Artin scaling fails
88 times. Thirty successive changes compose exactly after reduction. This is
the wild analogue of Theory 21's warning that a raw fiber product is not the
normalized tame pullback, but it is not promoted to general Herbrand theory.

## 8. Differential, integral, and constraint viewpoints

For a generically étale local relation `F(z,x)=0`, the two-term relative
cotangent presentation records the derivative of the constraint. Its torsion
Euler length equals the different in eleven finite separable DVR panels. This
binds the main polynomial/constraint line to ramification without selecting an
analytic root branch.

It also gives the beginning of an object-per-dimension reading:

```text
relations              degree 0/1 constraint data,
relative cotangent     infinitesimal response,
torsion Euler length   local ramification defect,
conductor divisor      global pushed-forward defect.
```

The supplied total vanishing numbers agree, but no vanishing-cycle chain map
was built. Consequently no derived equivalence, Stokes complex, or integral
theory is inferred. This missing map is now a sharply formulated high-value
frontier rather than a vague calculus analogy.

## 9. Object-per-dimension gains a weighted filtration

Ramification depth supplies an honest graded carrier. The fold

```text
depth contributions -> local Artin conductor -> branch divisor
```

is exact on fourteen profiles and retains occurrence provenance until the
final collision. A cyclic order-four character contributes

```text
1, 1/2, 1/2
```

across its levels, totaling `2`. This is useful evidence against forcing
levels to be literal cell dimensions: integral totals may have fractional
graded pieces. No canonical boundary operator was discovered.

Object-per-dimension therefore gained real traction as **weighted object per
filtration level**, while remaining open to a future cellular realization.

## 10. EML and ETP acquire precise roles

EML remains an optional branch-local characteristic-zero chart. Nine supplied
charts are valid and two unsupplied controls remain absent; six
positive-characteristic wild relations stay in the algebraic/inertia carrier.
EML is useful syntax, not universal wild semantics.

ETP gains a new external conductor-proof schema. Forty exact local and tower
certificates have literal declarations, children, equations, and boundaries.
They do not mutate the frozen ETP constructors and therefore preserve the
difference between a true identity and an admitted proof cell.

## 11. The first literal conductor coherence cube

An oriented cube was supplied with axes

```text
different <-> conductor,
local     <-> global,
atomic    <-> factorized.
```

Its six faces carry named local conductor, tower, fold, GOS, and
Riemann–Hurwitz certificates. Cubical incidence gives `boundary^2=0`, and all
six semantic faces commute. This is the first literal higher cell in this
line: it is stronger than observing six equal numbers.

It remains one bounded cube. A universal adapter bicategory would require
composition, identities, associators, and higher coherence beyond this
fixture.

## 12. Symbolic lift

Seven residue-stratified families

```text
m(i)=p i+r,       p in {2,3,5}, 0<r<p, 0<=i<10^12
```

carry affine genus, Swan, Artin, different, Euler, base-change, restriction,
and reverse-reindex formulas. They represent exactly `7*10^12` covers while
materializing none. The higher cube and the local/global theorem therefore
survive at schema level rather than only instance level.

## 13. Unified lineage map

The campaign now supports the following architecture:

```text
polynomial / relation complex
        | derivative and cotangent
        v
intrinsic different / ramification divisor
        ^                    |
        | occurrence fold    | filtered lift
        |                    v
factorization blocks <-> Artin = tame defect + Swan
        |                    |
        | tower induction    | constructible pushforward + GOS
        v                    v
proof-backed coherence cube -> global Euler / Riemann-Hurwitz
        ^                    ^
        |                    |
external ETP certificates   Work2/Fox tame face

EML supplies optional local charts; symbolic schemas lift the whole diagram.
```

The bare essence is not one chosen carrier. It is an operation arranged in a
typed complex together with the defects, interfaces, and higher witnesses
that survive changes of representation.

## 14. Promotion and live frontier

Promoted:

- the filtered Artin/Swan decomposition of the intrinsic different;
- conductor–different and branch-pushforward adapters;
- decorated permutation sheaves and wild GOS Euler descent;
- exact tame specialization to Work2/Fox topology;
- conductor induction through factorization towers;
- bounded p-reduced Artin–Schreier base change;
- cotangent-length comparison without derived overclaim;
- the weighted depth fold and graded carrier;
- external conductor proof cells;
- one literal oriented coherence cube;
- seven-trillion-member symbolic lift;
- the Wild Conductor Coherence Theorem.

Retained for discovery:

```text
literal cotangent-to-vanishing-cycle chain adapter
general wild/Herbrand base change
intrinsic differential on the ramification-depth grading
native ETP admission for conductor proof cells
positive-characteristic or relation-native alternatives to EML charts
several composable cubes and their higher associativity obstruction
arithmetic replacement for the tame surface/Fox chain carrier
systems-of-equations and complete-intersection conductor complexes.
```

The clean Work-354 reconstruction awards the seven withheld review points,
bringing the selected organizer to `78/84`. The missing six points are the
deliberately unclaimed cotangent-derived adapter.

> **Freeze evidence, not ontology.**
