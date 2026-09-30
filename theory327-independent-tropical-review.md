# Theory327 independent tropical review

Reviewer: orthogonal geometric/corpus role, separately assigned after completing
the geometric lane. This is an advisory review. The root alone adjudicates;
`automatic_promotions=0`. Only this new review document is owned or edited by
the reviewer. No source mirror, root mathematics, atlas or runtime file changed.

## Scope, initial pins and bounded verdict

The full proof, implementation, tests and needed inherited moment theorem were
read. Initial checked SHA256 pins:

| Artifact | SHA256 |
|---|---|
|`theory327-tropical.md`|`9cb6b55a5414684c2b0f53a58db0451383a8f079c616b4a1749f518e7f221209`|
|`apoly/theory327_tropical.py`|`2741c1474237ce1004e957fda3a639ba2ba7093faf6f1146023fa5e1059485d2`|
|`apoly/test_theory327_tropical.py`|`a3dac6a7ac1bd33f9a1322b963829099190abddba6f09c06783094f45347223e`|
|`theory326-tropical.md`|`1c862486dccbb9b93da6af2e53f81f88c0d015eaaa88b6591f7cc08f35e1ac4e`|
|`apoly/theory326_tropical.py`|`540a9c14d825b29d69bfb93df7bf7811d102ecbd1820bb43575b7ee72b1006a3`|

No counterexample to the stated receiver-local mathematics was found.
The terminating rational enumeration, bounded executed certificates, marked
isogeny class and analytic theta-limit argument have distinct authority and
are consistent. The genus6 result is correctly a local-initial/adjunction
consistency residual, not an unconstructed global semistable genus theorem.
Several publication/type precisions were reported to the root before this
review was written; they are recorded below, not silently patched here.

## 1. Complete moments, rational synthesis and actual minimality

The necessary inherited premise is precisely Theory326's endpoint theorem
for `1<=p<=m`, a specified finite Q-offset space, and vertices in its tensor
space or one affine translate (`theory326-tropical.md`, lines14–49). The
review does not replay its historical campaign or elevate its general source
geometric theorem.

The proposed unbounded enumeration is mathematically valid: all coordinates
of a finite allowed certificate are rational in the declared finite basis,
so one finite height contains all its vertices, lengths and directions.
For each direction, basis elements of `Lambda^(p-1)U` span every possible
incident coefficient. Exact finite Gaussian elimination then finds a solution
with all introduced vertices included as rows. Cancellation at Steiner
vertices is therefore checked, not presumed. No efficiency bound follows.

The executable implements a finite candidate pool, not this unrestricted
enumerator. Its `bounded-pool-miss` explicitly retains
`universal_nonfillability=False` (`theory327_tropical.py`, lines54–98).
The code's literal mode interfaces do not expose arbitrary unguarded real
offsets. The fixed example's basis `{1,sqrt(2),sqrt(3)}` is Q-independent;
there is no numerical rational-relation oracle.

For the first chain, both nonzero offset directions occur in the coefficient
`e1 wedge e2`, so `D_x beta=0`. Its two nonzero offset rows contain the rank2
identity minor, hence x cannot be a rank1 tensor `s tensor u`. A single
nonzero segment with exactly the required endpoint boundary would have to
join those same endpoints, contradicting that rank. The executed two-segment
certificate therefore proves minimality2. It does not prove minimality of
the combined four-segment result.

I independently reconstructed the returned certificates using exact Fraction
arithmetic without importing the root's solver, direction or wedge helpers.
For every segment I checked `end-start=s tensor u`, computed `u wedge beta=0`
with separately written exterior signs, and accumulated every endpoint
coefficient. The first2 and combined4 segment boundaries equal the requested
literal chains exactly. The higher-moment hostile's mixed difference has
coefficient `(1 wedge sqrt(2)) tensor(e1 wedge e2 wedge e3 wedge e4)`;
its sign and nonzero second grade are correct.

## 2. Degrees, periods and the complete marked class

An independent Sage reconstruction used its own quadratic field Q(sqrt(2))
and matrices, without importing the root's Q(sqrt(2)) arithmetic or isogeny
pilot. It returned

    M Pi - Pi M = 0,
    complex/tropical cover degrees = 9,3,
    all nine lifted endpoint residuals = (0,0),
    sum(endpoint_period tensor primitive_tangent)
       = [[5,-4],[-4,5]].

The period-label calculation is independent of the root's flux/inverse-period
calculation. The sheet quotient is `Z²/MZ²`, identified by coordinate sum
modulo3 because both columns of M have sum3 and determinant-3. This gives
exactly `j'=j+k1+k2 mod3`. The displayed endpoint-period vectors are
integral, and the adjugate vectors are primitive for all three old tangents.
The real torus has lattice index3; the complex torus has the same matrix
acting on both marked lattice summands and hence index9. Neither degree
may replace the other.

Balancing cancels the vertex terms in the displacement tensor, so the direct
period-label tensor is exactly the complete homology matrix. Independently,
pulling back the principal alternating Chern form gives
`S=M^T M=[[5,4],[4,5]]`. Poincare duality with the theta identity class as
orientation calibration gives its complementary-index adjugate
`adj(S)=[[5,-4],[-4,5]]`. Thus the negative off-diagonal entries are necessary,
not convention-free rank data. The root's code and written formula agree.

## 3. Analytic theta limit and the algebraic-recipe boundary

The standard premises were inspected in the cited primary sources:
[Milne, Abelian Varieties v2.00](https://www.jmilne.org/math/CourseNotes/AV.pdf),
ChapterI, Theorems2.8–2.9 and Section6, and
[DLMF21.2](https://dlmf.nist.gov/21.2),
[DLMF21.3](https://dlmf.nist.gov/21.3), current version1.2.8.
These justify polarizable complex tori, their algebraic homomorphisms,
projectivity, theta-series definition/convergence and quasi-periodicity.
Algebraicity of an analytic theta divisor on a projective complex variety
also uses the standard Chow/GAGA premise. Those are not finite Python or
newly formalized conclusions of this campaign.

Since `Im(i s Pi)=Re(s)Pi` is positive definite, the stated analytic family
is valid for Re(s)>0. At the first tropical vertex the u,v quadratic formula
excludes every lattice index except0,e1,e2. At the other vertex the affine
index reflection n -> (1,1)-n gives the three other indices and minimum-t.
Translations of the two corresponding unit triangles triangulate the whole
index lattice. Each is a lower supporting triangle by the proved minimum
inequalities. Consequently their dual graph has precisely the stated two
vertex orbits and three edges, with no missing extra corner component.

The large-s argument does not misuse ordinary compact convergence in the
period matrix. Positive definiteness supplies a separate uniform quadratic
lower bound for q_n on each compact y-set. After subtracting the minimum,
the large-index tail has a uniformly summable Gaussian majorant; polynomial
Fourier derivative factors remain dominated. The finitely many nonminimum
indices have a positive gap on an off-wall compact set. This gives uniform
zero exclusion there for all real phases.

On an edge, select opposite phases for its two leading terms and one complex
normal coordinate with nonzero derivative. At a vertex the chosen three
phases give a nonsingular point of `1+U+V=0`. In a bounded complex displacement
chart, the normalized tails converge with derivatives, so the one-variable
implicit-function/Rouche argument supplies nearby actual zeros. Their y
displacements are of order1/s and tend to zero. Compactness of the fixed
marked tropical torus gives the asserted analytic Hausdorff limit.

The stated Puiseux obstruction is correctly scoped to the displayed recipe:
with q=exp(-2pi s), the Fourier coefficients have exponents1 and2+sqrt(2).
Multiplication by any finite base-change degree cannot make both integral
(or rational). Individual projective fibres and divisors are algebraic, but
this does not produce an algebraic one-parameter Puiseux family, a log model,
or a global semistable degeneration. The irrational analytic ray is not
being silently promoted to one.

## 4. Newton normalization, local genus and arithmetic genus

The first raw Newton triangle is `(0,0),(1,2),(2,1)`, with area3/2,
three primitive boundary edges and one interior point(1,1). Its projective
cubic is `XY(X+Y)+Z³=0`. The independent Sage derivative ideal has radical
supported only at the affine cone origin. Directly, Z derivative forces Z=0,
and the two remaining derivatives have no nonzero common projective solution
in characteristic0. Hence this compactification is smooth of genus1.

The second raw triangle is instead `(1,2),(2,1),(3,3)`, with interior point
`(2,2)`. Its initial Laurent polynomial is

    XY² + X²Y + X³Y³.

Multiplying by `(X³Y³)^-1` and inverting the torus coordinates gives the
same normalized `1+XY²+X²Y` equation. Period/sheet shifts add harmless
Laurent monomial translations. Thus all six normalized local initial
compactifications have genus1; the normalization convention should be stated
when naming the interior point or one shared equation.

The graph is connected and has `9-6+1=4` first Betti number. The algebraic
divisor has self-intersection18 (equivalently degree9 pullback of a principal
theta divisor of square2), so adjunction gives arithmetic genus10 without
assuming smoothness or connectedness of every complex divisor. The identity
`4+6=10` is a correct local-initial/adjunction consistency test and a fold
residual6. It is not by itself a construction of a semistable model or proof
that these six local pieces glue into one particular smooth degeneration.
The root already expressly withholds that stronger inference.

## 5. Reported precisions, execution and conclusion

The following were sent to the root before any review-file edit:

1. State the Laurent-monomial normalization and inversion for the shared
   Newton equation/interior-point convention. No genus or class changes.
2. Explicitly inherit `1<=p<=m` in the general synthesis statement.
3. Name Chow/GAGA when analytic-divisor algebraicity is treated as a standard
   premise, and Milne2.9 when identifying the torus map as algebraic.
4. A malformed JSON mode `[]` or `{}` currently raises TypeError at dictionary
   lookup, rather than the native ValueError. An exact string check would make
   strict rejection uniform. Neither malformed input constructs mathematics.

Independently executed
`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python apoly/test_theory327_tropical.py -v`:
all7 tests passed (0.045s). Separate certificate reconstruction passed for
the2- and4-segment outputs; separate Sage period/degree/marked-class and cubic
checks agreed. An initial Sage command had a compound-statement syntax error;
the successful reconstruction above is the evidence, not that failed invocation.

Advisory verdict: accepted at the stated receiver-local mathematical scope,
with the reported publication/interface precisions pending root disposition.
No root code, proof, evidence or source file was modified by this review.

## Final amendment acceptance

The root applied the requested p-range, explicit raw/normalized Newton
distinction, named Chow/GAGA premise with a primary Serre citation, and exact
string mode rejection with malformed-list/dictionary hostiles. I inspected
those changes and independently reran the amended7-test suite: all passed
(0.052s). The mathematical outputs remain unchanged. Milne2.9 was also
directly verified in this review as the standard algebraic-homomorphism premise.
The primary Serre GAGA reference resolves to Jean-Pierre Serre's1956 paper
in Annales de l'Institut Fourier6, pages1–42; no new local proof of GAGA is
being claimed. [Primary paper](https://numdam.org/articles/10.5802/aif.59/).

Final reviewed SHA256 pins:

| Artifact | SHA256 |
|---|---|
|`theory327-tropical.md`|`4039c257ef67d9f5f2d060765dede8b7711654173c17e841b43ba3ea973fbee7`|
|`apoly/theory327_tropical.py`|`268eb93bbf6635a47355f2016ec92a6d71dfbd4b883da1def891fbf6b7883da3`|
|`apoly/test_theory327_tropical.py`|`6c86aefd241dff2121f6622165c4f57929bb80bac7ef11c9bb02d173b802c195`|

Final advisory verdict: **accepted at the stated receiver-local mathematical
scope, with no unresolved proof or implementation correction from this review**.
Analytic-ray/global-semismodel and arbitrary Hodge-lifting debt remain expressly
outside that scope; the local genus residual is not promoted beyond its proof.
