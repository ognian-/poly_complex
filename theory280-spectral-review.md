# Theory280 spectral — independent skeptical reconstruction

Advisory independent review; `automatic_promotions=0`. Accept the stated
three-character theorem and disconnected example. No blocking issue found.
The review distinguishes actual subgroup limits from a supplied finite
relation lattice and reduced products from ordinary determinants.

For Haar measures on finite subgroups, each Fourier coefficient is exactly
zero or one. Weak convergence forces each coefficient eventually constant.
Conversely the eventual relation set is a subgroup, and its annihilator's
Haar measure has exactly these Fourier coefficients. Uniform trigonometric
approximation proves weak convergence. Countable diagonal extraction proves
subsequential compactness in this class. No claim about finite-prefix
certification follows. Nonsaturation must be retained: the saturation records
the identity component, while its finite index is the component count.

Independently reconstruct the product formula as follows. For character i of
order d_i, the complete nonidentity sum is `(M/d_i) log(d_i)` for log absolute
values. Removing either other character's kernel subtracts
`log(M/d_j)`, because character i is injective on that kernel. The two
subtracted sets intersect only at identity, which was already omitted.
Multiplication by `2w_i/M` gives the author's formula. Inclusion-exclusion
similarly gives zero mass `sum 1/d_i-2/M`. It includes empty support, whose
reduced product is one and reduced logarithm zero.

For finite K, eventually all finitely many lattice generators hold, so
H_n is a subgroup of K. Finitely many character tests distinguish its finitely
many subgroups and force eventual equality. For infinite K, bounded subgroup
sizes would lie in a fixed finite torsion grid, contradicting the limit;
hence M tends to infinity. Each character order either stabilizes at its
finite limit order or escapes. The correction is at most
`4(a+b+c)log(M)/M`. This establishes reduced-log convergence by an exact
identity, not an unjustified weak-limit exchange with log at zero.

At most one of u,v,uv has finite order on an infinite K. If one does, the
other two are nontrivial on K's identity component and push Haar to circle
Haar on each component. Their logarithmic means vanish on every retained
component; the excluded finite-character kernel has precisely mass 1/d.
The finite root product therefore gives `2w_i log(d)/d`, including d=1 where
the entire multiplier is zero. If none has finite order all three logarithms
are integrable with mean zero and their zero sets have measure zero.
Thus the printed limit really is the reduced logarithmic integral on K.

For `T × mu_2`, weights `(1,2,1)`, the positive component has
`lambda=16|1-u^2|^2=64 sin^2(theta)`. It carries half the total measure.
This independently yields the half-arcsine law, moments
`16^p binom(2p,p)/2`, reduced determinant four and the finite product
`16^(N-2)(N/2)^4`. At N=2 the empty support convention remains valid.
The Bessel integral formula and its large-t coefficient are correct: the two
Gaussian neighborhoods of zero and pi give circle average
`1/(8 sqrt(pi*t))`; the positive half then gives `1/(16 sqrt(pi*t))`.
The zero half is retained in the full heat trace. Saturating the lattice
would instead make the multiplier identically zero and lose this spectrum.

The code's literal guards, rank-one divisibility and rank-two Cramer membership
implement the supplied-lattice scope. Its zeroth moment includes total Haar
mass, not only positive support. The moment sum follows finite Fourier
support, so every fixed moment stabilizes exactly once those relations do.
This is not a moment-completeness or unspecified-sequence convergence solver.

The review script independently enumerates all finite subgroups of small
torsion grids, checks exact zero decisions, reconstructs Laurent products
without the author's polynomial builder, and compares moments by literal
character annihilation on independently enumerated finite groups. It also
checks 13 heat Taylor coefficients by separate exponential/Bessel series and
retains the nonsaturation hostile. Direct floating logarithms for integer
and noninteger positive weights are diagnostic only. Counts and digests are
in `theory280-spectral-review.json`; no author files were changed.
