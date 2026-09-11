# Theory 121 -- genuine Tate gluing and the twisted-shadow bridge

Status: native relative-spectral theorem with explicit genuine reconstruction.
Date: 2026-09-11. Works 3293--3302.

Let `k` be a perfect field of characteristic two, let

\[
 A=k[e]/(e^2),\qquad M=A\otimes_k A,
\]

and let `C_2=<tau>` exchange the two tensor factors.  Computations over
`F_2` are the smallest control; the incidence application uses `F_8` so
that seven distinct affine slopes remain available.

## 1. The coefficient Mackey and Green packet

In the ordered basis `(1|1,1|e,e|1,e|e)`, define

\[
 \underline M(C_2/e)=M,
 \qquad
 \underline M(C_2/C_2)=M^{C_2},                           \tag{121.27}
\]

with restriction the inclusion and transfer the norm `N=1+tau`.  Then

\[
 \operatorname{res}\operatorname{tr}=1+\tau,
 \qquad
 \operatorname{tr}\operatorname{res}=2=0.                \tag{121.28}
\]

These are exactly the nontrivial `C_2` Mackey identities.  Multiplication
on `M` and on its invariant subalgebra satisfies Frobenius reciprocity,
so (121.27) is also a coefficient Green functor.  Its geometric degree-zero
quotient is

\[
 M^{C_2}/N(M)
 =k[1|1]\oplus k[e|e].                                    \tag{121.29}
\]

Thus the former invariant/norm calculation is now an orbitwise packet with
restriction and transfer, rather than a bare quotient.

Every ordinary Mackey functor has a genuine Eilenberg--MacLane realization.
Consequently `H underline M` is an actual genuine `C_2` object.  Its
underlying naive object is `HM`, and the degree-zero geometric-fixed quotient
is (121.29).  This statement does not assert that all geometric-fixed
homotopy groups are concentrated in degree zero.

## 2. The complete Tate calculation

Over characteristic two, a complete resolution for `C_2` applies the same
differential

\[
 N=1+\tau
\]

in every degree.  It squares to zero, has rank one on the four-dimensional
module `M`, and has a three-dimensional kernel.  Therefore

\[
 \widehat H^n(C_2;M)
 \cong k[1|1]\oplus k[e|e]
 \quad\hbox{for every }n\in\mathbb Z.                     \tag{121.30}
\]

The single-row Tate spectral sequence for `HM` has no possible differential
or additive extension. Equivalently, the complete-resolution model computes
the target directly:

\[
 \pi_j\bigl((HM)^{tC_2}\bigr)
 \cong \widehat H^{-j}(C_2;M).                             \tag{121.31}
\]

Writing `u` for the cohomological degree-one periodicity class gives the
graded algebra description

\[
 \widehat H^*(C_2;M)
 \cong A^{(1)}\otimes_k k[u,u^{-1}],\qquad |u|=1,          \tag{121.32}
\]

where the nilpotent generator of `A^(1)` is represented by `[e|e]`.

## 3. A relative spectral lift and a genuine gluing object

The pure square

\[
 q:A^{(1)}\longrightarrow\widehat H^0(C_2;M),
 \qquad a\longmapsto[a\otimes a]                          \tag{121.33}
\]

is `k`-linear after Frobenius twisting and is an isomorphism.  On a chosen
dual-number presentation it has the linear cycle representative

\[
 1\longmapsto1|1,\qquad e\longmapsto e|e.
\]

For `1+e`, this representative differs from the literal tensor square by the
norm `1|e+e|1`.  Hence the representative is presentation-dependent, while
the homotopy class (121.33) is not.

Under `Hk`-modules versus complexes of `k`-vector spaces, (121.33) determines
a relative spectral map

\[
 \Delta_A^{\mathrm{rel}}:
 H(A^{(1)})\longrightarrow(HM)^{tC_2}.                    \tag{121.34}
\]

Ayala--Mazel-Gee--Rozenblyum reconstruct genuine cyclic objects from their
geometric strata and Tate gluing maps.  At `C_2`, the pair

\[
 E_0=HM,\qquad E_1=H(A^{(1)}),\qquad
 \gamma:E_1\xrightarrow{\Delta_A^{\mathrm{rel}}}E_0^{tC_2} \tag{121.35}
\]

therefore defines an actual genuine `C_2`--`Hk` module `G_A`.  This is the
first genuine realization of the campaign's pure-square packet.  It is not
identified with `H underline M`; they are two different constructions with a
shared degree-zero receiver unless an additional comparison is supplied.

Nor is (121.34) silently cast to the sphere-relative Nikolaus--Scholze Tate
diagonal: `HA smash_S HA` has extra derived homotopy, whereas the present
target is the explicitly controlled relative object
`HA smash_{Hk} HA = HM`.

## 4. Periodic multiplication and Frobenius

Algebra multiplication `mu:M->A`, with trivial `C_2` action on `A`, induces
in every Tate degree

\[
 \widehat H^n(C_2;M)\longrightarrow
 \widehat H^n(C_2;A)\cong A\,u^n.                         \tag{121.36}
\]

It sends `[1|1]u^n` to `u^n` and `[e|e]u^n` to zero.  Consequently the
periodic square

```text
A^(1) u^n  --q_n-->  Tate^n(C2; A tensor A)
    | Frobenius                   | mu_*
    v                             v
 A u^n       ------identity----> A u^n
```

commutes for every integer `n`; its composite is `a -> a^2`, with nilpotent
kernel `k e`.  Equation (121.32) therefore retains a periodic copy of the
nilpotent direction that multiplication forgets in every degree.

This closes all homotopy groups of the relative Eilenberg--MacLane target.
It does not construct an `E_infinity` multiplication on `G_A`.

## 5. A twisted Hochschild--Tate bridge

Set

\[
 R=M=k[e_1,e_2]/(e_1^2,e_2^2),\qquad \tau(e_1)=e_2.
\]

The degree-zero `tau`-twisted Hochschild shadow is

\[
 HH_0^\tau(R)=R/(\tau(a)b-ba)
             =R/(e_1+e_2,e_1e_2)\cong A.                 \tag{121.37}
\]

The second generator appears because `(e_1+e_2)e_1=e_1e_2`.  Combining the
diagonal quotient in (121.37) with (121.33) gives an algebra isomorphism

\[
 \beta:HH_0^\tau(R)\xrightarrow{\sim}
 \widehat H^0(C_2;R),qquad
 1\mapsto[1],\quad e\mapsto[e_1e_2].                      \tag{121.38}
\]

This is a nontrivial bridge: twisted Hochschild reduction records the
nilpotent on the diagonal, while Tate records it on the pure tensor corner.
For the dual-number control the pure-square adapter identifies them.

Sun's theorem supplies twisted shadows, Morita invariance, and orbitwise
twisted Dennis traces assembling into a Mackey morphism for Green functors.
Equation (121.38) is the finite top-orbit adapter needed to compare that
shadow to this Tate receiver.  We do **not** claim that `beta` has been lifted
to a Mackey-natural equivalence, to twisted `THH`, or to a cyclotomic map.

## 6. Coefficiented incidence totalization

Let `C` be a bounded finite-dimensional incidence complex over `k`, with
trivial `C_2` action, and let `C_2` act on `M tensor C` through `M`.  Since
the incidence direction is bounded, the two totalizations agree and the
field Kunneth theorem gives

\[
 H^*\operatorname{Tot}\bigl(\widehat C(C_2;M)\otimes C\bigr)
 \cong \widehat H^*(C_2;M)\otimes H^*(C).                 \tag{121.39}
\]

This is a genuine coefficiented Fubini law: Tate periodicity and incidence
degree remain separately typed.

For the complete rank-two incidence complex of `k` distinct lines, Theory
121.C and the same augmented-simplex proof in characteristic two give a
single residual in incidence degree one of dimension `k-2`.  Hence each Tate
degree of (121.39) has dimension

\[
 2(k-2).                                                   \tag{121.40}
\]

Over `F_8`, seven distinct affine slopes give rank ten per Tate degree; a
simple collision leaving six distinct slopes gives rank eight.  The lost
rank two is exactly one coefficient-Tate packet.  This statement requires a
field large enough to retain the declared distinct-line configuration; it is
not obtained by reducing seven rational slopes modulo two.

## 7. Hostile boundaries

The following separations survive every computation above.

1. `Sym^2(A)` has dimension three, while Tate degree zero has dimension two;
   the mixed symmetric class is the norm killed by Tate.
2. If two is invertible, finite-group Tate cohomology vanishes; the
   characteristic-two theorem cannot be exported to characteristic zero.
3. `H underline M`, `G_A`, the naive spectrum `HM`, and a cyclotomic spectrum
   are four different types.
4. The bridge (121.38) is proved for the dual-number control, not for every
   twisted algebra or every orbit.
5. Proper Tate gluing supplies genuine equivariance but no circle action,
   cyclic bar object, restriction Frobenii for all primes, or cyclotomic
   coherence.
6. A multiplicative statement on (121.32) is not an automatically coherent
   genuine `E_infinity` algebra structure.

**Theorem 121.I (genuine relative Tate theorem).** For the characteristic-two
dual-number packet, the pure-square quotient extends from degree zero to the
entire periodic Tate target, admits a relative spectral representative, and
is a legitimate gluing arrow for an actual genuine `C_2`--`Hk` module.
Multiplication recovers Frobenius in every degree.  The same pure-square
adapter identifies the finite twisted Hochschild shadow with Tate degree
zero, and coefficiented incidence totalization obeys the bounded Fubini law
(121.39).  These constructions raise the old edge by one genuine and all
relative homotopy layers, while stopping strictly before cyclotomic
coherence.

> **Freeze evidence, not ontology.**
