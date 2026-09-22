# Theory 234 source report: the two Courtade--Kumar proof routes

Both manuscripts were submitted on 21 September 2026 and are pinned at version 1.

## 2609.24931v1

Zijie Chen, Amin Gohari, Adel Javanmard, Honghao Lin, Vahab Mirrokni, Chandra Nair,
and David P. Woodruff, *A Proof of the Most Informative Boolean Function Conjecture*.

The paper follows the differential-equation/auxiliary-receiver route.  The conditional entropy
along the Boolean noise semigroup has derivative equal to an average edge cost.  Splitting one
cube coordinate maps the two sections to the four-moment packet

\[
(a,b,e,f)=(\mathbb EU,\mathbb EW,\mathbb EH_2(U),\mathbb EH_2(W)).
\]

The unrestricted coupling envelope is

\[
\zeta(a,b,e,f)=\inf \mathbb E j(U,W),
\]

over all joint laws with those four moments.  The hybrid potential
\(B=\max\{\phi,\psi\}\) satisfies the local Bellman inequality
\(\zeta\ge R_B\).  Static induction lifts this local comparison to every cube dimension and
semigroup integration yields the Courtade--Kumar inequality.  The compact analytic regions are
closed using exact rational subdivisions and outward-rounded interval arithmetic.  The external
certificate archive is not reproduced in this repository.

## 2609.24184v1

Vu Khac Ky and Tuan Tran, *Dictators are most informative*.

The proof uses coordinate compression, Fourier--Walsh analysis, entropy production, profile
clocks, conditional-expectation projections, martingale complement energy, and square completion.
For a selected coordinate set \(K\),

\[
P_K h=\mathbb E[h\mid X_K]
\]

retains the Fourier modes supported in \(K\), while the proof explicitly retains
\(h-P_Kh\), its variance, and its Dirichlet energy.  The paper also proves entropy-smoothing
inequalities for general finite reversible Markov semigroups.  Compact scalar ranges are checked
with outward-rounded arithmetic; the high-correlation tail is analytic.  Its public verification
repository is an external source and has not been vendored here.

## Authority

The general Courtade--Kumar theorems remain `source-authorized-preprint` in Theory 234.  The
campaign independently reconstructs only finite Boolean-cube clients, exact fold identities,
linear spectral decompositions, and stable algebraic kernels.  A source hash is not an arithmetic
replay, and agreement of two proof endpoints is not a comparison theorem between their interiors.

