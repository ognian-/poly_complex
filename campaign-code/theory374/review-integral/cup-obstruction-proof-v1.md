This is a fresh independent proof of the scoped map obstruction. It does not
identify a Laurent-module basis or Yoneda representative.

Let X be the actual connected native grid-three cubical three-skeleton of the
marked four-torus, with no native four-cells. Attaching the omitted four-cells
recovers the full marked torus T. The inherited marking identifies
pi1(X)=Z^4 with the coordinate loops of T; the inclusion i:X -> T induces that
identity. In particular H1(X;Z)=Z^4 and the universal coefficient theorem gives
H^1(X;Z)=Hom(Z^4,Z). Let e_0,...,e_3 in H^1(T;Z) be the integral coordinate
generators and set alpha_j=i^*e_j. These form the marked basis of H^1(X;Z).

The actual CW dimension of X is three, so its cellular cochain group in degree
four is zero. Thus H^4(X;Z)=0 and

    alpha_0 cup alpha_1 cup alpha_2 cup alpha_3 = 0.

Suppose a continuous f:T -> X induced the identity on the marked pi1. The
description of H^1 as homomorphisms on abelianized pi1 implies
f^*alpha_j=e_j for every j. Naturality of the integral cup product would give

    0 = f^*(alpha_0 cup alpha_1 cup alpha_2 cup alpha_3)
      = e_0 cup e_1 cup e_2 cup e_3.

The last class evaluates to +1 on the coordinate-oriented fundamental class
of T=(S^1)^4 (or -1 after reversing orientation), by the integral product
orientation and Kunneth pairing. It is therefore nonzero. This contradiction
proves there is no such f.

The guards are the original native CW dimension three, the actual integral
H^1 coordinate marking, the prescribed identity on pi1 and cup-product
naturality. This proof does not need a trivial pi1 action on higher homotopy
groups. It supplies an alternate proof of the stated map nonexistence only.
The separate signed Laurent calculation identifies the native primitive
all81ones Ext^4 class and retains its lift-choice independence, module action,
deck exponents, based whiskers and orientation; the cup argument does not
replace those calculations or identify their coordinates. No complete
Postnikov tower, arbitrary prescribed endomorphism, native higher filler,
original force/state/history map or broader parent closure follows.
