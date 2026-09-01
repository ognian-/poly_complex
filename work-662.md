# Work 662 — Correspondence composition is the nested fold

Status: complete. Date: 2026-09-01.

If

\[
X\xleftarrow{}S\xrightarrow{}Y,
\qquad
Y\xleftarrow{}T\xrightarrow{}Z
\]

are finite weighted correspondences, their composite is the fibre product
\(S\times_YT\), with multiplied weights. Directly from finite distributivity,

\[
\boxed{L_{T\circ S}=L_TL_S.}
\tag{62.1}
\]

Thus weighted-span linearization is functorial after the canonical
rebracketing of fibre products. Parallel composite witnesses are precisely
the summands accumulated by matrix multiplication.

## Fold as pushforward

For a finite map \(f:X\to Y\), define

\[
(f_!h)(y)=\sum_{x:f(x)=y}h(x).
\]

Then

\[
\boxed{(g\circ f)_!=g_!f_!.}
\tag{62.2}

This identifies the finite nested fold with additive pushforward—equivalently,
finite left Kan extension—not merely by analogy but by the same fibrewise
sum.

For a cartesian square

\[
\begin{array}{ccc}
X\times_ZY&\longrightarrow&X\\
\downarrow&&\downarrow f\\
Y&\xrightarrow{g}&Z,
\end{array}
\]

the pointwise fibre identity gives Beck–Chevalley:

\[
g^*f_!=\pi_{Y!}\pi_X^*.
\tag{62.3}

Deleting even one genuine pullback point supplies an explicit counterexample;
base change is not licensed by a merely commutative-looking square.

## Trace as a closed-path fold

For an endocorrespondence with transfer \(T\),

\[
\boxed{
\operatorname{tr}(T^n)
=\sum_{\text{closed length-}n\text{ witness paths}}
\prod\text{weights}.}
\tag{62.4}

This places the fold and periodic-transfer readings in one construction:
composition forms paths, pullback to the diagonal closes them, and pushforward
sums their weights.

The certificate verifies 375 correspondence compositions, 162 associative
triples, 192 cartesian base-change squares with 192 hostile noncartesian
controls, 750 nested-fold evaluations, and 75 weighted trace/path identities.
All are exact over the integers. No analytic Fubini theorem is inferred.

The executable certificate is
[`apoly/correspondence_fold_base_change.py`](apoly/correspondence_fold_base_change.py),
with evidence in
[`evidence/correspondence-fold-base-change-v1.json`](evidence/correspondence-fold-base-change-v1.json).

> **Freeze evidence, not ontology.**
