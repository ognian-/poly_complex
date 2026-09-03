# Work 988 — a nonsplit nonabelian perfectoid ComparisonNerve is realized, with one factor visibly controlled

Status: complete. Date: 2026-09-03.

The construction and higher-nerve checks are in
[apoly/nonabelian_perfectoid_comparison.py](apoly/nonabelian_perfectoid_comparison.py),
with evidence in
[evidence/nonabelian-perfectoid-comparison-v1.json](evidence/nonabelian-perfectoid-comparison-v1.json).

## Construction

Over the perfectoid field used in Work 949, take the nonsplit unramified
\(C_2\)-torsor \(Y\to X\) and the split regular \(S_3\)-torsor. Their fibre
product

\[
U=Y\times_X\coprod_{S_3}X\longrightarrow X
\]

is a finite étale \(C_2\times S_3\)-torsor. Its group is nonabelian and the
cover is nonsplit: a section would descend through the \(S_3\) quotient to a
section of \(Y\to X\). The control is explicit—the \(S_3\) factor itself is
split, so this is not advertised as a connected nonabelian field extension.

## Result

The action-groupoid bar construction is locally isomorphic to the
codiscrete ComparisonNerve in every degree, while its middle face maps retain
noncommutative multiplication. Face and degeneracy identities are checked
through degree three; the top panel has \(12^4=20{,}736\) simplices. The 72
noncommuting ordered pairs disappear under the \(C_2\times C_2\)
abelianization, proving that higher composition carries data beyond counts.

Integer-linear Catalan operations commute with the action and division-free
norm through seven levels. Over the field \(K\), \(1/12\) exists and gives a
Reynolds contraction. Over \(\mathcal O_K^+\), the factor \(1/3\) is not
integral. Hence nonsplitting, nonabelian composition, and coefficient
averaging are three independent coordinates of one actual perfectoid Cech
nerve.

The perfectoid finite-étale setting and completed-solid effectivity use the
source frameworks of [Perfectoid spaces](https://arxiv.org/abs/1111.4914)
and [completed-solid v-descent](https://arxiv.org/abs/2403.01951); the local
nerve calculation does not reprove those theorems.
