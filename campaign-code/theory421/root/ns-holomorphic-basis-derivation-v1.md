# Holomorphic forms on the actual NS radical quotient

Work over characteristic zero with the retained cube root zeta, on the smooth
projective E: p^3-s^3=2. The differential omega=ds/(3p^2) is its nowhere-zero
regular differential, including at p=0 by using dp/(3s^2). Let a=s^3+1,
F_j=zeta^j p^2-s^2, u_j=s^4 F_j/a and t_j^2=u_j, with the already retained
t0*t1*t2=-2s^6/a. The actual C25 is E(t0,t1,r), r^2=a; its field and144-label
identification are completed Theory420 inputs.

Put k_j=zeta^j, I_j=[1:k_j:0], and let B_j be the three finite a=0 points
where p=-k_j*s. Then

    div(F_j)=B_j+I_j-2 sum_(ell!=j) I_ell,
    div(u_j)=4 sum_(s=0) P-sum_(ell!=j) B_ell-3 sum_(ell!=j) I_ell.

These are exact divisors. The three s=0 points are simple for s, all nine
a=0 points are simple for a, and the expansion at infinity is
p=k_ell*s*(1+2/s^3)^(1/3). Thus p-k_j*s has order2 at I_j and pole1 at
the other two infinity points. In particular, omission of infinity changes
the answer. The quadratic quotients with radicals t_j, r, and
v_j=r*t_j/s^2 (so v_j^2=F_j) have respectively8,12,4 branch points over E.
Their nontrivial H1 dimensions are8,12,4 by the faithful cyclic-character
Euler characteristic formula, and their holomorphic dimensions are4,6,2.
Here the involution character is real, so complex conjugation exchanges
its two Hodge halves. This applies the source's rank/Hodge-projection
mechanism only; no general CM-supply or Hodge conjecture conclusion is used.

Define

    f_j=s^2*(p+k_j*s)/a,
    H_j=(1, p-k_j*s, s*(p-k_j*s), p*(p-k_j*s)).

Four actual holomorphic differentials on E(t_j) are

    f_j * H_j * omega/t_j.

At s=0, f_j has order2, cancelling the order2 zero of t_j. At B_j,
the zero of p+k_j*s cancels that of a. At the other six a=0 points,
f_j has pole1, t_j has pole1 in the ramified cover uniformizer, and
pullback omega has zero1; the total order is zero. At I_j all factors
are regular. At each other infinity, f_j is a unit and omega/t_j has
zero4 on the quadratic cover, while H_j has poles at most4 after pullback.
There are no other possible poles. The four polynomials H_j are linearly
independent (degree below the cubic equation of E), giving the full
four-dimensional character space.

Six holomorphic forms on E(r) are

    (1,s,p,s^2,sp,p^2)*omega/r.

They are regular at all finite branch points. At each infinity omega/r
has zero4 on the ramified cover, and the displayed degree-two monomials
have poles at most4. Independence and dimension give a basis. A generic
cubic would produce a pole, providing a direct hostile control.

Two forms on E(v_j) are

    (1,p-k_j*s)*omega/v_j.

At the three finite zeros of F_j and at I_j, ramification cancels the
denominator. At the other infinity points, omega/v_j has zero1 and the
second factor has at most a simple pole. They are independent and exhaust
the two-dimensional character space.

Pull these forms back to C25 and add omega. Their characters, in the basis
(t0,t1,r), are respectively1,2,3;4;5,6,7; and0. Distinct characters are
independent, so this is an explicit basis of25 holomorphic differentials:

    1 + 3*4 + 6 + 3*2 = 25.

The first13 forms (invariant and t_j) are the pullback from C13; the first
five in the t0 subfield give C5. All25 pull back to precisely the h-even
forms of C49 because C49->C25 is the actual retained double cover. The
remaining h-odd space has dimension24 and is not constructed here.

For each deck character chi the projector (1/8) sum_g chi(g)g* acts on
these actual differential representatives. These are genuine holomorphic
Hodge inputs, rather than an arbitrary positive form on a rational vector
space. They still do not give the98-cycle period matrix, the integral
comparison with the compact cellular basis, or the original Work2/K3,
18/84/134 and octic markings. Denominator8 does not remove integral gluing.
The full Prym addition kernel and projective factor equations remain open.
