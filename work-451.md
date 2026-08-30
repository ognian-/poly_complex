# Work 451 — Coxeter reaches the whole completed carrier

Status: complete. Date: 2026-08-30.

The former whole-carrier symmetry frontier closes in two complementary ways.
Let `zeta=zeta_12`.  Weighted coordinate scaling

```text
x -> zeta^4 x,
y -> zeta^3 y
```

fixes `W=x^3+y^4`.  Acting on every bar slot therefore gives a continuous
order-twelve chain automorphism `T_bar` of the entire product-completed
curved negative-cyclic bar complex.  It preserves Hochschild multiplication,
curvature insertion, Connes `B`, and the completion.  Exact weight checks cover
64 form states, 363 bar states under all three operators, every materialized
factorial section term through weight two, and every term in the 363
uncurved homotopies, with zero failures.

The special deformation retract `(q,j,H_q)` gives a second action:

```text
P       = j q,
T_split = j T q + (1-P),
T_split^-1 = j T^-1 q + (1-P).
```

Thus `T_split` acts by Coxeter on the semantic summand and by identity on the
contractible HKR kernel.  It has order twelve on the whole carrier.  On the
1,782-coordinate prefix, `P` has rank six and kernel dimension 1,776; all
projection, section, and kernel-generator tests vanish exactly.

The two actions are deliberately not identified.  The slot action is
nontrivial on many kernel directions, whereas the split action fixes them.
Their difference lands in `ker(q)`, vanishes on `im(j)`, and has the explicit
continuous homotopy

```text
S = H_q (T_bar-T_split),
D S+S D = T_bar-T_split.
```

So the semantic Coxeter action is canonical only in the derived sense; its
contractible-kernel realization retains geometry.

Both actions preserve the Work 450 categorical form.  Every nonzero entry of
`-G_Res` joins reciprocal characters, and the Work 414 non-scalar
polarization commutes because it is a spectral polynomial in `M+M^-1`.
The asymmetric Seifert lift remains available after orientation is retained.

The Gauss–Manin side also reaches the whole completed carrier, but by a
different mechanism.  Work 424's strict connection

```text
nabla_bar = partial_lambda + U^-1 L_W,
U = 1-lambda^2*x/3
```

preserves bar length, so its exact curved/Connes commutator identities extend
componentwise to the product completion.  Factorial HKR folds it to
Gauss–Manin through the explicit Cartan homotopy.  The finite chart correction

```text
A_lambda=(u/12)
  (4y partial_x^2-lambda(y partial_y^2+partial_y))(-) dxdy
```

is retained; it is genuinely nonzero off top degree and vanishes on the six
top modes.  The higher/categorical pairing is horizontal on homology.

Finally, the Work 449 quasi-isomorphism transports Coxeter to the categorical
source in the derived category:

```text
[T_B] = [Psi]^-1 [T_split] [Psi].
```

This derived action has order twelve and preserves the canonical pairing.
No strict inverse to `Psi`, equivariant structure on the chosen `K`, or
family-horizontal `End(K)` chain map is claimed.  Those are now a precise
chain-model refinement, not a missing semantic symmetry.

```text
report  Coh_poly/work451-e6-completed-categorical-symmetry/v1
digest  c4d883083bae09e96ba4fc83b9c20856c395a336ee78d0c1b8c446a12a82f090
```

> **Freeze evidence, not ontology.**
