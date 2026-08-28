# Work 210 — one additive Peiffer constructor

Status: complete.

Date: 2026-08-28.

Sixth work of the Interacting Resolution Base-Change campaign.

## 1. Outcome

Work 210 adds exactly one proof-relevant constructor for the already typed
E46 Peiffer boundary.  It does so in a new extension; Work 126 and its sole
macro/expansion cell remain untouched.

The constructor binds the two literal paths

```text
derive/E46/E4512/peiffer-left-first
derive/E46/E4512/peiffer-right-first
```

together with both path digests, their common source and target, the address
traces

```text
root, left,  right, root
root, right, left,  root
```

and oriented boundary \((-1,1)\).  It is declared data, not a filler inferred
from parallel endpoints.

## 2. Additive rather than retrospective

The original Work-126 inventory has one declared comparison cell and no
endpoint factory.  The extension is the exact union of that base inventory
with the singleton

```text
cell/E46-E4512/declared-Peiffer-interchange.
```

Thus its declared-cell count is two, while the original source and inventory
remain unchanged.  This is the intended meaning of repair under “freeze
evidence, not ontology”: add one witnessed capability without rewriting the
older boundary classification.

## 3. The relative module changes by one column

Use the Work-197 boundary basis

\[
B=(b_{\rm macro},b_{\rm Peiffer},b_{31},b_{23}).
\tag{210.1}
\]

The extended filler boundary matrix is

\[
\partial_{m proof}=
\begin{pmatrix}
1&0\\
0&1\\
0&0\\
0&0
\end{pmatrix}.
\tag{210.2}
\]

It has rank two and Smith diagonal \((1,1)\).  Therefore

\[
\boxed{
\operatorname{coker}(\partial_{\rm proof})
\cong\mathbb Z^2,}
\tag{210.3}
\]

down from the previous \(\mathbb Z^3\), with no torsion and no filler kernel.
The Peiffer class becomes zero.  The native square and triangle remain the
two basis classes, and the native top-chain class remains

\[
(-1,1)\ne0.
\tag{210.4}
\]

## 4. Constructor locality

The cell accepts one oriented boundary only.  It rejects:

* the same Peiffer pair with orientation swapped;
* the E4 short/long pair;
* an E46 direct path paired with a Peiffer path; and
* native square endpoint tokens.

The constructor is consequently not a generic interchange law or endpoint
factory.  Digest, trace, signature, and orientation are all load-bearing.

## 5. What remains open

The native square still has only a matching independence skeleton.  It lacks
a signature-preserving adapter into the E46 calculus and a constructor for
the adapted paths.  The native triangle still lacks both a non-Boolean
unequal-route adapter and a constructor.  The outer five-cycle still lacks a
proof-relevant 3-constructor.

Hence

\[
\boxed{
\text{one local proof repair kills one class, not every nearby hole}.}
\tag{210.5}
\]

The rank-two cokernel is a bounded measurement on these four named
boundaries, not a universal obstruction to future proof languages.

## 6. Verification

The gate constructs the selected path catalogue once as input data, checks
the exact constructor and additive inventory, computes the integral Smith
data, retains all three higher controls, and rejects fifteen focused
mutations.  No predecessor experiment is replayed.

The report identifier is

```text
Coh_poly/work210-peiffer-additive-extension/v1
```

with digest

```text
ac72bd1fe46f8aa030eb0efd05a8ebc725d5a3f480c4ab0dcdb1facaf6a0bbfe
```

Work 211 now returns to factorization: it will ask how much more separation
is gained by combining the COPY conormal direction with a richer but still
collision-tested factor observable.
