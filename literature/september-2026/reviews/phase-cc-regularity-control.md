# Local regularity obstruction — a bounded source-input check

Source18236v1 uses power functions sum_j p_j |x_j|^(nu_j) at516–547,
and Lemma lemma_regularity at583–613 claims every alpha<1 derivative
regularity from support compatibility and nu_j>r+1.

The main reviewer checked the reader's proposed local test directly. Restrict
to real coordinates and let

u(x,y)=xy log(x^4+y^8), n=(1,1), nu=(4,8), p_1=p_2=1.

The printed r=min(sum_S n_j−1,min_S n_j)=1, and both exponents exceed2.
The sum is positive off the origin. For t>0, differentiating at the two
off-origin points gives

partial_x u(t^2,t)=t(log(2t^8)+2),
partial_x u(0,t)=t log(t^8).

Their distance is t^2, and the derivative difference is t(log2+2).
The alpha-Hölder quotient is therefore (log2+2)t^(1−2alpha), unbounded
as t decreases to0 whenever alpha>1/2. No uniform local derivative
Hölder estimate with such alpha can hold for this function.

This exact elementary comparison obstructs the **printed lemma under its
stated hypotheses**. It is not a disproof of existence of a different
invariant parametrization, of a theorem under stronger anisotropy bounds,
or of an alternative conjugacy construction. In complex coordinates the
real restriction already suffices to obstruct the stated regularity.
Finite algebraic solvability and weighted coefficient convergence are
separate from this analytic realization input.

Authority: manually reconstructed local calculation only. No full source
theorem certification, numerical evidence, atlas binding or promotion.
