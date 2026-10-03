# Phase IL — separate coefficient tests from a common neighbourhood

The orthogonal reader proposed an accumulation of distinct-prime torsion
births against 2609.23528v1, Proposition `pr-26.9.8.a1(1)`. The root independently
read its persistence definition at lines 579–614, regularity definition at
620–640, proposition at 705–745 and coefficient converse at 789–816 in
`totally-geodesic_embeddings_of_graphs.tex`, pinned SHA-256
`e5b197b945da7db7314904441a6446d69bbb3f28ba6cf07e27607942949868b0`.
The displayed converse moves from coefficient-dependent regularity to one
neighbourhood without a producer of that common neighbourhood.

There is an explicit obstruction in the receiver category of free chain
complexes. Let p_j be pairwise distinct primes, b_j=1/j, and, for t>0, set

    C_2(t) = C_1(t) = direct_sum_{j: b_j <= t} Z,
    d_2(t)(e_j) = p_j e_j, d_1(t)=0, C_0(t)=Z.

For t<=0 retain only C_0=Z. The structure maps are identity in degree zero
and coordinate inclusions elsewhere. They compose, and each complex is free.
Its integral homology is H_0=Z, H_1=direct_sum Z/p_j and H_n=0 for n>=2.
No p-primary part contains an element of order p^2. In particular there is
no Z/p^k subgroup for k>=2.

Over Q, every diagonal differential is invertible on its finite-support
direct sum, so all reduced homology vanishes for every t. Over F_q, all
diagonal entries are invertible except the one p_j=q, if it occurs. Its
summand contributes F_q in both degrees one and two: the latter is the
Tor contribution and cannot be omitted. Choose epsilon<b_j for that q.
Every transition inside (-epsilon,epsilon) is then an isomorphism on all
F_q homology groups. If q never occurs, any such neighbourhood works.

Every integral neighbourhood of zero contains a positive b_j. The map from
t=0 to t=b_j introduces nonzero H_1 and is not an isomorphism. Thus zero is
integrally critical but regular for each fixed rational or prime-field
coefficient system in this chain receiver. This is an independently
reconstructed quantifier obstruction, not a finite-computation extrapolation.

The proposed space realization is a weak-topology wedge of Moore spaces,
with one degree-p_j attaching map per born summand. It has the intended CW
cellular chains. The source's stated category is triangulable spaces; a
complete triangulable realization and its topology/structure maps have not
been independently supplied in this phase. Accordingly, the space-level
counterexample remains a candidate. No source theorem or atlas relation is
promoted or refuted by the chain result alone.

The source-local debt and candidate remain searchable in the advisory card.
A sufficient common-neighbourhood producer, such as finitely many actual
transition matrices with finite-rank cone homology on one neighbourhood,
is a guarded successor question. Per-fibre finite generation or agreement
among readers does not supply it. All four benchmark clients remain
unchanged; automatic promotions are zero.
