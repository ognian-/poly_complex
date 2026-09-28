# Theory310 — integral spectral gluing and four-port reopening

Advisory packet at closed309 baseline
`7aa3d78819329e24b72335951cd525ee5888488d`. The JSON pins the actual K7
carrier, inherited spring records, atlas309/grammar309, and producer.
This lane read no corpus, changed no old record or global atlas/grammar,
and made no commit. `automatic_promotions=0`.

The actual21-state unit-metric spring has saturated observed and hidden
intersection lattices of ranks11 and10. Their orthogonal sum has index
**1536**, with finite gluing group

    (Z/2)^5 direct_sum Z/48.

The projector denominator48 is exactly the **exponent**, not the order,
of this quotient. Both component discriminant groups have order1536 and
are joined by an explicit bilinear anti-isometry. The packet retains
their integral bases, Gram matrices, Smith transformations, native glue
lifts, spectral operators, and dual loads, so it reconstructs the entire
native lattice and pencil.

Future integer loads expose a second distinction: four new scalar ports
are necessary and sufficient to reopen all ten hidden dimensions. The
native coordinate ports e1,e2,e7,e12 open7,8,9,10 dimensions successively.
Gluing labels alone do not determine spectral visibility: the zero-label
integral hidden port e12-e2 already opens three dimensions.

## 1. A reusable exponent and projection theorem

Let Lambda=Z^n and let `Q^n=W direct_sum V` be a rational complementary
decomposition. Write Pi for the projection onto W along V and define

    L_W = W intersect Lambda,  L_V = V intersect Lambda,
    M = L_W direct_sum L_V,  A = Lambda/M.

The lattice M has full rank, so A is finite. Projection induces an
isomorphism

    A -> Pi Lambda / L_W,   [x] |-> [Pi x].              (1)

It is surjective by definition. If `Pi x in L_W`, then
`x-Pi x in V intersect Lambda=L_V`; hence its kernel is exactly M.
Similarly `A` is isomorphic to `(I-Pi)Lambda/L_V`.

For every positive integer d, (1) gives

    d A=0
    iff d Pi Lambda subset L_W
    iff d Pi has integer entries.                      (2)

The last equivalence uses that the image of Pi already lies in W.
Consequently the least common denominator of the entries of Pi is
exactly the exponent of A. It equals1 precisely when the split admits
an integral unimodular adapted basis, recovering Theory309's criterion.
It need not equal the order of A. No metric, positivity, or unimodularity
is required for (1)–(2), only a rational complementary decomposition.

The receiver-specific application is a positive rational metric G,
symmetric energy K, and dual load matrix E. The observed space is

    W=span{G^-1 E, (G^-1 K)G^-1 E, ...,
           (G^-1 K)^(n-1)G^-1 E},

and `V=W-perp-G`. Self-adjointness of `G^-1 K` makes both spaces invariant.
All arithmetic and subspaces here are exact, not numerical eigenspaces.

## 2. Saturated native intersection lattices

The addressed carrier remains
`theory173-k7-incidence-carrier.json`, SHA256
`3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011`.
From its actual120-by20 signed incidence matrix A, reconstruct

    K=diag(A^t A,2)+(e0-e20)(e0-e20)^t,
    G=I21, E=diag(1_20,1).

The exact observed rank is11, hidden rank10, and the inherited native
orthogonal projector is recovered with `Pi[1,1]=19/48`.

The producer first computes the rational observed Krylov space. Integer
kernels of its metric annihilator and of the resulting hidden annihilator
produce column bases O and H of the two saturated intersections. This
does not treat a denominator-cleared rational basis as automatically
saturated. The packet supplies integer left inverses

    J_O O=I11,  J_H H=I10.                              (3)

Together with the correct rational spans, these certify exact saturation:
if `x=Oa` is integral with rational a, then `a=J_O x` is integral. The same
argument applies to H. Native orthogonality is `O^t H=0`.

Put `F=[O,H]`. The frozen integer unimodular Smith matrices U,V satisfy

    U F V = D,
    D=diag(1 repeated15 times, 2 repeated5 times, 48).   (4)

Thus

    [Z21 : O Z11 + H Z10] = |det F| = 1536,
    Z21/(O Z11 + H Z10) = (Z/2)^5 direct_sum Z/48.

An independent literal verifier checks(3), all of(4), the unimodularity
of U,V by fraction-free determinants, and the full native Krylov rank.
It also checks that K preserves each lattice's rational span and that
the old external loads are orthogonal to H. These are sufficient to
identify the actual observed/hidden spaces, not an abstract replacement.

The two positive integral Gram matrices

    G_o=O^t O,  G_h=H^t H

both have determinant1536. Their nonunit Smith factors are both
`[2,2,2,2,2,48]`. Hence neither projector denominator nor the dimension of
the hidden space is a substitute for the lattice index.

## 3. Bilinear discriminant gluing, with actual lifts

For an integral unimodular ambient metric, projection gives canonical
isomorphisms

    A ~= L_W^*/L_W ~= L_V^*/L_V.                         (5)

Indeed Pi Lambda lies in `L_W^*`: for `l in L_W`,
`<Pi x,l>=<x,l>` is integral. Conversely, any integer functional on the
primitive lattice L_W extends to Lambda since the quotient is free.
Unimodularity identifies the extended functional with an ambient integral
vector x, whose W-projection is the desired dual vector. Thus
`Pi Lambda=L_W^*`; similarly on V. Combined with(1), this proves(5).

Under these identifications the discriminant bilinear pairings are
opposite modulo Z, since for integral x,y

    <Pi x,Pi y> + <(I-Pi)x,(I-Pi)y> = <x,y> in Z.       (6)

These are **bilinear discriminant forms**. The ambient unit lattice is
odd, and the observed lattice contains an odd-norm vector, so no
unqualified even-lattice quadratic form modulo2Z or quadratic
anti-isometry is asserted.

The gluing is reconstructive. For the six nonunit positions j in(4), set

    x_j=U^-1 e_j in Z21,
    c_j=F^-1 x_j=V e_j/d_j in Q21.                      (7)

The x_j are actual native integer vectors. Their classes generate A with
orders `d_j=(2,2,2,2,2,48)`. The top11 and bottom10 coordinates of c_j
give paired classes in the two dual lattices. The packet freezes all six
native x_j and both rational components, not only invariant factors.

In this ordered generator basis the observed discriminant pairing is
the following matrix modulo Z; the hidden pairing is its negative:

    1/48 * [[24,  0,  0,  0,  0, 24],
            [ 0, 24,  0,  0, 24,  0],
            [ 0,  0, 24,  0,  0,  0],
            [ 0,  0,  0, 24,  0, 24],
            [ 0, 24,  0,  0,  0,  0],
            [24,  0,  0, 24,  0, 19]].                 (8)

The independent checker verifies dual integrality of each component,
checks(6) exactly, and enumerates all1536 generator combinations modulo
the respective integral component coordinates. Each component yields
1536 distinct dual classes. The Gram determinants then prove that they
exhaust both discriminant groups.

Equivalently, the admissible state coordinates in the rational spectral
split are

    F^-1 Z21 = Z21 + sum_j Z c_j = V D^-1 Z21.          (9)

Thus adjoining the six frozen paired glue classes to the two integral
intersection lattices reconstructs the original Z21, not merely an
isomorphic group of the same order. Explicitly, U maps the F columns to
the D-column lattice and the x_j to the missing nonunit unit vectors;
together these generate every native integer coordinate.

The assumptions in(5)–(6) are essential. For the hostile four-state metric
`G=2I4` and two independent diagonal lines, the same split has gluing
group `(Z/2)^2`, exponent2 and index4, while each component Gram
determinant is16. The gluing group then does not exhaust the component
discriminant groups. The generic exact constructor retains this
unimodularity guard. With `G=I4`, the same example already demonstrates
exponent2 versus index4 without large matrices.

## 4. Preserve the full pencil, metrics, and load variance

The spectral-coordinate matrices are

    G_s=F^t G F=diag(G_o,G_h),
    K_s=F^t K F=diag(K_o,K_h), E_s=F^t E.               (10)

Both metrics, both energies, and the entire dual-load matrix are frozen.
The native matrices reconstruct as `G=F^-t G_s F^-1`,
`K=F^-t K_s F^-1`, `E=F^-t E_s`. Their full response is unchanged:

    E_s^t (K_s+z G_s)^-1 E_s = E^t (K+zG)^-1 E

where the full pencil is regular. The old loads have zero hidden block,
but the hidden spectrum remains in the reconstructive package.

Unlike Theory309's unimodular chain normal form, F is not unimodular.
Accordingly

    det(K_s+zG_s) = 1536^2 det(K+zG),
    det G_s = 1536^2 = 2359296.

One must retain this factor when reconstructing a native determinant.
The generalized characteristic polynomial, normalized by det G_s, is
unchanged. Using identity metrics in both blocks or allowing arbitrary
independent integer block coordinates would change the receiver.

For a new native integer dual port ell in the unit metric, the vector
decomposition uses `F^-1 ell`, whereas the transformed dual load is
`F^t ell`. They are not interchangeable; rather
`G_s^-1 F^t ell = F^-1 ell`. The bounded service returns both.

## 5. Exactly four new scalar ports are needed for full reopening

The ten-dimensional hidden operator `L_h=G_h^-1 K_h` has characteristic
polynomial

    (z-12)^4 (z^2-23z+116)
      (z^4-54z^3+1081z^2-9496z+30832).                 (11)

Its minimal polynomial is the product of these three factors with only
one copy of `z-12`, of degree7. Therefore the Krylov space generated by
any single new scalar port in the hidden space has dimension at most7.
Native coordinate port e1 achieves7, so this upper bound is sharp.

The frozen exact eigenspace for eigenvalue12 has dimension4. The operator
is self-adjoint for the positive hidden metric, so its eigenspace
projection commutes with all Krylov powers. Each scalar port contributes
at most one vector to this four-dimensional eigenspace. Consequently at
least four new scalar ports are necessary to observe the entire hidden
space; none of the old loads contributes there by the definition of the
hidden space.

The following addressed ports attain the lower bound:

| Added native coordinate ports | Newly observed hidden dimensions | Total observed dimensions |
| --- | ---: | ---: |
| e1 | 7 | 18 |
| e1,e2 | 8 | 19 |
| e1,e2,e7 | 9 | 20 |
| e1,e2,e7,e12 | 10 | 21 |

The packet gives exact coordinates and gluing labels for every port.
Fresh Sage checks independently form the full21-step native Krylov
matrix with the old two external loads augmented by each displayed
prefix; their ranks are18,19,20,21. No numerical eigenvalue separation
or rank tolerance is used.

The labels of e2 and e12 are the same,
`(1,0,1,0,0,28)` in the displayed invariant factors. Nevertheless their
difference `e12-e2` is a nonzero *integral hidden* vector, has zero gluing
label, and opens three hidden dimensions. Thus a finite gluing label alone
does not encode spectral visibility; lattice vectors, metrics, and port
maps must remain in the reconstructive package. Integral separate
decomposability is an arithmetic condition, not the assertion that a
port has no hidden component.

## 6. Bounded service, validation, and non-claims

The Sage-free service is
`apoly/theory310_metric.py:integer_port_certificate` with closed schema

    {"coefficient":"Z", "receiver":"native-K7-spectral-gluing",
     "ports":[[twenty-one literal integers], ...]}

It accepts1..4 ports, each entry in -8..8, and rejects booleans, floats,
wrong dimensions, extra fields, and wrong receiver/coefficient labels.
These are executable budgets, not theorem bounds. It freshly checks the
packet byte digest and all source digests on every call, including warm
calls, and returns exact rational observed/hidden coordinates, integral
transformed dual loads, native projections, six gluing residues, separate
integrality flags, and individual/joint hidden Krylov ranks. It retains
the original21-state/full-hidden sidecar and performs no promotion.

Eight pure exact tests pass under audited Python. Three additional
direct-Sage tests independently reconstruct the integer intersections and
Smith quotient, exercise exponent/index and nonunimodular-discriminant
hostiles, and recover the full native future-port Krylov ranks. All eleven
pass on the direct Sage host. The initial audited-Python optional-Sage
probe encountered that environment's missing Singular runtime; tests now
activate the separate Sage lane only when launched in the actual Sage
host, and clean audited-Python runs explicitly skip those three tests.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory310_metric.py -v
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/sage -c "import unittest; import test_theory310_metric as t; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(t)); assert r.wasSuccessful()"
```

Authority is receiver-local mathematical proof and independent exact
reconstruction, not Lean kernel verification. No new CW attaching map,
regular-polyhedral realization, chain homotopy equivalence, or ordinary
state-dimension reduction is inferred. There are exactly21
native states throughout; the integer gluing augments the data of the
rational11+10 split rather than deleting the hidden ten. Broad metric
changes or changed integer port maps require fresh observed-space and
lattice checks. Corpus, benchmark, trajectory, and publication obligations
remain the main campaign's separate recurrent lanes.

The strongest successor is a portable gluing-aware spectral constructor
for changed positive integral metrics and joined receivers, with explicit
ambient discriminant corrections when unimodularity fails. Any such
constructor must preserve actual lattice embeddings and dual ports; the
invariant factors alone are insufficient.
