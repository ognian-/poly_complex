# Actual finite orbit: normal state, failed H1, all logarithmic L2 powers

The changed input is integral-history/state-bridge-proof-v1.md and its exact
finite-orbit-normal-face-state-receipt-v1.json. The source-first question and
actual read-only source/atlas queries are frozen in
orbit-step-logdomain-source-first-v1.json before this derivation. Root supplied
the watched reopening; the integral lane supplies the finite orbit, normalization
and state lift. This is a new domain qualification, not a replay of that lift.

Use its actual scalar rho_g=3/4+27gJ on the marked324 open faces, where J is1
on the three I012 faces with v0=v1=v2=2, v3 arbitrary. Every face has mass1/324;
rho_g has trace1, lower bound3/4, maximum111/4 and jump27. The mean has values
7/4 and3/4. The inherited actual J sends these densities to T4 almost everywhere.
Probability normalization retains the stated compact period tuple
(189/4,81/4,81/4,81/4), not the integral cochain unit-period tuple. No new
face-function-to-cochain readout is defined here.

Inside every cube with center c, radial exit-face choice is determined by the
largest |x_j-c_j|, including its sign. A constant function on every open face
therefore pulls back to a bounded function constant on finitely many polyhedral
regions. All discontinuities lie on cube boundary planes x_j=k/3 or bisectors
x_j-c_j=plus-or-minus(x_k-c_k). Remove their null intersections and centers.
There are at most12 grid planes and972 addressed bisector planes. On T4 modulo
period1 these reduce to exactly48 distinct planes:12 grid and36 diagonal
planes. The exact partition receipt enumerates the actual81 centers, six pairs,
two signs and all period constants; no unproved infinite partition is used.

For a torus translation h with |h|<=1/12, if the value changes, the segment
from x to x+h crosses one of those48 planes. A grid plane's distance-|h|
neighborhood has Haar volume<=2|h|. A diagonal plane x_j+/-x_k=b modulo1
has such neighborhood volume<=2sqrt2|h|<4|h|: the character x_j+/-x_k modulo1
is Haar uniform and its Euclidean gradient has length sqrt2. Taking the union
and bounding the squared jump by27² gives the explicit translation bound

    ||rho_g(.+h)-rho_g||_2² <= 48*4*27² |h| =139968 |h|.

The invariant mean satisfies the same bound, with its jump at most1. Outside
this small ball use the finite L2 norm. Consequently, for every0<s<1/2,

    integral_{|h|<1/12} ||rho(.+h)-rho||_2² / |h|^(4+2s) dh
      <=139968 area(S3) (1/12)^(1-2s)/(1-2s) <infinity.

Here rho denotes the ambient radial density, not the face function before J.
This is its periodic fractional H^s seminorm. For completeness its Fourier
comparison follows directly by Tonelli: each Fourier mode contributes the
integral of |exp(2pi i n.h)-1|²/|h|^(4+2s). Splitting at |h|=1/|n| and using
the bounds min(4,4pi²|n|²|h|²) gives an upper constant times |n|^(2s).
For the lower bound integrate |h|<=1/(4|n|), where the squared sine is bounded
below by a positive constant times |n.h|²; the angular integral of that square
is a positive multiple of |n|². Its radial integral is a positive constant
times |n|^(2s). Finitely many small modes are absorbed by the L2 norm. This
proves membership in H^s, equivalently Dom A^(s/2), for the actual flat A.
The same equivalence holds for a fixed positive constant K by ellipticity.

The literal Psi has growth<=C(1+log(1+lambda)). For every finite m>0 and every
s>0, elementary scalar growth gives

    Psi(lambda)^(2m) <= C_{s,m}(1+lambda)^s.

Choose any fixed0<s<1/2. Every one of these27 distinct scalar orbit states and
their mean is therefore in Dom Psi(A)^m for every finite m>0. This supplies
actual L2 logarithmic generator powers despite the matched-seam H1 failure.
In particular it supplies the scalar L2 Gamma form domain at m=1/2. It does
not establish an entropy jump-energy identity, convergence through native
approximants, an ambient/radial semigroup intertwiner or a weakstar sector.

There is an actual endpoint hostile inside cube c=(5/6,5/6,5/6,1/6). Write
xi=x-c, take xi0=xi3=-r, a/3<r<2a/3, |xi1|,|xi2|<a/12, a=1/6.
This open three-dimensional patch separates the selected bottom normal3 exit
face from an unselected normal0 exit face. Its values are111/4 and3/4.
For translations in an open cone around the normal (e0-e3)/sqrt2 and sufficiently
small length, a smaller interior patch sweeps a slab of volume at least a
positive constant times |h|. Thus the squared translation difference is bounded
below by a positive constant times27²|h| on a positive-solid-angle set of h.
The preceding seminorm integral then diverges at s=1/2, and for all larger s.
This proves the specific state fails H^(1/2), hence H1. Translating the patch
gives the same conclusion for every orbit atom. The mean also has a nonzero
jump between axis families; it is not smoothed by averaging this orbit.

For the full-B state sigma tensor rho_g, the L2 conclusion holds precisely when
the declared B density sigma lies in L2(B); in particular it holds for sigma=1
and every bounded/finite-dimensional ancillary density. The normal L1 state
lift in the integral packet permits arbitrary normal sigma, which need not be
in L2, so no L2-power assertion is made for an arbitrary unbounded sigma.
All spatial deck translations preserve these norms/domains and the B reference.
The original81 sheet, original Fermat law, prescribed forcing, complete
initialized history and a generic positive cochain functor remain pending.
