# Theory 114 excision-source contract

Status: prospectively frozen. Date: 2026-09-10.

## Tamme

- arXiv:1703.03331v3, source SHA-256
  `4afe18413f7e4c5f6cca1f5796f2c9e1ce9edc2e4cb3931505912f1a652eb7ca`.
- The lax pullback of \(A\to C\leftarrow B\) has objects
  \((a,b,p(a)\to q(b))\).
- It has a split exact sequence
  \(B\to A\mathbin{\overrightarrow\times}_C B\to A\).
- For an excisive square \(D\to B\), \(D\to A\), there is the distinct
  exact sequence
  \(D\to A\mathbin{\overrightarrow\times}_C B\to C\), and every weakly
  localizing invariant sends the original square to a Cartesian square.
- A pullback square of ring spectra with a Tor-unital leg yields such an
  excisive square of perfect-module categories.

## Land--Tamme

- arXiv:1808.05559v3, source SHA-256
  `5bbf831765c006982254e3294794724c358697505d32ea2a76d1d52869e6dbc0`.
- Every pullback square of \(E_1\)-rings has a functorial repair ring
  \(A'\odot_A^{B'}B\), whose underlying spectrum is
  \(A'\otimes_A B\); localizing invariants send the repaired inner square
  to a pullback.
- The relative invariant of the repair-to-\(B'\) map records excision
  failure.  For a Milnor square it is a 0-truncation.
- Truncating invariants are blind to that repair when the induced \(\pi_0\)
  map is an isomorphism.
- The source's polynomial family produces
  \(k\langle x,y\rangle/(yx-\alpha)\) as repair, demonstrating that its
  multiplication is not the naive commutative derived-tensor multiplication.

Nonzero Tor is a connectivity obstruction.  It is **not**, without a
separate invariant computation, a proof that algebraic K-theory excision
fails.

## BGT and Fiorenza--Loregian

- arXiv:1001.2282v4, SHA-256
  `00ffceff96c0919fe1a44cf5cc9e2382715e34ffa6b74d58acaafccc8d468981`,
  supplies the additive/localizing-invariant boundary.
- arXiv:1507.03913v2, SHA-256
  `6c3bb9278b5b8e003c2895e6d621b5c157ee11d5d9273873ba9ad8e731b8e55c`,
  supplies recollement and stable ttf context.

A direct-sum decomposition produced by a split exact sequence or recollement
is not identified with general Mayer--Vietoris excision.

> **Freeze evidence, not ontology.**
