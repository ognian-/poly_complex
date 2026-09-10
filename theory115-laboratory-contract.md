# Theory 115 native laboratory contract

Status: prospectively frozen. Date: 2026-09-10.

## Lattice laboratory L

The primary object is the generic line (F\zeta) over
(R=\mathbb Q[t]_{(t)}\subset F=\mathbb Q(t)), with the marked normalized
lattice (R\zeta) and integral syzygy lattice (R s_2). The original fixture
has (s_2=t^2\zeta). A hostile family replaces the exponent by
(m\in\{0,1,2,3,5\}) without claiming it arises from the same polynomial
family.

The syzygy basis ((s_1,s_2)) and the Koszul boundary

\[
 b_{12}=t^2s_1+(x-ty)s_2
\]

remain marked. Any comparison between the lattice quotient and marked
Koszul torsion must say which generator it uses.

## Formal-local laboratory F

Use the exact four-corner ring diagram

```text
R = Q[t]_(t)  ------> F = Q(t)
     |                    |
     v                    v
Rhat = Q[[t]] -----> Fhat = Q((t)).
```

The directly executable panel represents rational functions as coprime
polynomial pairs and truncated Laurent series only when a finite calculation
is required. Ring intersection is proved symbolically: a rational function
lies in `Rhat` precisely when its `t`-adic valuation is nonnegative, hence it
is regular at the height-one point and belongs to `R`.

Base-change panels include `B`, `K2`, `K3`, `H1(K3)`, the marked section, the
free module `R`, and torsion modules `R/(t^m)`. Completion is never replaced
by one finite truncation in a theorem statement.

## Augmentation laboratory A

The total augmentation is (K_3\to B=H^0(K_3)). Its generic normal form is

\[
 K_{3,F}\simeq B_F\otimes\Lambda(\zeta)\longrightarrow B_F.
\]

The finite residue calibration replaces (B_F) by (mathbb Q) and studies
(E=\Lambda_{\mathbb Q}(\zeta)\to\mathbb Q). The bar resolution computes
(operatorname{Tor}^E_n(\mathbb Q,\mathbb Q)) and the unit endomorphism map
tests full faithfulness. These calculations may obstruct category functors;
they do not establish a general infinity-categorical theorem by themselves.

## Observer and reopening laboratories O

Four bounded panels are admitted:

1. the exact category of finite-length `R`-modules and flags of DVR lattices,
   calibrating the relative index theorem;
2. Hochschild chains of the dual-number/exterior calibration, separating
   covariant homology from cohomological variance;
3. the nodal Milnor square and powers of a common Noetherian ideal, testing
   pro-excision without claiming ordinary excision; and
4. a generic complete-intersection presentation versus the special
   height-two, three-generator ideal, testing the higher-codimension
   matrix-factorization guard.

Finite Reedy diagrams and Waldhausen histories are used only after their
objects and ambient exact category are named.

## Reproducibility boundary

All exact matrices, valuations, quotient lengths, bar ranks, and finite
incidence diagrams are reconstructed in new Theory 115 code. Imported source
theorems remain separately labelled. No historical Work is replayed.

> **Freeze evidence, not ontology.**

