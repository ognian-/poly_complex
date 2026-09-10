# Relative factorization through the complete-intersection envelope

Status: native and source-guarded theorem development. Date: 2026-09-10.

## 1. Explicit Chen square

The regular pair factors as

\[
 f_1=x\cdot x,
 \qquad f_2=y(x-ty).                                  \tag{116.27}
\]

Tensoring these two rank-one factorizations gives an **explicit Chen square**
with four rank-one vertices. The two directions compose to `f_1` and `f_2`,
and the scalar squares commute. Its terminal map is

\[
 [x,y]:S^2\longrightarrow S,
\]

so its total-cokernel is

\[
 \operatorname{TCok}=S/(x,y)=\mathbb Q[t].            \tag{116.28}
\]

This is the global marked module `M` as a module over `B_2`. The ring `B_2`
has dimension one, `t` is regular on `M`, and the underlying `S`-module has
projective dimension two. Hence `M` is in Chen's source-supported
total-cokernel receiver.

## 2. Burke–Walker projective chart

The same regular pair defines the potential

\[
 W=f_1T_1+f_2T_2
\]

on the projective auxiliary space. The **Burke–Walker projective chart** and
Chen's square both land, through their respective source theorems, in the
classical complete-intersection receiver `D_sg(B_2)` and carry the marked MCM
object `M`. This is a common receiver, not a newly proved direct equivalence
between every presentation of the two factorization categories.

Neither classical chart contains the negative exterior generator merely by
remembering `B_2`.

## 3. Integral factorization wall defect

The integral factorization chart is real, but it models `B_2`, not the finite
family `B_3`. Their comparison is

\[
 0\to J=(y^3)\to B_2\to B_3\to0.                     \tag{116.29}
\]

Generically `J` vanishes. On the special fibre it has the infinite basis
`y^n`, `n>=3`, inside `Q[x,y]/(x^2,xy)`. Its generator has exact base order
two: `t^2y^3=0` and `ty^3` is nonzero. This is the **integral factorization
wall defect**.

Thus applying the two-potential factorization chart integrally does not cross
the wall for free. It replaces the target by a complete-intersection envelope
and exposes a coherent supported comparison ideal.

## 4. Generic exterior comparison

The third potential is attached relatively:

\[
 K_3\simeq K(B_2;y^3).
\]

After inverting `t`, `y^3=0` already in `B_2`, and

\[
 K_{3,F}\simeq B_{2,F}\otimes\Lambda(\zeta).          \tag{116.30}
\]

Chen and Burke--Walker see the classical `B_{2,F}` object. The **generic
exterior comparison** shows exactly what their minimal classical receiver
omits. The relative Koszul cell restores that exterior direction; its
integral cycle is `s_2=t^2zeta`.

Tu's curved Koszul duality remains a guarded observer, not an application:
the present family has not supplied the source's scalar isolated formal
potential over `C`, conilpotent curved model, and integral compact generator.
Base extending and localizing until those hypotheses hold would already erase
the order-two lattice. No integral cobar detector is inferred.

## Theorem 116.D

Factorization crosses the current wall compositionally:

```text
Chen/Burke--Walker factorization of (B2,M)
  -> relative Koszul attachment by y^3
  -> (K3, Ann(y^3), J, B3).
```

The first stage is a regular complete intersection over the total base. The
second stage records an order-two annihilator and formal-support ideal,
becomes an exterior direction generically, and produces the non-CI finite
special family. This is stronger than a generic-only factorization chart but
does not pretend that the three potentials form a regular sequence or admit a
classical three-dimensional MF theorem.

> **Freeze evidence, not ontology.**
