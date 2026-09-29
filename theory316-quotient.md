# Theory316 — closed invariant one-forms beyond a single weight

This is the orthogonal continuation of the wave40 quotient-differential
mechanism. It generalizes the native Theory314 weight-two positive control,
not the paper's deep smoothness/K-regularity theorem.

The rational executable uses a diagonal **mu_m group-scheme** action over Q.
Equivalently one may extend to Q(zeta_m), use the diagonal cyclic action,
and retain the displayed rational invariant polynomials. It does not assert
that a primitive m-th root already acts by scalar multiplication on Q^2.
The Euler argument commutes with this action before and after base change.

Let k have characteristic zero, V a finite-dimensional vector space and G a
finite linear group. Put S=k[V], R=S^G. Every CLOSED invariant polynomial
one-form alpha on V lies in the image of Omega^1_R -> (Omega^1_S)^G.
In fact alpha=df for an invariant polynomial f, unique modulo constants.

Give coordinates and their differentials weight1 and write alpha=sum alpha_w,
w>=1. The Euler field E=sum x_i partial_i commutes with the linear G action.
Cartan's formula and closedness give

    w alpha_w = d(i_E alpha_w).

Thus f=sum i_E(alpha_w)/w is an invariant polynomial and df=alpha. This
constructs a native quotient differential, not merely an invariant observer.
It works in every positive weight and dimension; finite dimensionality of
each homogeneous piece makes the construction finite on every input.

This does NOT say that the Kähler image equals all closed invariant forms:
the Kähler image also contains nonclosed forms. Nor does it make cotorsion
vanish. The old eta=x dy-y dx is invariant, nonclosed, and outside the
weight-two Kähler image. For higher weights a nonclosed form may well be in
the image, for example x^2 d(y^2) for the simultaneous-sign quotient.
Our receiver rejects nonclosed forms only as candidates for an exact
primitive; it does not reject their possible Kähler realization.

There are two independent guards. In characteristic p the closed form
x^(p-1)dx on A1 has no polynomial primitive: the required derivative
coefficient would be p. On a torus dlog x is closed but not the derivative
of a Laurent polynomial. Its missing information is a residue, not a
failure of all descent: for x->x^m it is (1/m)dlog(x^m). Thus a logarithmic
extension must retain the residue lattice and coefficients instead of
feeding Laurent terms through a positive-weight polynomial contraction.

This gives a useful native Work2/EML/factorization adapter: closedness plus
the polynomial grading supplies an explicit primitive and hence a quotient
Kähler representative. A polynomial jet can evaluate it, but local primitives
still require overlap constants/periods to globalize. It is not a global
Hodge-class inverse on projective varieties, and it does not turn a
nonclosed cotorsion witness into a Hodge class.

## Source and first origin

Primary mirror: `../poly-assist/sources/arxiv/2609.21043/source/main.tex`,
introduction lines351–405 and differential comparison lines418–452. The
source distinguishes Kähler/reflexive forms and links surjectivity to
smoothness under its stated finite-quotient hypotheses. The elementary
Euler argument above is our direct reconstruction of the underdeveloped
positive side; no new external theorem priority is claimed. The frozen
orthogonal query O returned related vocabulary but not this construction.
Its first origin is manual development of the already-read wave40 method,
not autonomous retrieval or sketch discovery.
