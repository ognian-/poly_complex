# Initial execution of the explicit quotient-side involution

This is a bounded initial pass on the new explicit-bridge question, independent
of the frozen K3 integral-lattice packet. It does not identify a Kummer target.
Work over C with a≠0,±1, on the actual minimal K3 model

    Q_a: y²=x³−r⁴(r−1)²(r−a²)².

The rational transformation

    iota(r,x,y)=(a²/r, a⁴x/r⁴, −a⁶y/r⁶)

has order2. Substitution multiplies the defining equation by a¹²/r¹², and the
Jacobian calculation gives iota*(dr∧dx/y)=dr∧dx/y. Thus it is symplectic on its
coordinate domain. It extends to an automorphism of the smooth minimal K3,
since a birational map between smooth minimal K3 surfaces is an isomorphism.

The only fixed base values are r=±a. They avoid the singular fibre positions
0,1,a²,infinity precisely under the stated parameter guard. On either fixed
smooth fibre, iota acts as (x,y)→(x,−y). It fixes the zero section and the three
finite points y=0. Their equations are

    r=a:  x³=a⁶(a−1)⁴,
    r=−a: x³=a⁶(a+1)⁴.

Each cubic has nonzero discriminant −27 times the square of its right side.
There are therefore exactly8 fixed points. This is an actual symplectic
involution on Q_a, not merely an analogy from its double-cover presentation.
The standard Nikulin resolution described in the already pinned Piroddi §4.2
has eight A1 exceptional configurations.

The invariant functions

    u=r+a²/r,  X=x/r²,  v=(r−a²/r)y/r³

satisfy exactly

    v²=(u²−4a²)(X³−(u−1−a²)²).

This equation is irreducible over C(u): its right side has odd degree3 in X
and is not a square in C(u)(X). The quotient map is generically of degree2:
r satisfies r²−ur+a²=0, and after choosing r we recover
x=Xr² and y=vr³/(r−a²/r). These formulas work on a dense open subset.
The transformation is nontrivial and fixes all three displayed invariants,
so they generate the invariant function field.

`check_involution_v1.py` verifies the full symbolic rational identities,
weighted coefficient factors, two-form multiplier, cubic discriminants and
recovery formulas. Its output is `symbolic-receipt-v1.json`. The fixed-point
count also uses the zero section on each complete smooth elliptic fibre;
it is not inferred solely from affine elimination.

The resulting resolved K3 is now an explicit candidate for the bridge target.
What remains is to compute its actual integral transcendental lattice and
prove or disprove the Kummer identification, then identify the abelian carrier,
marked donor curves, and field descent. A symplectic involution alone does not
prove it is the particular Shioda–Inose structure furnished by Morrison.
No Kummer identification, explicit abelian equations, or Shioda–Inose marking
is promoted by this initial pass. Unlike the frozen rank-four lattice theorem,
these involution identities require no nonisogeny assumption and remain valid
on the smooth rank-jump fibres.
