# Work 140 — Primitive attachments and relative fillers

## 1. Outcome

Work 140 isolates the exact integral statement behind Work 123's bounded
three-cell.  For a two-skeleton

\[
B:\qquad C_2\xrightarrow{d_2}C_1
\]

and a completion obtained by adjoining chain groups

\[
R_4\xrightarrow{d_4}R_3\xrightarrow{d_3}C_2,
\qquad d_2d_3=d_3d_4=0,
\]

the relative connecting map is literally

\[
\delta:H_3(X,B)=R_3/\operatorname{im}d_4
       \longrightarrow H_2(B)=\ker d_2,
\qquad [r]\longmapsto d_3r.
\tag{140.1}
\]

The two exactness conditions needed for this map to be an integral
equivalence are different and are now named separately:

\[
\ker d_3=\operatorname{im}d_4,
\qquad
\operatorname{im}d_3=\ker d_2.
\tag{140.2}
\]

The first says that the completed complex has no absolute degree-three
class among the new chains.  It does **not** say that the relative group
\(R_3/\operatorname{im}d_4\) vanishes.  The second says that the new
attaching boundaries fill every integral two-cycle of the base.

This distinction turns the Work-123 shell into an honest relative filler,
without promoting it to a global coherence constructor.  The implementation
is in:

- `apoly/primitive_relative_filler.py`, the production exact-integer model;
- `apoly/primitive_relative_filler_review.py`, an independent reconstruction;
- `env-lean/EnvLean/PrimitiveRelativeFiller.lean`, the generic theorem and
  Work-123 specialization; and
- `experiments/exp155_primitive_relative_filler.py`, the release gate.

## 2. Generic integral calculation

Because the base has no degree-three chains,

\[
H_2(B)=\ker d_2.
\]

Because the relative degree-two group is zero,

\[
H_3(X,B)=R_3/\operatorname{im}d_4.
\]

The equation \(d_3d_4=0\) makes (140.1) well-defined.  Its kernel and image
are

\[
\ker\delta=\ker d_3/\operatorname{im}d_4,
\qquad
\operatorname{im}\delta=\operatorname{im}d_3\subseteq\ker d_2.
\tag{140.3}
\]

Thus (140.2) gives injectivity and surjectivity, respectively.  This is the
displayed piece of the long exact sequence of a pair, kept at chain level so
that orientation, saturation, and torsion remain visible.

The executable constructor computes saturated integer kernels, connecting
coordinates, Smith diagonals, and both absolute and relative groups.  A
rational rank match is deliberately insufficient.

## 3. Exact Work-123 replay

Work 123 supplies

\[
\mathbb Z^9\xrightarrow{d_2}\mathbb Z^{21},
\qquad \operatorname{rank}d_2=8,
\]

and one new three-chain with signed boundary

\[
g=(1,-1,1,-1,1,-1,1,1,-1)^T.
\tag{140.4}
\]

The saturated kernel is exactly

\[
\ker d_2=\mathbb Z g.
\]

With \(d_3(1)=g\) and no relative four-chain, the frozen results are:

| quantity | exact value |
|---|---:|
| boundary ranks \((d_2,d_3,d_4)\) | \((8,1,0)\) |
| \(H_2(B)\) | \(\mathbb Z\) |
| \(H_3(X,B)\) | \(\mathbb Z\) |
| completed \(H_2(X)\) | \(0\) |
| completed \(H_3(X)\) | \(0\) |
| connecting matrix | \((1)\) |

The chosen positive relative generator maps to the chosen primitive shell,
so no hidden sign reversal remains.

## 4. An independent rank-seven control

The standard cubical chain complex of \(Q_4=[0,1]^4\) is generated afresh
from words in \(\{0,1,*\}^4\).  Its cell counts and boundary ranks are

\[
(16,32,24,8,1),
\qquad
(15,17,7,1).
\tag{140.5}
\]

Both consecutive boundary products vanish.  Relative to its two-skeleton,

\[
H_2(Q_4^{(2)})\cong\mathbb Z^7,
\qquad
H_3(Q_4,Q_4^{(2)})\cong\mathbb Z^7,
\]

and the representative-level connecting lift
\(R_3\to\ker d_2\) has Smith diagonal

\[
(1,1,1,1,1,1,1).
\tag{140.6}
\]

A maximal \(7\times7\) minor has determinant \(-1\).  The lift's
one-dimensional kernel is exactly the image of the oriented four-cell
boundary, so it descends to the actual relative group.  Hence the connecting
map on \(R_3/\operatorname{im}d_4\) is an integral rank-seven equivalence and
the completed cube has zero homology in degrees two and three.

This is an independently generated cubical control.  No identification with
Work 138's partition-forest \(P_4\) is made.

## 5. Controls expose primitivity

Three nearby fixtures prevent a rank-only reading.

### 5.1 Doubled shell

Replacing \(g\) by \(2g\) leaves the rational boundary ranks unchanged but
changes the connecting matrix from \((1)\) to \((2)\).  The completed group is

\[
H_2\cong\mathbb Z/2.
\tag{140.7}
\]

The new three-chain remains injectively attached, but it does not fill the
primitive integral cycle.

### 5.2 Zero shell

Attaching one three-chain with zero boundary leaves

\[
H_2\cong\mathbb Z,
\qquad
H_3\cong\mathbb Z.
\tag{140.8}
\]

Cell count alone therefore implies neither filling nor acyclicity.

### 5.3 Broken shell

Flipping one sign in (140.4) makes \(d_2d_3\ne0\).  The candidate is rejected
before a relative connecting map is constructed.

## 6. The Work-139 bridge is a mapping cone, not a pair

Work 139's path-fan policy is a chain map

\[
F:C_*^{\mathrm{native}}\longrightarrow C_*^{\check C}.
\]

It is not an inclusion, so \((\check C,\mathrm{native})\) is not asserted to
be a literal cellular pair.  For each of the 21 frozen native \(H_2\)-basis
cycles \(z\), Work 139 provides a formal Čech three-chain \(w\) with

\[
\partial w=Fz.
\]

Using the convention

\[
d_{\operatorname{Cone}(F)}(w,-z)
   =(\partial w-Fz,\partial z),
\tag{140.9}
\]

Work 140 checks both components and obtains 21 explicit closed cone cycles.
The connector is minus the source projection, so it returns \(+z\).  The
filler-support census is

\[
0^{19},\qquad 6^2,
\]

matching the rank-two chain image found in Work 139.

This is a degree-local bridge only.  It does not compute the full homology of
the mapping cone, and its Čech fillers are not native three-cells.

## 7. Formal surface

The Lean development proves, over integer modules:

- well-definedness of \(\delta([r])=d_3r\);
- injectivity from \(\ker d_3=\operatorname{range}d_4\);
- surjectivity from \(\operatorname{range}d_3=\ker d_2\);
- the resulting linear equivalence;
- the Work-123 primitive generator calculation with positive orientation;
  and
- the mapping-cone filler-cycle sign formula.

The file contains no `sorry`, `admit`, custom axiom, `unsafe`, or
`native_decide`.  Its printed dependencies are only Lean's standard
foundational axioms.

## 8. Frozen boundary of the result

Promoted:

1. Equation (140.1) is the integral relative connecting map for the stated
   two-skeleton completion.
2. Conditions (140.2) make it an integral equivalence.
3. Work 123 realizes the positive rank-one primitive case.
4. The standard four-cube realizes an independent rank-seven case.
5. All 21 frozen Work-139 basis cycles have explicit closed representatives
   in the stated mapping-cone convention.

Not promoted:

- primitive chain coordinates do not imply a primitive homology class in a
  base with old higher boundaries;
- the Work-139 map is not an inclusion;
- formal Čech fillers are not native cells;
- no full Work-139 mapping-cone homology is claimed;
- the cubical control is not Work 138's \(P_4\);
- no unrestricted native three-cell schema or global coherence theorem is
  claimed.

The point of Work 140 is therefore small but structural: it identifies the
precise integral mechanism by which an added higher cell kills a lower
cycle, and it retains the data needed to tell a primitive filler from a
rational or merely formal shadow.

## 9. Reproducibility

Run:

```bash
python experiments/exp155_primitive_relative_filler.py
```

The release gate freezes direct source hashes, the production and clean-room
digests, exact integer data, named adversarial mutations, and a focused Lean
compilation.  Its released result is

```text
production ccc43ff4ea4a544c55fa717c0152bcd486c942d751ef797bf1aa7791752038e1
review     9004d3cc46abb6c9df1c987e867010f2f34064e2a8f227fdfbd465cfe451a9e2
62 passed, 0 failed; 21 attacks rejected
```
