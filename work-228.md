# Work 228 — Coherent decorated base-change theorem

Status: complete.

Date: 2026-08-28.

Twelfth work of the Coherent Decorated Base-Change campaign.

## 1. The selected theorem

Let

\[
\begin{array}{ccc}
C&\xrightarrow{F}&A\\
R\downarrow&&\downarrow S\\
D&\xrightarrow{G}&B
\end{array}
\]

be a diagram of bounded finite free integral chain complexes and chain maps.
Suppose a supplied degree-one map (Q:C_n\to B_{n+1}) satisfies

\[
GR-SF=dQ+Qd.
\tag{228.1}
\]

For

\[
\operatorname{Cone}(F)_n=A_n\oplus C_{n-1},\qquad
d_F=\begin{bmatrix}d_A&F\\0&-d_C\end{bmatrix},
\]

the forced comparison is

\[
\boxed{M_Q=\begin{bmatrix}S&-Q\\0&R\end{bmatrix}.}
\tag{228.2}
\]

It is a chain map. If (R) and (S) are degreewise integral isomorphisms, it
has the explicit inverse

\[
\boxed{
M_Q^{-1}=
\begin{bmatrix}
S^{-1}&S^{-1}QR^{-1}\\
0&R^{-1}
\end{bmatrix}.}
\tag{228.3}
\]

Without those vertical hypotheses, (M_Q) remains a comparison and need not
be an equivalence.

## 2. Composition and the second coherence degree

Two composable corrected squares paste by

\[
\boxed{Q_{21}=Q_2R_1+S_2Q_1,}
\tag{228.4}
\]

and their cone comparisons compose literally:

\[
M(Q_2)M(Q_1)=M(Q_{21}).
\tag{228.5}
\]

If a separately chosen direct correction satisfies

\[
Q_{\rm direct}-Q_{\rm paste}=dH-Hd,
\]

then the corresponding cone maps are related by

\[
\boxed{L_H=\begin{bmatrix}0&-H\\0&0\end{bmatrix}.}
\tag{228.6}
\]

A closed degree-one discrepancy does not automatically have such an (H);
the zero-differential control retains a nonzero Hom-complex obstruction.

## 3. New unification: rectangular coefficient change

The strongest new consequence is a general coefficient law. For any integral
matrix

\[
u:\mathbb Z^k\longrightarrow\mathbb Z^\ell,
\]

tensor the upper chains with (\mathbb Z^k), the lower chains with
(\mathbb Z^\ell), the horizontal maps with the corresponding identities,
and (R,S,Q) with (u). Equation (228.1), the corrected cone law, and
composition all remain exact. No invertibility of (u) is required.

This identifies two formerly separate discoveries as instances of one law:

- the two-sheet branch lift uses (u=I_2);
- COPY conormal refinement uses
  \(u=[1\;1]^T:\mathbb Z\to\mathbb Z^2\).

For composable coefficient maps (u) and (v), correction pasting agrees
exactly with transport along (vu). A rectangular (2\times1) witness verifies
the order and rejects the ill-typed reverse product.

This is a substantial relation between EML/branch and factor/COPY: their
extra meanings differ, but their chain transport is the same coefficient
base-change mechanism.

## 4. Sparse restriction and gluing

Compatible sparse maps have a unique entrywise union. Applied to the actual
nonzero indexed correction at (N=10^{12}), eight basis roles and nine map
roles—including (Q)—intersect and unite exactly on

\[
U=\{0,1\},\quad V=\{1,2\}.
\]

All four restricted squares are corrected cone maps; at most 80 basis cells
are materialized and the ambient family is never scanned. Altering one
overlap coefficient is rejected as a literal conflict.

This is a generic sparse-gluing lemma with one exact indexed-schema
application, not a generic sheaf or descent theorem.

## 5. Admission table

| sector | chain-level admission | meaning that remains separately typed |
|---|---|---|
| factor | nonzero (Q), conormal coefficient map | occurrences, COPY ideal, factor observers |
| guarded EML | nonzero (Q), cone isomorphism | positivity and occurrence interfaces |
| branch | rank-two coefficient transport | sheet, value, jet, (\pi i) constant, discriminant |
| ETP | declared correction/paste/(H) cells | paths, traces, orientation, signature, declaration |
| HDAG/Work2 | strict (Q=0) transition comparison | lineage, history, joint realizability |
| indexed | four glued corrected restrictions | index, shared incidence, halo |
| extraction | typed theorem interfaces | declared cost algebra and requested realization |

The common spine transports these fields when supplied. It does not infer
one from another.

## 6. Two important theorem boundaries

First, homotopy commutation repairs cone naturality but not literal kernel
naturality. On the non-strict interval fixture, (F=0) and (G=R=1), so a
nonzero element lies in (\ker F) while its (R)-image does not lie in
(\ker G). The correction turns that failure into a boundary inside the cone;
it does not create a degreewise kernel map.

Second, the first larger universal formulation remains rejected. Its first
frozen failure is:

```text
the lazy-indexed-correction extraction query has no admissible candidate
```

It also fails at the absent factor ETP adapter, the nonexistent symmetric
integral conormal retraction, the branch discriminant, and the non-equivalent
HDAG resolutions. Each has an explicit reopening datum.

## 7. Consequence for the global direction

The common object is now sharper than “a typed complex.” It is a coherent
chain spine with:

1. degree-zero transformations (R,S);
2. degree-one correction cells (Q);
3. degree-two comparisons (H);
4. functorial coefficient change;
5. separately admitted analytic, factor, proof, history, indexed, and cost
   semantics.

This gives object-per-dimension real traction without assigning one universal
operation to each cell dimension. The dimensions record duties in a
resolution of transformations.

The report identifier is

```text
Coh_poly/work228-coherent-decorated-base-change-theorem/v1
```

with digest

```text
f09ad90addddb5a0c0532178a1c2917f19f612d0892a2414763fba3689cd1244
```

Work 229 independently reconstructs the theorem before importing this file,
then publishes Theory/Ledger 13, the atlas, and the read-only capstone.
