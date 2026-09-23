# Theory 246 — pinned normality sources and their actual uniformity

The prime-polynomial lane starts from the handoff pinned at SHA-256
`cc9f1f99c118434d915e6d6b4d9cac83e72d014d29182718aba40d018f721072`.
The source audit is advisory; the elementary transfer theorem is proved
separately in [`theory246-prime-transfer.md`](theory246-prime-transfer.md).

* The [prime-gap manuscript at commit
  `ba60f73f8d08b6796a3afa96779290f930fac6de`](https://github.com/CaptainSude/normality-of-prime-gap-constant/blob/ba60f73f8d08b6796a3afa96779290f930fac6de/paper/normality-of-prime-gap-constants.tex)
  has raw source SHA-256
  `33909f92d53045dacfdb429b4d0b2f99daa060852f123b24ff897326a340d5c9`.
  Its Lean files state the sparse-atypical-numeral and uniform-prime-pair
  estimates as external inputs; the [explicit scope document](https://github.com/CaptainSude/normality-of-prime-gap-constant/blob/ba60f73f8d08b6796a3afa96779290f930fac6de/lean/EXTERNAL-INPUTS.md)
  has SHA-256
  `a80cb6b296fafe9b0f8fbbfe57e8173e2607be303033d371c61ff4c4ce8f39d8`.
  It is therefore a kernel-checked **conditional implication**, not a
  Lean verification of the analytic inputs.  We did not rerun its build.
  [Pollack–Vandehey Proposition 2](https://arxiv.org/html/1405.6266v1)
  supplies a primary atypical-integer/string estimate; the uniform
  prime-pair bound is sourced to [Korevaar's formulas (1.3),(1.5)](https://arxiv.org/html/0806.0934).
  The manuscript's particular Pollack–Vandehey proposition number refers
  to a different publication/version and should not be silently equated
  with the accessible author's manuscript numbering.
* The [fixed-polynomial working note, revision
  `a32cf2e0c5bb2cb61b896df4cf4245681f398061`](https://gist.githubusercontent.com/Mira-acc/ea2791119de611279237096e35cbc976/raw/a32cf2e0c5bb2cb61b896df4cf4245681f398061/gistfile1.txt)
  has raw SHA-256
  `bb7b91c43981a5fc8798f499696902e387291e16337260bbd68b45cfa280799c`.
  Its Lemmas C/D and prime-block argument are scoped to **fixed degree and
  fixed block arity**, with coefficient size at most a fixed power of
  \(\log X\).  Slicing along a nonzero top homogeneous coefficient,
  splitting at the finitely many sign roots, and checking repeated Hankel
  entries are plausible fixed-degree steps, but we retain their claims as
  source-scoped pending independent reconstruction.  The note's
  \(O_r(1)\) correction to the [Lichtman–Teräväinen fixed-tuple sieve](https://arxiv.org/html/2111.08912v3)
  matters for inadmissible shifts: the tuple \(\{0,1\}\) has zero
  singular series yet \((2,3)\) is an actual small-prime pair.

The growing tower has two independent mismatches with that fixed note:
\(k\asymp(\log X)^\gamma\) is not fixed, and
\(e^{Ck^2}\) can be far larger than \((\log X)^C\) for any fixed \(C\).
The classical Weyl saving exponent \(2^{1-k}\) becomes too weak on this
scale.  [Bourgain–Demeter–Guth's VMVT theorem](https://arxiv.org/html/1512.01565v3)
has degree-dependent implicit constants, while [Wooley's stronger
Weyl-type estimates](https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n3-p12-p.pdf)
are stated at fixed degree.  Neither, by citation alone, provides the
height-, degree-, digit-window-, and selector-uniform estimate (U).
There is therefore **no proved positive polylogarithmic degree exponent**
from these inputs, and the handoff's \(\gamma<1/3\) is not frozen as an
analytic threshold.

An honest limited diagonal successor is available.  If, for every fixed
\(k,w,\varepsilon\), an independently audited estimate
\(\#E_k(X;w,\varepsilon)=o(X/\log X)\) holds, a slow enough
non-explicit nondecreasing schedule \(K_*(X)\to\infty\) can be chosen so
that the weighted union (U) holds with \(K_*\) in place of \(K\), and
\(K_*(X)\le (\log X)^\gamma\).  At stage \(m\), choose a threshold after
which the first \(m\) degrees and first \(m\) word/tolerance tests have
weighted exceptional sum at most \(X/(m\log X)\), then set
\(K_*(X)=m\) until the next stage.  This is a conditional **existence of
some arbitrarily slow unbounded schedule**, not an explicit growing-degree
normality theorem and not a substitute for (U) at the proposed rate.

The literature [normality-preserving \(C^2\) maps paper,
arXiv:2609.24665v1](https://arxiv.org/abs/2609.24665) addresses maps of
already-normal real inputs.  It does not control atypical polynomial
values indexed by integers or primes and was rejected as an analytic
shortcut for this receiver.  No source proximity has been promoted.
