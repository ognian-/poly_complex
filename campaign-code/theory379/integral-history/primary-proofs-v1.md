# Theory379 integral, higher, phase, and retained-history constructions

These are advisory receiver-local results. Source proximity does not promote them.
Every full parent and unproved residual remains pending. The six prospective
questions and their actual reviewed search outputs were frozen before choosing
these constructors. Q and Z coefficients are distinguished throughout.

## I1. Executable exterior module covers and higher relations

The source 2609.37610, main.tex lines339–350,449–491, explains sign-sensitive
exterior syzygies and the square-ideal augmentation required by its PBW lift.
We implement a different, independently justified finite adapter over
E=Lambda_Q(x_0,...,x_(n-1)), n<=3. The source general Schreyer correctness theorem,
which refers to an external proof, is not imported.

For an actual E-linear map F:E^r→E^s, expand every basis image x_I e_j as
x_I F(e_j), in increasing variable order. Products with repeated variables are
zero; the sign counts inversions. Compute the full Q-linear kernel K. It is an
E-submodule. Form JK=sum_i x_i K, where J=(x_0,...,x_(n-1)) is the augmentation
ideal. Select actual kernel vectors whose classes form a basis of K/JK, retaining
the ambient coordinates and signs. They generate K: if M is their E-span, then
K=M+JK implies K/M=J(K/M), and J^(n+1)=0 forces K/M=0. Their number is minimal,
since any module generating family must span K/JK. This proves each new free
cover, not just a vector-space basis. Repeating gives an exact finite segment of
a free resolution. Input F itself need not be a minimal presentation. We do not
claim a graded-minimal resolution if the supplied columns are inhomogeneous.

The public CLI exterior_resolution_v1.py accepts a dense exact rational
presentation, one to three steps, and bounded dimensions. Every next expanded
matrix G is checked by FG=0 and rank(G)=dim_Q ker(F); thus the returned segment
is exact at every intermediate term. Unknown fields, Boolean variables, floating
coefficients and oversized input reject. The two-variable augmentation
presentation [x,y] gives free ranks 1,2,3,4,5 through three new kernel covers. The
changed presentation [x+y,xy] gives 1,2,2,1. That example deliberately includes a
redundant initial column; new covers are minimal over the local algebra.

This is a new separately callable source adapter. It is not a PBW Groebner
basis, an integral saturation result, a full infinite resolution, or a native
Source composition port. Over Z the nilpotent-ideal generation argument alone
does not replace Q-linear nullspace and quotient computations. Replacing Q by a
field of characteristic two changes the signs and is not an admitted input.

## I2. Initialized reversible stopped tag transitions

Source 2609.10592v2 gives, for alphabet size m, deletion v and productions P,

    c(w)=m^len(w)+sum_i w_i m^i,
    F(c(w))=floor(c(w)/m^v)+m^(len(w)-v)(c(P(w_0))-1).

Its marker retains leading zero letters and length. The term is used only on
nonhalting words len(w)>=v. The source's constant-free compilation additionally
uses m^v>=4 and transport base N=c(w)>1; it permits a principal complex excursion
inside the floor primitive. We execute the exact integer formula, not enormous
floating nested exponentials or an unverified universal machine.

Put B=m^v. Initialize an actual history register h=1. At every nonhalting step
let p=c(w) mod B be the deleted v-digit prefix and set

    (c(w),h) -> (c(step(w)), B*h+p).

This is injective on every admitted finite state. To invert a reached output,
divide its history by B to recover p and the preceding history; the low digit of
p selects P. Check that the current word ends in that exact production, remove
that suffix, and prepend the recovered v-digit prefix. This recovers the unique
predecessor and verifies the forward equation. Empty production is handled
without slicing away the entire word. The marker h=1 makes an initialized run
recognizable; inverse iteration returns exactly the original state and marker.

initialized_tag_v1.py is a public bounded interpreter for arbitrary supplied
m<=8, v<=8, productions, initialized word, and up to128 steps. Its actual positive
and changed inputs run24 binary and30 ternary steps. An exhaustive changed test
checks1213 words of lengths2..6 over these alphabets. State alone has explicit
collisions, while every retained pair inverts. Invalid digits, Boolean budgets
and the source threshold failure reject. A declared budget stop does not prove
termination. The mathematical injection applies to every finite valid history;
no finite register is claimed to encode a completed infinite history.

This now supplies a deterministic initialized discrete operation/history
adapter. It does not supply the original differential-equation recorder,
continuous all-box map across floor seams, a universal machine instance,
singular forcing/observer producer, or a polynomial-fibre Fold congruence.

## I3. A larger original Work2 phase chamber

Use the original X3 with81 vertices,324 edges,486 faces and324 three-cells, its
81 balanced puncture periods and four compact periods. Consume the marked
integer sections and contraction as completed inputs. Fix compact phases
(1/9,-1/10,1/11,-1/12), a new integral J on all324 cells, and a new rational
primitive h on all486 cells, as explicitly retained in the executable receipt.
Let f_(a,b) have puncture phases a,b,-a,-b at addresses0,1,40,41 and zero elsewhere,
added to this fixed harmonic+delta(h)+J base. Then

    R(f_(a,b))=(a+b)/14

on the closed polygon

    3a<=4b, 3b<=4a,
    11a+4b<=7, 4a+11b<=7, a+b>=14/243.

Its five vertices are (7/15,7/15), (1/2,3/8), (3/8,1/2),
(2/81,8/243), (8/243,2/81). At every vertex the actual exact solver returns a
324-coordinate residual, integral J,486-coordinate primitive, and85-component
dual. Every cochain equality, period equality and primal/dual equality is checked
in rational arithmetic. Convex interpolation of those five certificates preserves
the fixed integer J and the affine f family, and bounds the infinity norm by
(a+b)/14. It applies to every real point of the polygon, not just sampled rationals.

For the lower bound suppose a competitor had radius r<(a+b)/14. The polygon
implies max(a,b)+8(a+b)/14<=1. Therefore each nonzero integer puncture correction
would have absolute residual period at least1-max(a,b)>=8(a+b)/14>8r,
contradicting its eight-face boundary norm. Every puncture correction is zero.
The sum of the two adjacent positive puncture cycles has exactly14 faces and
period a+b, forcing r>=(a+b)/14. This strict-competitor argument also covers the
closed boundary where equality occurs in the integer-sector separation.

The old square [1/4,1/3]^2 is a strict subset. At the changed point(2/5,1/5)
outside the ratio cone, the full integer-sector solver exhausts its search and
proves R=1/20, rather than the false extension3/70. The polygon is not claimed
maximal, nor are all84-phase minimizer orbits classified.

## I3b. Full-rank native power and retained attachments

The actual product of four degree-two circle maps restricts to a continuous
cellular map F:X3→X3. On the lifted unit cubical lattice its formula is

    F(a,I)=sum_(epsilon in {0,1}^I) (2a+epsilon,I).

All1215 nontrivial boundary-column checks through auxiliary degree4 hold over Z.
All1215 actual columns through degree3 and81 auxiliary degree4 columns are
retained. Deck semilinearity is t_i→t_i^2; pi1 is injective of index16. Compact
exterior actions in degrees1,2,3 are respectively2,4,8 times identity.

The universal-cover missing-four-cell module is an actual pi3 module. On the
selected generator F sends it to the sum of16 distinct auxiliary four-cubes.
Its boundary has64 nonzero oriented three-cells, so the corresponding attached
four-cell cannot extend into X3 under this specified map. No four-cells were
attached to the original receiver. This supplies full-rank higher data rather
than inferring it from a finite matrix. A rank-four even H1 map still gives no
projective Hodge carrier: H4(X3)=0 and the native four-cup remains zero.

The new injective map also changes the old affine-quarter-translation guard.
On its image2Z4, the prescribed source value1/4 on e3 factors uniquely as the
value1/4 on2e3. Extending to the whole target Z4 requires a choice1/8 or5/8 for e3.
Thus the old rank-three kernel obstruction disappears, but a retained finite-index
extension choice replaces it. All26244 coordinate carry identities on deck pairs
are checked, including the actual nonzero carries.

## I3c. Lawful integral character cochains on the full original X3

For every sign character chi:Z4→{±1}, a local cochain is represented by its values
on every original addressed cell and extended by f(a+3n,I)=chi(n)f(a,I). Use the
actual cubical differential and the ordered Alexander–Whitney product

    (f cup g)(a,I)=sum_(I=J disjoint K) (-1)^shuffle f(a,J) g(a+1_J,K).

The product of chi and psi lies in character chi*psi. The formula is associative:
both parenthesizations are the same ordered triple partition with the same
shuffle sign and successive vertex shifts. Expanding the boundary of each cube
proves the Leibniz identity; interior partition terms cancel in pairs. The
character factors are exactly those of the lifted vertex shifts, so no seam is
discarded. Truncating degrees>3 is a differential two-sided ideal and gives an
honest associative DGA on the direct sum of all16 local systems. It is not a
strictly graded-commutative DGA; the output contains an explicit original-cell
commutator, replacing the failed naive square-one degree-zero presentation.

The same actual degree-two cellular map gives integral cochain maps
F*:C*(X3;chi)→C*(X3;1) for all16 characters. Every basis chain-map identity and
all applicable differential-square identities are checked, and all full matrices
are retained. Therefore Cone(F*)^k=C^k_triv + C^(k+1)_chi with
d(b,a)=(db+F*a,-da), including degree-1, is an actual integral cone for each
character. No cone cohomology or derived equivalence is inferred from its Euler
characteristic. The native power is not strictly multiplicative for this cellular
AW model: the exact changed0/1-cochain counterexample is retained. A coherent
multiplicative comparison still needs an explicit homotopy or higher adapter.

## I4. A genuine next Heisenberg matching cell

Consume the completed rational simplicial free Lie object through degree2.
Its generators are x,y in degree0; R,S in degree1; A,B,C,D,T in degree2.
The degree2 faces are A=(R,R,0),B=(r,R,R),C=(S,S,0),D=(s,S,S),
T=(Z,0,0), with r=[x,[x,y]],s=[y,[x,y]],Z=[y,R]-[x,S].
Define Q=T+[A-B,y]-[C-D,x]. Direct substitution and Jacobi give

    d0 Q=0, d1 Q=0, d2 Q=Z.

Consequently W=[A,Q] is a nonzero normalized degree2 cycle: all three faces
vanish, since d2 A=0. It is nonzero because its free-Lie expansion contains
[A,T] with coefficient1, and the other summands contain no T. W has weight7.
Attach an actual degree3 free generator U with faces(W,0,0,0), and add all
necessary degeneracies of R,S,T. The source gives explicit degree3 generator
maps, all168 face-face, face-degeneracy and degeneracy-degeneracy identities.
Equality on free generators proves equality of continuous free Lie maps.
Every image is homogeneous in positive weight, hence extends continuously to
the pronilpotent completion. The interval construction uses all five monotone
labels0000,0001,0011,0111,1111; its two constant endpoints retain their U fillers.

The independent exploratory Lyndon computation finds no simultaneous face
kernel in weights4,5,6 and a six-dimensional one in weight7. Only the displayed
W and its filler are promoted as a mathematical construction; the finite kernel
census is computational. We have not proved that the remaining weight7 cycles
or all matching objects lift, nor that the complete resolution is acyclic.
H0 remains the rational Heisenberg Lie algebra. No integral BCH or original
X3 augmentation section is supplied.

## I4b. A real EML bilinear primitive and its complete graph metric

Consume the proved global-real clone recovery for f(x)=x^3+x+1 with c=1.
Subtraction, f and the constant1 give the exact finite expressions

    q6(x)=f(x+1)-f(x-1)-4=6x^2,
    q6(x+y)-q6(x)-q6(y)=12xy.

Thus the original EML operation generates a concrete scaled bilinear primitive.
Division by12 is not silently introduced; a full field-operation or transcendental
completeness assertion would need more. At characteristics2 or3 the scaled
primitive collapses, which is an explicit coefficient guard.

The actual graph G(x,y)=(x,y,12xy) retains its inverse through the first two
coordinates and has full induced metric

    [[1+144y²,144xy],[144xy,1+144x²]], det=1+144(x²+y²).

At(2,1/3) the determinant is593. Transported addition on the graph is valid via
the retained inverse, but ambient vector addition has the third-coordinate
error12(x*b+y*a). This exhibits an operation-sensitive object and metric using
an actual EML producer; neither a scalar Jacobian nor a Gamma coordinate change
alone removes the error. A probability/state/heat or Hodge-period adapter is
still an independent obligation.
