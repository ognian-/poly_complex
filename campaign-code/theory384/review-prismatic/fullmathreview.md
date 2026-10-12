# Theory384 independent prismatic review

All three frozen candidates are admissible as qualified written mathematics,
subject to root adjudication. The finite Roos service is admissible only as a
separately callable checked instance. There is no native period-ring, infinite
limit, solid, or arithmetic Galois-element execution. No broad parent closes.

Two further deductions in this review strengthen the first candidate: its
completion defect B already descends to W(k), and for the specified field
C=C3 each of its two residue defects is nonzero. They are review discoveries
requiring root adjudication, not retrospective changes to the frozen primary.

## Inputs and source boundary

I read the Theory383 independent geometric adapter, including its finite
perfect-cone/base-change proof, and use that accepted result as a necessary
input. I do not use the superseded primary shortcut from graded comparison
to completeness. I read the Stacks Roos, derived completion and principal
completion sections; Anschütz Definition3.22 and its CM period setting; the
September2024 erratum; Kedlaya Definition4.6.6, Proposition4.6.7,
Corollary4.6.8 and Lemma4.6.12; BMS's definition of the tilt and Lemma3.23;
and the accepted Theory379 CM11 absolute-simplicity proof. Source pins are in
`review-v1.json`. Primary web reinspection confirmed the principal-completion
and Lubin–Tate hypotheses. The arithmetic and finite-service reconstructions
below are new independent implementations, not reruns of the primary scripts.

## The source limit and its residue tensor

Write R=O_C^flat, A=W(R), m the maximal ideal of R, k=R/m and W=W(k).
The accepted geometric input gives the two principal inclusion towers
I_(s,j), their 3-saturation, and actual periods a_j with nonzero residues and
intersection I_(s,j)=a_j A. Their residue thresholds beta_(s,j) increase to
finite positive alpha_j. Retain these actual periods: the existence of an
arbitrary element with the limiting valuation would not alone prove the
Ainf intersection statement.

For one row, apply the Roos functor to 0→I_s→A→A/I_s→0. The constant
A tower has no R1lim; the quotient tower is surjective and has no R1lim.
Consequently the original inclusion tower has H0=aA and
H1=(lim A/I_s)/image(A), with no higher groups. The same argument over R
gives H0=abar R and Q=(lim R/J_s)/image(R). These quotients do not presume
surjectivity of R→lim R/J_s.

For epsilon∈m choose N with alpha-beta_N<v(epsilon). For compatible
representatives x_s, the difference x_s-x_N has valuation at least beta_N
when s≥N. Thus epsilon(x_s-x_N)∈J_s for all s≥N. For s<N the original
compatibility already gives this inclusion. Therefore epsilon times the
inverse-limit point is represented by the single element epsilon x_N, so
mQ=0. This is an all-index valuation proof. The finite service only checks
its explicit numerical tail bound on the actual beta sequence.

Every finitely generated ideal of this valuation domain is principal and
free. The maximal ideal is the filtered union of those ideals and is flat.
Perfection gives m²=m: for x∈m, write x=x^(1/3) x^(2/3), with both factors
in m. Thus for a k-vector space Q, m⊗_R Q=(m/m²)⊗_k Q=0. The flat
resolution [m→R] in degrees -1,0 computes k⊗^L_R Q=Q in degree0.
A discrete valuation ring is an effective hostile: m/m² is then nonzero and
Tor1^R(k,k)=k. The idempotence premise cannot be dropped.

Tensoring the Roos complex by R=A/3 is legitimate because R is a two-term
perfect A-complex. Products and the Roos fibre commute with this finite
complex. The individual ideals are free and 3-saturated, so their reductions
are exactly J_s. Hence Kbar=K⊗^L_A R has H0=abar_0 R⊕abar_1 R (with its two separate
marked generators) and H1=Q=Q0⊕Q1. Applying k⊗^L_R to the truncation
triangle gives cohomology k² in degree0 and Q in degree1. There is no
exchange of k-tensor with an infinite limit here.

The Bockstein sequence for K identifies H0(K)/3 with H0(Kbar); hence
B[3]=0 and B/3B=Q. Derived completeness is preserved under the inverse
limit and under cohomology. For this 3-torsion-free B, derived completeness
is ordinary completeness: its derived reductions are B/3^n, the transitions
are surjective, and B=lim B/3^n. This uses no finite generation. In particular
B is 3-adically separated.

For D=(W⊗^L_A K)^∧3 and B_W=(W⊗^L_A B)^∧3, reduction modulo3 gives
D/3^L=k⊗^L_R Kbar and B_W/3^L=Q[0]. To justify the latter concentration
argument for an arbitrary derived-complete complex X, induct along
W/3^n→W/3^(n+1)→W/3: all derived reductions of X are in degree0 and their
transition maps are surjective. Their derived limit is a module, and its
degree -1 reduction modulo3 says it is 3-torsion-free. This proves the
primary assertion that B_W is complete and torsion-free, without an
unbounded-complex or coherence shortcut.

The tensor-completed truncation triangle is W²→D→B_W[-1]. Its long
exact sequence gives H0(D)=W² and H1(D)=B_W, all other groups zero.
The finite-stage specialized tower has zero derived limit by its actual
3-adic contraction. Thus the comparison to zero fails. Its cone is D[1],
with H^(-1)=W² and H0=B_W. Restoring the original odd cohomology shift
[-1] places D's two groups in degrees1,2 and its comparison cone's groups
in degrees0,1. The primary reference to the first nonzero degree is correct,
but it must not be read as excluding the second group.

## Review deduction: the defect itself descends to W(k)

The natural unit map B→B_W reduces to the map
Q→k⊗^L_R Q, which is an isomorphism by the flat-idempotent calculation.
Both complexes are derived3-complete as A-modules. Derived Nakayama applied
to its cone proves that B→B_W is an isomorphism. Thus the derived-completed
W specialization preserves the entire defect, not merely its residue.

There is also a direct annihilator proof, useful for detecting coefficient
mistakes. For epsilon∈m and every n, choose delta=epsilon^(1/3^n)∈m.
Since m(B/3)=0, [delta]B⊂3B. Iterating this containment gives

    [epsilon] B = [delta]^(3^n) B ⊂ 3^(3^n) B.

Separatedness gives [epsilon]B=0. An element of ker(A→W(k))=W(m) has
Teichmüller expansion sum_(j≥0) 3^j[epsilon_j] with every epsilon_j∈m.
Each finite partial sum kills B; the remaining tail lands in 3^N B for
arbitrarily large N. Hence W(m)B=0. This makes B canonically a W-module;
as a complete torsion-free module over the DVR W it is flat. The unit-map
argument further proves that its completed derived base change has no hidden
Tor. This parallels the almost-annihilator mechanism of BMS Lemma3.23,
but applies it to these actual two CM rows. It is not an inferred annihilator
from mQ=0 alone: perfection and 3-separatedness are essential extra inputs.

Subject to root adoption, the stronger reviewed formula is therefore

    H0(D)=W²,  H1(D)=B,  B a complete torsion-free W-module,
    B/3=Q0⊕Q1.

No rank, preferred W-basis, numerical element of B, or solid realization is
supplied by this sharpening.

## Review deduction: actual nonzero defect when C=C3

Here C3 denotes the completion of an algebraic closure of Q3, with a fixed
embedding of Qbar. That embedded Qbar is countable and dense. To see density
without importing an unproved cardinal claim, let alpha be algebraic over Q3
and let f be its separable minimal polynomial. Approximate f's coefficients
by rationals sufficiently closely. In the complete finite field Q3(alpha),
the approximating polynomial has value arbitrarily small at alpha and
nonzero derivative of the same norm as f'(alpha). Hensel's lemma gives a
nearby root beta. It is algebraic over Q and can be made arbitrarily close
to alpha. Completion gives density in C3.

Every coset of 3 O_C3 is open, so the countable dense subset implies that
O_C3/3 is countable and discrete. The definition
R=lim_F(O_C3/3) realizes R as a subspace of a countable product of countable
discrete spaces. Its inverse-limit topology is the valuation topology:
the kernel of projection to coordinate n is the ball with valuation at
least 3^n v_C(3), in the conventional normalization. These thresholds tend
to infinity. Thus R is second countable and metrizable, hence separable.
This pins precisely the hypothesis left conditional in the frozen primary.

For each actual row, pass to a cofinal subsequence of strictly increasing
beta_s. There are infinitely many strict steps, including both alternating
rows at r=1. Enumerate a dense subset d_1,d_2,... of R. Within the current
coset modulo J_s choose at the next strict level a subcoset excluding d_n;
there are at least two such subcosets because J_(s+1) is properly smaller.
These nested cosets define a compatible point in lim R/J_s. If represented
by x∈R, their intersection would contain x+a_j R. Since v(a_j)=alpha_j
is finite, this contains a nonempty open ball and hence some d_n, a
contradiction. Therefore Q_j≠0 for j=0,1.

Together with the preceding deduction this yields B_j≠0 and H1(D)≠0
for the actual C3 receiver. It is an existence proof by countable diagonal
choice, not an executable construction of a compatible infinite family.
The dimension of Q_j and the rank/type of B_j remain unknown. The
arbitrary-C theorem remains conditional about Q: spherical completeness
makes Q vanish. The failure of the comparison persists in either case
because its H0 is W².

## Arithmetic descent and its necessary qualifications

Arithmetic descent must specify C=completed Kbar for K=Q3(i), or explicitly
supply a compatible continuous G_K-action on C extending that one. The
arbitrary algebraically closed complete C of the limit theorem does not by
itself carry a G_K-action. BMS explicitly distinguishes those settings.
This qualification leaves the mathematical matrix formula intact.

The independent script uses generic doubling and addition formulas on
E:y²=x³−x, reduces the full rational functions modulo its curve equation,
and obtains [-3]=(x^9,y^9) in characteristic3. It then solves the formal
curve equation with z=-x/y: x=z^-2 u, y=-z^-3 u,
u=(1+sqrt(1+4z^4))/2. Substituting the characteristic-zero addition formulas
reproduces coefficients -3,-96,-2432,-62976,-1628160 in degrees1,5,9,13,17.
This reconstruction does not call the primary multiplication/formal-group
methods. The rational-map identity proves the full reduction is z^9, not
only agreement through a finite truncation. The uniformizer is -3; using
+3 gives -z^9 and fails the stated Lubin–Tate normalization.

Kedlaya's uniqueness theorem now identifies the actual formal group with
the Lubin–Tate formal O=Z3[i]-module. The algebraic automorphism [i] has
formal derivative i and commutes with [-3], so it is the specified O-action.
The connected special 3-divisible group has no nonidentity geometric
3-power torsion points; all characteristic-zero torsion reduces to zero.
Thus its formal Tate module is the full T3(E), free of O-rank1. Define
chi by its actual action gP=chi(g)P; no Artin reciprocity convention is
needed beyond this definition.

The trace pairing on basis(1,i) has matrix diag(2,-2) and determinant -4,
a 3-adic unit. Consequently H1_et is its integral contragredient: [i]* acts
as multiplication by i and g acts as multiplication by chi(g)^(-1).
On the F-fixed basis v_lambda, [i]* sends lambda to -i lambda. The
identification c=bar(lambda), up to an O-unit, therefore forces
h_g=bar(chi(g))^(-1). The conjugation and inverse are both required.

For the retained period t, phi²(t)=-tilde_xi t. The two fixed vectors
v_1,v_i have determinant -2i/(t phi(t)), a unit of W(C^flat); they span
after this extension. The formula
G_g=diag(u_g h_g,phi(u_g h_g))g, with u_g=g(t)/t, acts on them as required.
Its integral-unit assertion follows especially cleanly from theta: ker(theta)
is G_K-stable, so g(xi)/xi is a unit. Frobenius commutes with G_K, hence all
inverse-Frobenius divisor ideals and their intersection aA are stable.
Therefore g(a)/a, and then u_g, are units.

From phi²(u_g)/u_g=g(tilde_xi)/tilde_xi and phi²(h_g)=h_g, matrix
multiplication proves FG_g=G_gF. The identity
u_(gh)=u_g g(u_h), together with h_(gh)=h_g h_h, proves the cocycle law.
For the divided map f=tilde_xi^(-r)F on the preserved Nygaard domain, put
q_g=g(tilde_xi)/tilde_xi. The exact direction of the target twist is

    f G_g = q_g^r G_g f.

Indeed the right Galois action on tilde_xi^(-r) contributes
(g tilde_xi)^(-r); multiplying by q_g^r restores tilde_xi^(-r).
The cocycle is the actual geometric one because its action on the two
etale spanning vectors agrees with the actual comparison, and A injects
into W(C^flat). This also supplies continuity in the geometric Ainf topology;
it should not be claimed merely by dividing the continuous function g(t)
by a nonunit t in an unspecified topology.

The period-only cocycle satisfies the Frobenius square but acts trivially
on all v_lambda. It is a real falsifier of the inference that Frobenius
compatibility alone identifies arithmetic descent. The remaining G_Q3 coset,
its CM conjugation, numerical periods, and filtered/solid arithmetic
comparison remain pending.

## The actual CM11 obstruction

The independent arithmetic script uses Euler-criterion character sums,
not the primary square-test counting implementation. It confirms counts
(4,10,28,82,364) and also the predicted n=6,7,8 counts(730,2188,6562).
The curve is smooth at3: the derivative 11x^10 cannot vanish at a root of
x^11-1 in characteristic3. Its odd degree gives one point at infinity and
genus5. Newton identities with the genus-five functional equation determine
1+24T^5+243T^10. Its lower Newton polygon has vertices(0,0),(5,1),(10,5),
so slopes1/5 and4/5 each have multiplicity5. The elliptic source E has
supersingular slopes1/2,1/2. Slope decomposition therefore forces every
F-linear rational crystalline H1 map in either direction to be zero.
No unproved Tate-conjecture converse is used for this implication.

In characteristic zero, the accepted Theory379 field endomorphism algebra
Q(zeta11) makes A11 absolutely simple: a proper abelian factor would give a
nontrivial rational idempotent. A nonzero homomorphism E→A11 would have a
positive-dimensional proper abelian image; a nonzero A11→E would have a
proper positive-dimensional connected kernel. Both contradict simplicity.
Here "abelian-variety maps" means group homomorphisms; constant maps and
translations are irrelevant to H1 and must not be included in a literal
no-maps claim. This obstruction excludes direct H1 arrows on these actual
receivers. Higher tensor, correspondence and cycle constructions remain
separate targets, with slope and weight conditions still to be tested.

## Service, validation and effort

The finite service passed512 changed (r,n) pairs, r=1..32 and n=1..16.
The independent oracle appends a different arbitrary forcing tail and solves
the triangular Roos equations backwards using a four-by-four integer matrix;
it does not reuse the primary sum of powers or even/odd grouping. All
advertised initial outputs agree, and the exact valuation tails were separately
reconstructed. Twenty direct process calls check positive/stdin/file cases,
changed coefficient/receiver/twist/range/schema guards, duplicate keys,
nonfinite JSON values, malformed input and the100000-byte cap. The public
registry wrapper is not yet installed and may canonicalize JSON; direct
parser behavior must not be transferred unqualified to that wrapper.

The exact computations support finite arithmetic only. The infinite
completion, Galois identification and slope interpretation rely on the
written derivations and the pinned mathematical comparison theorems.

Estimated substantive effort:4.5 units, of which1.5 are actual independent
source-to-receiver arithmetic implementation and guard validation. These are
estimates, not elapsed time. The new corollaries enrich the same derived-limit
family; validation receipts are not extra independent mathematical families.
