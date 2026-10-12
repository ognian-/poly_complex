# Actual full G_Q3 descent with a retained coset lift

Candidate for independent reconstruction. Use the actual E:y²=x³−x, the
Theory384 proof of its Lubin–Tate group for pi=−3, and its retained CM Ainf
model. Write G=G_Q3, H=G_Q3(i), O=Z3[i]. Work over C=C3 with the actual
continuous G action. The period equation and geometric comparison are inputs;
no numerical construction of a Galois element or Witt period is claimed.

For any retained O-basis P of T3(E), define a_g by gP=a_gP. If sigma_g is the
action of g on O, the actual Tate action on coordinates is a_g sigma_g, and

    a_gh=a_g sigma_g(a_h),             a_h=chi(h) for h in H.

This follows from the actual geometric CM action [i](x,y)=(-x,iy), whose
conjugate under the other coset is [-i]. It is a normalizer representation,
not an arbitrary matrix satisfying a Frobenius equation. By the Weil pairing,
its determinant is the actual cyclotomic character chi_cyc. Thus

    Norm(a_g)=chi_cyc(g) for g in H,
    Norm(a_tau)=-chi_cyc(tau) for tau outside H.

In particular a_(tau²)=Norm(a_tau). An involutive coefficient conjugation
must not be mistaken for an involutive Galois lift.

There exists a lift tau outside H with chi_cyc(tau)=1: the unramified
quadratic K and the totally ramified cyclotomic extension Q3(mu_(3^infty))
are disjoint, and an automorphism of their compositum extends to Q3bar.
Retain such a lift, without declaring its order finite. Then

    chi(tau²)=-1,        rho_T(tau)²=-Id.

This determines its square on the actual Tate module, not its square in G.
Let r be the unique root r²=−2 in Z3 with r=1 mod3, and a0=r+i.
Norm(a0)=−1. The norm-one quotient a0/a_tau can be written bar(b)/b
by Hilbert90. The solution b can be chosen in O^times: divide by an
appropriate power of3, fixed by conjugation, to make its valuation zero.
Replacing P by bP makes a_tau=a0. This leaves chi on H unchanged. The
retained tau and basis therefore give explicit coset data

    a_h=chi(h),            a_(h tau)=chi(h)(r+i).

Conjugation compatibility chi(tau h tau^-1)=bar(chi(h)) follows from the
actual representation, and chi(tau²)=−1 supplies the missing square relation.
The finite checker reconstructs r modulo3^n, n=1,...,12, checks the determinant,
the square−Id and the full semilinear cocycle/dual laws on varied unit inputs.
It rejects replacing the lift by plain conjugation or using the Tate character
in place of its cohomological inverse.

For completeness, H1 is the Z3-dual of T3. In trace coordinates
f_c(v)=Tr(cv), the action is

    g(f_c)=f_(a_g^-1 sigma_g(c)).

Indeed g^-1v=sigma_g^-1(a_g^-1v) and invariance of trace gives the displayed
formula. In the Theory384 period parameter lambda=bar(c), set
h_g=bar(a_g)^-1. Then g sends v_lambda to v_(h_g sigma_g(lambda)), and
h_gh=h_g sigma_g(h_h). This handles both cosets with the same formula.

Keep t with phi²(t)=−tilde_xi*t and v_lambda=(lambda/t,phi(lambda)/phi(t)).
For every g in G set u_g=g(t)/t. All original principal Nygaard ideals are
G-stable because g(xi_h)/xi_h is a unit; their actual principal intersection
is consequently stable. The Theory384 argument therefore proves u_g is an
Ainf unit for the whole G, not only H. Define

    G_g=diag(u_g h_g, phi(u_g h_g)) composed with g.

The coefficient action already conjugates i in the other coset. An extra
unjustified basis swap would double that conjugation. Since phi commutes with
g and phi²(h_g)=h_g, the same direct calculation gives F G_g=G_g F.
The displayed cocycles give G_gG_h=G_gh, and its action on every v_lambda is
the actual cohomological normalizer action. These vectors span after the
faithful W(Cflat) extension, so this is the actual geometric integral descent.
Continuity is inherited from that geometric comparison. It is not deduced
merely by dividing continuous functions by a non-Ainf-unit period.

The Nygaard submodule xi^r Ae1+xi^(r−1)Ae2 is preserved for every r. If
f_r=tilde_xi^(-r)F denotes the retained divided map, the target trivialization
changes by q_g=g(tilde_xi)/tilde_xi, and

    f_r G_g=q_g^r G_g f_r.

This is a map to the transported target, not an invariant divided map in a
fixed trivialization. The normalized tau fixes the cyclotomic tower, hence
q_tau=1; arbitrary g retains the factor. No new filtered exactness assertion,
solid tensor comparison, original CM11 H1 map, or global Hodge cycle follows.
The actual whole-G descent facet advances; numerical period realization and
the target comparisons remain distinct pending obligations.
