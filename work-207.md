# Work 207 — guarded EML fold under integral base change

Status: complete.

Date: 2026-08-28.

Third work of the Interacting Resolution Base-Change campaign.

## 1. Outcome

Work 207 constructs a second literal resolution of the guarded EML occurrence
fold.  The displayed diamond complex from Work 202 is integrally split into
the shared target complex plus its contractible occurrence kernel:

\[
\begin{array}{ccc}
C_*^{\rm displayed}&\xrightarrow{F}&T_*^{\rm shared}\\
\downarrow R&&\downarrow \mathrm{id}\\
T_*\oplus K_*&\xrightarrow{G}&T_*.
\end{array}
\tag{207.1}
\]

Both horizontal maps retain the guard \(u>0\).  The vertical map is a literal
unimodular change of chain coordinates, the square and its inverse commute in
all three degrees, the kernels agree integrally, and the mapping cones are
chain-isomorphic and acyclic.

This does **not** identify the displayed and split semantic state sets.  The
split chain basis retains named occurrence and diamond coordinates precisely
so that the algebraic comparison does not erase the semantic distinction.

## 2. The displayed EML resolution

The displayed source has ranks

\[
(5,5,1)
\tag{207.2}
\]

with vertex basis

```text
source, uL, uR, joined, z
```

and the five edges from the source to the two occurrences, from each
occurrence to `joined`, and from `joined` to `z`.  Its unique two-cell has
boundary

\[
e_0-e_1+e_2-e_3,
\tag{207.3}
\]

the occurrence diamond.  The shared target is the path

```text
P --t0--> U --t1--> Z
```

of ranks \((3,2,0)\).  The fold identifies `uL`, `uR`, and `joined` with
\(U\), sends the two incoming arms to \(t_0\), sends `join-z` to \(t_1\),
and kills the diamond.

## 3. Target-plus-kernel coordinates

A chain-map section embeds the target path in the displayed source.  Appending
literal bases for \(\ker F\) gives square integer assembly matrices

\[
V_i=[s_i\mid k_i],\qquad |\det V_i|=1
\tag{207.4}
\]

in every degree.  Their inverses \(R_i=V_i^{-1}\) put the displayed
differential into block form

\[
d_{T\oplus K}=d_T\oplus d_K.
\tag{207.5}
\]

The split fold \(G\) is projection onto \(T_*\).  Direct matrix calculation
gives

\[
GR=F,
\qquad
FV=G
\tag{207.6}
\]

in degrees zero, one, and two.  This is an exact fold-preserving base change,
not merely an equality of terminal outputs.

## 4. The occurrence kernel

Both kernel presentations have ranks

\[
(2,3,1).
\tag{207.7}
\]

The displayed basis explicitly includes the differences `uL-uR`,
`uL-joined`, three edge differences, and `diamond`.  In the split
coordinates these become \(k_0,k_1,l_0,l_1,l_2,q\).  Applying \(R\) to the
displayed kernel bases gives the identity on these kernel coordinates.

Writing

\[
A=\begin{pmatrix}1&0&-1\\0&1&1\end{pmatrix},
\qquad
B=\begin{pmatrix}1\\-1\\1\end{pmatrix},
\tag{207.8}
\]

the kernel differential is \(K_2\xrightarrow{B}K_1\xrightarrow{A}K_0\).
Explicit maps \(h_0:K_0\to K_1\) and \(h_1:K_1\to K_2\) satisfy

\[
AB=0,\quad Ah_0=1,\quad h_0A+Bh_1=1,\quad h_1B=1.
\tag{207.9}
\]

Thus the occurrence kernel is contractible.  Contractibility records why the
fold is a quasi-isomorphism; it does not make the fold occurrence-faithful.

## 5. Cone invariance

Both mapping cones have ranks

\[
(3,7,5,1).
\tag{207.10}
\]

and zero integral homology.  The block maps induced by \(R\) and \(V\) are
mutual chain inverses with determinant absolute value one in all four
degrees.  Cone transport is therefore stronger here than a homology
comparison: it is a literal integral chain isomorphism.

## 6. Guarded value and tangent transport

For two displayed occurrences,

\[
H_E(u_L,u_R)=e^{u_L}-\log u_R,
\qquad u_L,u_R>0.
\tag{207.11}
\]

The diagonal map sends both occurrences to one shared \(u>0\), yielding

\[
h_E(u)=e^u-\log u,
\qquad
dh_E=\left(e^u-\frac1u\right)du.
\tag{207.12}
\]

Three symbolic identities and 25 positive-real tangent samples verify the
value and first-jet comparison.  The split presentation retains the
occurrence-difference tokens even though the diagonal kills their semantic
value.  Zero is not admitted, and no complex branch transport is inferred.

## 7. A chain-isomorphic but noncommuting control

The split complex admits a triangular unimodular chain automorphism that
mixes kernel coordinates into the shared target coordinates.  It preserves
the terminal \(Z\) coordinate and is a chain isomorphism in every degree.
After composing it with \(R\), however, the fold-square defects have ranks

\[
(1,1,0).
\tag{207.13}
\]

The intermediate shared coordinate is not preserved.  Therefore

\[
\boxed{
\text{chain isomorphism plus terminal agreement}
\not\Rightarrow
\text{commutation with the chosen occurrence fold}.}
\tag{207.14}
\]

The exact missing datum is literal fold-square commutation on the typed shared
interface.

## 8. Scope

Work 207 establishes one guarded EML base-change square and one matched
falsifier.  It does not claim:

* an isomorphism of semantic state sets from a change of chain basis;
* occurrence faithfulness from a contractible kernel;
* validity without the positivity guard;
* complex branch or discriminant transport;
* equality of the factor and EML carriers; or
* a generic base-change theorem.

The factor and EML panels now independently exhibit the same structural
lesson: vertical equivalences become useful only when they preserve the
chosen fold square.

## 9. Verification

The release gate checks both chain complexes, both folds, the unimodular
coordinate change, the forward and inverse squares, the explicit kernel
contraction, both cones, guarded values and jets, the twisted control, and
fifteen focused mutations.

The report identifier is

```text
Coh_poly/work207-eml-resolution-base-change/v1
```

with digest

```text
1ee49a86913d92af66eb19cee7d6e377d9aa89078b8b0f9b40343850a63b3301
```

Work 208 will test whether the same discipline survives a genuinely
interacting lazy indexed family with finite incidence-closed observation.
