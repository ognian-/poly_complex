# Theory288: certified central-dual-number path receiver

Advisory receiver-local reconstruction; main-agent adjudication alone may
promote. `automatic_promotions = 0`. The finite tests accompany, not prove,
the following all-degree algebraic arguments.

## 1. Base algebra, presentation and exact normal forms

Let Q be a finite quiver with nonnegative integral arrow weights. Its
weight-zero base subquiver is acyclic. Let J be the two-sided ideal generated
by finitely many nonempty paths, and A = Q[Q]/J over the rational numbers.
Here Q[Q] means the rational path algebra; vertices remain distinct objects.
The surviving base paths, those avoiding each forbidden contiguous subpath,
form a basis. Algebra product p*q traverses q first and then p, provided
target(q)=source(p); otherwise it is zero. A path s→t lies in e_t A e_s.

Adjoin a separate loop epsilon_s:s→s at every vertex, with weight zero,
and impose precisely the following extra relations:

    epsilon_s^2 = 0;
    epsilon_t a = a epsilon_s, for each base arrow a:s→t.

These are categorical products. In the executable traversal lists, the
second relation compares [a, epsilon_t] with [epsilon_s, a]. The transport
relations are genuinely nonmonomial. Denote this presented algebra by C.
There are no additional arbitrary linear or polynomial relations.

Put D = Q[epsilon]/(epsilon^2) and B = A tensor_Q D. The map sending a base
arrow a to a tensor 1 and epsilon_s to e_s tensor epsilon respects every
relation and defines a surjection C→B. In C, epsilon=sum_s epsilon_s is
central: orthogonal idempotents eliminate nonincident terms, and each arrow
commutes with epsilon by its transport relation. Moreover epsilon^2=0,
since different-vertex epsilon loops are noncomposable. The base arrows
therefore induce the converse map A tensor D→C. The two maps agree with the
identity on all vertices, base arrows, and epsilon loops, so they are inverse.

Consequently C=B and its basis is exactly

    (p,0) = p tensor 1,
    (p,1) = p tensor epsilon,

for surviving base paths p. The canonical raw representative for (p,1) is
p epsilon_source(p), namely epsilon_source followed by p in traversal order.
No rank experiment or presumed diamond condition enters this proof.

This also supplies a direct normal-form procedure. First validate every raw
path endpoint and arrow incidence. Delete epsilon loops while counting them.
Two or more epsilon loops make the word zero, even when separated by base
arrows, because transport moves them to the same endpoint. With at most one
epsilon, test the remaining base word against J; otherwise retain (p,bit).
In particular, [c,epsilon_Phi,v] may acquire the forbidden contiguous base
subpath [c,v] only after transport. Checking the unreduced word for monomial
relations alone would be unsound. Linear combination and rational coefficient
cancellation complete the exact polynomial normal form.

An alternative useful proof path is the oriented rewrite that moves every
epsilon to the initial endpoint. The number of preceding base arrows drops
at every such move; epsilon-square reductions shorten the word. Hence this
strategy terminates. Its result is the basis just constructed by inverse
algebra maps, so uniqueness does not depend on an unproved general confluence
claim. Both the universal-map and the explicit-reduction arguments survive
as evidence; this is not a general Groebner algorithm.

## 2. Local finiteness despite raw degree-zero cycles

For the base algebra, a path of degree at most N has at most N positive
arrows, each separated by zero segments of length at most |V|-1. Therefore
its length is at most |V|(N+1)-1. There are finitely many surviving such paths.
The C presentation has a zero-weight loop at every vertex and fails the
Theory287 raw zero-DAG check, but the certified normal form has only two
epsilon layers. Thus dim B_d=2 dim A_d and every degree piece is finite.
This is a genuinely larger admitted family, not a change of weighting to
make a forbidden zero cycle disappear. An arbitrary other zero-cycle in
the BASE quiver remains outside this checker, even if some unimplemented
relation could kill it; rejection is a scope boundary, not impossibility.

Let A_N be the degree quotient killing paths of degree greater than N.
Because weights are nonnegative and all relations preserve weight, this is
a two-sided ideal. Then B_N=A_N tensor D has the explicit two-layer basis,
and multiplication is

    (a,u)(b,v) = (ab, av+ub).

For individual normal monomials (p,i)(q,j), compose the base paths, set the
answer to zero if they are noncomposable, killed by J, beyond the cutoff,
or i+j>=2; otherwise return (pq,i+j). This multiplication is associative
by the tensor presentation, including all noncomposable cases.

The degree completion satisfies

    Bhat = product_d B_d = Ahat tensor_Q D = lim_N B_N.

The tensor/product interchange here is justified by D's explicit finite
two-dimensional basis, not a claim about arbitrary completed or solid
tensor products. For every coefficient of degree d, only finitely many
degree splittings and finitely many normal basis elements occur. This
proves well-defined multiplication, completeness, and separation. For the
source-shaped free E/Phi quiver, dim B_N=6(2^(N+1)-1), twice the independently
derived Theory287 count. This count is not the proof of faithfulness.

## 3. Regular projectives, variance and completion

For each vertex s, P_s=B_N e_s is the left regular projective summand;
its basis consists of both epsilon layers of paths starting at s. A corner
element x in e_t B_N e_s is detected by L_x(e_s)=x. Every element is the sum
of its source-idempotent columns. Thus all P_s jointly separate B_N. For a
literal defect supported on selected sources, the selected P_s suffice.
This is a sufficient condition, not a claim that every omission fails.

Right projectives Q_t=e_t B_N are indexed by path TARGETS. Right
multiplication detects x on e_t because e_t x=x. With column matrices,

    L_ab=L_a L_b,  R_ab=R_b R_a,  L_a R_b=R_b L_a.

The right action remains opposite even with central epsilon; only epsilon
is central, not the base path algebra. Same-order right composition is a
semantic rejection, including any truncation where a numerical coincidence
would hide the mistake.

The projections B_M→B_N for M>=N preserve idempotents, products and both
layers, intertwining left and right projectives. A nonzero completed element
has a nonzero (p,bit) coefficient at some degree d; every cutoff N>=d keeps
that coefficient, detected on the appropriate idempotent. Therefore the
compatible finite regular-projective family separates Bhat. No single
cutoff is a universal detector for arbitrary completed inputs.

For completeness, evaluation at vertex s on finite B_N modules is represented
by B_N e_s, with Hom(B_N e_s,M)≅e_s M by f↦f(e_s). If T:F_s→F_t is natural,
then x=T_{B_N e_s}(e_s) lies in e_t B_N e_s, and naturality with the map
ae_s↦am proves T_M(m)=xm. Conversely such x defines T. Hence

    Nat(F_s,F_t) ≅ e_t B_N e_s.

Representing-module maps are contravariant (right multiplication); this
does not assert that left multiplication by x gives a B-linear map between
the representing projectives. Compatible operations on degree-nilpotent
modules correspond to completed corners, with the same declared scope.

## 4. The first-order ideal and an exact observer obstruction

The augmentation pi:B→A has kernel I=epsilon A, with I^2=0 and I/I^2=I
isomorphic to the regular A-bimodule. Writing x=a+epsilon u, pi(x)=a, so
base reduction completely forgets u. Restricting the module category to
modules annihilated by epsilon restricts the preceding natural operations
by the surjection e_t B_N e_s→e_t A_N e_s; its kernel is exactly
epsilon e_t A_N e_s. Thus base-only observations cannot recover first-order
operations, even when every vertex and every degree is supplied.

This obstruction is not just an invented missing matrix entry. The exact
sequence of B_N modules

    0 → epsilon B_N → B_N → A_N → 0

does not split: epsilon kills both outside modules, while it sends 1 in
B_N to nonzero epsilon. If B_N were their B_N-linear direct sum, epsilon
would kill the middle as well. More explicitly, multiplication by global
epsilon has rank dim A_N and kernel=image=epsilon B_N. Every constituent
observer kills epsilon although the extension detects it. As an A_N-module
or rational vector space the sequence DOES split; forgetting the B_N action
is exactly the hostile relaxation. This is a receiver-local extension
obstruction, not a realization in any Hodge, geometric or condensed client.

In block form on B_N=A_N⊕epsilon A_N, an element a+epsilon u acts by

    L_(a+epsilon u) = [[L_a,0],[L_u,L_a]].

The analogous right block uses R_a,R_u with opposite multiplication. This
gives an alternate exact construction and an independent full-column test
against the parent path receiver.

For the source-shaped monomial specialization vc=0 (traversal [c,v]), the
nonzero element v epsilon_Phi is invisible on P_E: every E-starting path
ending at Phi ends in c, and appending v creates [c,v]. It remains visible
on P_Phi by its idempotent column. This combines the old source-coverage
obstruction with the new first-order layer; no extra Hodge relation vc=0
is asserted for the source, where vc=-N1.

An optional future jet adapter would require actual data: a representation
rho:A→End(V) and a linear delta satisfying
delta(ab)=rho(a)delta(b)+delta(a)rho(b), together with each defining relation's
linearized vanishing, define rho+epsilon delta over D. This elementary
identity follows by multiplying two dual-number matrices. It is a guarded
research recipe, not supplied geometric deformation data or a constructor
binding the present normal-form algebra to a conormal or period jet.

## 5. Executable boundaries and evidence

`check_dual_path_defect` is a pure strict function. It accepts exactly Q,
one to four base vertices, up to six base arrows of weights0..3, up to eight
nonempty base monomial relations, and exactly one fresh named epsilon loop
per vertex. Literal raw paths have length and weight at most12; at most32
terms have integer numerators[-128,128] and denominators1..32. Cutoffs are
0..6 and supplied degree bounds0..12. Extra fields, booleans as integers,
incorrect endpoints, arbitrary presentations, and unknown loops reject.
The full dual algebra dimension is capped at512; the parent base extension
cap is8192 and sparse composition cap262144. Resource rejection is not a
mathematical obstruction. Full bases are built before projective selection.

Raw literal bounds are checked BEFORE zero coefficients, cancellation,
nilpotence and monomial reduction. Therefore killed or cancelled high-degree
terms cannot conceal a false supplied bound. A nonzero selected operator is
always a sound witness. A zero action earns the receiver-separation status
only with sufficient literal bound, correct variance, all required source
or target projectives, and the regular rather than augmentation family.

The exact polynomial normal form is also returned. It can decide a supplied
polynomial independently of the selected observer, so a conservative
`partial-receiver` status is NOT a claim that the polynomial itself remains
undecided. The frozen workload measures selected action certificates and
guard feedback, not superiority over direct normal-form evaluation. No
claimed learned improvement follows from these authored arms.

The author tests check both variances and independent block columns, all
low-degree associativity triples, degree-projection intertwining, exact
normal-form cancellation, the nonsplit self-extension, source/target
coverage, augmentation blindness, malformed presentations, and resource
rejection. The stronger all-degree statements rest on the proofs above.
