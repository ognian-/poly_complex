# Theory301 — independent restricted-native tensor-algebra review

Advisory review at baseline `c065ac3cb28cd67a4290a3fbb00431c21958ef73`;
`automatic_promotions=0`. Main-agent adjudication remains separate.

**Verdict: accept the stated restricted graded tensor-algebra theorem.** No
blocking mathematical gap was found. The universal relative-tensor argument
precedes and is independent of the receiver separation argument. Together
they establish the claimed actual subalgebra, not merely a matrix model.
The endpoint-only failure is a genuine native-module separator. Whole
associated-graded spanning, full-H tensor structure, native filtered field
splitting and analytic/solid realization remain explicitly unproved.

Read completely: Theory301 native proof, JSON, implementation and tests;
the necessary Theory300 independent-shift/coefficient proof and independent
review; Theory291 actual native field/matrix bridge; Theory299 field-inverse
closure argument. These are necessary new-proof premises, not trust-ritual
replays. No corpus theorem is needed or imported for this algebraic lane.

## 1. Actual degree-one balancing and its universal presentation

Use the actual characteristic-zero fields from the retained native model:
E=F(theta), J=E(s), K=J(b), u=1-2theta nonzero, and g=s+bu. The inherited
transcendence argument is valid: beta(s)=g cannot be algebraic over E since
g is transcendental over L; b is transcendental over L, so s,b are jointly
independent over E. The embedding tau:J->K sends theta to1-theta and s to g.

The graded native identity e*c=tau(c)*e holds on the field J, not merely
its polynomial subring. For a nonzero c in J, the whole conormal bimodule
has invertible right-c action and left tau(c) is invertible. Applying this
inverse to the known identity proves the inverse identity on e. This is
stronger than and avoids the invalid claim that an invariant submodule is
automatically inverse-stable under an invertible operator.

Therefore K tensor_(J,tau,id) K maps to the ACTUAL restricted bimodule
M=K[e]K by a tensor d -> a[e]d. Writing the right field as J(b) proves its
universal localization presentation S^-1 K[Y], with S=tau(J)[Y]\{0}.
Both directions follow by the field localization universal property.
Clearing a finite common right-K denominator reduces a potential kernel
to the inherited left-K independence of [e B^i]. Thus the presentation is
an isomorphism onto M, not a guessed formal bimodule with extra relations.
The auxiliary commutative multiplication is never mistaken for native
degree-one multiplication.

## 2. All tensor powers and every prefix denominator

Independently reconstruct an n-fold tensor as n+1 copies of the actual K.
Adjacent relative-J balancing imposes exactly

    theta_j=1-theta_(j-1),
    s_j=s_(j-1)+u_(j-1)*b_(j-1), b_j=Y_j.

Successive elimination leaves b_1,...,b_n independent and yields
u_j=(-1)^j*u and
s_j=s+u*(b-Y1+Y2-...+(-1)^(j-1)Y_(j-1)). Each whole field copy requires
inverting every nonzero E[s_j,b_j] denominator. These are exactly the
claimed phi_j(q), for every prefix1..n, together with the already-inverted
left K coefficients. Conversely these substitutions define all field-copy
maps into the claimed localization and satisfy balancing, so no missing
tensor relation or denominator can remain. Centrality is used only in the
auxiliary commutative ring presentations, not asserted in T_K(M).

The composition identity Phi_n(phi_j(q))=phi_(n+j)(q) includes coefficients
of q and readdressing of all internal variables. A LEFT K denominator of
the second factor becomes a prefix-n denominator. Consequently
P star Q=P*Phi_n(Q) is well-defined, associative, and precisely tensor
concatenation. It is not a separate product reverse-engineered from matrices.

## 3. Native injectivity and actual nonzero specialization

The actual source-automorphism receivers from Theory300 preserve the needed
adjacent L/T restrictions and hence satisfy the native one-sided laws.
Theory291's normal-form bridge makes them algebra homomorphisms from A.
Their images of the whole ideal I have index increase at least2, so the
whole I^(n+1) vanishes in dimension2n+1; only checking powers of e would
not suffice, but that is not the argument used.

For the degree-n extreme entry, n ideal steps leave no room for off-diagonal
coefficient entries. ANY lift of a coefficient in K has the required
diagonal sigma_i(a): changing its lift changes it by I with zero diagonal.
Thus the unique path gives product(lambda_j)*f(b_1,...,b_n). No multiplicative
or inverse-preserving section K->A is required. The supplied rational
degree-three word uses Psi((b-s)^-1), rather than inventing the inverse of
B-S in A; this distinction is correct and material.

Every permitted denominator is an actual automorphism image sigma_(2j)(q)
of a nonzero native field element q. Hence it never vanishes at ANY actual
tuple(lambda_j) in(F*)^n. After clearing denominators, the numerator vanishes
on the entire affine image of that grid. Its triangular Jacobian determinant
is (-1)^(n(n+1)/2)*u^(-n), nonzero. The infinite F-grid is Zariski dense even
over the larger coefficient field Omega: repeatedly use the univariate
root bound. This proves all-degree injectivity of native multiplication.
The same proof with fixed left H coefficients justifies the stated H-left
MODULE extension, not unrestricted middle-H multiplication.

The code's indeterminate-u guard is honest and necessary. A symbolic
nonzero expression such as u^2-c can specialize to zero in the actual E
when c is that native square in F. The implementation does not claim to
decide native nonzeroness. The theorem instead starts with q!=0 IN E[s,b],
and field automorphisms preserve precisely that native nonzero condition.
One must not expose a successful symbolic PrefixFraction parse as a native
field/nonzero certificate without this extra gate.

## 4. Endpoint-only obstruction

The actual product(e*b^-1)*e has coordinate1/Y1 in the new degree-two
localization. The old endpoint denominators have the form phi_2(q), and
their restriction to Y1=0 is q(g,Y2), nonzero because g is transcendental
over E and Y2 is an independent variable. Thus none is divisible by Y1,
nor is any finite product of them. The identity1/Y1=P/d would imply
d=Y1*P, contradicted by that restriction. The common H-left native injection
proves this is an actual module exclusion, not just a difference between
two unrelated coordinate displays. The required correction really is to
retain all prefixes.

## 5. Independent exact corroboration and result boundary

Before importing the submitted implementation, reconstructed the adjacent
field recursion and coefficient transports directly with SymPy. Checked
125 coefficient/rational composition identities, n,m=0..4, for b,u,s and
the two fresh fractions1/(b-s),(b+s)/(bs+1). A fresh fraction associator
with left and internal-prefix denominators vanishes exactly. Independently
built alternating section matrices in degrees1..4 and checked the native
words(e*Psi((b-s)^-1))^n, their unique extreme entries, and the triangular
Jacobian determinant. This reconstruction imports no submitted or inherited
native helper. It completed successfully in2.796 seconds under the audited
absolute launcher. The reconstruction source is frozen in the review JSON.

Separately all eight submitted tests passed in1.762 seconds. Tests are exact
finite corroboration, not formal proofs of the field/tensor theorem. No
new mandatory repair or mathematical restriction is required at the pinned
submission hashes. The review accepts only finite tensor words and the
associated-graded K-restricted subalgebra under the inherited native field,
normal-product, ideal-generator and ordinary source-automorphism premises.

Reopen on changes to those premises; any claim of full-H coefficient action,
whole-I/I² generation, full associated-graded PBW, filtered K splitting,
native inverse-lifting, infinite words or analytic/solid realization needs
new proof. A possible successor is an actual new middle coefficient beyond
K. An independent alternative is to study formal word-length completion of
the already proved free F-subalgebra into the ordinary I-adic completion;
that is a future question here, not a completed analytic or solid result.
