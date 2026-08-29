# Theory 24 — Derived Vanishing Adapter Comparison

Status: additive theorem synthesis. Date: 2026-08-29. Predecessor:
`theory-23.md`.

## 1. What changed

Theory 23 identified the Jacobian–trace–residue pairing spine and proved that
its common scalar

```text
dim Jac(f) = Res(Hess(f)) = mu(f) = rank vanishing homology
```

was structural, but it deliberately stopped before a natural geometric map.
Theory 24 supplies that missing comparison at two different levels:

1. a **literal phase-decorated chain quasi-isomorphism** for every `A_k` germ
   and its diagonal Thom–Sebastiani tensors;
2. a **canonical completed derived zigzag** for general isolated
   characteristic-zero complex hypersurface germs, using classical
   matrix-factorization/cyclic, twisted de Rham, microlocal, and
   Riemann–Hilbert comparison theorems.

These levels must not be collapsed.  The first is a formula implemented in
the campaign.  The second is a typed synthesis of classical derived
equivalences whose local chain matrices are not materialized here.

The governing rule remains:

> **Freeze evidence, not ontology.**

## 2. Literal `A_k` comparison

Let

```text
f(z)=z^n,    n>=2,
```

and choose a cyclic phase `zeta`, so the Milnor fiber over `1` is the ordered
torsor

```text
F_n={1,zeta,...,zeta^(n-1)}.
```

The Jacobian top-form carrier has basis

```text
z^(m-1) dz,    1<=m<n.
```

Define

```text
Psi_n(z^(m-1) dz)
  = (1/n) sum_(r=0)^(n-1) zeta^(-m r) [zeta^r].
```

Every column has augmentation zero because

```text
sum_r zeta^(-m r)=0,    1<=m<n.
```

Character orthogonality gives

```text
(1/n) sum_r zeta^((m-l)r)=delta_(m,l),
```

so `Psi_n` is a chain quasi-isomorphism onto the reduced zero-chains.  Root
rotation acts on the `m`-th column by the same character as monodromy on the
Jacobian mode.  The bilinear dot product satisfies

```text
<Psi_n(m),Psi_n(l)>
  = 1/n    if m+l=0 mod n,
  = 0      otherwise,
```

which is the normalized Grothendieck residue pairing.

The phase is mathematical data.  Cyclic relabeling multiplies every
nontrivial character mode.  Thus `Psi_n` is natural over the phase torsor,
not canonical on bare unlabelled roots.

## 3. Thom–Sebastiani as a chain map

For `f=x^a` and `g=y^b`, the join of the two finite fibers is the complete
bipartite graph

```text
F_a * F_b = K_(a,b).
```

Orient each edge from the `a`-fiber to the `b`-fiber.  For nontrivial modes
`m,l`, set

```text
Psi_(a,b)(m,l)
  = (1/(ab)) sum_(r,s)
      zeta_a^(-m r) zeta_b^(-l s) [r,s].
```

The boundary at either color is zero by the character sum in the other
coordinate.  Since

```text
rank boundary(K_(a,b)) = a+b-1,
dim H_1(K_(a,b))       = ab-a-b+1
                       = (a-1)(b-1),
```

tensor character orthogonality proves that `Psi_(a,b)` is a degree-one chain
quasi-isomorphism.  It retains:

- product monodromy;
- product phase torsor `C_a x C_b`;
- product residue scale `1/(ab)`;
- the suspension degree;
- the Koszul orientation sign;
- tensor factor addresses.

Triple joins flatten to the same oriented simplex, giving a literal
associator on the tested and symbolic diagonal sector.

For `b=2`, this is the missing stabilization map to the join model.  It shifts
homological degree by one, twists monodromy by `-1`, and multiplies the residue
pairing by `1/2`.  The analytic equivalence

```text
Milnor(f+g) ~= Milnor(f) * Milnor(g)
```

is the classical Sebastiani–Thom theorem.  It is recorded as a theorem arrow,
not rebranded as the locally constructed graph.

## 4. The genuine object-per-dimension middle

Polynomial differential forms carry two actual anticommuting differentials:

```text
df wedge : Omega^q -> Omega^(q+1),
d        : Omega^q -> Omega^(q+1).
```

Because `d(df)=0`,

```text
(df wedge)^2 = 0,
d^2          = 0,
{d,df wedge} = 0.
```

Therefore

```text
D_u = df wedge + u d
```

satisfies `D_u^2=0`, while `u=0` recovers the Koszul carrier.  This is the
first analytic sector in the unified theory where “object per dimension” is
not merely a grading or a `K0` shadow: form degree has an intrinsic incidence
operator, a second compatible operator, and a literal total complex.

Finite weight slices demonstrate the laws; they do not materialize the full
`u`-adic or Laurent completion.

## 5. Matrix factorizations and the canonical derived spine

The curved exterior differential `delta` of a matrix factorization satisfies

```text
delta^2 = f Id,
```

not `delta^2=0`.  Graded tensor products require the Koszul sign; unsigned
tensors retain nonzero cross terms.

For an isolated characteristic-zero complex hypersurface germ, the selected
global comparison is the typed span

```text
MF(f), Hochschild and periodic-cyclic carrier
    |
    | classical HP/HKR comparison
    v
(Omega((u)), df wedge + u d)
    |
    | classical microlocal RH / derived V-filtered comparison
    v
monodromic vanishing-cycle object.
```

The adapter stores:

- coefficient field and characteristic;
- source and target complex types;
- homological/parity shift;
- `u`-adic or periodic completion;
- monodromy action and twist;
- phase, orientation, and local-system torsors;
- pairing transport;
- coordinate-naturality scope;
- child proof certificates;
- whether an arrow is literal or theorem-certified.

The classical inputs are the MF/cyclic comparison, higher-residue pairing,
formal microlocal twisted de Rham formula, derived `V`-filtered comparison,
and Sebastiani–Thom theorem.  Theory 24's contribution is the coherent typed
architecture, explicit diagonal realization, tested normalizations, and
sharp boundary ledger.  It does not claim a new proof of those classical
general theorems.

## 6. Pairings

The literal diagonal sector carries three compatible descriptions:

```text
Grothendieck residue
<-> scaled Fourier dot product
<-> intersection/Cartan and Seifert data.
```

For `A_k`, the integral Cartan form has determinant `k+1`; Coxeter monodromy
has characteristic polynomial

```text
1+t+...+t^k
```

and preserves the Cartan form.  For diagonal sums, the leading residue
coefficient factors tensorially, as does Hessian integration.

The full higher-residue `u`-series is still external.  Its categorical
comparison is theorem-certified, but higher coefficients are not locally
materialized.  This is the current eight-point frontier; it is not the old
rank-without-map obstruction.

## 7. Naturality and torsors

Linear right-equivalence pullback commutes literally with

```text
d,  df wedge,  and D_u.
```

The determinant from differential-form orientation and the determinant from
relation orientation cancel in normalized residue transport.  Scaling a
potential by a unit requires choosing a root of that unit, leaving a finite
phase torsor.  Stabilization requires a shift and sign.  None of these fields
is optional bookkeeping: removing one makes a naturality square false or
ill-typed.

## 8. Systems of equations

For a transverse finite system

```text
F=(x^a-1,y^b-1),
```

the full tensor Fourier map identifies its `ab`-dimensional coordinate
algebra with its `ab` solution chains.  Introduce dual multipliers and the
Cayley potential

```text
W_F=lambda_1 F_1+lambda_2 F_2.
```

Under an equation change `F -> A F`, use

```text
lambda -> A^(-T) lambda.
```

Then `W_F` is exactly invariant.  At a transverse solution its Hessian is the
block matrix with determinant `det(dF)^2`, so each lifted point is Morse.

The modes split canonically as

```text
ab = 1 + (a-1) + (b-1) + (a-1)(b-1).
```

Removing the trivial mode gives reduced system homology.  The final,
bivariately nontrivial sector is precisely the Thom–Sebastiani join sector.
This explains the relation between systems and hypersurface vanishing without
identifying them.

At a singular ICIS point, `ker(dF)^T` leaves positive-dimensional multiplier
directions.  The naive Cayley critical locus is not isolated.  No general
singular-ICIS theorem is promoted.

## 9. EML, ETP, and the poly complex

The unified roles are now sharper:

```text
EML       supplies a uniform local analytic chart and its jet chain rule;
poly      expands signed algebraic occurrences and preserves factor addresses;
D_u       carries the genuine object-per-form-degree differential;
MF/cyclic supplies curved factorization and the categorical source;
ETP       records typed comparison proofs and their boundaries;
topology  supplies finite fibers, joins, monodromy, and intersection forms.
```

For a supplied characteristic-zero EML jet,

```text
d E(x,y) = e^x dx - dy/y.
```

The value feeds `df wedge`; its derivative feeds the de Rham axis.  This is a
literal local EML-to-calculus adapter, not global branch completeness.

Seventy-five exact external proof cells instantiate the new derived-vanishing
interface.  Frozen ETP remains unmodified because its native signature does
not yet admit this cell.  External truth and native constructor admission
remain different questions.

The main polynomial complex remains the local algebraic normal-form and
provenance sector.  It does not directly evaluate exponential/logarithmic
semantics or replace the derived comparison.  Its strength is complementary:
signed occurrence geometry, cancellation, coordinate response, relation
systems, and factorization boundaries.

## 10. Work2 and positive characteristic

The complex/tame finite-fiber formula overlaps the Work2 topological line on
the cyclic one-variable sector.  Positive characteristic then forks:

```text
carrier                         status in characteristic p
-----------------------------------------------------------
matrix factorization            survives: delta^2=f
mixed df-wedge/d identity        survives algebraically
tame cyclic Fourier              survives after splitting if p does not divide n
Jacobian quotient                fails when p divides n
EML exp/log chart                not supplied
complex analytic RH              not available
target comparison                must become etale/crystalline/l-adic
```

Cartier witnesses explain why the same square-zero formula has different
cohomology:

```text
d(z^p)=0,
[z^(p-1) dz] survives in the cokernel.
```

The filtered ordinary-plus-Swan complex from the Work2 line is a plausible
typed `l`-adic target shadow, but it is still not an actual `R Phi` object.

## 11. Higher coherence

The new comparison cube has axes

```text
direct <-> derived,
atomic <-> factorized,
chain <-> paired/monodromic.
```

Four faces are literal; two are theorem-certified.  Together with the
conductor and JTV cubes, it forms three oriented facets of a four-dimensional
tesseract boundary.  Two shared squares cancel.  The exterior has fourteen
square faces and `boundary^2=0`.

This is not a four-cell.  Five of the eight required three-facets remain
absent.

## 12. Symbolic lift

Six one-parameter schemas represent six trillion `A_k` maps.  Six
two-parameter schemas represent six trillion Thom–Sebastiani maps.  They
retain formulas for:

- Fourier/join columns and entry counts;
- chain boundaries and character inverses;
- phase torsors;
- monodromy and residue pairing;
- stabilization shifts;
- mixed and MF carriers;
- system-mode partitions;
- proof cells and comparison cubes.

Twenty-four congruence strata solve

```text
n(i)=0 mod p
```

and split 24 trillion characteristic-tagged instances into tame and
inseparable members.  No member, coefficient array, differential matrix,
completion, or cube is materialized.

## 13. Resolution of the former eight-point obstruction

Theory 23's missing criterion was:

```text
equal Jacobian/Milnor rank does not supply a natural vanishing map.
```

Theory 24 resolves it as follows:

| Scope | Resolution |
|---|---|
| phase-decorated `A_k` | literal Fourier chain quasi-isomorphism |
| diagonal sums | literal tensor-to-join chain quasi-isomorphism |
| general isolated characteristic-zero hypersurface | canonical completed derived zigzag |
| universal direct chain formula on bare objects | not claimed |

The tournament score is `97/105` before review and `104/112` after the clean
reconstruction.  The remaining eight points name **full local higher-residue
materialization**, a new obstruction.  The score records coverage; it did not
select the mathematics.

## 14. Live frontier

The highest-value reopenings are now:

1. materialize higher-residue coefficients and compare them to intersection
   data beyond the leading term;
2. instantiate finite bar/HKR and microlocal comparison maps on a richer
   non-diagonal singularity;
3. build actual thimble paths and period matrices, retaining their torsor;
4. replace the singular-ICIS Cayley failure with a derived or sheaf-theoretic
   complete-intersection construction;
5. construct an actual étale/crystalline or `l`-adic nearby-cycle adapter;
6. supply one or more of the five missing coherence facets;
7. test whether the poly occurrence complex can carry a geometric realization
   of the comparison maps rather than only their algebraic proof boundaries;
8. seek the native ETP admission theorem without weakening its signature.

No failed route is frozen permanently.  Each has a concrete reopening datum.

> **Freeze evidence, not ontology.**
