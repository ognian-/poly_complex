# Theory319 — independent geometry-lane review of RDIC and the cycle producer

Advisory skeptical review; `automatic_promotions=0`. The reviewer constructed
the separate supported-geometry lane, not the RDIC or producer lanes. Review
scope was the requested native analytic-domain and geometric-localization
arguments, not a fresh broad source audit.

## 1. Verdict

No blocking mathematical issue found in the reviewed versions. The RDIC
minimal graph closure really is a complex because the selected smooth core
is invariant; this is stronger than merely showing a formal differential
expression squares to zero. The positive-measure zero stratum, flat-weight
primitive failure and determinant-class thresholds remain distinct. The
geometric producer's finite-complement localization and rank-two normal
bundle argument preserve the required support and Chern correction.

This verdict is receiver-scoped written review plus execution of finite
tests; it does not promote an analytic proof to formal-kernel authority.

Reviewed raw-file SHA-256 pins:

```text
afeac01a167151a80c04d4adc80acd3cd7df0c21090b1149c3f6ea2f4e854bba  theory319-rdic.md
6418120a2e68ff524545b0a3dc7bc7c00da99300ed09020bbdcd2c786456980c  apoly/theory319_rdic.py
d7d403f38f46d1bac42e7085720dcaba591930f3f968118bfdbe4e1edc017e64  tests/test_theory319_rdic.py
594e3cc7ba24f751bc8e56d0044a15b0ec093ac7c2c4df4b861f0daddc336e4c  theory319-producer.md
```

## 2. RDIC: graph closure, not an arbitrary closed extension

For total degree n let C_n consist of compactly supported smooth sections
on the union of the open constant-rank strata. The logarithmic connection
coefficients can blow up at an omitted endpoint, but are smooth and bounded
on each fixed compact support. Consequently `D_n C_n subset C_(n+1)` is
literal, and `D_(n+1)D_n=0` on C_n follows from the displayed graded sign,
parallelism and one-dimensional curvature zero.

Closability is justified: compactly supported smooth test sections lie in
the domain of the Hilbert adjoint by integration by parts, and are dense.
For `f in Dom(closure D_n)`, choose a graph-convergent sequence f_j in C_n.
Then `g_j=D_n f_j` lies in C_(n+1), converges to `(closure D_n)f`, and
`D_(n+1)g_j=0`. Its graph convergence proves that `(closure D_n)f` lies in
`Dom(closure D_(n+1))` and maps to zero. No uniform coefficient bound near
the omitted rank-jump point is needed for this argument.

The document explicitly keeps this **minimal cut-domain** separate from
gluing across the internal rank jump, alternative closed extensions,
selfadjoint Laplacians, and computed total cohomology. Those guards are
essential and present. The spatial total differential is not right-A-linear,
so the vertical von Neumann dimensions cannot be transported to it; the
code labels that distinction explicitly.

## 3. RDIC: independent threshold and projection audit

- `J e1=(-1,-1,2,-1)` has norm squared7. Since e1 is orthogonal to the
  displayed kernel vector `(0,1,1)`, `e1/w` is indeed the minimal primitive
  for the supported constant test cycle; adding kernel components cannot
  reduce its norm.
- On the zero stratum d0 vanishes and d1 remains S. The degree0 and degree1
  harmonic ranks are therefore3, whereas on the positive stratum they are1.
  This gives the claimed `tau*(t+2b)` in each degree. A strictly positive
  tiny weight cannot be substituted for a positive-measure zero stratum.
- The power primitive integral is a constant multiple of
  `integral x^(-2a) dx`, hence the strict threshold `a<1/2`. For flat
  weights its integrand grows like `exp(2/x^a)` and diverges for every a>0.
- The closed-range separator is stronger than that single test: for any
  positive power exponent or flat exponent, `f=w*x^(-1/2)` belongs to L2
  but its minimal primitive does not. The constant-positive and entirely
  zero differential cases have closed image for different reasons.
- The two nonzero JJ* eigenvalues have sum29 and product152, giving the
  four-log-weight term in the reduced determinant. Flat determinant class
  has strict threshold `a<1`, not the primitive threshold. At U empty, the
  remaining positive S*S branch contributes exactly `tau*t*log2`; the
  singular formulas in L are not evaluated.
- For the residual r, `h dot r=8` and `||h||^2=38`, giving positive-stratum
  norm squared32/19; on the zero stratum `||r||^2=4`. The returned positive
  residual therefore persists even in a closed-image regime.
- The fixed-metric obstruction is a genuine invariant: a parallel d0 under
  skew-Hermitian connections has constant Frobenius norm, while
  `||d0||_F^2=29 w^2` varies. The supplied nonmetric repair has
  `J Q0=J`; both vertical maps are checked, not only d0.

Ran `PYTHONPATH=apoly python -m unittest discover -s tests -p
'test_theory319_rdic.py' -v`: all13 tests passed. They cover signed mixed
terms, strata, thresholds, actual coefficient projections, wrong connections,
wrong complexes, metadata injection and aliasing. They remain exact finite
companions to, not formal proofs of, the analytic arguments above.

Minor wording observation only: the reflection lift is unbounded in the
nonconstant cases; the immediately preceding sentence provides that scope.
At power exponent0 the lift is the bounded identity, as the formulas show.

## 4. Supplied geometric producer: localization and bundle check

For a smooth projective fourfold B' and finite omitted set S,
`CH_2(S)=0`; the localization exact sequence gives an integral isomorphism
`CH^2(B') -> CH^2(B' minus S)`. This is the correct dimension-indexed group,
and is unaffected by the nontrivial size of the isogeny preimage S.
The document correctly takes `S=s^(-1)(B[2])`, not automatically B'[2].

On the open set, isogeny and Kummer-quotient maps are etale and the supplied
embedding is a smooth codimension-two embedding. Their composite is an
immersion and its tangent quotient is an actual rank-two algebraic bundle N.
The abelian tangent bundle is trivial and the hyper-Kahler tangent bundle
has trivial determinant, so `c1(N)=0` and the c2 identity follows from the
tangent exact sequence.

A reflexive coherent extension across the finite complement, sufficiently
positive twist, and a general regular section produce the stated actual
codimension-two cycle on the open set. Its closure differs from any other
extension by no possible two-dimensional cycle supported on S. The formula
`c2(N tensor H^m)=c2(N)+m*h*c1(N)+m^2*h^2` therefore gives exactly the
claimed correction, with the mixed term absent only because c1(N)=0.

Although the initial class is displayed in rational Chow, the pullback and
proper pushforward formula from the supplied integral Chern class also has
an integral representative, so invoking integral uniqueness is consistent.
No exact pure-Weil normalization, embedding existence beyond the supplied
family, equations of sections, or new Hodge-class spanning statement was
adjudicated in this brief review.
