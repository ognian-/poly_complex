# Work 222 — Branch data as coefficients on corrected squares

Status: complete.

Date: 2026-08-28.

Sixth work of the Coherent Decorated Base-Change campaign.

## 1. Exact local-system lift

The actual EML correction from Work 219 extends to the two-sheet permutation
module

\[
T=\begin{bmatrix}0&1\\1&0\end{bmatrix},\qquad T^2=1.
\]

Tensoring every chain group and map with (mathbb Z^2) preserves

\[
GR-SF=dQ+Qd.
\]

The rank-one EML correction becomes rank two. It intertwines simultaneous
deck transport in every degree, and the corrected cone map remains a chain
map.

Composing this lifted EML square with a strict deck square gives exactly

\[
Q_{\mathrm{deck}\circ\mathrm{EML}}=Q\otimes T,
\tag{222.1}
\]

and the cone comparison is the literal composite predicted by Work 220.
This is a genuine coefficient-level base-change result, not just a label
carried alongside the chain complex.

## 2. The falsifier: unmatched deck actions

If the source carries deck exchange but the target coefficient is held fixed,
the correction no longer intertwines. Its residual rank profile is
`(1,0,0)`. This algebraic failure is the coefficient analogue of a one-sided
deck move leaving the diagonal carrier.

The simultaneous-action hypothesis is therefore load-bearing.

## 3. Three analytic layers

For the finite two-sheet root panel, the affine EML deck correction splits as

\[
c_s(y)=
\underbrace{e^{-y}-e^y}_{\text{analytic}}
-\underbrace{(1-2s)\pi i}_{\text{locally constant}}.
\tag{222.2}
\]

Across 16 sheet states:

- all 16 value transports pass;
- all 48 first-jet transports pass;
- all 16 involution checks pass;
- eight constants are (+\pi i) and eight are (-\pi i).

The derivative of the locally constant term is zero. Consequently first jets
cannot reconstruct branch monodromy, even when all tested tangents agree.

## 4. Erasure and discriminant

The sheet-erasure map `[1 1]` is deck-equivariant but has kernel rank one. It
collapses 16 branch-aware states to eight base states. The bare chain square
survives, while EML values and monodromy do not.

At ((x,y)=(0,0)), the algebraic relation (y^2=x) remains meaningful, but
the root cover is not étale and the lifted logarithm is undefined. No branch
coefficient transport is extended through that discriminant. The lane can be
reopened on its complement with a supplied local trivialization.

## 5. Consequence

Branch structure now has a precise place in the unified picture:

\[
\boxed{
\text{chain correction}
+\text{ local-system coefficients}
+\text{ affine value/jet/constant transport}.}
\]

These layers compose, but none may be inferred from another. The finite phase
panel is not a generic sheaf base-change theorem and chooses no preferred
branch representation.

The report identifier is

```text
Coh_poly/work222-branch-coefficient-corrections/v1
```

with digest

```text
83593ed3d75daed138052da60dbd533bb8721deb585bf52da480313bd2921188
```

Work 223 tests the analogous question for COPY conormal modules and factor
transport.
