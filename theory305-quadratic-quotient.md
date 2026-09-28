# Theory305 — complete order-two isotropy through a twelve-dimensional quotient

Independent attacker/reviewer packet, advisory until main-agent adjudication.
Baseline: `8feaa4480de8d777be641dea8927a838a231c082`. Inputs are the actual
rank175 integral primitive lattice from Theory304 and the exact Theory305
finite-form packet. Their complete file digests are frozen in
`theory305-quadratic-quotient.json`. No corpus or external source was read in
this lane. Automatic promotions are zero.

The new conclusion is a complete count of order-two isotropic classes, not a
complete short-vector test. There are exactly

    2^122 + 2^116 - 1
      = 5,399,988,732,876,220,733,671,716,182,388,899,839

nonzero isotropic order-two classes. Only4096 elements of a nonsingular
quotient were enumerated. The distinction matters: every one of these classes
defines an abstract even index-two extension, but its minimum new-coset norm
and possible geometric realization remain separate questions.

## 1. The actual restricted quadratic form takes integer values

Write R for the frozen LLL-changed integral Gram and V for the123-row binary
kernel basis of R modulo2. The row coefficients c in F2^123 represent

    x(c) = (c V)/2 in N-dual/N.

Independently checked ranks are rank(R mod2)=52 and rank(V mod2)=123, with
R V^t even, so these are all the elements of D(N)[2], without collisions.
Put W=V R V^t. Every entry of W is even, and every diagonal entry is
divisible by4. The latter is an actual input property, not a generic property
of every even lattice's two-torsion form: the lattice <-2> is a hostile
example with a half-integral value and is rejected by this constructor.

For binary c the restriction therefore has values in Z/2Z:

    q(c) = c W c^t /4 mod2
         = sum_i c_i (W_ii/4)
           + sum_(i<j) c_i c_j (W_ij/2) mod2.

Changing an integer coefficient lift by2z changes its half-vector by zV in
N and hence changes q by an even integer. The polar form is

    P(c,d) = q(c+d)-q(c)-q(d) = c (W/2) d^t mod2.

It is alternating because W_ii/2 is even. This P is twice the restricted
discriminant bilinear form, expressed in F2; it is not the full nondegenerate
bilinear pairing on D(N).

## 2. The entire radical is singular, and the quotient has dimension12

Literal binary row reduction gives rank(P)=12 and radical dimension111.
The receipt retains all111 radical basis vectors as bitsets, with their
quadratic values. All these values are zero. On the polar radical q is
linear, since its polar correction vanishes; zero on a basis thus proves
zero on the entire radical. Consequently q descends to the nonsingular
quadratic space E/rad(P), where E=F2^123.

The chosen complement is the coordinate subspace at zero-based indices

    1,5,6,7,11,12,16,17,36,41,43,47.

These are pivot columns of P. Their images in E/rad(P) are linearly
independent: a linear combination in the radical would give a dependence
among those columns. Since there are rank(P) of them, they identify the
whole quotient. The restricted12-by12 polar matrix is independently checked
to have full rank. Thus the choice of complement is only a coordinatization;
any other complement gives the same descended form and the same counts.
No assertion that this basis change is a native automorphism is involved.

The radical here does not make the full discriminant pairing degenerate.
Its vectors can pair nontrivially with higher-order elements of D(N), which
has exponent64. Nor does a singular radical vector vanish in D(N).

## 3. Exact quotient count and the total formula

Enumerating all2^12=4096 quotient coordinate vectors gives

    q=0: 2080;       q=1: 2016;       Gauss sum: 64.

For a nonsingular2m-dimensional quadratic form over F2, the sign of
2^-m times its Gauss sum is (-1)^Arf. One direct derivation chooses a
symplectic basis: each plane contributes the sum

    sum_(a,b in F2) (-1)^(a q(e)+b q(f)+ab)
      = 2 (-1)^(q(e)q(f)),

and the plane sums multiply. Here m=6 and the sum is+64, so the Arf invariant
is0. The exact enumerated zero count also equals2^11+2^5, independently
checking the expected quadratic-form formula.

Each quotient element has precisely2^111 lifts and q is constant on each
fiber. Therefore

    # {c:q(c)=0} = 2080*2^111 = 2^122+2^116.

Removing the unique zero element gives the displayed nonzero count. OverF2
each nonzero order-two class is the unique nonzero generator of its
order-two subgroup, so this also counts the distinct isotropic subgroups of
order2. It does not classify their embeddings up to lattice isometry or
native geometric automorphism.

## 4. Scope, controls, and the unchanged geometric debt

The reusable pure-Python kernel uses integer bit-row elimination, independently
of the Sage arithmetic used to produce the input. It reconstructs W from
R and V, and R from the old B and U, before evaluating the form. It handles
the alternative case where q is nonzero on the polar radical: translation by
a radical vector with q=1 pairs zeros and ones, so exactly2^(n-1) elements
are zeros. It never pretends that a quadratic quotient descends in that case.
An explicit quotient-dimension budget rejects a large exhaustive quotient
scan rather than silently expanding the search.

Tests include a hyperbolic plane, an anisotropic plane, zero and nonzero
radical restrictions, a radical multiplier, all64 quadratic polynomials in
three binary variables checked against complete enumeration, every polar
identity for those small forms, malformed/nonintegral inputs, the budget
guard, and the pinned actual reconstruction. Six tests pass in the audited
Python environment. The initial independent Sage probe gave the same rank,
radical restriction and2080/2016 counts before this separate implementation.

The earlier bounded short-vector portfolio remains exactly as before:
15129 signed lifts,5539 distinct isotropic classes,190 classes with an
explicit witness of norm at most12. This new complete isotropy count neither
adds short witnesses nor proves that any remaining coset lacks one. In
particular, no8-saturation theorem, NS equality, new algebraic cycle, native
symmetry quotient, or exhaustive2^123 vector enumeration follows.

The useful successor is to exploit this small nonsingular quotient while
retaining the111-dimensional radical fibers and their integral norm data.
Collapsing those fibers for a shortest-vector search would lose precisely
the information that isotropy alone does not determine. Any geometric
symmetry reduction still requires a proof that the proposed native group
preserves the actual generated lattice.

Reproduction from the repository's current environment:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/theory305_quadratic_quotient.py

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory305_quadratic_quotient.py

Campaign integration, recurrent lanes and all authoritative atlas/grammar
changes belong to the main agent. This packet is one exact mathematical
family, not4096 independent training examples.
