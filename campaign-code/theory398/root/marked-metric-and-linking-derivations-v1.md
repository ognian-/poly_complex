# Theory398: marked flux rigidity and an integral linking retract

These claims concern the actual fixed Work2 marking and the actual preceding
quotient. They preserve the original 85 columns. No whole benchmark or parent
is closed. The finite matrix identities are independently replayable; the
smooth statement below has its own stated analytic receiver hypotheses.

## Flux energy and a strict scalar-geometric obstruction

Let B be the first 81 columns of the literal 324-by-85 mark matrix, and let
R=diag((1+(j mod 3)/5)^2). Thus R is the dual chain metric, not the Work2
cochain metric H=R^-1. Let N omit boundary column 80 and retain all four
ambient torus columns. The previous exact constrained energy is z^t K z,
K=(N^t R N)^-1. Split z=(q,a), with 80 independent puncture fluxes q and four
ambient periods a. Minimizing over a gives

    K_flux=K_qq-K_qa K_aa^-1 K_aq=(B_0^t R B_0)^-1.

The exact current check performs this Schur calculation, rather than fixing
a=0. Restoring the omitted sum-zero flux gives capacitance L=B^t R B. This
is a connected weighted graph Laplacian on 81 vertices, with 324 unordered
negative entries and **2916 unordered zero entries** off the diagonal. Every
literal row of B has one +1 and one -1; these are the oriented dual edges of
the original periodic four-cube complex.

Here is a precise geometric receiver for which this matrix is impossible.
Let M be the connected compact four-torus minus the 81 marked points. Choose
a smooth Riemannian metric on M extending smoothly to the compact torus and
exactly Euclidean in disjoint coordinate balls around the points. Choose a
positive smooth scalar density rho on M, equal to c_i r^alpha_i in these
balls, with c_i>0 and alpha_i>2. Use the full finite-energy trace domain,
obtained by completing smooth functions constant near each point for the
conductivity energy integral rho^-1 |du|^2. No additional internal interface,
disconnection, nonlocal penalty, or artificial domain condition is imposed.
For the original minimal flux-form cutoff regime one may restrict further to
alpha_i>=4; the argument already applies for alpha_i>2.

The point values are continuous traces in this energy space modulo constants.
Radial Cauchy--Schwarz uses integral_0^epsilon r^(alpha_i-3) dr<infinity;
angular Poincare plus finite energy makes the trace independent of direction.
Ordinary Poincare on the compact region between the balls supplies global
coercivity modulo constants. Thus the direct Hilbert-space minimization with
specified point values has a unique minimizer modulo the constant mode.
The maximum principle, or truncation in its variational proof, gives
0<=u_i<=1 for the harmonic function with value one at point i and zero at
the other points. The strong interior maximum principle gives u_i>0 away
from the points.

At another point j, spherical averaging in its Euclidean radial ball obeys
(r^(3-alpha_j) ubar_i')'=0. Its zero trace therefore gives
ubar_i(r)=b_ij r^(alpha_j-2). The coefficient b_ij is strictly positive:
u_i is positive on any fixed interior sphere, and averaging there is
positive. The flux with outward normal from the punctured domain is

    C_ji=-vol(S^3) c_j^-1 (alpha_j-2) b_ij < 0.

Integration by parts identifies C with the symmetric Dirichlet-to-Neumann
matrix of the minimized energy; constants give row sums zero. The dual
flux minimization for closed three-forms with energy integral rho |eta|^2,
allowing all four ambient periods to vary, is q^t C_red^-1 q. Indeed its
Euler equation gives *eta=rho^-1 du (with a consistent global flux sign),
and the integration-by-parts pairing is the puncture flux/potential pairing.
Consequently equality with the complete original marked Work2 energy would
force C=L, contradicting L's 2916 zero couplings.

This excludes this explicit smooth scalar weighted receiver. It does not
exclude a singular network limit, changed marks, a vector-valued/nonlocal
operator, an internal barrier, a different constrained domain, or a more
general density/metric asymptotic not covered by the proof. It supplies no
quantitative approximation theorem. The next useful construction is a
controlled network approximation or an explicitly changed domain, preserving
which analytic guard changed.

## Positivity is already rigid on all original boundary marks

Suppose P is a 324-by-324 matrix in the literal oriented three-cell basis,
P_ij>=0, P1=1, and PB=B. No projection, metric, or chain-map hypothesis is
needed. Write b_i for row i of B. The 324 rows are distinct and all satisfy
||b_i||^2=2. For every i,

    sum_j P_ij ||b_j-b_i||^2
      = 2+2-2 <sum_j P_ij b_j,b_i> = 0.

Every summand is nonnegative, so P_ij>0 forces b_j=b_i and hence j=i.
Therefore P=I. In particular a nontrivial normalized positive conditional
update cannot retain all 81 boundary columns, hence cannot retain all 85
marks. This is a statement about the specified coordinate-positive operator,
not an assertion that every abstract positive operator has that basis.

For comparison, weighted averaging of any block is a positive unital
R-selfadjoint projection with entries R_jj/sum_block R_kk. Three changed
literal two-cell blocks are computed. All lose a boundary mark. More
generally, a positive unital R-selfadjoint projection preserving the whole
integral coordinate lattice must be identity: each integer stochastic row
has exactly one 1; selfadjointness forces a reverse edge, and idempotence
excludes a nontrivial two-cycle. These proofs retain separately the choices
of metric, positivity, normalization, integrality and marking.

## A retained choice removes the quotient's denominator

The previous one-factor quotient has four integral coordinates and boundary
b. Its coarse circle inclusions I0,I1 were already integral. The previous
homotopy chose f=(3,0,0,-3), producing a rational complement. Instead retain
**f=(1,0,0,0)** and e=b f. Then

    T0=[I0,e],  det T0=-1;    T1=[I1,f],  det T1=1.

Both are unimodular. The first three rows of T_k^-1 define integral p_k,
and h=f times the last row of T0^-1 defines an integral homotopy. The exact
identities are pI=1, b I1=I0 B, p0 b=B p1, b h=1-I0 p0, and
h b=1-I1 p1, with the SDR side identities.

The four-factor Koszul tensor construction retains the same coarse
inclusions. Every matrix of the resulting retraction and homotopy is
integral. In the three-skeleton E=d4 H3 has rank 175. Order the degree-four
basis using T1 in every factor. The 175 words in {0,1,2,*}^4 containing a *
give top columns t_w and cycles z_w=d4 t_w. Exact multiplication constructs
an integral coordinate map c with cZ=1 and Zc=E. The entire truncated
complex retracts over Z onto the original three-skeleton plus 175 free
degree-three generators, retaining all 85 original mark columns exactly.

The old projector is not overwritten. Applying the new retraction to its
images of Z gives an exact bridge: its lower 175-by-175 block is identity,
while its upper block records a rational addition of original coarse cycles.
Thus the old complement and the new integral complement are distinct
retained choices. Inverting two in the old coordinates is not a theorem
that the original quotient admits no integral splitting.

## Ordered geometric linking spheres and cup scope

On the actual real period-three torus, assign word coordinate a=0,1,2 to
p_a=a+1/2 and *=3 to p_*=1/4. These are precisely the 256 marked punctures
used in Theory397. A word with a star lies in the old cube whose corresponding
star entries have index zero. In each such cube join every new point to the
old center by a straight segment. The directions have entries 0 or -1/4,
with distinct nonempty supports, so their interiors are disjoint and meet
only at the old center. Small disjoint balls and thin tubes around these
segments give a retained star of tethers, avoiding the original cube faces.
Orient every small new sphere by the boundary orientation from
(dx0,dx1,dx2,dx3).

The punctured four-ball with k points retracts relative to its outer boundary
onto that boundary with k-1 attached linking spheres, after retaining these
tethers. Applying this in every old cube identifies (V,X), relative to the
literal original skeleton X, with (X wedge 175 S^3,X). The old cube boundary
represents the sum of all its puncture spheres, rather than just the former
center sphere. Assign the explicit integral cycle z_w to the corresponding
new small sphere, with the chosen positive orientation. Together with the
identity on X this is a cellular chain comparison of the retained CW models;
its inverse and homotopy are the displayed integral maps. Tethers and CW
collapse are part of the data, not a canonical construction.

The augmentation square-zero extension used previously can now be formed
over Z with this integral splitting. Its cohomology ring has the expected
extra top classes: positive-degree classes times a new degree-three class
vanish, and the unit acts as identity. This is a declared changed DGA. A
strict singular-cochain map for the original fine Serre diagonal, a specified
A-infinity comparison, and an original geometric metric pullback remain
separate obligations; the earlier fine-cup obstruction is not removed.
