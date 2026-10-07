# Theory346 — finite Hodge transport under a moving metric

Let Dq:Vq→V(q+1) be a finite real cochain complex with D(q+1)Dq=0,
and let Gq(t) be positive definite Gram matrices. All comparisons below use
this same differential and actual vector spaces. A geometric realization,
infinite-dimensional extension or flow producer is a separate input.

The adjoint is δ(q+1)=Gq⁻¹DqᵀG(q+1), and
Lq=δ(q+1)Dq+D(q−1)δq. Thus
〈Lqu,u〉Gq=‖Dqu‖²G(q+1)+‖δqu‖²G(q−1).
The kernel is ker Dq∩(im D(q−1))⊥Gq. Every cohomology class has a unique
representative here: decompose the cocycle space orthogonally against its
boundary subspace. Consequently its dimension is
bq=dim Vq−rank Dq−rank D(q−1), independently of the positive metric.
For a kernel-basis matrix H, its actual orthogonal projector is
P=H(HᵀGqH)⁻¹HᵀGq. The executable receiver checks P²=P, LqP=0 and Tr P=bq.

The orthogonal Hodge decomposition is harmonic ⊕ exact ⊕ coexact. Since
D²=0, the positive spectrum of Lq is the multiset union of the squared
positive singular values of D(q−1) and Dq in the specified adjacent metrics.
This follows by applying the singular-vector decomposition to each map;
the two contributions act on mutually orthogonal subspaces and vanish on
the other subspace. It preserves multiplicities even at internal crossings.

Suppose mGq(0)≤Gq(t)≤MGq(0) for every degree, with 0<m≤M. On the quotient
Vq/ker Dq the norm is the distance to ker Dq. Taking an infimum over kernel
translations preserves the same norm comparisons. The Rayleigh quotient
‖Dqu‖²/ dist(u,ker Dq)² is therefore between m/M and M/m times its baseline
value. Apply finite-dimensional min–max on this quotient: every ordered
positive squared singular value has those bounds. Apply this argument to
both adjacent maps and merge their multisets; the ordered positive
eigenvalues of Lq satisfy the same bounds. In particular a compact positive
metric box supplies a uniform complement gap. Positivity at each time alone
does not supply such a box or a uniform gap.

Write det(zI+Lq)=z^bq∏(z+λj). If its two lowest nonzero coefficients are
c0=∏λj and c1=c0 Σ λj⁻¹, then c0/c1≤min λj. This is a certified rational
lower bound, not the exact eigenvalue. When the complement is empty no
complement gap is asserted. Ordinary heat trace, for t≥0, satisfies
bq≤Tr exp(−tLq)≤bq+(dim Vq−bq)exp(−tγq). The dimension here is the actual
finite dimension; a normalized von Neumann trace is a different receiver.

For C¹ metrics, Uq=Gq^1/2 identifies each moving Hilbert space with the fixed
Euclidean space. Aq=UqLqUq⁻¹ is symmetric. Its derivative includes both
metric-adjoint variation and the derivative of Uq; it is not generally a
positive fixed perturbation X. The map from SPD Gram matrices to Aq is
smooth, so Lipschitz (with its first derivative bounded) on any fixed compact
metric box. If G(t) approaches G∞ at rate C exp(−at), the operator does also,
in this explicit transport. Ordered eigenvalues obey the same norm rate by
min–max. A cluster isolated by an exterior gap γ has a smooth projector even
at internal crossings. For orthonormal cluster vectors i and exterior
vectors j, its cross derivative entry is
〈j,P′i〉=〈j,A′i〉/(λi−λj). Hence
‖P′‖HS²≤2‖A′‖HS²/γ². For the harmonic cluster use its complement gap.
This identity follows by differentiating AP=PA and P²=P; it is invariant
under a change of orthonormal basis at an internal crossing.

For two symmetric n-dimensional matrices A,B with norm difference ε, each
ordered eigenvalue differs by at most ε. If both spectra are nonnegative,
|Tr e^−tA−Tr e^−tB|≤ntε, by the scalar derivative bound on [0,∞).
This proves quantitative finite heat response without assuming commuting
operators or importing the affine positive-perturbation concavity theorem.
One can alternatively use a fixed contour around an isolated cluster and
the resolvent identity; that route retains the same exterior-gap guard.

A usable constant follows when the coordinates satisfy mI≤Gq,Hq≤MI.
Set ε=maxq‖Gq−Hq‖, Bq=‖Dq‖²+‖D(q−1)‖² (omit missing maps), and r=√(M/m).
The inverse identity gives
‖δG−δH‖≤‖D‖(1/m+M/m²)ε, and ‖Lq‖≤(M/m)Bq.
The square-root identity RG(RG−RH)+(RG−RH)RH=G−H has integral solution
∫₀∞exp(−tRG)(G−H)exp(−tRH)dt. Its norm is ≤ε/(2√m); conjugating
the inverse identity gives ‖RG⁻¹−RH⁻¹‖≤ε/(2m^3/2).
Expand RG LG RG⁻¹−RH LH RH⁻¹ in three differences. The resulting bound is
‖AG−AH‖≤Cqε, where
Cq=Bq[(M/m)(1+r)/(2m)+r(1/m+M/m²)].
Thus the heat bound is dim(Vq)tCqε. Along the straight Gram interpolation,
an isolated cluster with a uniform exterior gap γ has
‖PG−PH‖HS≤√(2dim Vq)Cqε/γ, by the derivative formula above.
For harmonic projectors the earlier min–max bound supplies γ uniformly.
These conservative constants remain valid for noncommuting Grams.

The native pilot has dimensions(2,2,1), D0=diag(1,0), D1=(0,1),
G0=I, G2=1 and G1(s)=((1,s),(s,1)), |s|<1. The middle Laplacian is
((1,−s³/(1−s²)),(0,1/(1−s²))) in its moving metric. Its positive eigenvalues
are 1 and (1−s²)⁻¹, and the fixed differential is genuinely coupled in
these coordinates. At s=0 the degenerate positive cluster splits smoothly
as a multiset; its total sum has S″(0)=2>0. This exact counterexample rules
out importing Theory325 concavity for arbitrary metric paths. At s→1 the
metric becomes singular, so the compact-box hypotheses must be retained.

Authority: the argument above is receiver-local mathematics. Rational
matrix receipts independently check instances and guards, not the entire
analytic source literature. No claim about Theory345's missing four-cells,
its full analytic Hodge operator, or a manifold's full spectrum follows.
