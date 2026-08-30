# Theory 29 — The Completed Diagonal Bridge

Status: additive theorem synthesis. Date: 2026-08-30. Predecessor:
`theory-28.md`.

## 1. The completed intersection now exists

Let

```text
A = Q[x,y],
f = x^3+y^4,
H_E6 = Q[x,y]/(x^2,y^3).
```

Works 431–441 replace Theory 28's finite bar window by one all-order
comparison.  The resulting chain of typed objects is

```text
matrix-factorized diagonal
        | inverse Hodge complement
        v
curved diagonal Koszul source
        | completed comparison I-hat
        v
product-completed normalized two-sided bars
        | diagonal trace
        v
product-completed curved negative-cyclic Hochschild bars
        | factorial HKR P
        v
(Omega_A[[u]], df wedge + u d).
```

There is also a corrected section in the reverse analytic direction:

```text
J_! : (Omega_A[[u]],df wedge+u d)
      -> completed curved negative-cyclic bars,

P J_! = identity.
```

Thus the analytic complex is a literal split summand of the completed bar
carrier.  This is the first completed intersection object joining the
matrix-factorized diagonal, normalized bars, and the full twisted form
complex.  It is an identity-kernel-level theorem.  It is not yet a Morita
comparison with `HH(End(K))`, and the complementary completed HKR kernel has
not been contracted.

> **Freeze evidence, not ontology.**

## 2. The uncurved comparison is explicit

The normalized two-sided bar resolution and the rank-four diagonal Koszul
resolution are related by explicit maps.  On exterior generators,

```text
e_x       -> [x],
e_y       -> [y],
e_x e_y   -> [x|y]-[y|x].
```

The ordered projection is defined by divided differences.  In degree two it
selects

```text
pi[x|y] = e_x e_y,
pi[y|x] = 0.
```

Together with the recursively lifted `A^e`-linear homotopy, these maps give a
strict retract.  The finite reconstruction checked 155 projection equations
and 48 homotopy equations.

The ordering is a chart choice, not hidden canonicity.  Work 441 shows that
reversing it changes the completed representative even after the visible
analytic gauge has been removed.

## 3. Curvature identifies the matrix-factorized diagonal

The alternating bar insertion `beta_f` satisfies

```text
(b+beta_f)^2 = f_left-f_right.
```

It transfers to wedge by the divided differences

```text
G_x = x^2+xX+X^2,
G_y = y^3+y^2Y+yY^2+Y^3.
```

On the Koszul source, contraction by `(x-X,y-Y)` plus wedge by `(G_x,G_y)`
squares to the same potential difference.  Hodge complement

```text
1 -> e_xy,
e_x -> e_y,
e_y -> -e_x,
e_xy -> -1
```

conjugates this operator entrywise to the Work 422 matrix-factorized
diagonal.  Therefore the completed Koszul/bar map is also a literal map from
that identity kernel after inverse Hodge complement.

What this does not do is identify the diagonal with the Hochschild chains of
a compact generator.  The arrow

```text
HH(End(K)) -> diagonal kernel
```

still requires an evaluation bimodule or an explicit dg cyclic Morita map.

## 4. Why the all-order recursion closes

Write `i` for the uncurved inclusion, `h` for its comparison homotopy,
`delta_f` for divided-difference wedge, and `beta_f` for bar curvature.  Set

```text
I_0 = i,
R_n = beta_f I_(n-1)-I_(n-1) delta_f,
I_n = -h R_n.
```

The transferred first obstruction vanishes.  If the source has exterior
degree `r`, then

```text
I_n(K^r) lies in normalized bar degree r+2n.
```

For `n>=2`, the residual has degree above the two-dimensional Koszul
projection, so every later projected obstruction vanishes by degree.  This
is an all-order proof, not an extrapolation from a finite experiment.

The same estimate provides the topology needed at the curvature
specialization `t=1`.  The target is the product over bar lengths.  In every
fixed output coordinate only finitely many adjacent differential terms
contribute.  Consequently the specialized comparison is componentwise
literal even when its image is not in the ordinary direct sum.

This keeps five notions separate:

```text
perturbation-word product,
bar-length product,
u-adic completion,
formal curvature-t completion,
t=1 specialization.
```

They happen to coexist here; they are not synonyms.

## 5. Trace and Connes produce the completed negative-cyclic bridge

Diagonal trace turns the two-sided comparison into normalized Hochschild
chains and turns the Koszul source into polynomial differential forms.  The
operators satisfy

```text
b beta_f + beta_f b = 0,
b B + B b = 0,
beta_f B + B beta_f = 0,
B^2 = 0.
```

The source operators are

```text
df wedge,
u d.
```

The same recursive construction, now colored by curvature and Connes
directions, gives

```text
J : (Omega_A[[u]],df wedge+u d)
    -> product_length C_bar(A)[[u]].
```

The recurrence applies to every differential form, not only the six top
classes.  The nine apparent ordered-transfer failures initially observed in
Work 435 were empty coefficient dictionaries represented on only one side;
Work 437 corrected that bookkeeping without weakening the theorem.

## 6. Factorial HKR is the finite analytic adapter

Standard HKR uses `1/n!` in bar degree `n`.  On 363 normalized test chains
through degree four it satisfies

```text
HKR b = 0,
HKR beta_f = df wedge HKR,
HKR B = d HKR.
```

Only bar degrees zero, one, and two can contribute in two variables, so the
map is continuous on the bar-length product.

Its composite with the ordered completed section is not identity but the
finite triangular automorphism

```text
F(a) = a-(u/2) partial_x partial_y(a) dxdy,
F = identity on positive-degree forms.
```

If `N=F-id`, then `N^2=0` and

```text
F^-1 = id-N,
J_! = J F^-1,
HKR J_! = identity.
```

This is a remarkable compression: an infinite completed comparison has only
one nonidentity factorial-HKR shadow.

The splitting does not prove that HKR is a quasi-isomorphism on the chosen
completion.  It gives

```text
completed bars = image(J_!) plus ker(HKR)
```

as a split module/chain-map statement, but no continuous contraction of the
kernel has yet been constructed.

## 7. Curvature and Connes create an intrinsic 2-cell

Refine every comparison level by words in two colors:

```text
f = curvature/divided-wedge,
u = Connes/de Rham.
```

There are `2^n` histories at depth `n`.  Their sum is the uncolored completed
map.  The first histories `f,u` and pure second histories `ff,uu` close
separately.  The mixed histories do not:

```text
fu fails separately in exterior degrees 0,1,1,
uf fails separately in exterior degrees 0,1,1,
fu+uf closes in every exterior degree.
```

Equivalently, six of eight individual mixed-route equations fail, but all
four mixed square shells have the filler

```text
I_fu+I_uf.
```

The dimension-two object is therefore forced by the differential.  It is
not an annotation attached after discovering two equal endpoints.

Later histories remain virtual schemas.  Materializing depth three is both
unnecessary and combinatorially expensive; the bar-degree theorem closes
the whole symbolic tower.  This is a concrete example of the virtual
polyhedral principle: retain the indexed higher cell, not every runtime
instance.

## 8. The analytic shadow of the higher tower

Factorial HKR annihilates:

```text
every curvature history,
every history of depth at least two.
```

Exactly nine first Connes histories survive on the 64 tested monomial forms,
and their sum is `N`.  The curvature/Connes square thus projects to the
nilpotent gauge triangle.  Since `F^-1` commutes separately with both source
perturbations, that square crosses the analytic chart by a strict comparison
prism.

This triangle exists on the split image.  It does not extend as the global
identity

```text
HKR = F pi_ordered
```

on all bar chains: the bare zero-chain `xy` is already a counterexample.
The missing full projection homotopy is another expression of the open HKR
kernel problem.

## 9. Pairing lives on the semantic quotient

For the six completed top-form cycles, the depth-two prefix contains 1,782
distinct `(u power,bar word)` coordinates.  Factorial HKR followed by the
Jacobian quotient gives

```text
q: V_1782 -> H_E6,
rank(q)=6.
```

The completed cycles form a section at depths zero, one, and two.  Every
positive comparison level lies in `ker(q)`.  Pulling back the Grothendieck
residue form gives

```text
rank                 6,
radical              ker(q),
radical dimension    1776.
```

All three prefix Gram matrices equal the exact residue matrix.  The result is
all-order because every positive comparison level of a top form has bar
degree at least four and hence zero factorial-HKR image.

The factorial convention is essential: unscaled HKR doubles the top section
and multiplies its Gram matrix by four.

Through the Theory 27–28 adapters, this residue form is the special-fibre
higher-residue form and is related to the E6 intersection form by the
non-scalar monodromy polarization `D`.  The completed bridge therefore
carries the Work2 topological structure on its rank-six quotient without
assigning metric content to its contractible/forgotten coordinates.

## 10. The categorical pairing gap is not merely two missing vectors

The raw connection-supertrace probe of `End(K)` reaches

```text
y, y^2, xy, xy^2.
```

Its restricted residue form has rank two and radical

```text
<y^2,xy^2>.
```

The missing modes `x` and `1` are exactly their residue duals.  The unary
socle trace is isotropic, with pairing rank zero.  By contrast, the full
matrix-factorized diagonal port and the completed summand have pairing rank
six.

This makes the categorical requirement sharper.  Adding two arbitrary
vectors is insufficient.  One needs dg Hochschild and Connes corrections
whose trace comparison supplies the correct duality and normalization.

## 11. Transport changes the full chart but not the rank-six sector

For the family Moser field

```text
W=-(y^2/3)partial_x+(lambda*x*y/6)partial_y,
```

the factorial gauge is not horizontal.  Direct conjugation gives

```text
nabla_factorial = F nabla_ordered F^-1
                 = nabla_ordered+A_lambda,

A_lambda(a)=(u/12)
 [4y partial_x^2 a
  -lambda(y partial_y^2 a+partial_y a)] dxdy.
```

The correction is zero on positive-degree forms and commutes with the
special-fibre twisted differential.  It is nonzero on 36 of 192 sampled
states, so analytic normalization changes the full connection genuinely.

On top forms `A_lambda=0`.  Hence the completed rank-six connection, residue
pairing, and polarization are unchanged.  Its Coxeter modes have exponents

```text
(7,10,1,11,2,5) mod 12
```

and orders `(12,6,12,12,6,12)`.  Every nonzero residue pair joins reciprocal
modes.  The order-twelve action and the spectral polarization therefore
commute on the split completed summand.

No slotwise Coxeter action on the entire completed bar carrier is inferred.

## 12. Falsifiers separate invariance from canonicity

### 12.1 Coordinate order

Reversing the Koszul/bar coordinate order gives

```text
F_y=id+(u/2)partial_x partial_y(-)dxdy=F_x^-1.
```

After correcting both sections, they agree through total perturbation weight
one.  At weight two they differ by 26 nonzero bar terms, all killed by
factorial HKR.  Thus the semantic splitting is stable while its completed
representative remains gauge-dependent inside the forgotten kernel.

### 12.2 Singularity

For the A2 potential

```text
x^3+y^2,
```

the eight comparison equations through depth two close, the same universal
factorial gauge appears in 64 tests, and the completed top sector has rank
two with residue determinant `-1/36`.  The all-order degree mechanism is
unchanged.

This shows that the bridge is not an accidental numerical feature of E6.
It does not yet establish a theorem for every isolated singularity.

## 13. ETP and EML acquire exact side ports

Two ETP proof cells are now admitted:

```text
gauge inverse:  F_y F_x = identity from N^2=0,
mixed square:   boundary(I_fu+I_uf) = -mixed shell.
```

Their input and output signatures match, and their child certificates are
the literal equations.  They record external proof provenance; they do not
manufacture additional internal bar fillers.

The guarded safe-real EML chart also meets transport.  Its Work 415
coordinate tangent is

```text
V_0=+(y^2/3)partial_x=-W_0.
```

Consequently its factorial connection correction is `-A_0`.  This yields a
typed chain

```text
guarded EML presentation jet
 -> coordinate tangent
 -> inverse Moser transport
 -> factorial connection chart.
```

It is a local presentation-jet adapter.  It is not an EML-to-bar compiler,
does not expand an EML tree, and does not supply complex branch or `LogLift`
semantics.

## 14. Consequences for the unified lineages

The roles are now more precise.

| Lineage | What enters the completed bridge | New strength | Retained boundary |
|---|---|---|---|
| poly complex | incidence, product completion, oriented higher boundaries | mixed routes force a genuine 2-cell; virtual histories avoid materialization | no global finite presentation of all semantic equivalences |
| factorization | matrix-factorized diagonal and Hodge complement | literal identity-kernel-to-completed-bar map | `HH(End(K))` Morita/Chern source missing |
| fold | trace, factorial HKR, Jacobian augmentation | full twisted complex is a split summand; rank-six semantics is the quotient | completed kernel contraction missing |
| Work2 topology | residue, higher residue, Coxeter modes, polarization | all act naturally on completed rank-six cycles | global rapid-decay/thimble comparison open |
| ETP | addressed external proof cells | certifies gauge inverse and mixed-square boundary with exact signatures | proof cells do not replace internal fillers |
| EML | guarded presentation jets | inverse Moser tangent and connection-chart port | no complex branch lift or bar compiler |
| object per dimension | maps, path defects, fillers, comparison prisms | dimensions are forced by separate route failure and summed closure | no universal ontology equating cell dimension with coherence degree |

The common essence has sharpened from

```text
semantic carrier + resolution + fold
```

to

```text
a typed semantic carrier,
a completed resolution by virtual histories,
a split fold with a visible kernel,
intrinsic higher cells coupling nonclosing routes,
pairing and transport on the semantic quotient,
and representation gauges acting inside the kernel.
```

The fold is no longer merely forgetting history.  It separates a semantic
summand from a structured kernel in which coordinate order, comparison
history, and prospective categorical data live.

## 15. Object-per-dimension gains a completed local model

The evidence supports the following scoped assignment:

```text
degree 0   representation states and semantic classes,
degree 1   chain maps, perturbation histories, and chart adapters,
degree 2   coupled route fillers and proof comparison cells,
degree 3   gauge/perturbation comparison prisms,
higher     virtual word histories and transported coherence schemas.
```

The crucial advance is diagnostic.  If the two mixed histories are kept as
unrelated edges, six equations fail.  Their sum is closed only after the
dimension-two filler is admitted.  Dimension records a real coherence duty.
Different geometries may still realize that duty.

## 16. The completed diagonal bridge theorem

For `A=Q[x,y]` and `f=x^3+y^4`:

1. the matrix-factorized diagonal is Hodge-conjugate to a curved Koszul
   source admitting an all-order map into the bar-length-product normalized
   curved bar resolution;
2. diagonal trace and Connes refinement give an all-order map
   `J` from `(Omega_A[[u]],df wedge+u d)` into completed curved
   negative-cyclic bars;
3. standard factorial HKR is a continuous strict projection `P`, and
   `J_!=J F^-1` satisfies `P J_!=identity`;
4. the curvature/Connes refinement carries intrinsic coupled mixed 2-cells
   and a symbolic all-order history schema;
5. the six completed top classes inherit the exact residue/higher-residue
   pairing, E6 polarization, Moser/Gauss–Manin transport, and order-twelve
   Coxeter action;
6. the mechanism survives coordinate-order reversal and the A2 Fermat
   singularity, while the representative section remains noncanonical in
   the completed HKR kernel;
7. typed ETP proof and safe-real EML presentation-jet ports attach without
   changing the internal categorical claims.

The theorem does not assert a completed HKR quasi-isomorphism, a dg cyclic
Morita map from `End(K)`, a categorical pairing comparison, a whole-carrier
Coxeter action, complex EML branch semantics, or a global rapid-decay
identification.

## 17. The next diagonal intersection

Seven frontiers remain live:

1. contract the completed factorial-HKR kernel or find its first surviving
   class;
2. construct the compact-generator evaluation/Morita map into the
   matrix-factorized diagonal;
3. compare the categorical negative-cyclic trace pairing with residue;
4. lift family and Coxeter transport from the split image to the whole
   completed carrier;
5. fill or classify the 26-term coordinate-order kernel difference;
6. attach complex branch-aware EML/`LogLift` semantics;
7. connect the local completed carrier to global rapid-decay thimbles.

The highest-value successor is the intersection of the first three.  A
continuous kernel contraction would turn the split bridge into a local
quasi-isomorphism.  A dg cyclic Morita source would select categorical
cycles.  Their pairing comparison would test whether those two constructions
are compatible rather than merely adjacent.  Failure at any corner would
produce a precise class, trace defect, or continuity obstruction.

