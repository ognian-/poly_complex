# Theory355 — bounded source reading

Authority: advisory, source scoped. Automatic promotions: 0. The root agent alone adjudicates.

Baseline `52bd98d4025c07a32714eeb6282bd5df09f7ed95`; blind packet SHA-256 `d1d9581ab16d5c1c813e49143b15c7fa522bf07b9274f2ba858bee638ace22d0` was frozen before this source lane.

Five research papers and five official standard-premise articles were selected. The mirror under `../poly-assist` was read only. Raw source and metadata paths, complete-file digests, inclusive passage digests, hypotheses, adapters, falsifiers and residuals are in `theory355-source-packet.json`. No complete paper was absorbed.

## Exact receiver challenges

### 2609.16131v1 — Schottky versus super Schottky in genus 4

[Primary paper](https://arxiv.org/abs/2609.16131v1). Version: v1 pinned mirror. Selected anchors: 915–981 (fresh passage), 983–1003 (fresh passage).

The displayed Q_u=X0X2-X1^2+uX3^2 splits into a Segre determinant after u=r^2. The deck involution transposes that matrix and exchanges rulings; at r=0 they specialize to the cone's single ruling.

Receiver and adapter: Over C set X0=x0, X2=x1, X1=i*x2, X3=i*x3, u=s, r=t. This identifies the displayed quadratic polynomial; the fixed cubic and spin curve are omitted target data, not transported conclusions.

Guards:

- Complex coefficients and 2 invertible; the coordinate adapter uses i.
- For nonzero split parameter the matrix-coordinate map is invertible; its determinant has a factor t, so it is not a central-fibre Segre isomorphism.
- The source's curve smoothness, spin lift and canonical normalization concern C_u=Q_u intersect G; they do not assert our total-family Picard or Chow group.
- Divided antisymmetric coordinate (X01-X10)/(2r) extending regularly is an algebraic coordinate identity, not an integral homology half-projector.

Cheapest falsifier: t=0 kills invertibility of the Segre-coordinate map. In Z^2 with deck swap, (1+deck)/2 applied to (1,0) is (1/2,1/2), outside the lattice.

Residual: Integral local system, actual relative-cycle closures, Cartier versus Weil class, specialization map and scheme multiplicities need receiver-local derivations.

### 2609.20753v1 — Quantum Entropy Contraction and Factorization from Hypercontractivity

[Primary paper](https://arxiv.org/abs/2609.20753v1). Version: v1 pinned mirror. Selected anchors: 764–823 (fresh passage), 829–840 (fresh passage), 319–327 (inherited reinspection).

For two state-preserving conditional expectations, entropy is measured relative to the intersection expectation of the input. Their chain rule includes singular states, and convexity converts approximate tensorization to contraction of the average.

Receiver and adapter: With sigma=I/81, source standard Tr and density Tr rho=1 translate to tau=Tr/81 and tau-density a=81 rho. The logarithmic scaling cancels in D_tau(a||E(a))=D_Tr(rho||E(rho)).

Guards:

- Actual CP, unital, trace-preserving, idempotent, bimodule expectation and E*T=T*E=E must be supplied.
- The source result averages two expectations. Our Gamma clock averages 81 translations; only the convexity/reference mechanism is proposed, with direct local proof required.
- Source fixed-state HC entails scalar fixed space; the actual clock's fixed algebra has dimension81.
- Any matrix amplification requires its own preserved expectation and uniform coefficient; no complete HC result is supplied here.

Cheapest falsifier: The Fourier rank-one fixed projection is invariant and has positive entropy to I/81, while its entropy to E(rho)=rho is zero. Scalar primitive contraction therefore has the wrong receiver.

Residual: Actual support, production, rates and decay are proved independently in the clock lane; this selected passage is compatible evidence, not that proof's dependency.

### 2609.15902v1 — Relative Entropy Decay via BKM coercivity for Quantum Markov Semigroups

[Primary paper](https://arxiv.org/abs/2609.15902v1). Version: v1 pinned mirror. Selected anchors: 418–466 (fresh passage), 580–640 (fresh passage), 2448–2600 (fresh passage).

Relative entropy to the faithful asymptotic expectation is finite under its comparison bound. For faithful states production uses the generator and logarithmic defect; the convention EP>=2alpha D gives exp(-2alpha t) decay. An explicit nonprimitive KMS-symmetric M3 example has positive KMS gap and zero MLSI.

Receiver and adapter: Source generator sign is P_t=exp(t L); receiver uses T_u=exp(-u K). Thus source L=-K. A receiver EP>=c D translates to alpha>=c/2 in this source convention.

Guards:

- The long-time limit must exist and be a faithful conditional expectation; faithfulness of a map differs from faithfulness of every input state.
- Relative-entropy finiteness requires support(rho) subset support(E_*rho); faithful-input differentiation does not automatically give a finite derivative at singular input.
- KMS gap, GNS gap, BKM coercivity and a Doeblin component are different premises.
- The M3 counterexample is nontracial and not GNS-symmetric, so it does not contradict the trace-random-unitary receiver's direct proof.

Cheapest falsifier: Source W=[[0,1/sqrt2,0],[sqrt2,0,0],[0,0,1]] has fixed algebra CP+CQ and KMS gap (9-sqrt73)/8>0, while its endpoint quotient tends to zero and MLSI vanishes.

Residual: No generic gap-to-MLSI theorem is admitted. Root's c*=81q4 and rational lower bound arise from actual kernel positivity, with independent convexity/Klein proof.

### 1911.08930v3 — Prelog Chow rings and degenerations

[Primary paper](https://arxiv.org/abs/1911.08930v3). Version: v3 directory; metadata unversioned, TeX date today; exact bytes only, revision ambiguity inherited. Selected anchors: 628–636 (fresh passage), 545–606 (inherited reinspection), 641–669 (inherited reinspection).

Integral prelog specialization assumes a regular total space and reduced snc central fibre. Ramified base change from that setup instead gives rational Cartier division and saturated landing after torsion quotient. A degeneration-to-normal-cone example specializes the hyperplane class to its compatible pair.

Receiver and adapter: Only principal-Cartier central-fibre specialization is proposed for the explicit closures. The cone is irreducible and singular, hence not snc; after s=t^2 the total space has a node at the vertex.

Guards:

- The source's original degeneration is strictly semistable before its ramified theorem; ramifying an arbitrary cone smoothing does not meet this premise.
- Original total space regularity does not make the singular rank3 central fibre snc.
- Scheme cycle multiplicity uses local lengths; the double line cut by a hyperplane cannot be replaced by its reduced support.
- Q-Cartier division and saturation modulo torsion never produce an integral inverse or an integral eigenspace splitting.

Cheapest falsifier: Central Q0 cone fails smooth-component snc condition despite regular original total space. The split total space is singular at x0=x1=x2=t=0 in the x3=1 chart.

Residual: A semistable modification with cycle tracking remains a successor frontier; it is not supplied by these source passages.

### 0810.4896v3 — Vanishing cycle sheaves of one-parameter smoothings and quasi-semistable degenerations

[Primary paper](https://arxiv.org/abs/0810.4896v3). Version: v3 pinned mirror. Selected anchors: 450–485 (fresh passage), 1324–1385 (fresh passage).

The selected Lefschetz-pencil discussion works with rational cohomology, identifies the vanishing-cycle local monodromy eigenvalue as -1 in the specified parity, and splits invariant from vanishing cohomology orthogonally.

Receiver and adapter: The explicit deck and lattice proof are receiver-local. The historical rational decomposition is a comparison question and coefficient guard; no pencil theorem is transported to our single-parameter family.

Guards:

- Smooth complex projective ambient, very ample hyperplane family and actual Lefschetz setup must be supplied for the source theorems.
- Rational orthogonal decomposition does not assert Z-direct sum.
- Invariant and vanishing subspaces are topology; no algebraic-cycle, Picard or Chow inverse follows.
- A finite-order monodromy eigenvalue -1 requires the base-change/branch convention; unipotent logarithm N is not nonzero here.

Cheapest falsifier: Z H + Z delta has determinant -2 in the ruling basis, hence index2. L1=(H+delta)/2 exists rationally but not as an integral combination of H,delta.

Residual: A general nearby-cycle or integral Clemens–Schmid adapter remains absent; the packet supports only the coefficient distinction.

## Official geometry premises

These are separate standard inputs, excluded from the five-paper count. Each fetched official HTML page and its retrieval metadata is frozen under `campaign-code/theory355/primary-sources/`; the selected HTML article and rendered text have separate digests. No upstream corpus file was changed.

- [Stacks 02RX](https://stacks.math.columbia.edu/tag/02RX), Localization: For X locally of finite type over the dimension-function base, U open and Y=X minus U reduced closed, CH_k(Y) -> CH_k(X) -> CH_k(U) -> 0 is exact. Receiver: At Spec C take delta=0; U={x1!=0} is A2 and reduced complement is ruling L=P1. This reduced complement is not the scheme divisor x1=0, which has multiplicity2.
- [Stacks 02S2](https://stacks.math.columbia.edu/tag/02S2), Proper pushforward preserves rational equivalence: A proper map between schemes locally of finite type over the dimension-function base takes rationally equivalent cycles to rationally equivalent cycles. Receiver: The closed immersion Q0 -> P3 is proper; its ruling pushes to a projective line. This is the required degree detector, with dimension1 cycle grading retained.
- [Stacks 02TX](https://stacks.math.columbia.edu/tag/02TX), Projective bundle formula: For finite locally free rank r E on X locally of finite type over the dimension-function base, the sum of CH_(k+i)(X), i=0,...,r-1, identifies with CH_(k+r-1)(P(E)) using flat pull and powers of c1(O(1)). Receiver: Set X=Spec C, r=4 and k=-2: CH1(P3)=Z, generator a line. This upgrades generated-by-L to infinite cyclic in combination with localization and proper pushforward.
- [Stacks 0BE8](https://stacks.math.columbia.edu/tag/0BE8), Normal Picard-to-Weil injection: For a locally Noetherian integral normal scheme X, the map Pic(X) -> Cl(X) is injective. Receiver: Q0 is projective, integral and Noetherian; vertex chart is C[p2,pq,q2]=C[p,q]^(plus/minus1), normal, and other charts are smooth. Cartier membership still needs the local ideal test; injection supplies no surjectivity.
- [Stacks 02RV](https://stacks.math.columbia.edu/tag/02RV), Rational equivalence definition: For locally finite collections of integral (k+1)-dimensional closed subschemes, sums of their pushed principal divisors define rational equivalence on k-cycles. Receiver: Each irreducible curve in A2 is a height1 prime of C[z,w], hence is principal by UFD; its principal divisor witnesses CH1(A2)=0 directly. This is a receiver argument from the definition, not an unverified homotopy-invariance import.

## Coefficient and authority boundary

The local ruling basis gives H=L1+L2 and delta=L1-L2. Their lattice has index2; it becomes all of the space only after rationalization. The historical rational invariant/vanishing decomposition cannot erase this index. Separately, specialization sends each explicit ruling closure to the cone ruling, while a hyperplane restricts with double-line multiplicity. Picard, Weil, Chow and cohomology receivers remain distinct.

The source quantum normalization EP>=2alpha D makes a receiver EP>=cD correspond to alpha>=c/2. The direct clock proof uses its actual expectation, support(E rho), convexity/Klein and explicit positive Doeblin component. The source M3 example prevents replacing those premises by a generic positive KMS gap. Scalar fixed-state entropy remains the inherited wrong receiver.

The original quadric total space is regular, but its cone central fibre is not snc. The square-root base change creates a singular total space. Ordinary Cartier-fibre Chow specialization is available only after its own premises are matched; neither prelog landing nor integral saturated inversion follows.

New passages in 2609.20753v1 and the normal-cone example in 1911.08930v3 are marked relative to the frozen Theory354 source packet. New selection of a mirrored paper is not a repository-wide first-origin claim. The explicit family and entropy receivers were derived independently by the mathematics lanes; matching literature strengthens the guard audit.

A conditioned scan of the selected quadric source did not provide a geometric kernel/cokernel small-resolution construction. Its adjacent kernel terminology concerns the Szegő sheaf. The root's node incidence charts and deck-lift path test remain receiver-local work; this scan is bounded reading debt, not a proof that no source exists.

Remaining debt: unread paper regions, prelog exact-version ambiguity, a semistable model with integral cycle tracking, general integral nearby cycles, complete relative norm estimates, and all native standing-client interfaces. No atlas, grammar or current-search file was mutated by this lane.

Reproduction: `python campaign-code/theory355/source-reader.py --check`. This is an offline pin/anchor/chronology audit, not a theorem checker.
