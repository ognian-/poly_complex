# Multilevel Mackey–Tambara authority contract

Status: frozen algebraic interface. Date: 2026-09-07.

## 1. Tower and action

The native laboratory is

\[
 A_0=\mathbb Z/27,qquad
 A_1=A_0[t]/(t^2+t+1),qquad
 A_2=A_1[u]/(u^3-t).                                   \tag{1872.1}
\]

Thus `A2` is free of rank three over `A1` and rank six over `A0`.  The map

\[
 \gamma(u)=u^2,qquad \gamma(t)=t^2                    \tag{1872.2}
\]

is to be verified as an order-six automorphism.  Its order-three subgroup
`C3=<gamma^2>` fixes `A1`; its order-two subgroup `C2=<gamma^3>` supplies
complex conjugation.  Reduction modulo three is a second finite panel, not a
reflecting functor.

## 2. Typed operations

For subgroups `H <= K <= C6`, and only after verifying that `x` is
`H`-fixed, the campaign uses

\[
 \operatorname{res}_H^K:(A_2)^K\hookrightarrow(A_2)^H,
\]

\[
 \operatorname{tr}_H^K(x)=\sum_{g\in K/H}g x,qquad
 N_H^K(x)=\prod_{g\in K/H}g x.                          \tag{1872.3}
\]

`res` is a ring map, `tr` is additive, and `N` is multiplicative.  The last
two are not interchangeable.  Coset representatives and their witness
bijections are retained even when an aggregate is independent of the choice.

Conjugation has two levels which must not be conflated.  Because `C6` is
abelian, subgroup conjugation fixes every subgroup.  Nevertheless `gamma`
acts nontrivially on coefficient elements.  A valid conjugation cell records
both facts.

## 3. Equations to be decided natively

The first gate must decide:

- trace and norm agreement with multiplication-matrix trace/determinant;
- restriction, projection, and unit-degree laws;
- additive and multiplicative transitivity down `A2 -> A1 -> A0`;
- coefficient conjugation compatibility;
- the Mackey double-coset comparison for both nested and transverse
  `C2,C3 <= C6` panels; and
- index-three norm-of-sum reciprocity, including its mixed orbit-transfer
  terms.

No item is assumed merely because it has the name “Mackey” or “Tambara.”
Each receives a symbolic derivation or exhaustive finite certificate and a
counterexample deck for stronger variants.

## 4. Authority boundary

The finite ring tower is an Artin quotient of a cyclotomic presentation.  It
is not the completed cyclotomic tower of the source paper.  The subgroup
formulas are ordinary finite algebra; they do not construct genuine
equivariant spectra, spectral norms, a Tambara functor, a Mackey functor, or
coherent normed infinity-categorical data.

Likewise:

- equality of orbit sums or products does not identify their factor or
  coset witness spaces;
- an abelian double-coset panel does not settle nonabelian conjugation;
- reduction modulo three may reveal torsion but cannot reflect arbitrary
  equality over `Z/27`; and
- the words restriction, Frobenius, and transfer remain typed by their
  source and target objects.

The grammar may use `Mackey-shaped` or `Tambara-shaped` for verified finite
relations.  Unqualified promotion requires a separately constructed object
with all relevant coherence.

> **Freeze evidence, not ontology.**
