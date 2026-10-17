# Integral projective descent is a norm lattice of index eight

Candidate proof for independent review. This concerns the actual smooth octic
fourfold and its homogeneous Milnor cover, with integral **cohomology**. It
does not identify the original24/Pham marking or compute the integral Smith
form of parameter monodromy. The rational comparison from Theory424 and the
signed target norms from Theory427 are inputs, with their variances retained.

## The actual spaces and their finite-dimensional cochains

Let X={F=0} in P5 be a smooth member of the native degree8 family, let
U=P5 minus X, and let M={F=1} in C6. Scalar multiplication by eighth roots
of unity acts freely on M, and the map q:M→U is its degree8 quotient. The
origin is the only critical point of the homogeneous polynomial: a nonzero
critical point would project to a singular point of X, by Euler's identity.
The homogeneous Milnor fiber has the homotopy type of a bouquet of
five-spheres. Thus its integral cohomology is Z in degree0 and a free group
A=H5(M,Z) in degree5, with no other positive degrees.

The complement is affine: it is the standard affine open D_+(F) in Proj of
the homogeneous polynomial ring. It is smooth of complex dimension5. The
affine Morse bound gives a CW model of real dimension at most5. The precise
source is Milne's separately pinned group-cohomology chapter for the algebra
below, and Milnor, *Morse Theory*, Theorem7.2 for the affine dimension bound.
The latter follows from a proper strictly plurisubharmonic Morse function:
its negative Hessian subspace has real dimension at most the complex
dimension, because the Levi form is positive. Morse attachment consequently
uses only handles of index at most5.

Lift this CW model through q. Its cellular cochain modules C0,...,C5 are
coinduced C8 modules: each base cell has a full orbit of lifts. They are
Tate-acyclic. The augmented cochain complex is an exact six-step sequence

    0 → Z → C0 → C1 → C2 → C3 → C4 → C5 → A → 0.

These are the cochains of the actual cover, not an abstract tensor selected
by a character count. This avoids identifying an augmentation tensor with
its dual. Infinite sets of cells cause no issue: for a finite group the
cochain product is still coinduced, and the same acyclicity applies.

## The exact defect of integral invariant descent

Tate dimension shifting through those six acyclic modules gives

    TateH0(C8,A) = TateH6(C8,Z) = Z/8.

By definition TateH0 is A^(C8)/N A, where N=sum_g g acts on cohomology. Thus
the integral norm lattice has index8 inside the invariant lattice. This
statement uses the positive cohomological shift; Theory427's homological
augmentation sequence had the opposite shift. Cyclic periodicity makes the
even-degree answer agree, without supplying a basis identification.

There is also a geometric identification of this norm lattice. Since the
lifted CW model stops in degree5, every top cochain is closed. Invariant top
cochains are exactly norms of top cochains, cell by cell. Their classes in A
are therefore exactly N A. It follows that

    image(q*:H5(U,Z)→A) = N A.

The pullback is injective here. In the integral Cartan–Leray spectral sequence
E2^(p,q)=H^p(C8,H^q(M,Z)), only rows q=0 and5 occur. For total degree5, the
only other possible term is H5(C8,Z), which is zero. There are no incoming
differentials to E^(0,5), and the only outgoing one is d6 to H6(C8,Z)=Z/8.
Because U has CW dimension at most5, that target must be killed. Hence the
edge sequence is

    0 → H5(U,Z) --q*--> A^(C8) --d6--> Z/8 → 0,

and its kernel is exactly the norm image just identified geometrically.
This also independently checks the index from Tate shifting.

## Gysin and naturality in the actual smooth family

The integral Gysin sequence for the smooth complex divisor X in P5 contains

    H5(P5,Z)=0 → H5(U,Z) → H4(X,Z) --i_*--> H6(P5,Z).

Define primitive integral cohomology here as ker(i_*); this specifies its
integral meaning rather than choosing a rational complement to h². The
sequence gives an actual natural isomorphism

    H4_prim(X,Z)(-1) ≅ H5(U,Z) ≅ N H5(M,Z).

Together with the preceding calculation, the full invariant Milnor lattice
contains this integral primitive lattice with cyclic quotient Z/8. On the
declared smooth octic family their common rank is14707. The twist records
the Gysin Hodge grading; it changes no underlying abelian group. Geometric
pullback, trace and Gysin commute with parameter transport, so this is a
comparison of integral local systems, not unrelated fiberwise isomorphisms.

The distinction is useful: dividing the norm by8 constructs a rational
projector, while the *unnormalized* norm image is the actual integral
projective descent lattice. One must not simply replace H4_prim by all
invariant Milnor cohomology in a Smith-form calculation.

## Controls and the next exact marking question

For any degree d smooth hypersurface in P^(n+1) with n even, the same argument
has a Milnor fiber of odd complex dimension n+1 and gives a cyclic defect
Z/d. Changing to odd n changes the parity: the total-degree base term is
nonzero, so the asserted injective edge sequence no longer follows. This
is a real guard, not a cosmetic sign. The standard odd-dimensional lens
cover S5→L5(d) is a simple top-degree control: pullback multiplies the
orientation class by d, agreeing with the norm and the cyclic quotient.

The companion tests cyclic augmentation **dual** tensors at changed degrees
and tensor arities, with literal norm matrices and saturated invariant
lattices. These finite checks validate the algebraic parity mechanism; the
actual fourfold statement rests on the geometric cochain/Gysin argument.
No finite toy tensor is presented as an original24/Pham basis.

The remaining task is to express this actual norm-image lattice and its
cycle-class and parameter-monodromy maps in the retained geometric/Pham
marking, including the selected projector and original24 coordinates. The
rank300 signed target lifts do not by themselves perform that comparison.
The earlier nonliftable mod2 target vector remains outside the reduction of
the integral target, and the graph's Smith factors(2,2,8) are not asserted
to be fourfold Smith factors. This integral descent result narrows those
questions without closing them.

The group-cohomology, Morse and Gysin mechanisms are established mathematics.
Novelty, if any, must lie in later explicit receiver constructions or bounds;
this application is not advertised as a new general theorem.
