# Theory385: independent review of the three prismatic producers

This is a fresh skeptical advisory review of the three root candidates only.
The receiver proofs and finite reconstructions below support qualified
admission; none is formally verified, a native compiler port, or closure of
the original prismatic/CM11 parent. Root retains sole admission authority and
`automatic_promotions = 0`. The complete candidate seal has SHA256
`edd1e89f1a6648dea946f143ee1684f58d6f95adc9d53aca78c9a088dcd1e44f`.
The baseline commit observed by this review is
`2221729d29bbc5d8d20eb22e58c588b069f3b7a6`.

The review consumed the three component proofs, both transport contracts,
the strict adapter, the clarifications and CM divisor descent addendum.
Necessary inherited inputs are the actual Theory383/384 CM geometric model,
its attained period ideals and etale comparison, the Theory384 polynomial of
CM11 at 3 and C3 separability argument, and the characteristic-zero CM/NS
identification underlying the actual five Theory381 divisors. These inputs
are dependencies, not discoveries from re-running old work.

## 1. Full Galois normalizer descent

Let O=Z3[i], H=G_Q3(i), and retain an O-basis P of the actual Tate module of
E:y²=x³−x. A Galois element acts as a_g sigma_g on the O-coordinate, where
sigma_g is identity or conjugation. Applying gh to P gives
a_gh=a_g sigma_g(a_h). The geometric endomorphism [i](x,y)=(-x,iy) proves
this semilinear structure, including the nontrivial coset. This is not an
attempt to infer arithmetic descent from the Frobenius square alone.

Multiplication by a has Z3-determinant Norm(a), whereas conjugation has
determinant -1. The Weil pairing therefore gives
Norm(a_g)=(-1)^epsilon(g) chi_cyc(g). The extension Q3(i)/Q3 is unramified
quadratic. Each Q3(mu_(3^n))/Q3 is totally ramified, as follows by applying
Eisenstein to Phi_(3^n)(1+X). Thus their compositum admits an automorphism
that conjugates i and fixes all cyclotomic roots. Extension to the algebraic
closure supplies the required tau. Its norm is -1; hence a_(tau²)=-1 and its
Tate image squares to -Id. Nothing here makes tau finite order in G_Q3.

Hensel gives a unique r=1 mod 3 with r²=-2. Then a0=r+i has norm -1.
Hilbert 90 supplies b with bar(b)/b=a0/a_tau. Since this quadratic extension
is unramified, rescaling b by a power of 3 makes it a unit without changing
that quotient. Changing P to bP replaces a_tau by a_tau bar(b)/b=a0 and
does not change the H-character. The actual representation also yields
chi(tau h tau^-1)=bar(chi(h)) and chi(tau²)=-1, which are exactly the
missing conjugation and square relations.

The trace-dual calculation is worth retaining. For f_c(v)=Tr(cv),
g^-1(v)=sigma_g^-1(a_g^-1 v), whence

    (g f_c)(v)=Tr(sigma_g(c) a_g^-1 v).

The cohomological scalar in the lambda=bar(c) coordinate is consequently
h_g=bar(a_g)^-1, and lambda transforms as h_g sigma_g(lambda). This is
the contragredient and not the Tate scalar. Independent finite checks form
the actual 2-by-2 matrix, conjugate its inverse transpose by the trace
pairing diag(2,-2), and then change from c to lambda. They agree with this
formula through 3^9 on varied units. This reconstruction does not reuse the
candidate's scalar cocycle implementation.

For the retained period t with phi²(t)=-tilde_xi t, the actual principal
Nygaard intersection is G-stable: the generators xi_h change by units for
every g, not just H. Therefore u_g=g(t)/t is an Ainf unit, using the
attained generator and inverse Frobenius. The proposed map

    G_g=diag(u_g h_g, phi(u_g h_g)) g

acts on v_lambda=(lambda/t,phi(lambda)/phi(t)) as
v_(h_g sigma_g(lambda)). The action of g on O already supplies conjugation;
an additional basis swap is incorrect. The equations
phi²(u_g)/u_g=g(tilde_xi)/tilde_xi and phi²(h_g)=h_g directly give
F G_g=G_g F. Both u and h obey the appropriate semilinear cocycle, which
proves the group law, including the other coset.

One wording qualification is necessary. Ainf -> W(C^flat) is injective but
is not a faithfully flat extension: a nonzero Teichmuller element in the
maximal ideal becomes invertible and its quotient is killed. The uniqueness
argument only needs injectivity on the entries of the retained finite free
matrix and spanning by the two etale vectors after extension. Those facts
are sufficient. Read the primary's phrase “faithful W(Cflat) extension” in
this restricted sense, and avoid any general descent assertion from it.
Continuity is inherited after identification with the retained actual
geometric descent; it is not proved by division by a nonunit period.

Finally, writing q_g=g(tilde_xi)/tilde_xi and f_r=tilde_xi^-r F,

    G_g f_r=g(tilde_xi)^-r G_g F
           =q_g^-r tilde_xi^-r F G_g,

so f_r G_g=q_g^r G_g f_r. The direction of this factor is correct. It is a
transported divided target, not an invariant map in a fixed trivialization.
The chosen tau fixes the cyclotomic tower and therefore q_tau=1. Arbitrary
g requires the factor. Numerical periods, arbitrary Galois element execution,
filtered exactness, a solid Witt comparison and a CM11 H1 arrow remain open
or obstructed as previously recorded.

## 2. The actual reduced solid receiver

Here R=O_C3^flat has its valuation topology, and all ideals carry their
subspace topology. The category is modules over the commutative solid ring
underline(R), using solid relative tensor. It is not an identification with
an unspecified analytic Ainf-ring category.

The pinned May 2026 [Scholze notes](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf)
were inspected at Theorem 2.2 and its proof, Proposition 5.7, Theorem 5.8,
and Theorem 6.2. They provide exact products and filtered colimits, exact
evaluation on extremally disconnected profinite sets, stability of solid
objects under limits/colimits/extensions, and the solid derived tensor.
The following valuation and module arguments are receiver-local additions.

Every discrete abelian group is solid by a free presentation and closure
under colimits. R and its complete principal ideals are inverse limits of
discrete quotients at valuations tending to infinity, so are solid. The
topology is retained: multiplication by any nonzero ideal generator is a
homeomorphism R -> aR. Products and exactness in solid R-modules are detected
on underlying solid abelian groups. In particular the countable Roos
two-term complex computes the derived inverse limit.

The sequence 0 -> J_s -> R -> R/J_s -> 0 is exact as condensed modules.
Indeed R/J_s is discrete, and a continuous map from a compact profinite set
has finite image. Choosing lifts on its finitely many clopen fibers lifts
the map continuously to R. For the quotient tower, transition maps on
extremally disconnected sections are consequently surjective. Its Roos
degree-one cohomology vanishes sectionwise and hence as a condensed object.
The constant R tower has no higher limit either. Thus for each row

    H0(K_top)=underline(a_j R),
    H1(K_top)=Q_j,top=coker(underline(R) -> lim underline(R/J_s)).

The kernel equals the actual attained intersection ideal, with its topology.
Evaluation at a point is exact, so Q_j,top(*) is the ordinary defect Q_j.
This does not identify Q_j,top with a discrete condensed object.

The annihilator proof is genuinely uniform. Let S be extremally disconnected
compact, epsilon:S->m continuous, and let a Q_j,top-section lift to a
compatible family x_s:S->R/J_s. Compactness and the increasing open cover
{v>1/n} of m give v(epsilon(t))>=delta>0 uniformly in t. Choose N with
alpha-beta_N<delta, and continuously lift the finite-image x_N to X_N:S->R.
For all s>=N, the product epsilon(x_s-X_N) vanishes modulo J_s; for smaller
s compatibility gives the same conclusion. Thus the product family is the
image of epsilon X_N. Since every section lifts on such S and these sets
detect morphisms, the bilinear action m x Q_j,top -> Q_j,top is zero.
Its solid tensor factorization is zero as well. Pointwise annihilation
alone would not have sufficed.

Choose principal generators t_n with positive valuations decreasing strictly
to zero. Every compact family in m factors continuously through one t_n R,
by the same uniform bound. Therefore

    underline(m)=colim_n underline(t_n R)

in condensed, hence solid, R-modules. Each term is the relative unit R up
to its retained generator. The inclusion t_n R -> t_(n+1)R becomes
multiplication by t_n/t_(n+1) on those copies, and this quotient has strictly
positive valuation. Tensor preserves colimits; exact filtered colimits and
free relative units therefore make m flat. The resolution

    0 -> underline(m) -> underline(R) -> underline(k) -> 0

is an actual bounded solid flat resolution. The last map is an epimorphism
on profinite sections because k is discrete and finite-image lifts exist.

There is also a useful direct derived justification. Exact filtered colimits
identify m[0] with the derived filtered colimit of these rank-one units.
Relative derived tensor preserves that colimit. For Q=Q_0,top plus Q_1,top,
the induced system is Q with zero transition maps, by the just-proved
annihilator. Its derived colimit is zero (the sequential telescope map on
the direct sum is the identity). Hence

    m tensor_R^L Q=0,       k tensor_R^L Q=Q[0].

This avoids substituting ordinary module tensor or relying on a general
comparison of analytic module categories. The candidate's bounded flat
resolution computation has exactly this meaning.

The truncation triangle with free H0=a_0R plus a_1R and H1=Q now gives
H0(k tensor_R^L K_top)=k², H1=Q, and no other cohomology. At every finite
stage the tensor is k² in degree zero. Its maps, in the ideal generators,
are zero at a cofinal set of strict valuation increases in each row. This
includes r=1, where one must pass past repeated thresholds. Restricting to
such a cofinal subsequence makes 1-shift the identity in the Roos model;
the target derived limit is zero. The comparison cone has H^-1=k² and
H0=Q. Restoring the original odd elliptic shift raises those degrees by one.

For C3, the inherited separability proof applies to the tilt: O_C3/3 is
countable discrete, R is a subspace of its countable Frobenius inverse
product, and that topology is the valuation topology. Each row has a
countable dense enumeration and infinitely many strict thresholds. Given a
current coset, an element z_n of exactly the current threshold separates
two subcosets at the next strict threshold. At least one excludes d_n.
The nested selected cosets define an inverse-limit point. If their
intersection contained x, then x+intersection J_s would contain an open
ball and hence some dense d_n, contradicting its exclusion. This proves
Q_j,top(*) != 0 for both rows. The choices are retained mathematical data;
no finite prefix supplies an actual infinite numerical C3-flat element.

The service implements characteristic-3 monomial prefixes only. Its declared
test list is not a dense C3-flat enumeration. Both the infinite proof and
the actual valuation-topology receiver are written mathematics. Full Witt
layers, an analytic Ainf-module, compatible Galois action on that solid
comparison, and the original geometric/compiler comparison remain pending.

## 3. CM11 tensors, the actual curve correspondence, and divisor descent

The accepted H1 polynomial is X^10+24X^5+243. Write its two five-orbits as
alpha*zeta5^i and beta*zeta5^j with alpha beta=3. The ten within-orbit
products in each orbit contribute slopes 2/5 and 8/5. The 25 mixed products
are 3*zeta5^(i+j), each fifth root appearing five times. Since
alpha^5+beta^5=-24 and alpha^5 beta^5=243,
alpha^10+beta^10=576-486=90. It follows that

    char(Λ²F)=(X^5-243)^5 (X^10-90X^5+59049)^2.

Independent code reconstructs 90 H1 power sums by Newton recurrence and
then uses Tr(Λ²F^n)=(Tr(F^n)^2-Tr(F^(2n)))/2 to recover the entire degree-45
polynomial. This is independent of the candidate's exterior companion
matrix. The H1 polynomial is squarefree; semisimplicity is also a standard
geometric input. The mixed eigenvalues give fixed ranks 5 when 5 does not
divide n and 25 when it does. Different slopes exclude all other
eigenvalues for every n, not just the finite tested list.

The divisor interpretation uses Tate's theorem, inspected in
[Milne's account, Theorem 2.1 and Corollary 2.3](https://www.jmilne.org/math/articles/2007e.pdf).
Use Q_l with l different from 3 for divisor cycle classes and the rational
crystalline theory for slopes. This proves rational divisor ranks, not
explicit equations or integral saturation. Geometric NS has rank 25 and
is rationally defined over F243. The fixed characteristic-zero variety has
geometric NS_Q of rank 5 from its real CM field, and its classes inject
under smooth proper specialization. The geometric quotient has dimension
20. A nonzero quotient class cannot lift as a divisor on this fixed variety;
changing the lift is a distinct question.

The descent addendum is needed: those two rank-five spaces are different.
The actual automorphism zeta11 transforms under arithmetic Frobenius by
zeta11 -> zeta11^3, while the canonical polarization is fixed. The
identification L -> lambda_theta^-1 lambda_L is Galois-equivariant.
Consequently the five-dimensional liftable NS space carries sigma3 on the
real CM field. The quotient Gal(Q(zeta11)^+/Q) is cyclic of order 5, and
3 is a generator; its fixed field is Q. Thus its invariant divisor line is
exactly theta. Independent polynomial reduction in Q[X]/Phi11 recovers the
same matrix, characteristic polynomial X^5-1 and fixed vector (1,0,0,0,0).
Using inverse Frobenius replaces sigma3 by its inverse but does not change
these ranks or the rational representation type.

The geometric special NS representation has five copies of the regular
rational C5 representation. The liftable subrepresentation has one copy.
Semisimplicity over characteristic-zero coefficients shows the quotient has
four copies. It follows that there are four new rational directions over F3
and twenty over F243. More generally the quotient fixed rank over F_(3^n)
is 4 if 5 does not divide n and 20 otherwise. This last all-n formulation
is an immediate review corollary, still requiring root adjudication. It
does not produce integral generators or chosen divisor equations.

For the higher correspondence, retain the actual Abel–Jacobi embedding
j:C->A based at infinity, the theta divisor and e=0 in E. The cycles
Gamma=j(C) x {e} of codimension 5 in A x E and Delta=E x Theta of
codimension 1 in E x A have degree-preserving H2 action. Direct projection
formula gives Gamma_*(v)=(integral_C j^*v) eta and Delta_*(eta)=theta.
The symplectic pairing gives integral_C j^*theta=5. Equivalently use
[Milne, Remark 6.10(d)](https://www.jmilne.org/math/xnotes/JVs.pdf): the
intersection is W^r against a translate of W^(g-r), as corrected in the
candidate clarification. For r=1 and g=5 this is the curve against theta.
The primary's W^(g-r-1) text is a citation typo, not the formula used.

In a symplectic exterior integral basis the theta column and primitive curve
functional each have five entries equal to 1 and other entries zero.
Thus N=Delta_*Gamma_* is an integral rank-one matrix with N²=5N. P=N/5
has literal 1/5 entries, so denominator 5 is necessary for this particular
projector and sufficient. It is Z3-integral. The actual curve removes the
factorial 24 occurring in theta^4; no division by 24 in a Chow group is
used. The cycles themselves and their cup-pairing calculation transport to
good reduction. The rational Frobenius companion was not used as an
integral geometric marking.

This projector captures the polarization line in H2. It neither evades the
H1 slope obstruction nor supplies primitive Hodge cycles or the new special
divisors. Its integrality at 3 is a statement about this retained cycle
action, not a complete prismatic/solid compiler interface.

## 4. Execution, provenance, and retained commitments

The sealed review contains independent arithmetic, 48 candidate-dispatcher
instances and 12 actual adapter CLI calls. The finite service verification
uses closed parity sums for thresholds and reconstructs every monomial
coset compatibility and prior exclusion. It includes both r=1 rows, depth
48 and changed r=6, plus boolean/float/string inputs, bad schema, extra
fields and out-of-range values. All checks pass.

The maintained public CLI currently reads the Theory384 service registry.
It correctly refuses this unpublished service. The review invokes the
candidate's actual execution function and the strict adapter CLI, but does
not forge a root admission. After root admission, the root must perform the
final documented public CLI check against the admitted registry. The v2
contract is qualified for separately callable finite checked-instance
admission with zero native ports. A finite success cannot promote the
solid/infinite theorem or construct unprovided geometric operands.

The local pinned PDFs and source manifest were inspected and hashed. The
official Scholze and Milne URLs were reopened during review. The read-only
2026 corpus note was checked at its theorem statements and proof: its
omega1 split-epimorphic injective construction is a different index shape
from this countable inclusion tower; its countable split-monomorphic
representation likewise supplies no tensor-comparison theorem here.
No mirror source was modified or managed.

For both watched facets, t369-nonsplit-finite-filtered-minor-specialization
and t371-finite-DVR-to-actual-prismatic-tower, update the residual only:
full G_Q3 descent after retained actual choices, the reduced valuation-topology
solid defect, and an actual polarization H2 correspondence are now available.
Neither finite-DVR agreement nor this H2 projector yields the missing
filtered solid Witt comparison or original CM11 H1 arrow. Full Ainf/Witt
realization, numerical periods, arbitrary arithmetic execution, integral
special-divisor equations/saturation and primitive higher-cycle supply
remain open. This three-producer review is not a pass over the campaign's
complete commitment corpus and cannot close those broader facets.
