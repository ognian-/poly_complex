# Kähler comparison-nerve source contract

Status: frozen. Date: 2026-09-06. Source: Haiden--Katzarkov--
Kontsevich--Pandit, *Towards Categorical Kähler Geometry*,
[arXiv:2609.00978v1](https://arxiv.org/abs/2609.00978v1), submitted
2026-09-01.

This campaign works against the following five source interfaces. The wording
below is normalized for testing; the linked version of the paper remains the
authority.

| Interface | Normalized source target | Typed obligations |
|---|---|---:|
| Conjecture 3.4 | Objects admitting constructible metrized models of arbitrarily narrow phase form a Bridgeland slicing with central charge \(Z_\Omega\). | 7 |
| Conjecture 5.8 | For \(A=\mathbb C Q/I\) and additive \(\theta\), \(C(Q,I,\theta)\) depends only on \((A,\theta)\), not on the presentation. | 7 |
| Question 5.18 | Does the source mass decrease along the source metric flow (5.15)? | 5 |
| Question 6.24 | Can spherical completeness be omitted from Theorem 6.23? | 3 |
| Conjecture 7.10 | Harmonic paths in \(\mathcal N_{\rm ne}(E)\) correspond bijectively to pairs of ascending-phase filtrations with harmonic norms on their subquotients. | 7 |

The 29 obligation identifiers are inherited verbatim from Work 901. Their
open/closed status is not inherited: every closure in this campaign requires
a new theorem receipt identifying its exact sector.

## Source-native definitions that may not be collapsed

For a presentation \(P=(Q,I,\theta)\), the source first doubles the path
algebra and imposes a star and moment relation of the form

\[
 e_i^*=e_i,
 \qquad
 \sum_{a\in Q_1}[a,a^*]=\sum_{i\in Q_0}\theta_i e_i.
\tag{KSC.1}
\]

It then selects positive/Hilbert-space representations, takes the induced
universal \(C^*\)-seminorm, and completes (or retains the corresponding
pro-\(C^*\) topology in the cyclic setting). Thus the following implications
are not licensed without proof:

\[
 A_P\cong A_{P'}
 \not\Rightarrow B_P\cong_*B_{P'}
 \not\Rightarrow \mathcal A_P\simeq\mathcal A_{P'}
 \not\Rightarrow \|\cdot\|_{u,P}=\|\cdot\|_{u,P'}.
\tag{KSC.2}
\]

Likewise, graph energies, finite-dimensional compactness, phase
concentration, and endpoint feasibility are only adapters. They are not the
source flow, a replacement for spherical completeness, a slicing, or a
harmonic-path bijection.

## Version and authority rule

All exact-source claims in Works 1553--1584 refer to v1. A later version may
be compared in a future Work, but it cannot silently alter this contract.
Finite computations and grammar search have witness authority only. No
historical Work is replayed.

> **Freeze evidence, not ontology.**
