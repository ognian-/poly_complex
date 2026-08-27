# Work 152 — nonzero Work2/current coefficient cospan

Status: complete.

Date: 2026-08-27.

Sixth work of the Composable Adapter Atlas / Second Bridge campaign.

## 1. Outcome

The previously missing Work2/current coefficient bridge exists, but not as
the direct arrow that had been sought.

There is no nonzero additive map

\[
\mathbb F_2^4\longrightarrow\mathbb Z^3.
\tag{152.1}
\]

Every element of the source is killed by (2), whereas (\mathbb Z^3) is
torsion-free, so every image must be zero.  This is a genuine algebraic
obstruction, not merely missing implementation evidence.

Both source systems do, however, admit nonzero maps to a common target:

\[
\boxed{
\mathbb F_2^4
\xrightarrow{\alpha}
\mathbb F_2
\xleftarrow{\beta}
\mathbb Z^3.
}
\tag{152.2}
\]

For one selected witness,

\[
\alpha(d_0,d_1,d_2,d_3)=d_0,
\qquad
\beta(a,b,c)=a\bmod2.
\tag{152.3}
\]

The frozen Work2 inverse defect (1011), the current A-column
((-3,3,0)), and the current B-column ((-1,-1,2)) all map to (1).  Thus the
maps distinguish named nonzero operations.  Both the Work2 inverse pair and
each current two-step path map to (1+1=0), preserving composition and guarded
reverse cancellation.

The selected pair is not canonical.  Exhaustive enumeration finds exactly
(32) pairs of (\mathbb F_2)-valued linear functionals satisfying these
sample constraints.  The full family is retained.

This is a nonzero coefficient cospan.  It is not a map of carriers,
histories, operation kinds, Git branches, or higher cells.

## 2. Artifacts

- `apoly/coefficient_micro_adapter.py` — production projection atlas,
  homomorphism checks, history comparison, obstruction, and zero control;
- `apoly/coefficient_micro_adapter_review.py` — independent single-blob and
  current-history reconstruction;
- `env-lean/EnvLean/CoefficientMicroAdapter.lean` — global additivity,
  reversal, named-sample, and direct-obstruction theorems;
- `experiments/exp167_coefficient_micro_adapter.py` — release gate; and
- this report.

The production report is

```text
Coh_poly/work152-coefficient-micro-adapter/v1
da4d1deb0fed900734fedaafc21ae7972794f7ca9f10114d5518fb181b1983d0
```

with source SHA-256

```text
dacc30de8a8eb659033fcbd75c8303aaec75be9e4b8c68a8b95762579d7502a9
```

The independent review digests are

```text
clean     79e20f90fe2b36587aafae4b48bd8a732014e71f59d44de5896c3c89f96a2bbc
public    e4e792cbf52707512c777581f0c15bf7e53a6d8579920873dccf725ca21a092e
combined  8b0e2f90cc5494b4a41225a95db760d3851cd8dadada5e40939b9329f471bf75
```

The release gate passes

```text
109 passed, 0 failed; 19 attacks rejected
```

and the Lean module compiles without proof escapes.

## 3. Bounded evidence cut

No Work2 module or experiment is imported or executed.  The old-side sample
comes from one pinned blob only:

```text
commit    a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e
path      work2-45.md
blob      4da39b306db13a26735732aebfa9fc1f09c916df
bytes     17999
sha256    76eafcd76db760e66dfd1c069aeaad9786c2519b1abe5d558f00b4b95ddf51bd
```

The exact anchored statement says that the selected flip/flip inverse pair
has equal defect (1011), hence XOR total (0000).  Work 145 independently
retains the larger aggregate fact that all (315) selected pairs are exact
reverses with equal, zero-total defects; Work 152 does not reconstruct those
rows.

The current side uses the two literal Work-145 histories.  Both have weights

\[
A=(-3,3,0),
\qquad
B=(-1,-1,2),
\]

and total

\[
A+B=(-4,2,2).
\]

Every current step retains an exact typed reverse.

## 4. Complete projection atlas for the declared target

Every homomorphism

\[
\mathbb F_2^4\to\mathbb F_2
\]

is a dot product with one of (16) binary functionals.  Exactly (8) send
(1011) to (1).

Every parity homomorphism

\[
\mathbb Z^3\to\mathbb F_2
\]

is specified by one of (8) binary functionals.  Exactly (4) send both (A)
and (B) to (1).  The product therefore gives

\[
8\cdot4=32
\]

admissible pairs.  Every pair sends all three named operation weights to
(1).  Work 152 selects the first-coordinate pair (152.3) because it is
simple, not because the evidence distinguishes it from the other (31).

This nonuniqueness matters.  The discovered bridge is a space of adapters,
not a forced global coefficient identification.

## 5. Homomorphism and reverse checks

For (\alpha), every pair in (\mathbb F_2^4) is checked:

```text
addition checks/failures    256 / 0
reverse checks/failures      16 / 0
residue kernel/image          8 / 2
```

For (\beta), the bounded integer panel ([-2,2]^3) is checked:

```text
addition checks/failures  15625 / 0
reverse checks/failures     125 / 0
mod-2 kernel/image             4 / 2
```

The executable panel is backed by the global formulas

\[
\alpha(u+v)=\alpha(u)+\alpha(v),
\]

\[
\beta(a+b)=\beta(a)+\beta(b),
\]

and

\[
\beta(-a)=\beta(a)
\]

in characteristic two.  These are formally proved in Lean.

## 6. History-weight compatibility

The Work2 sample maps as

\[
1011,1011
\xmapsto{\alpha}
1,1,
\qquad
1+1=0.
\tag{152.4}
\]

Both current histories map as

\[
A,B
\xmapsto{\beta}
1,1,
\qquad
1+1=0.
\tag{152.5}
\]

Projection commutes with addition, so the direct totals map to the same
common totals:

\[
\alpha(1011\mathbin{\mathrm{xor}}1011)=0,
\]

\[
\beta(-4,2,2)=0.
\]

For every current step (w), its typed reverse carries (-w), and

\[
\beta(w)+\beta(-w)=1+1=0.
\]

Thus the cospan preserves precisely the two structures required by the
campaign: composition and guarded reverses, while still distinguishing a
nonzero operation.

It does not say that a Work2 flip is the same operation as A or B.  Equality
of their projected coefficients is weaker than an operation correspondence.

## 7. Why the direct arrow fails

Let

\[
f:\mathbb F_2^4\to\mathbb Z^3
\]

be additive.  For each source basis vector (e_i),

\[
2e_i=0,
\]

so

\[
2f(e_i)=f(2e_i)=0.
\]

Every coordinate of (\mathbb Z^3) is torsion-free, hence (f(e_i)=0).  The
four basis vectors and three target coordinates give the twelve displayed
coordinate constraints in the executable record, and therefore (f=0).

Lean proves the stronger function-level statement:

```text
work2_to_current_addHom_zero
```

for every additive homomorphism of the declared types.

This explains the earlier missing arrow and redirects the search correctly:
a nonzero common target must contain two-torsion (or use a different typed
construction).  The common quotient (\mathbb F_2) is the smallest useful
choice for this fixture.

## 8. Zero-map control

The zero maps from both sources to (\mathbb F_2) preserve addition and
reverse cancellation.  They nevertheless send

```text
1011 -> 0
A    -> 0
B    -> 0
```

and distinguish no named operation.  They are rejected by the explicit
nonzero-admission condition.  This prevents a vacuous coefficient target
from masquerading as a bridge.

## 9. Independent review and attacks

The clean reviewer reads the one pinned Work2 blob, rebuilds the current
histories through Work 145, enumerates all (16\times8) functional pairs, and
independently obtains the (32)-pair admissible atlas.  It recomputes the
homomorphism checks, kernels/images, mapped totals, direct obstruction, and
zero control.  Twenty public comparisons pass.

Focused attacks reject:

- calling the selected projection unique;
- deleting an admissible pair;
- zeroing the selected Work2 map;
- breaking current additivity;
- hiding the torsion obstruction;
- accepting the zero maps;
- inferring an operation correspondence;
- inventing a carrier/history map;
- merging the coefficient tags; and
- claiming Work2 bulk execution.

## 10. Consequence for the unified direction

Work 152 changes the status of the Work2 lane from “no coefficient map” to a
more informative diagram:

\[
\boxed{
\text{direct nonzero arrow obstructed}
\quad\text{but}\quad
\text{nonzero common-target cospan exists}.
}
\]

This is structurally parallel to Work 150's use of a common branch cover and
Work 151's use of a common boundary tensor.  In all three cases, two adjacent
representations meet through a third typed object rather than by being
identified directly.  That recurrent adapter shape is now a serious
candidate for Work 154's atlas, while Work 153 turns to a different question:
when terminal data can reconstruct the arrangement that produced it.
