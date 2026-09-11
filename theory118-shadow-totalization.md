# Shadow versus incidence totalization

Status: native finite comparison theorem with a nonexact control.
Date: 2026-09-11.

## 1. A common typed square

Retain the coordinate ring (S), the coupled object (C), and the seven
incidence faces from Theorem 118.B.  Write

\[
F^0=D_1\oplus D_2\oplus D_3,
\quad F^1=P_{12}\oplus P_{13}\oplus P_{23},
\quad F^2=T_{123},                                        \tag{118.32}
\]

with differential (\beta,\gamma).  The augmentation in (118.22) is a
quasi-isomorphism

\[
C\xrightarrow{\sim}\operatorname{Tot}_I(F).              \tag{118.33}
\]

Now base-change a presentation-invariant coefficient from Theorem 118.A:

\[
M_{13}=S/(t)\oplus S/(t^3),\qquad
M_{22}=S/(t^2)\oplus S/(t^2).                             \tag{118.34}
\]

For any perfect (S)-complex (M), define the finite linear coefficient
shadow

\[
\operatorname{Sh}_M(X)=M\otimes_S^{\mathbb L}X.           \tag{118.35}
\]

This is a concrete exact functor.  It is not being renamed `THH`, a general
bicategorical shadow, or a cyclotomic spectrum.

The desired comparison has an actual map:

\[
\kappa_{M,F}:
\operatorname{Tot}_I\operatorname{Sh}_M(F)
\longrightarrow
\operatorname{Sh}_M(\operatorname{Tot}_I F),              \tag{118.36}
\]

given by associativity, finite distributivity, and the Koszul sign rule.

## 2. Finite exact-shadow theorem

More generally, an exact functor between stable categories preserves finite
colimits and finite limits.  A bounded totalization is assembled from finite
direct sums, shifts, and cones.  Therefore (118.36) is an equivalence whenever
(F) is finite and bounded and the proposed shadow is exact on its objects.

In the present laboratory every face in (118.32), (C), and both coefficients
in (118.34) are perfect: they are quotients by coordinate regular sequences or
by a nonzero monomial.  Consequently

\[
\operatorname{Tot}_I(M\otimes_S^{\mathbb L}F)
\simeq M\otimes_S^{\mathbb L}C.                            \tag{118.37}
\]

This proves coefficiented incidence descent at finite amplitude.  It does not
say that an arbitrary shadow preserves arbitrary totalizations.

## 3. The hostile coefficient remains visible

At the (t^2)-branch face, the two coefficients give

\[
\begin{array}{c|c}
M& H_0,H_1\text{ elementary divisors of }
M\otimes_S^{\mathbb L}S/(t^2)\\\hline
M_{13}&(1,2)\\
M_{22}&(2,2).
\end{array}                                                \tag{118.38}
\]

Thus the comparison does not erase the selected Smith memory.  Rotation of
the derived coefficient words, restriction to an incidence face, and finite
totalization form a jointly separating span: the word component separates the
coefficient, while the seven-face component separates pair and triple
incidence.  No single scalar target is required.

Presentation descent also commutes with (118.36).  An independent target
basis change induces the cokernel map (\bar b); tensoring (\bar b) with
every face yields a natural transformation of diagrams, and totalization
preserves its naturality square.

## 4. Fubini is a signed chain isomorphism

Let (K^\bullet) be a bounded coefficient complex.  On a homogeneous tensor,
the double-complex differential is

\[
d(k\otimes f)=d_Kk\otimes f+(-1)^{|k|}k\otimes d_Ff.       \tag{118.39}
\]

The two terms anticommute, hence (d^2=0).  Totalizing first in the coefficient
direction or first in the incidence direction gives the same finite direct
sums and (118.39), up to the canonical Koszul permutation.  This is the
finite Fubini filler for (118.36).

The evidence uses the all-three-low incidence chamber, whose nonaugmented
dimensions are (3\to3\to1), and a nontrivial coefficient complex
(mathbb Q^3\to\mathbb Q^2) of rank one.  The total complex has dimensions

\[
9\longrightarrow15\longrightarrow9\longrightarrow2       \tag{118.40}
\]

and homology dimensions ((2,1,0,0)), exactly the tensor product of the
coefficient homology ((2,1)) with the incidence homology ((1,0,0)).

## 5. Derived restriction and Beck--Chevalley

For a face map (S\to S/J), associativity supplies

\[
\begin{aligned}
&(M\otimes_S^{\mathbb L}X)\otimes_S^{\mathbb L}S/J\\
&\qquad\simeq
(M\otimes_S^{\mathbb L}S/J)
\otimes_{S/J}^{\mathbb L}(X\otimes_S^{\mathbb L}S/J).     \tag{118.41}
\end{aligned}
\]

This is the scoped base-change or Beck--Chevalley square.  Perfectness makes
all four corners legal and finite.  Underived base change is not substituted
for it.

## 6. The smallest nonexact obstruction

Let (A=\mathbb Q[t]), (N=A/(t)), and resolve (N) by

\[
P=[A\xrightarrow{t}A].                                    \tag{118.42}
\]

Degreewise ordinary tensor gives

\[
P\otimes_A N=[N\xrightarrow{0}N],                         \tag{118.43}
\]

with (H_0=N) and (H_1=N).  Compressing (118.42) to its cokernel first and
then tensoring gives only (N[0]).  The augmentation comparison

\[
\operatorname{Tot}(P\otimes_A N)\longrightarrow
H_0(P)\otimes_A N                                         \tag{118.44}
\]

has residual (N[1]=\operatorname{Tor}_1^A(N,N)[1]).
Thus ordinary tensor does not descend through the quasi-isomorphism used to
compress the presentation.  This is the first comparison cone, not a failure
of the derived theorem.

Cyclic sliding alone supplies no exactness hypothesis.  A bicategorical or
THH shadow may replace (118.35) only after dualizability, exactness/localizing
behavior, and the relevant variance are checked in its native source.

## Theorem 118.C -- finite coefficiented-incidence Fubini

For the coordinate three-branch packet and any perfect coefficient complex
(M), the map (118.36) is a natural equivalence.  It is compatible with
presentation descent and derived restriction to every face.  For (M_{13})
and (M_{22}), the coefficient-word and incidence components form a jointly
separating span.  If derived tensor is replaced by degreewise underived tensor
after homological compression, the first obstruction is the appropriate
`Tor_1`, explicitly nonzero in (118.44).

> **Freeze evidence, not ontology.**
