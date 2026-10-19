# The unpermuted octic orbit has zero old-projector image

This is an advisory consequence of the already proved residue formula and the
actual inherited projector, for root admission after independent review. All
vanishing and containment assertions below are in H^4(X,Q). They do not assert
that the projector cycle vanishes in CH^2(X)_Q; residue support cannot decide
that Chow-theoretic statement.

Let S be the actual degree128 surface on the signed Fermat octic, and L_S its
primitive diagonal-orbit lattice. The established source-normalized residue is

    Q_S = -2048 sqrt(2) (x0^4-x1^4)(x3^4-x4^4)x2 x5
                         (x2^4 x5^4-2x0^2 x1^2 x3^2 x4^2).

In every one of its eight nonzero characters alpha, the third and fourth
zero-indexed entries alpha3,alpha4 are unequal modulo8: they are5,1 or1,5,
or7,3 or3,7. The actual old rational projector retains a character precisely
when

    (alpha3,alpha4,alpha2,alpha5)
       belongs to { n*(-1,-1,2,2) mod8 : n=1,3,5,7 }.

This is the literal ANN test in the independently reviewed Theory436 marked
permutation code. Every retained character therefore has alpha3=alpha4. None
of the eight characters of Q_S survives. This computes the projector itself;
it is stronger than merely observing that a chosen coordinate list is absent.

For a diagonal phase w, the pullback coefficient is multiplied by
zeta8^(alpha dot w), including the determinant on Omega. This is a nonzero
scalar and preserves the character support. Hence e(g_w^*[S]_prim)=0 for every
phase. Since these classes generate L_S, e(L_S)=0. The inherited projector is
an average followed by (1-rho_q^2)/2. Hyperplane-square h^2 is invariant under
these automorphisms, so e(h^2)=0 and therefore e([S])=0 as well.

If a class in L_S lay in the old regular24 projector image, e would be the
identity on that class. Since e kills it, the class would be zero. Thus this
is an exact noncontainment and zero-projection comparison, not an uncomputed
choice of original24 coefficients. In particular there is no nonzero original24
identification of an unpermuted primitive orbit class.

The coordinate permutation sigma exchanging x1 and x3 changes this receiver.
It changes the support, and its determinant changes the source residue sign;
the old/source Omega convention changes it again. The already proved identity
is e(sigma^*[S])=4A. Our independent sparse expansion reproduces its four retained
characters as a hostile receiver control. It does not transfer that identity
to S itself or erase the four complementary characters of sigma^*[S].

`unpermuted_projector_witness_v1.py` expands the literal polynomial using exact
integer sparse arithmetic, applies the ANN test, and executes all32768 canonical
phase exponent cases, retaining four changed examples. It verifies no character
lies in the old24 frame and that the permuted control keeps precisely the four
previously recorded characters. The output and its exact source dependencies are
in `unpermuted-projector-witness-v1.json`.

This resolves the narrow unpermuted S projection facet. It says nothing about
saturating the rank36 residual lattice, its full original-marking comparison,
all Hodge classes, integral Chow descent, or a new native atlas constructor.
