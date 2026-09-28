# Theory315 independent Hom / filtered-transfer review

Verdict: both constructions pass the requested mathematical review in their
separate native receivers. The varying-f1 Hom family has a genuine all-arity
proof; the filtered path comparison retains the same coefficient object,
both filtrations and all-component naturality. Neither yields a broad
strictification, geometric mixed-Hodge realization or benchmark discharge.
`automatic_promotions=0`; authoritative integration remains with the root.

Read the full current `theory315-hom.md`, `theory315-transfer.md`, both
producers and test files, the relevant inherited Hom data/operations,
and `theory315-corpus-hom.md`. Independently reread the mirrored DB source
definitions at278–355 and path/contraction/transfer material at550–745.
The review code is `apoly/theory315_review_hom_transfer.py`; its exact
output is `theory315-review-hom-transfer.json`.

## 1. Varying-linear Hom locus

The reduced shifted degree multiplicities are(4,5,3,1), giving unary
degree-zero dimension `4^2+5^2+3^2+1^2=51`. Reduced cohomology multiplicities
are(3,4,3,1), giving35. Unary degree-minus-one coefficients count
`5*4+3*5+1*3=38`. These are ambient parameter counts, not dimensions of
the polynomial solution locus.

For a closed f1 the inherited Hom identity gives
`f1=I P f1+delta H f1`. No invertibility enters this argument. At every
higher stage, closedness of the residual follows from the lower equations
and square-zero bar operators. Subtracting H R_n gives an arbitrary closed
Hom element, whose full cohomological-plus-exact parameterization supplies
all solutions. The given induction therefore does establish completeness
of the implicit bounded chart; it does not merely fit the sparse examples.

The expansion of the full bar equation really contains all ordered target
partitions and the actual f1. With shifted degree-zero f_i there is no extra
block tensor sign on the target. Source insertion signs depend on the
preceding shifted degrees. The production residual has the correct structure.
The first projected equation tests the induced cohomology algebra map, so
doubling a while fixing at gives the genuine projected residual+at on(a,t).
Its failure is independent of any later higher component or gauge.

### All-arity positive formula, checked without the new residual builder

For the two support families in the proposed f_n, the ordinary output u has
shifted degree0, matching all displayed inputs. The target differential sends
u to-v; a differential insertion in the inputs cannot land on a,b or u.
At arity2 the only product residuals are `s^2 v` on(a,a) and
`k(s-1)v` on(u,b). This fixes the two f2 coefficients with a minus sign.

For higher arities the reviewer independently checked the frozen native
tables for the two facts used by the proof:

- No positive source product has output a,b or u.
- The only nonzero target product involving u is `b2(u,b)=-v`.

All source insertions in the supported higher components therefore vanish.
Two higher outputs multiply to0. The only surviving target composition
appends f1(b)=s b on the right, forcing the recurrence
`c_(n+1)=-s c_n`. Starting from the two arity2 coefficients yields precisely
the two formulas in the candidate for every n. This argument includes s=0:
the exponent n-2 is nonnegative and no division by s is used. It also includes
k=0 with s nonzero, where the induced cohomology map is invertible although
the unary chain map is singular.

The independent sparse checker imports only the unchanged Theory313 S,T
tables. It builds all unary/binary insertions and target partitions directly
on dictionaries, without importing the Theory315 residual/continuation code.
It checks `B_T F-F B_S=0` through arity9 for(2,3),(-1/2,0),(0,5),(1,-7),
and(3/2,-2/5):45 exact full sparse equations pass. These are bounded
corroboration of the preceding all-arity argument, not its proof.

The higher bad-section example remains distinct from the first cohomology
obstruction. It composes two actually checked comparisons, then removes
lower parameters and records the resulting projection failure. No claim is
made that the whole varying-f1 locus is a linear torsor or that a changed
native pair automatically has the needed contraction.

## 2. Same-object filtered path contraction

The coefficient algebra is literally A=Q[x]/x^3, with even generator degree2.
Both realizations use A, and complex comparison is actual scalar extension.
The increasing W and decreasing F filtrations depend only on x-exponent;
the path differential and integration leave that coefficient untouched.
The stated product inequalities are the correct multiplicativity conditions
for these two variance conventions. Finite coefficient filtrations are
exhaustive/separated independently of the unbounded t-polynomial degree.

For any rational phi with endpoints0,1, direct polynomial differentiation
and integration prove all the displayed contraction identities. No monotone
substitution, analytic inverse, polynomial automorphism or implicit splitting
is required. If G'=g, then

    integral_0^t g(phi(u)) phi'(u) du = G(phi(t))-G(0),

which proves `p q_phi=p` and `h_phi q_phi=q_phi h_t`; endpoint evaluation
also gives `i_phi=q_phi i_t`. Thus q_phi is a same-object filtered cdga map.
It induces identity on the coefficient cohomology, including every W/F
associated-graded piece, so the filtered quasi-isomorphism assertion is
justified. It does not falsely call t→t^2 a polynomial automorphism.

Induction on each tree gives the stronger identities
`I_n^phi=q_phi I_n^t` and `b_n^phi=b_n^t`. The root and internal homotopies
both commute in the required direction by the displayed equations. Even
coefficient degree eliminates hidden signs when the x-powers are collected.
Hence every component preserves both tensor filtrations; the argument is
not a finite-degree extrapolation.

The independent reviewer uses symbolic polynomials rather than the producer's
Form class or transfer functions. For t,t^2,2t-t^2,3t-2t^2,t^3, it checks130
zero-/one-form contraction identities and195 naturality identities through
polynomial degree12. The nonmonotone3t-2t^2 is an intentional control.

It also evaluates the two binary trees for b3(e0,u,u) directly. One is zero
because dt^2=0; the other has lifted internal coefficient
`(phi-phi^2)/2`, so its root integral is

    integral_0^1 (phi-phi^2) phi'/2 = 1/12.

Multiplying coefficient factors x*x*1 gives exactly `x^2 u/12` in W4/F2.
This is independently nonzero in a nonscalar coefficient sector, not just
a comparison of ranks. Integration of t dt=1/2 correctly forbids an
unqualified integral version.

## 3. Source theorem and claim boundaries

The mirrored DB source is
`../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex`, SHA-256
`a368975a6001ae521380c9bb2813280d2116621dfe54e86220a1f04a6ec3103c`.
Its mixed-Hodge premises include comparison maps, strictness and purity;
its weight convention is explicitly distinguished from Deligne's shifted
convention. The candidate does not pretend that the14D noncommutative pair
or an arbitrary geometric DB object satisfies these premises.

The source's path contraction has opposite homotopy sign to the native
`dh+hd=1-ip`; the candidate preserves the already reconstructed sign bridge.
Its printed Bernoulli-index defect remains rejected. The new calculation
uses actual trees, not the defective printed scalar factor.

For the general all-arity transfer and shuffle assertion, I separately read
the established primary input: [Cheng–Getzler, math/0610912v2, Theorems6/12
and the latter proof](https://arxiv.org/html/math/0610912v2).
Theorem6 supplies both operations and inclusion from a characteristic-zero
contraction; the proof of Theorem12 treats shuffle vanishing of both.
The candidate supplies the required contraction and shifted multiplication;
its polynomial reparametrization and filtration argument are local additions.
The source theorem is retained as a dependency, not relabelled as a new
general theorem or a formal proof. No source passage supplies a missing
geometric cycle-class map or a noncommutative-to-commutative cast.

## 4. Frozen review pins and residuals

At review time:

- Hom text SHA-256:
  `db1d8ae5f83bacc8f0e5451a8190bd23f72b83eeb21c5c54ebaad70de20b191a`.
- Hom producer SHA-256:
  `9980806856fd9b25eb4297e44d283ed6735dd64029cbbc70c090b5f225d6a313`.
- Transfer text SHA-256:
  `555a4459d375dd884543eceb1888dd729abbb1967a3e5098ade7b0b8c9c421c8`.
- Transfer producer SHA-256:
  `962375a77a7a2343054e45ff7bdc7d8090f18c97d662f3b0d20ccdc8ff7ab872`.
- Independent reviewer SHA-256:
  `e958c2266233c2d87dada842236259db9a35593a6cd152a957d8fe5c8b8ac655`.
- Independent receipt SHA-256:
  `814a93be7ceda9ba3100d7efa927274d88fa149040948c8f295b5e2d5abece57`.

All independent checks passed in the required absolute-path Sage/Python
compatibility wrapper. No new obstruction or required mathematical fix was
found. Remaining debt is correctly named: changed-pair native contractions,
global varying-f1 geometry, general filtered contraction existence, integral
transfer and genuine geometric/DB receiver identifications. None is paid by
this review. No atlas/grammar writes or corpus modifications were made.
