# Theory294: native comparison cells, Hilbert folds and relative lifting

Baseline: `096b55280bbcbda2765acd6cb04b03d8f07b446e`. This is an advisory
circulation/spectral packet; the main integrator owns atlas adjudication.
`automatic_promotions = 0`. The exact receiver is
`apoly/theory294_circulation.py`; executable checks and analytical arguments
below have distinct authority. No external source is needed for the finite
linear-algebra proofs. Theory293's scoped circulation construction and its
geometric-realization guard are inherited, not strengthened by terminology.

## 1. A native finite Hilbert chain complex, not a directed loop

For n=4 or5, take vertices0,...,n−1 and forward edges

    (0,1), (1,n−1), (0,2), (2,3), ..., (n−2,n−1).

For n=5 these are the two directed Tamari routes of lengths2 and3 pinned in
Theory293. Every edge increases the vertex label, so this graph has NO
nonconstant directed loop. The signed cellular1-cycle

    z = (1,1,−1,...,−1)^T

is the first forward history minus the second, not a directed trajectory.
With d1(v→w)=w−v, d1z=0. The graph is an undirected n-cycle, so its integral
cycle group is exactly Zz; one coordinate of z is1, making z primitive.

The native receiver starts with this geometric graph and may actually attach
a CW disk along the first path followed by the reverse of the second. Its
cellular differential is d2=z. Separately, the addressed presentation may
declare the disk as a generating comparison between those parallel forward
histories. Attaching a topological disk does not, on its own, construct a
directed homotopy. As in Theory293, conservatively retain only the old edge
paths and constants at new interior points for the path-generated circulation.
Reachability of old vertices is unchanged. A formal proposal to add a disk
does not change d2 in the native executor. A supplied native tag is an input
assumption, not verification of an external geometric producer.

Equip the cellular bases with the explicitly chosen Euclidean inner products.
For C2→C1→C0 put

    L1 = d1* d1 + d2 d2*.

For every vector x, <L1x,x>=||d1x||²+||d2*x||². Thus kerL1 equals
kerd1∩kerd2*. Every cycle decomposes orthogonally as an actual boundary plus
an element of this kernel: subtract its orthogonal projection to imd2,
which is still a cycle because d1d2=0. Consequently harmonic dimension is
the real first Betti number of THIS finite chain complex. This elementary
proof does not infer integral homology or a native chain from an observer.

The square L1 spectra, with multiplicity, are

| receiver | spectrum |
| --- | --- |
| graph only / merely formal disk | 0,2,2,4 |
| actual primitive disk | 2,2,4,4 |

The pentagon spectra are 0, (5−sqrt5)/2 twice, (5+sqrt5)/2 twice before
the disk; the actual disk replaces the single0 by5. Indeed the unfilled
operator is d1*d1, z is its kernel, and the added rank-one zz* acts on z
by ||z||²=n while vanishing on z-perp. Exact characteristic-polynomial
checks independently verify these statements. L2=[n] after the primitive
attachment. H1(Z) changes Z→0 and H2(Z) remains0.

These spectra depend on metric and basis normalization. They are neither an
intrinsic metric of a stream nor a test of algebraicity, Chow admissibility,
an analytic comparison, or any of the other receivers' native obligations.

## 2. Coefficient and directed-operator hostile controls

Attach instead a disk by degree m around the same undirected boundary:
d2=mz. Integral H1 is Z/m and H2=0; z has an integral filler exactly when
m=1. This is a legitimate cellular attachment but is NOT an ordinary
directed comparison u⇒v when m>1. Over R the harmonic first space vanishes
for every nonzero m. At m=2, the rational chain (1/2)disk fills z, while
2a=1 has no integral solution. Over F2 the m=2 complex has Betti numbers
(1,1,1), versus (1,0,0) for m=1.

The stronger spectral separator allows the chosen C2 metric to vary. Give
the integral2-cell basis squared norm m², keeping C0 andC1 orthonormal.
Then d2*=z*/m, hence d2d2*=zz* and d2*d2=[n]. The m=1 andm=2 examples have
identical real Hodge operators in every degree, even though their integral
H1 groups differ. In an orthonormal2-cell basis this is simply the real
isometry which forgets the integral lattice. No fixed-metric claim of
isospectrality is being made.

Direction supplies a different operator if one chooses the outgoing graph
Laplacian. For a single edge it is [[1,−1],[0,0]], which is nonnormal.
Its symmetric part has determinant−1/4 and is not positive semidefinite.
The cellular Hodge0-Laplacian is instead [[1,−1],[−1,1]]. Our selfadjoint
fold theorem rejects the outgoing operator, rather than transferring its
eigenvalue statements to heat/Hodge theory. Edge orientations in d1 are
incidence signs; reversing one conjugates the edge Hodge operator by the
appropriate diagonal sign matrix and does not erase directed-history data.

## 3. Every native path lifts; a specified comparison still does not

For each polygon make two copies of its vertices and edges. Map both sheets
to the same quotient polygon, and add actual vertical edges in BOTH
directions between corresponding vertices. Thus every vertex fibre is
strongly connected. Every quotient edge has a native lift in each sheet,
so every addressed quotient word lifts from every starting representative,
by Theory293's exact local edge criterion. This conclusion is all-length,
not obtained by testing finitely many words.

Give the quotient its disk alpha, but the source only the sheet0 disk
alpha:0. The cell map is surjective: alpha:0 maps to alpha. Now prescribe
both native boundary histories in sheet1. Their difference is z1. Every
native cellular2-chain in the source has boundary az0, never z1, because
the two vectors have disjoint horizontal-edge support. Whiskering a native
2-cell by any vertical or horizontal paths adds the same1-chain to both
boundaries and cannot repair this obstruction. Hence NO native directed
2-pasting of the available cells has this prescribed boundary, despite
path lifting, strongly connected vertical fibres and a native preimage of
every quotient2-cell. The obstruction persists even after allowing arbitrary
rational signed cellular2-chains, a strictly weaker requirement.

The checker solves the necessary simultaneous equations

    d2 c = prescribed_boundary,    p2 c = prescribed_quotient_cell.

For the wrong-sheet request, the coefficient matrix has rank1 and its
augmentation rank2. This exact certificate rules out rational, integral
and directed-pasting fillers. A positive rational solve would NOT prove
either of the latter two. The service reports direct registered native
generators separately from rational chain feasibility.

Actually attaching and declaring alpha:1 supplies a native comparison with
exactly the missing boundary. Both registered sheet-boundary fibres are
then inhabited. The graph, its vertical transport and its path lifting
are unchanged. This repairs those TWO specified fibres, not the infinitely
many possible histories containing vertical loops.

### A sufficient relative2-cell fibre condition

Fix a finite quotient2-pasting diagram and an already chosen, compatible
native lift of its entire1-skeleton. For each oriented face, form the fibre
of actual native directed comparisons over that face with EXACTLY its
chosen upper and lower lifted histories. If every such relative fibre is
inhabited, choose one witness per face and paste them along their equal
shared histories. Horizontal/vertical composition in the native free
2-category then constructs a lift of the prescribed diagram. Proof is
induction on the given pasting expression. No inverses, transport cells or
endpoint identifications are silently added. This is a sufficient local
condition; a different decomposition might fill the total outer boundary
even when a face fibre for the chosen decomposition is empty.

`registered_relative_fibres` exactly checks this condition for the two
registered polygon-boundary requests, retaining native generator witnesses.
It is deliberately NOT a universal test of relative2-fullness. A stronger
global theorem can be stated with explicit hypotheses: endpointwise path
lifting; native kernel comparisons between every ordered pair of parallel
histories with equal quotient image; and inhabited relative fibres for
every quotient generating2-cell and every pair of parallel boundary lifts.
These suffice to lift every finite quotient2-pasting with prescribed outer
boundary lifts. For vertical composition choose an intermediate path lift;
for horizontal composition choose an intermediate vertex and endpointwise
path lifts; use kernel comparisons to align the supplied outer histories
with the constructed ones. Induction proves the claim. Our repaired finite
example has NOT been checked against these global hypotheses, and the
missing kernel comparisons explain why mere fibre connectivity is weaker.

## 4. Exact spectral fold criterion and its two different leakage tests

Let J:Q→H be an isometric inclusion into a finite real Hilbert space, P=JJ*,
and L=L*. Write A=J*LJ and B=(I−P)LJ. A proposed quotient generator Lq
has exact intertwining

    exp(−tL) J = J exp(−tLq)   for all t >= 0

if and only if A=Lq and B=0. Necessity follows by differentiating at t=0;
sufficiency follows from LJ=JLq and the matrix exponential power series.
Selfadjointness also makes the orthogonal complement invariant. Compression
alone does not suffice. In fact

    J*L²J − A² = B*B.

Therefore even the weaker compressed equality J*exp(−tL)J=exp(−tA) for all
t is equivalent to B=0: differentiate twice and use positive definiteness.
This gives an exact second-moment hostile test, not an eigenvalue heuristic.

For a Hilbert chain complex with isometric inclusions Jk in every degree,
put qk=J(k−1)* dk Jk and FIRST check that these qk form a chain complex.
One must not assume compression preserves d²=0. At degree k define

    R− = (I−P(k−1)) dk Jk,
    R+ = (I−P(k+1)) d(k+1)* Jk.

Direct expansion gives

    Jk* Lk Jk − Lq,k = R−*R− + R+*R+.

Thus compressed Hodge equality holds exactly when BOTH differential leakage
terms vanish. It still need not imply spectral intertwining at this degree:
with d=[1,1], J0=1, J1=(1,0)^T and no C2, both R terms vanish at degree1,
but L1=[[1,1],[1,1]] has B=(0,1)^T. Coarse Hodge generator[1] is not an
invariant spectral restriction. At ALL degrees simultaneous vanishing of
the two R terms does make the differentials and adjoints intertwine, hence
all Hodge operators intertwine. The executable receipt deliberately keeps
these degreewise and global claims separate.

### Exact spectral preservation can still forget a native filling

Fold the square by interchanging its two branches. J0 has columns
e0,(e1+e2)/sqrt2,e3; J1 averages corresponding branch edges. The quotient
degree2 space is0. The normalized quotient is a weighted Hilbert line, NOT
automatically the ordinary unweighted incidence matrix of a three-vertex
graph. Before and after the actual square disk all leakage terms vanish,
and the visible Hodge1-operator is exactly

    [[3,−1],[−1,3]], with spectrum{2,4}.

The signed boundary z is orthogonal to the visible subspace. Its source
eigenvalue changes0→4 when the native disk is attached, yet the ENTIRE
coarse heat evolution remains identical. Exact spectral intertwining
preserves the retained modes, not completeness of observation or native
filling data. The other discarded eigenmode has eigenvalue2. This is a
concrete fold obstruction stronger than merely comparing two equal scalar
profiles: an actual reducing subcomplex misses the changed native cell.

## 5. A new guarded fold receiver: exact memory, not scalar compression

The actual directed V graph0→1←2 has edge Hodge operator L=[[2,1],[1,2]].
Retain its first edge mode. Here A=C=2 and off-diagonal coupling B=1, so
the naive coarse heat exp(−2t) is wrong: the exact visible heat is
exp(−2t)cosh(t), seeing both eigenvalues1 and3.

For a selfadjoint block operator [[A,B*],[B,C]], eliminate the hidden block
from L−zI, on the domain where C−zI and the Schur complement are invertible:

    J*(L−zI)^−1 J = [A−zI − B*(C−zI)^−1 B]^−1.

Multiplication of block triangular matrices proves this formula and
det(L−zI)=det(C−zI)det(A−zI−B*(C−zI)^−1B). In the V example the effective
scalar is2−z−1/(2−z) and the visible resolvent is
(2−z)/((1−z)(3−z)). The initial Schur domain excludes z=2; rational
continuation is a distinct operation, not an inverse of C−zI there.

Equivalently, for heat evolution x'=−Ax−B*y, y'=−Bx−Cy, direct integration
of y gives

    x'(t) = −A x(t) − B*exp(−tC)y(0)
            + integral_0^t B*exp(−(t−s)C)B x(s) ds.

For zero hidden initial data the V graph memory kernel is exp(−2t). This
is an exact finite memory receiver which preserves the coupled visible
dynamics lost by Markovian compression. It is not yet a topological fold
invariant and cannot recover all discarded modes: for diag(1,3), B=0 and
the visible resolvent is only1/(1−z), completely hiding eigenvalue3. To
retain a full characteristic determinant one must also supply the hidden
determinant factor; the visible memory alone does not determine it.

## 6. Actual cover-local histories and common refinement

On the geometric square graph give each incident edge length1 and take
open vertex stars of radius2/3. For the fixed route0→1→3, parametrized
uniformly on[0,1], their pullbacks are [0,1/3), (1/6,5/6), (2/3,1].
Two actual subordinate subdivisions are

    (0,1/4,3/4,1),    (0,1/5,4/5,1).

Every closed fragment lies in its stated open star. Their sorted union
(0,1/5,1/4,3/4,4/5,1) refines both, and the checker records each fragment's
parent interval in both decompositions. Restrictions retain the exact
same addressed path; concatenation reconstructs it up to the declared
subdivision equivalence. In general a path's compact parameter interval
and the Lebesgue subdivision argument give such finite local fragments;
the union of two finite cut sets gives a common refinement. This does not
construct a categorical cosheaf, directed disk homotopies, associahedral
grafting or an enriched atlas.

## Validation, non-claims and successor

The local test suite checks exact spectra, primitive/torsion controls,
native-versus-formal admission, comparison incidence/image hostility,
wrong-sheet rational rank certificates, both leakage terms, failure of
degreewise compression to imply intertwining,27 symmetric integer fold
controls, nonnormal/inexact/nonisometric rejection, exact memory identities
and actual open-star refinements. The written proofs handle the general
finite statements; finite tests are not presented as their proof.

Run with the pinned Python receiver (the wrapper's working directory must
be `/`):

    PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest discover -s /home/ogi-agent/github/poly_complex/tests -p test_theory294_circulation.py -v

All integral/geometric Work2, Hodge-cycle, Mellin and analytic obligations
remain in their own receivers. In particular the main lane's native
secondary Work2 filler may illustrate why actual higher producers matter,
but it is not identified with a disk in this finite CW model. No corpus
paper has been ingested through this sublane. No Lean kernel is claimed.

The strongest successor is a typed non-Markovian quotient constructor
with exact operator/metric provenance, coupled-mode observability guards
and admitted relative2-cell fibres tracked alongside it. It must retain
the hidden determinant/lattice when those are required. Universal relative
fullness and global native provenance remain open obligations, not a
finite-service verdict.
