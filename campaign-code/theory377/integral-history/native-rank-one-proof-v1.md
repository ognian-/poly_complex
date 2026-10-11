# Addressed singular native maps, higher action and deck carry

Advisory receiver-local proof, Theory377. Baseline33ead6a; original X3 is the
three-skeleton of the 3-by-3-by-3-by-3 cubical torus, with cell counts
81,324,486,324. The eight prospective written searches and all22 exact-source
resolutions preceded this constructor. No atlas promotion is made here.

## Rank-one construction on the actual cells

Use grid units1/3. A lifted oriented cell is [a;I], a in Z4, with increasing
axis list I. Its boundary is the alternating sum of the two faces in each
axis. Fix v,w in Z4 and put A=v w^T. Construct a lifted path q_v:R->R4 as
follows. At every integer z set q_v(z)=zv. On [z,z+1], traverse |v_j|
unit coordinate edges in axis j, with the sign of v_j, for j=0,1,2,3.
Choose fixed linear parametrizations of these pieces. If v=0 take the
constant path. Then q_v(z+t)=zv+q_v(t) and q_v(t+3)=q_v(t)+3v.
It induces a continuous map g_v from the three-edge circle to the original
one-skeleton of X3. Set

    F_v,w(x)=g_v(w dot x mod1),       x in T4.

The formula uses physical coordinates for x and g_v; equivalently use the
lift q_v(w dot a) in grid coordinates. It is well defined and continuous.
A source k-cell maps into the target one-skeleton, hence F is cellular;
vertices map to vertices and edges map to addressed edge paths. It restricts
to a native map X3->X3 and extends to the whole unpunctured T4. The marked
fundamental-group map is exactly A.

For every integral rank-one A, choose a primitive generator v of the
saturation of its column image; each column is an integer multiple of v,
giving integer w. Thus the family covers every rank at most one matrix,
including A=0. The factorization and path order are retained choices.

The full integral chain map is:

    F0[a;empty]=[v(w dot a);empty],
    F1[a;i]=P_v(w dot a,w dot a+w_i),
    Fk=0 for k>=2.

Here P_v(z,z+n) is the oriented concatenation of the written unit paths;
negative n reverses the path, including its order. The target edge addresses
retain integer positions, then reduce modulo3 with the quotient as deck
exponent. The finite matrices in native-rank-one-addressed-matrices-v1.json
are the actual81/324/486/324 receiver matrices for v=(1,1,1,1), w=e0.
All columns, including zero columns and the81 source four-cells, are listed.

The chain identity in degree1 is the endpoint identity for P. In degree2,
the four terms telescope because every path runs on the same parametrized
q_v line: P(z,z+r)+P(z+r,z+r+s)=P(z,z+r+s), for all signed r,s. This also
proves F1 d2=0 when paths backtrack. Degrees3 and4 vanish termwise. This is
an all-integer proof; the exact tests of4860 chain columns are controls.
An independent proof is functoriality of the actual cellular factorization
through the three-edge circle.

## Explicit comparison with the selected radial singular map

Take A with first column (1,1,1,1), all other columns zero, k=(1,-1,0,0)
and c=(1/6,0,0,0). These are exactly admissible data in the inherited
prescribed-matrix construction. Write h(t)=(t+1/6,t,t,t), and let q(t) be
the physical staircase traversing four edges per interval [a/3,(a+1)/3].
In the lift, 0<=q0(t)-q1(t)<=1/3. For 0<=s<1,

    y_s(t)=(1-s)h(t)+s q(t)
    0<y_s,0(t)-y_s,1(t)<1/3.

Every grid puncture, including any lift, has coordinate difference in
(1/3)Z. Thus y_s misses every puncture for s<1. At s=1, q lies in X1 and
also misses every puncture. Applying the inherited cube-center radial
retraction r gives the actual continuous homotopy

    H_s(x)=r(y_s(x0)),   H0=f_A, H1=F.

The two endpoint functions and the homotopy are periodic in x0. The chosen
basepoint track is ((1-s)/6,0,0,0), fixed by r since the other coordinates
are zero. Reverse it if using the convention of a whisker from the target
basepoint to f_A(0). Changing that convention changes the recorded lift,
not the pi1 matrix. The exact725 rational controls illustrate this proof;
puncture avoidance is established by the strict interval argument.

For a general rank-one A, the inherited translated radial map also factors
through the same character circle. Its resulting loop and g_v represent
the same element v of pi1(X3)=Z4, hence are based homotopic after the chosen
whisker. This is an existence comparison with a retained loop homotopy;
only the diagonal example above has the explicit displayed homotopy.

## Higher and extension comparison

Since the actual F factors through S1, F_* on every pi_j, j>=2, is zero.
In particular the full infinite Laurent pi3 module maps to zero; this is
stronger information than a zero ordinary H3 matrix. It applies to the
chosen map, not to every map with the same pi1 matrix. Adding a3-sphere
in the image of a3-cell may alter higher data without changing pi1.

Let Lambda=Z[t0^±1,...,t3^±1]. A source deck translation by3n changes the
image lift by3An, giving the semilinear rule t^n -> t^(An). For the retained
four-extension class k in H4(Z4;pi3(X3)), pullback along A factors through
Z4 -> Z -> Z4. Restrict the coefficient module along these homomorphisms.
The group Z has the length-one free resolution

    0 -> Z[z^±1] --(z-1)--> Z[z^±1] -> Z ->0.

Therefore H4(Z;M)=0 for every restricted module M, and A^*k=0. This is
coefficient restriction and group-cohomology pullback. It does not assert
flatness of Lambda under A, or ordinary tensor exactness. The zero map on
pi3 sends the source k-class to zero as well, so the first Postnikov
naturality square agrees. Native geometric and cellular realizations were
constructed before drawing this extension consequence.

On integral cohomology, H1 pullback is A^T and every positive degree>=2
pullback is zero. Any two H1 images are multiples of w, whose exterior
square vanishes. This verifies cup naturality through degree3 while showing
exactly why no faithful H2/H3, full84-period or inverse comparison follows.

## Carry-aware state and its limitation

For a in {0,1,2}4 and n in Z4, write the actual lifted vertex as a+3n.
Composition of grid displacements uses

    (a,n)*(b,m)=(a+b mod3, n+m+floor((a+b)/3)).

For any integral A, its vertex adapter is

    Phi_A(a,n)=(Aa mod3, An+floor(Aa/3)).

Integer division yields the exact cocycle square, including negative
entries. In the rank-one family this is the vertex/deck part of the
constructed native cellular map. Dropping floor(Aa/3) fails whenever Aa
crosses a chosen fundamental-domain seam. It cannot be removed on the
ground that the finite residues compose correctly.

For A=ones*e0, two actual vertices (0,0,0,0) and (0,1,0,0) have the same
image. Retaining (a1,a2,a3) and the corresponding integer deck coordinates
repairs injectivity at the lifted vertex level. To reverse a transition,
retain its signed axis and the full path history as well. This is a precise
state requirement, not a newly asserted original EML/Fold/recorder functor.
The broader object, operation, full-tail and machine bindings remain open.

The local rank-one addressed comparison is proposed for admission. Rank2/3
addressed maps, all homotopy-class classifications, native original
EML/Fold operations, faithful period transport, full prism matrices for the
radial homotopy, and general five/seven fillers remain under their existing
registered residuals. No duplicate residual per proved statement is needed.
