# Theory276 — independent review of root-incidence spectral receiver

Advisory review, `automatic_promotions=0`. The native construction and the
displayed Mellin, beta-law, asymptotic and finite-cover formulas are accepted
in their stated scope, after one genuine dependence-language correction.
This is not a formal analytic proof or a new proof of Dyson's integral.
The linked JSON pins the exact reviewed files and bounded tests.

## Source boundary and correction

I inspected equations (1.10), (1.12), (1.13), (1.17) and (1.18) in the
[pinned Forrester–Warnaar v1](https://arxiv.org/pdf/0710.3981v1).
Setting a=b=0 in (1.18) telescopes to Gamma(1+k gamma)/Gamma(1+gamma)^k;
its printed domain becomes Re gamma>-1/k. This verifies the cited classical
input, not its entire historical proof. All later native-receiver claims
were checked separately below.

The initial draft called the A2 factors “pairwise dependent as a family”.
That is wrong: the matrices taking (u,v) to (u,uv), or to (v,uv), have
determinant +1 or -1, hence preserve normalized Haar measure. Every pair
of these three characters, and therefore every pair of their Laplacian
factors, is independent. The triple is jointly dependent. The main author
corrected this sentence and retained the initial draft and receipt; none
of the spectral formulas changed. This is mathematically useful: even
pairwise independence does not license the three-factor product law.

## Receiver-local reconstruction

The Laurent factors are actual integral group-ring elements. Fourier
transformation sends their product to the Vandermonde modulus squared;
dividing all k circle coordinates by the first is a Haar quotient giving
the stated k-1-dimensional torus. Each character zero set has measure zero,
but small positive values occur on open sets near collisions. Multiplication
therefore has trivial kernel, dense nonclosed range, and zero reduced Betti
numbers in both degrees. This argument does not identify unreduced homology
with zero and does not replace the two-term chain by torus homology.

Tonelli on 0<s<1/k and absolute convergence on the complex strip justify
the heat Mellin transform. Under the explicitly written Fox-H convention,
a=(0,k) contributes Gamma(1-ks), the first b=(0,1) contributes Gamma(s),
and k remaining b=(0,1) entries contribute Gamma(1-s)^k in the denominator.
Thus p=1,q=k+1,m=n=1 is consistent. The positive-real contour has
0<c<1/k. This is a fixed real-branch integral, not unrestricted continuation.

In Gauss multiplication the common s=0 normalizing constant cancels, leaving
k^(-ks) times k-1 factors Gamma(j/k-s)/(Gamma(j/k)Gamma(1-s)). These are
the negative moments of independent Beta(j/k,1-j/k) variables. Equality
of all nonnegative integer moments proves equality of the compactly
supported laws; Hadamard gives the common support bound k^k. The result
does not produce independent native root operators or a chain equivalence.

On vertical lines the full Mellin packet has exponential decay
exp(-pi*abs(Im s)/2); its polynomial factor has exponent Re s-k/2.
The first pole has residue -Gamma(1/k)/(k Gamma(1-1/k)^k). Rightward
contour displacement carries minus this residue, so the leading heat
constant is positive as written. A line between 1/k and 2/k crosses only
this pole. Positive integer cancellations remove, rather than create,
poles; k=2 causes no difficulty in that strip.

For the CDF route, the smallest beta exponent alpha=1/k occurs uniquely.
The remaining beta product has a finite negative alpha moment. Its global
CDF bound supplies domination after conditioning. This independently gives
the CDF constant 1/Gamma(1-1/k)^k and the stated heat constant via
Gamma(1+alpha). It explains the absence of a leading logarithm. The
convention NS=2/k is kept distinct from chain degree and module dimension.

Every root character is primitive and has uniform circle law, so summing
their finitely many integrable log factors proves log FKdet=0 without
joint independence. This step is not a weak-convergence determinant argument.

## Independent local A2 path and finite-cover count

For A2 write the homogeneous polynomial P=x²y²(x+y)². With y=vx, the
Jacobian is abs(x) and integration in x gives Gamma(1/3)/3 times
abs(v(v+1))^(-2/3). The three intervals separated by -1 and 0 each give
B(1/3,1/3), so the displayed homogeneous integral and its Haar factor
1/(4*pi²) agree with the Mellin constant by reflection. This integral is
finite even along the three rays. Uniform sine/linear comparison supplies
an integrable dominating function after t^(-1/6) rescaling. Outside a
small triple-collision chart, only separated smooth zero curves remain,
whose transverse quadratic zeros contribute O(t^(-1/2)). This validates
the local path without using Dyson's evaluation.

For fixed N, a nonzero eigenvalue is exactly an ordered selection of k-1
distinct nonzero residue classes appended to 0. The rank is therefore
(N-1) falling (k-1). For any fixed root pair and any nonzero difference,
there are (N-2) falling (k-2) selections. For an unanchored pair, the first
point has N-2 choices, then the remaining points contribute (N-3) falling
(k-3); the product is the same count. Each difference contributes the
circle product N². Multiplying over the binomial(k,2) pairs gives the
claimed pseudodeterminant. If N<k there are no positive eigenvalues, so
the empty pdet is 1; ordinary determinant remains zero.

The independent companion enumerates these pair counts for k=2..6 and
N=2..8, and checks all finite A2 pair projections for N=2..19. It does
not import the author's spectral implementation. All three tests pass.
I also reran the author's seven exact tests (1.582 seconds), including
integer boundary/Gram characteristic polynomials and alias hostiles.
These are finite implementation checks, not substitutes for analytic proof.

For fixed k the normalized log pdet is O(log N/N), and normalized nullity
is O(1/N). If k grows with N those conclusions have not been asserted.
Coordinate Laurent support inside [-m(k-1),m(k-1)] gives the sufficient
nonalias guard N>m(k-1) for each fixed trace moment; strict inequality and
the zero-th moment convention are both correct.

## Adjudication boundary

The accepted adapters connect this supplied abelian group-chain receiver,
root incidence, its positive spectral law and its heat Mellin packet.
Neither the source formula nor the exact finite tests gives a nonabelian
building, subfactor, Kähler/Hodge-cycle or arbitrary determinant-approximation
adapter. The mathematics originated in the main campaign, not this search
pilot. Main-agent atlas admission remains a separate manual decision.
