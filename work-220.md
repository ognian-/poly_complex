# Work 220 — Composition and secondary coherence

Status: complete.

Date: 2026-08-28.

Fourth work of the Coherent Decorated Base-Change campaign.

## 1. Pasting law

For composable corrected squares ((R_1,S_1,Q_1)) and
((R_2,S_2,Q_2)), the composite correction is forced to be

\[
\boxed{Q_{21}=Q_2R_1+S_2Q_1.}
\tag{220.1}
\]

Indeed,

\[
HR_2R_1-S_2S_1F
=d(Q_2R_1+S_2Q_1)+(Q_2R_1+S_2Q_1)d.
\tag{220.2}
\]

The cone construction respects this composition literally:

\[
\boxed{M(Q_2)M(Q_1)=M(Q_2R_1+S_2Q_1).}
\tag{220.3}
\]

No comparison up to homotopy is needed at this level.

## 2. Three-step witness

On a three-term contractible complex, folds with scalar weights

\[
0\longrightarrow1\longrightarrow3\longrightarrow6
\]

give corrections (1,2,3) times a fixed contraction. The two
parenthesizations both produce (6) times that contraction, and the induced
cone maps agree exactly. A noncommuting (2\times2) control rejects the
type-erased reversed formula: its false correction has boundary ranks
`(1,1)`.

Thus correction-cell pasting is associative in this typed matrix category.
That fact alone is not promoted to a global higher category.

## 3. Direct versus pasted correction

A direct correction need not equal the pasted one. Their difference (Z)
satisfies

\[
dZ+Zd=0.
\tag{220.4}
\]

On the positive three-term panel, a degree-(+2) map (H) supplies

\[
Z=dH-Hd.
\tag{220.5}
\]

The resulting two cone maps differ by a chain homotopy whose only nonzero
block is forced to be (-H):

\[
\boxed{L_H=
\begin{bmatrix}0&-H\\0&0\end{bmatrix}.}
\tag{220.6}
\]

The cone-map difference and (dL_H+L_Hd) both have rank profile
`(0,1,1,0)`.

## 4. A real secondary obstruction

For the zero-differential complex (mathbb Z[0]\oplus\mathbb Z[1]), a
nonzero map (Z_0:\mathbb Z\to\mathbb Z) is a degree-one correction cycle.
There is no degree-two target group, so every possible secondary boundary is
zero. Hence (Z) has no filler.

The obstruction is the nonzero degree-one cohomology class in the Hom
complex. It can be reopened by supplying degree-two data or an independently
typed proof cell; endpoint agreement does not erase it.

## 5. Consequence

The emergent structure now has two levels:

1. homotopy squares compose by (220.1), and their corrected cone maps compose
   strictly;
2. comparisons between independently chosen corrections are degree-two
   coherence questions, with either a literal (H) or an exact obstruction.

This is the first precise sense in which arranging operations in a complex
retains relations between transformations, rather than only their endpoints.

The report identifier is

```text
Coh_poly/work220-correction-composition-coherence/v1
```

with digest

```text
26a95f36765d6d929333ee13cf018f19bd659f1bf979f84b09241d0f6ff7d2f7
```

Works 221–224 now ask whether this two-level mechanism transports the actual
HDAG/Work2, branch, COPY/factor, and ETP decorations.
