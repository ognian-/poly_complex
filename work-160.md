# Work 160 — chain splits and connecting obstructions

Status: complete.

Date: 2026-08-27.

Fourth work of the Faithful Core / Typed Defect Fiber campaign.

## 1. Outcome

The three surjective arrows in the colored (P_4) tower all split in every
individual degree, but only one splits as a chain complex:

| release | degreewise section | chain section | disposition |
|---|---:|---:|---|
| fine (\to) coarse | yes | yes | direct-sum chain coordinate |
| coarse (\to) neutral | yes | no | nonzero order-two connecting class |
| fine (\to) neutral | yes | no | nonzero order-two connecting class |

Thus Work 160 gives both sides of the distinction sought in the charter:

\[
\boxed{
\text{degreewise split}
\not\Longrightarrow
\text{chain split}.}
\tag{160.1}
\]

It also finds that a chain split need not select a canonical chain section.

## 2. Fine-to-coarse chain split

The signed release has ranks

\[
(15,70,84,24)\longrightarrow(15,60,63,16)
\]

and kernel ranks

\[
(0,10,21,8).
\]

There are two immediately geometric sections:

- send the coarse lineage (01) to fine lineage (01a); or
- send it to fine lineage (01b).

Both are right inverses in all four degrees.  Both commute with all three
boundaries with residual ranks and nonzero counts

```text
(0, 0, 0).
```

Using the (01a) section and the saturated kernel basis, concatenate the
section and kernel-inclusion matrices.  Their determinants are

```text
(1, 1, -1, -1).
```

They are therefore integral coordinate changes, not merely rational ones.
In those coordinates every fine boundary is exactly block diagonal:

\[
d_{\rm fine}
\cong
\begin{pmatrix}
d_{\rm coarse}&0\\
0&d_J
\end{pmatrix},
\tag{160.2}
\]

with zero block residual in all three degrees.  Hence

\[
\boxed{C_{\rm fine}\cong C_{\rm coarse}\oplus J}
\tag{160.3}
\]

as integral chain complexes.  The defect coordinate of (x) is

\[
x-s(Ax)\in J,
\]

expressed in the frozen saturated kernel basis.

## 3. Chain-section noncanonicity

Swapping lineages (01a) and (01b), with determinant-line signs in higher
degrees, gives a typed chain involution of the fine complex.  It preserves the
release and exchanges the two sections.

```text
signed swap basis nonzeros        (15, 70, 84, 24)
missing typed images                 (0, 0, 0, 0)
section-difference nonzeros         (0, 20, 42, 16)
```

An invariant integral lift is impossible.  Reduction modulo two makes the
obstruction finite: the numbers of target basis vectors whose invariant-lift
system is inconsistent are

```text
(0, 10, 21, 8).
```

Already the ten degree-one failures rule out a section fixed by the swap.
So Work 160 freezes a chain product split while declining to canonize either
of its two natural sections.

## 4. Connecting obstruction

For each colored-to-neutral release, the first signed preimage in every row
gives an integral degreewise section.  Their chain residuals agree:

```text
residual ranks       (0, 18, 15)
residual nonzeros    (0, 60, 60).
```

The failure of these selected sections is not the nonsplitting proof.  The
proof is the frozen neutral class

\[
z=e_{30}-e_{31}+e_{32}.
\]

For both coarse and fine releases, the selected lift equals the Work-148
lift, has three nonzero coordinates, and its boundary equals the frozen
six-entry kernel defect.  That defect represents the nonzero class of exact
order two.  Work 148 also established that every colored two-cycle maps to
zero in neutral homology, so (z) has no closed colored lift.

A chain section would send every target cycle to a closed source lift.
Therefore neither colored-to-neutral release can have a chain section.

## 5. A sharp logical control

Choose the (01a) section in degrees zero and one, then the (01b) section in
degrees two and three.  This is still a right inverse in every degree, but
its chain residual is

```text
ranks       (0, 9, 0)
nonzeros    (0, 84, 0).
```

Nevertheless both coherent (01a) and coherent (01b) chain sections exist.
This directly falsifies the tempting inference

\[
\text{one selected section fails}
\Longrightarrow
\text{the release does not split}.
\tag{160.4}
\]

Only the no-closed-lift/connecting argument is promoted as the negative
theorem.

## 6. Formal theorem

`env-lean/EnvLean/ChainSplitObstructions.lean` proves without proof escapes:

- an additive section gives an explicit base-plus-kernel equivalence;
- the defect (x-s(qx)) lies in the kernel and reconstructs (x);
- a chain section sends every target cycle to a closed source lift;
- one cycle with no closed lift rules out every chain section; and
- a release-preserving symmetry moving one section to a distinct section
  rules out invariance of that section.

The executable matrices establish which side of those generic statements
each (P_4) arrow occupies.

## 7. Independent reconstruction

The reviewer reuses the frozen Work-148/149 source matrices but imports no
Work-160 production in its clean phase.  It independently reconstructs both
fine-to-coarse sections, the four unimodular product coordinates, all block
boundaries, the signed swap, the mod-two invariant-lift obstructions, both
colored-to-neutral degreewise sections and connecting witnesses, and the
mixed-section control.

```text
clean     e15070bb792a5f3ff2215eaae5ec3c2f5e920390b3ffad28075f43c07e267b9a
public    fed962b9d1f61c0af23c8d37606fcb986123bec999f168530413c5cea91caff1
combined  e054e79622421a08848b3aa88df4bba03a7096df2a58ec7728f5ede6d091e5e9
```

Frozen sources:

```text
production  4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75
review      32efcbaab3b6ab2e76a92c1862b4a2890b0f640cf1be069dec8cb22a53eda5e2
Lean        32a0d83cd461e440b1a3eb9424965f7844c1e7e08b9c6db99a9462d78f598362
release     4c9312f7cb3462759cb6b792f774185460ac71fb28811d75ee18f206bb13c2d6
```

The production identifier and digest are:

```text
Coh_poly/work160-chain-split-obstructions/v1
d05d0567e3528d74735baffa1b9ae5305edae1459767a0431bbd54c2a86ba7b1
```

The release gate passes:

```text
138 passed, 0 failed; 19 attacks rejected
```

## 8. Consequence for typed defects

Work 159's finite affine/product fibers and Work 160's chain products now
share a precise pattern: a supplied structured section turns a kernel into a
coordinate.  Work 160 adds the first exact obstruction to doing so in the
chain type.  The same underlying set-level choice may exist while the typed
coordinate does not.

The result recommends retaining both fields:

```text
degreewise section status
chain-compatible section status.
```

Collapsing them would erase the central discovery.

## 9. Retained nonclaims

Work 160 does not claim:

- that every degreewise-surjective chain map splits as a chain map;
- that failure of one chosen degreewise section proves nonsplitting;
- a canonical fine-to-coarse section;
- an identification of the fine and coarse neutral-kernel complexes;
- that every connecting class is a complete obstruction in arbitrary
  categories without the stated no-closed-lift hypothesis;
- an arbitrary-colored-complex splitting classification;
- a supplied higher comparison cell; or
- a global chain fibration or defect ontology.

Work 161 now moves from algebraic splitting to local analytic sections and
their transition obstruction.
