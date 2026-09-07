# Edwards cell-like approximation as a guarded production

Status: source theorem transport. Date: 2026-09-07.

The form admitted by this campaign is deliberately narrow.  Let
(f:M^n\to Q) be a proper cell-like map from a topological manifold without
boundary onto a finite-dimensional ANR.  In dimensions (n\ge5), if (Q)
has the disjoint-disks property (DDP), Edwards's approximation theorem makes
(f) approximable by homeomorphisms.  Equivalently, the induced decomposition
is shrinkable in this guarded setting:

\[
 \left.
 \begin{array}{c}
 M^n\text{ manifold},\ n\ge5,\\
 f\text{ proper cell-like},\\
 Q\text{ finite-dimensional ANR + DDP}
 \end{array}
 \right\}
 \Longrightarrow f\in\overline{\operatorname{Homeo}(M,Q)}. \tag{ECA.1}
\]

The source is R. D. Edwards, *Approximating certain cell-like maps by
homeomorphisms*, [arXiv:1607.08270](https://arxiv.org/abs/1607.08270), which
records both the guarded theorem and the stabilized (f\times\mathrm{id}_{
\mathbb R^2}) corollary.  The dimension-five completion is R. Daverman and
D. Halverson, *The cell-like approximation theorem in dimension 5*, Fund.
Math. 197 (2007), 81--121.

The global relation complex stores (ECA.1) as a production whose input ports
are exactly the five hypotheses.  DDP is not decorative: it is the general
position condition on the target that converts cell-like resolution into
manifold-like approximation.  Six executable rows independently remove
dimension, DDP, cell-likeness, ANR, and manifold-source guards.

In particular, this work rejects

\[
 \text{cell-like fibres}\Rightarrow\text{shrinkable}       \tag{ECA.2}
\]

without the ambient theorem.  Dimension four is marked unimported rather
than false.  The theorem is a powerful adapter precisely because its
boundary is preserved.

> **Freeze evidence, not ontology.**
