# Seven-face incidence, metric shadows, and three-branch coherence

Status: native theorem for the coordinate normal-crossing family.
Date: 2026-09-11.

Let

\[
 S=\mathbb Q[t,u,v]_{(t,u,v)},\qquad
 I_1=(t^a),\ I_2=(u^b),\ I_3=(v^c),\qquad a,b,c>0.       \tag{118.16}
\]

Every claim below is restricted to these three independently generated
coordinate ideals.

## 1. Two Rees objects, not one ambiguous one

The genuine multi-Rees algebra keeps three independent grading variables:

\[
\mathcal R_{\mathrm{multi}}
=S[I_1z_1,I_2z_2,I_3z_3]
\cong S[A,B,C],
\quad A=t^az_1, B=u^bz_2, C=v^cz_3.                     \tag{118.17}
\]

There are no relations among (A,B,C): their distinct (z)-multidegrees
make the displayed map injective.  On the diagonal, the ordinary Rees algebra
of (J=(t^a,u^b,v^c)) is instead

\[
\mathcal R_J\cong
\frac{S[T_1,T_2,T_3]}{
(u^bT_1-t^aT_2,\ v^cT_1-t^aT_3,\ v^cT_2-u^bT_3)}.         \tag{118.18}
\]

The complete-intersection ideal (J) is of linear type, so these Koszul
relations generate the kernel.  Equation (118.17) retains independent branch
axes; (118.18) records their diagonal comparison.  Neither is silently
substituted for the other.

## 2. The seven nonempty faces

Set

\[
\begin{array}{lll}
D_1=S/I_1,&D_2=S/I_2,&D_3=S/I_3,\\
P_{12}=S/(I_1+I_2),&P_{13}=S/(I_1+I_3),&
P_{23}=S/(I_2+I_3),\\
&&T_{123}=S/(I_1+I_2+I_3).
\end{array}                                                \tag{118.19}
\]

The split and coupled objects are

\[
D=D_1\oplus D_2\oplus D_3,
\qquad C=S/(I_1I_2I_3).                                   \tag{118.20}
\]

Since coordinate monomial ideals satisfy
(I_1\cap I_2\cap I_3=I_1I_2I_3), the signed incidence maps

\[
\begin{aligned}
\alpha([s])&=([s],[s],[s]),\\
\beta(x_1,x_2,x_3)&=(x_2-x_1,\ x_3-x_1,\ x_3-x_2),\\
\gamma(y_{12},y_{13},y_{23})&=y_{12}-y_{13}+y_{23}
\end{aligned}                                             \tag{118.21}
\]

form the exact augmented incidence complex

\[
0\longrightarrow C\xrightarrow{\alpha}D
\xrightarrow{\beta}P_{12}\oplus P_{13}\oplus P_{23}
\xrightarrow{\gamma}T_{123}\longrightarrow0.             \tag{118.22}
\]

In particular (\beta\alpha=0) and (\gamma\beta=0).

The clean proof is multigraded.  For a monomial (t^iu^jv^k), let (L)
be the nonempty set of branch thresholds it has not crossed.  The surviving
part of (118.22) has dimensions

\[
1,\ |L|,\binom{|L|}{2},\binom{|L|}{3}                    \tag{118.23}
\]

and is the augmented cochain complex of the simplex on (L), hence exact.
The computation in the evidence checks every threshold chamber and the signed
matrix products.

## 3. The residual is a kernel, not three uncorrected pair faces

Define

\[
E_{123}=\ker\bigl(gamma:
P_{12}\oplus P_{13}\oplus P_{23}\to T_{123}\bigr).        \tag{118.24}
\]

Then (118.22) splits into two exact extensions

\[
0\to C\to D\to E_{123}\to0,
\qquad
0\to E_{123}\to\bigoplus P_{ij}\to T_{123}\to0.         \tag{118.25}
\]

Thus the split/coupled excess is pairwise incidence corrected once by the
triple face.  In the Grothendieck group and at every multidegree,

\[
[D]-[C]=[P_{12}]+[P_{13}]+[P_{23}]-[T_{123}].             \tag{118.26}
\]

At a point below exactly two thresholds, the residual dimension is one; below
all three, it is (3-1=2).  A divisor-only or raw pair-count observer misses
this triple correction.

## 4. Relative object-per-dimension

The construction has a canonical semantic rank ascent:

| relative rank | object | information carried |
|---:|---|---|
| 0 | (C\to D) | selected coupled/split comparison |
| 1 | (D_i) | individual branch objects and ordered ports |
| 2 | (P_{ij}) | pair intersections and restriction maps |
| 3 | (T_{123}) | triple intersection and the correction map |
| 4 | (E_{123}) with (118.25) | extension object comparing global arrangements |
| 5 | (chi_{123}) | coherence of the six restriction squares |

This is relative dimension: ranks four and five are proof/comparison objects,
not new strata of `Spec(S)`.

## 5. Metric shadows and exact collision loci

The transverse branch multiplicities give

\[
e_1=a+b+c,\qquad e_2=ab+ac+bc,\qquad e_3=abc.              \tag{118.27}
\]

Here (ab,ac,bc) are pair-intersection multiplicities and (abc) is the
triple-intersection length.  The unordered branch orders are exactly the
three roots of

\[
z^3-e_1z^2+e_2z-e_3.                                     \tag{118.28}
\]

All three shadows are necessary in general.  The controls

\[
\begin{array}{c|c|c}
\text{retained}&\text{first triple}&\text{colliding triple}\\\hline
(e_1,e_2)&(1,4,4)&(2,2,5)\\
(e_1,e_3)&(1,6,6)&(2,2,9)\\
(e_2,e_3)&(2,9,9)&(3,3,18)
\end{array}                                                \tag{118.29}
\]

show respectively that omitting (e_3,e_2,e_1) loses information.  The full
packet is conservative only for the unordered positive-integer branch-order
family, not for arbitrary three-dimensional singularities.

## 6. Ordered ports and the coherence 3-cell

Add the ambient vertex (S) to the seven quotients (118.19).  For every
(A\subseteq\{1,2,3\}), put

\[
X_A=S/\sum_{i\in A}I_i.                                   \tag{118.30}
\]

These eight objects and their quotient maps form a strict Boolean 3-cube.
It has six square faces.  Each square commutes because quotienting by (I_i)
and then (I_j) equals quotienting by (I_i+I_j).  Consequently all six
permuted routes from (S) to (T_{123}) are the same canonical quotient.

Let (sigma_{ij\mid A}) be the identity 2-cell filling the corresponding
commuting square.  The literal cube interior supplies a 3-cell

\[
\chi_{123}:\partial[0,1]^3(\sigma_{ij\mid A})
\Longrightarrow [0,1]^3.                                 \tag{118.31}
\]

Its boundary is the named list of six squares, not merely equal endpoints.
The signed cellular boundary gives exactly (gamma\beta=0); the boundary of
the boundary vanishes.  This supports the scoped colored-polygraphic
production

```text
CoordinateIncidenceExtend3:
  (ordered branches; seven faces; six square fillers)
  -> (exact augmented incidence packet; chi_123)
```

The input colors keep branch ports ordered.  An `S_3` relabeling action is
available separately.  Forest--Mimram supply the source setting in which
critical branchings and named 3-cells support coherence; Hackney--Robertson
license colored props with ordered ports.  Our filler is native because this
coordinate quotient cube is strict.  No unrestricted `IncidenceExtend_3`
production is promoted.

## Theorem 118.B -- coordinate three-branch incidence

For (118.16), the seven face objects assemble into the exact complex
(118.22).  Its split/coupled residual is the canonical extension object
(E_{123}), whose class is pair incidence minus the triple correction.  The
metric packet ((e_1,e_2,e_3)) recovers the unordered branch orders and every
two-coordinate projection has explicit collisions.  The strict quotient cube
supplies six named square fillers and a scoped coherence 3-cell, yielding
`CoordinateIncidenceExtend3` with ordered ports.

> **Freeze evidence, not ontology.**
