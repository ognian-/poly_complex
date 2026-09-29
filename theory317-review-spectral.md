# Theory317 independent mathematical review — weighted law spectrum

Reviewer: post-blind geometry/chart agent, independent of the spectral proof
author. Reviewed `theory317-spectral.md` at SHA256
`912b87180efb11c2b388ecead401479c01a02e655795aacd0eed1b84f734f1f8`.
This is a mathematical proof/guard review, not an audit of its implementation
or a new computation of the inherited octonionic tensor.

Disposition: no correction requested in the reviewed scope.

- The nonzero multiplicities sum to50. Thus the extra zero-weight kernel is
  50 times its measure, and the log-weight coefficient is2*50=100. The
  reduced log formula is correctly restricted to weights positive almost
  everywhere; zero sets need the separately stated kernel correction.
- For power a>0, substitution v=scu^(2a) gives exponent nu=1/(2a).
  Integrating u^(-2az) over(0,t) gives the stated upper strip boundary;
  the nonzero limit50t of reduced heat at s=0 gives the lower boundary.
  The a=0 receiver is separately and correctly treated.
- For the flat family, solving c exp(-2/u^b)<=lambda gives
  u<=(2/log(c/lambda))^(1/b). The bound
  lambda<8 exp(-2/t^b) keeps this cutoff below t for every nonzero
  eigenvalue c. Integrating log w=-u^-b produces exactly the b=1
  determinant-class threshold without changing the kernel or gap.
- Uniform repair sufficiency uses the positive essential lower bound and
  the inherited real-form half-neighborhood estimate. Necessity uses
  measurable low-weight sets and the constant identity anchor. The chosen
  scalar expansion has Frobenius distance sqrt8*a and multiplicative
  defect squared64a²(1+a)², so the stated ratio is correct. No optimizer
  selection or optimal-constant claim is needed.
- The chart transport premise is substantive. The new chart construction
  explicitly supplies isometries on endomorphisms and binary tensors for
  transported local laws. For a fixed local octonionic tensor the transition
  must be in G2. General O(8), holomorphic Jacobians with unchanged Euclidean
  metrics, differing local scalar weights, and untransported measures do
  not satisfy that premise.

The spectral argument proves a measured multiplication-operator theorem,
not an arbitrary group/subfactor torsion theorem, global rigidity theorem,
holomorphic connection, or unguarded repair at a vanishing weight. These
nonclaims remain correctly visible. Authority remains root-adjudicated;
automatic promotions=0.
