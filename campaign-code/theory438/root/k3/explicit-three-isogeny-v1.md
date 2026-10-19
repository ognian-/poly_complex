# Exact three-isogeny and identification of the distinguished kernel

This supplements the explicit donor-cover calculation. Put D=a²−1 and
choose s=sqrt(−3)=zeta3−zeta3². The plus donor Weierstrass equation is

    E+: y²=x³+9x²−24x/D+16/D².

Its point P=(0,4/D) has exact order3. Define

    f(x)=x−48/(D x)+64/(D² x²),
    g(x)=1+48/(D x²)−128/(D² x³)=f'(x).

Direct substitution proves that (f(x),y g(x)) lies on

    E': Y²=X³+9X²+216X/D+(1728a²−2160)/D².

This is the normalized Vélu map: the x coordinate is
x+x(R+P)+x(R−P), as follows directly from the chord law; both kernel
points have x=0. Its rational function f has degree3, its only poles
above infinity are O,P,−P, and it preserves dx/y. It extends to a
degree3 isogeny of the smooth elliptic curves.

The minus quartic, with x_quartic=2+1/Z, gives the Weierstrass model

    E-: y_-²=x_-³+9x_-²+(24a²/D)x_-+16a⁴/D².

The actual isomorphism E'→E- and the resulting isogeny beta are

    x_- = −(X+12)/3,  y_- = Y/(3s),
    beta(x,y) = (−(f(x)+12)/3, y g(x)/(3s)).

They satisfy beta^*(dx_-/y_-) = −s dx/y. No j-only identification is used.

This also identifies beta with the previously constructed Jacobian
correspondence alpha=p_-* tau_* p_+^*. In the genus2 coordinates, write
eta_±=dx_quartic/y_quartic. Then

    p_+^*eta_+=(z−1)dz/W, p_-^*eta_-=(z+1)dz/W,
    kappa^*(dz/W)=−z dz/W, kappa^*(z dz/W)=−dz/W.

The trace identity p_+^*p_+*=1+kappa^* gives

    p_+^* alpha^*eta_-
      =(1+kappa^*) tau^*((z+1)dz/W)
      =(zeta3²−zeta3)(z−1)dz/W=−s p_+^*eta_+.

The quartic-to-Weierstrass changes negate both differentials, so this is
exactly beta's differential. Homomorphisms of complex elliptic curves are
determined by their derivative: a zero derivative forces a homomorphism
to be constant, hence zero. Thus alpha=beta and ker(alpha)=<P>, for all
permitted a, including CM values. This does not identify the separate
proposed abelian gluing with A_a or its integral Hodge marking.

The first exploratory Sage invocation required a kernel polynomial because
point-order computation over a general function field is unavailable. Its
codomain/j computation agreed, but rational_maps invoked an unavailable
Singular binary. The certificate below avoids both limitations by directly
checking these rational functions and differential identities in SymPy.
No success of that failed rational_maps invocation is claimed.
