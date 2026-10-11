# Theory378 integral/history constructions (advisory)

All statements below are receiver-local. The full inherited questions and source guards remain in the frozen inventory. These arguments do not change the atlas; root review is the admission boundary.

## 1. Executable coefficient correction and finite exterior kernels

The proof at `2610.02987/source/chainext.tex:956–1029` uses more than an integral-valued coboundary. For integer matrices D:C^(k−1)→C^k and E:C^k→C^(k+1), the actual inputs to `finite_cochain_v1.py correct` are ED=0; f,g,h over Q; an integer z with Ef=Ez; Eg=0; a rational instance bound B≥||g||∞; and f−g+Dh integral modulo Z. Replace every h_i by h_i−floor(h_i+1/2). The result hbar lies in[−1/2,1/2). Its difference from h is integral, hence

    ftilde = f − g + D hbar

is integral and E ftilde=Ef. Moreover ||ftilde−f||∞≤B+||D||∞/2. For the marked chain norms this row-sum norm of D is precisely the column-sum norm of the dual boundary. The checker verifies every premise and every conclusion exactly. It certifies a supplied instance B; it does not prove a uniform cohomological lifting volume.

The actual positive input uses all324 edges,486 faces,324 three-cells of the original X3 in degree2. At each face orientation choose the constant cocycle g=(1,−2,3,1,0,−1)/9; choose h_i=((17i+5)mod29−14)/31 and integral z_i=(11i+2)mod17−8; set f=z+g−Dh. The changed valid input doubles g and adds7/3 to every h entry. Both public CLI runs supply literal integer corrections. The hostile complex E=[5], f=1/5,z=0 has integer Ef=1 but fails Ef=Ez, so is rejected before correction. Uniform bounds and native affine/geometric comparisons remain distinct obligations.

The same file's `exterior` command independently adapts the sign-preserving mechanism in `2609.37610/source/main.tex:449–491`. It constructs the full finite Q-linear presentation E^r→E^p for E=Λ_Q(x_1,…,x_n), n≤4, using increasing bitmask monomials and left multiplication. A product with repeated variable is zero. Otherwise its sign is (−1) to the number of inverted variable pairs. Exact rational row reduction constructs every kernel basis vector, and all output vectors are independently substituted back into the presentation. Because E is finite dimensional, a Q-basis of the whole kernel also generates its E-module kernel. This is a full finite kernel computation, not an implementation of the source's Gröbner/Schreyer traversal, nor a minimal resolution. No integral saturation follows by clearing denominators. The three-generator example and changed generator z+2xy each have an actual complete rational kernel; the sign hostile zx−xz=−2xz and square controls prevent silent commutative transfer. The 80 extra native top classes are not identified with Λ^3 merely because the compact exterior receiver is executable.

## 2. Actual rank2 and rank3 native maps

Use original grid spacing1 with period3 in each coordinate. For an integral target vector v supported in a block of target coordinates, let P_v:R→R^4 traverse the signed coordinate edges from zv to(z+1)v on each interval[z,z+1], in increasing target-axis order, each at constant speed ||v||_1. Thus P_v(t+3)=P_v(t)+3v. For four vectors v_j with pairwise disjoint target supports define

    F(x)=Σ_j P_(v_j)(x_j).

A zero v_j contributes a constant. This descends to the torus and sends a k-cell to a signed Cartesian product of k edge paths. At any point at most r target coordinates vary, where r is the number of nonzero blocks. Therefore for r≤3 its image lies in the original X3, even when the domain is the completed torus. The exact addressed cubical chain map is the signed Cartesian product formula in `native_rank23_v1.py`. Product boundary and the disjoint supports prove its chain identity; the receipt also checks all1215 positive-degree columns, all3645 selected deck-translated columns, and records all1215 degree0..3 images with Laurent deck exponents.

The rank2 columns are (1,−1,0,0),(0,0,2,1),0,0. The rank3 columns are (2,−1,0,0),(0,0,1,0),(0,0,0,−2),0. Their compact degree-k actions are Λ^k A. The ranks are respectively(2,1,0) and(3,3,1) for k=1,2,3. Thus these genuinely advance beyond the old rank-one maps' vanishing higher cellular actions.

They still kill the universal puncture π3 module: each extends to all source four-cells with image inside X3, so F_3 d_4=0. This is not inferred merely from ordinary H3. On the universal cover of the completed torus, d4 is injective and the boundary spheres of its four-cells form the free Laurent π3 module of X3 by Hurewicz. The receipt checks every auxiliary four-boundary. None of these four-cells is added to the original receiver.

For either F, pinch an interior ball of the original3cell[(0,0,0,0);123] to S3 and insert the whiskered sphere difference z=(t0−1)d4e_target. Transport this bubble by the actual A-semilinear deck action on every translate. The resulting continuous map F' has exactly the same1215 finite cellular columns as F, since z has zero deck augmentation. But on the selected source four-boundary it has image−z≠0. Its other nonzero original fundamental-domain four-boundary is recorded separately, with its translated whisker. Thus the base map extends across the selected partial attachment, while F' does not. This is a rank2/rank3 example of finite-chain equality failing to determine the full Laurent higher map, retaining actual topological realizations.

The source rank deficiency also has consequences that cannot be hidden by richer F2/F3. Both maps kill e3 inπ1; coefficient restriction must useχ∘A, and ordinary base change along t3↦1 is not flat. On the first open stair branch the pullback flat metrics are diag(4,9,0,0) and diag(9,1,4,0), respectively. Four-volume is zero. These are no full metric/heat/state adapters. Any fourfold H1 cup pulled through X3 remains zero because H4(X3)=0. Geometry's new actual CM15 projective H1 producer is a different carrier and must retain its own ordered-period test.

## 3. A two-parameter original Work2 chamber

Keep all324/486/85 original constraints. Let f_base consist of the compact constant phases(1/9,−1/10,1/11,−1/12), distributed by1/27 on each orientation, plus the integral cochain j_i=(7i+378)mod13−6 and the coboundary of h_i=((17i+378)mod41−20)/43. Set

    f_(a,b)=f_base+a(dual_0−dual_40)+b(dual_1−dual_41).

Here all duals are the retained integral top-period section. For every real(a,b)∈[1/4,1/3]^2,

    R(f_(a,b)) = (a+b)/14.

The four corners have exact full486 primitives and full324 residuals, all using the same integer cochain j. Bilinear interpolation of their primitives/residuals preserves f_(a,b)−j−δh=r and gives ||r||∞≤(a+b)/14. This is an actual real chamber, not only the rational probes.

For the lower bound, any competitor improving this upper bound has radius≤1/21. Its integral puncture-period correction must be zero at every puncture: at a nonzero phase of size≤1/3, a nonzero integer correction has magnitude at least2/3>8/21; at a zero phase it has magnitude at least1>8/21. The two adjacent positive puncture cycles0,1 share one oppositely oriented face. Their sum is therefore a closed14-face cycle, with phase a+b and no integer correction. It forces radius≥(a+b)/14. This overlap bound is stricter than either isolated8-face bound in the interior of the rectangle. Arbitrary compact integer periods do not affect this argument.

The separate five-input pilot keeps its budget-stop flags. Where the generic solver stops, its feasible arrays are still valid and this independent lower argument can certify the applicable point. One larger-budget interior-point run explicitly enumerates every minimizing integer-period sector; this does not classify the continuum of cochain minimizers or all84-phase chambers. Exact solver wall time and sector counts are measured, without a general bit-complexity claim.

## 4. Faithful group information and a full finite raw-history decoder

These are two different observers on the actual native graph with81 vertices and324 edges. Its product-root tree has80 edges and its free fundamental group has rank244.

For the group observer set L=[[1,1],[0,1]],R=[[1,0],[1,1]], A=L²,B=R². On the projective real line A^n sends{|x|<1} into{|x|>1} and B^n sends{|x|>1} into{|x|<1}, for every nonzero n. Alternating reduced words, with a cyclic conjugation when necessary, prove by ping-pong that A,B generate a free group. The conjugates A^j B A^(−j),1≤j≤244, freely generate: expand a reduced word in those conjugates; group consecutive equal j's into nonzero B-powers, while consecutive distinct j's leave nonzero intervening A-powers. The resulting reduced word in A,B is nontrivial.

Assign those244 matrices to the actual non-tree edge basis and identity to tree edges. This constructs a faithfulπ1(graph)→SL2(Z), not merely a finite nilpotent quotient. The depth-seven190-letter commutator has a nonidentity image, and the proof applies at all depths. The actual boundary of one native two-cell maps to[[-107,5832],[-2,109]], so the representation cannot descend to X3. Nonunitarity also prevents treating these matrices as a trace-preserving group-von-Neumann *representation. A graph group is still not the original F570×Z3 or a property-T arithmetic lattice.

For raw finite path history use a separate code. Give a signed edge its tag k=2address+1 for positive orientation and k=2address+2 for negative orientation; append the positive matrix L^kR. Positive L/R words are uniquely decoded by comparing the two columns: a terminal R subtracts the second column from the first; a terminal L subtracts the first from the second. Every step strictly decreases the sum of entries until identity. For the admitted codes, blocks of k≥1 L's separated by R's recover exactly the signed-edge list. The initial vertex plus that list checks every intermediate endpoint. Matrix multiplication is concatenation of raw histories and every finite prefix is recoverable. The changed257-edge path is decoded exactly with maximum2030-bit entries.

A backtrack has identity group image but a nonidentity raw-history code. Consequently the raw code is a faithful finite-history monoid representation, not aπ1 representation or a homotopy-invariant Fold. It can repair the loss of old-position status in finite source prefixes, provided those prefixes are actually supplied. It supplies neither one finite matrix for an entire infinite tail nor the missing initialized physical recorder→native path map. For analytic random refinement it can retain finite discrete labels; continuous jump magnitudes, conditional law and old-label inclusion remain additional data.

## 5. A general guarded EML recovery reduction

Let f:R→R be any bijection, c=f(0), and S(x,y)=f(x)−f^(−1)(y). Define F(x)=S(x,c), z=S(c,F(F(c))), N(x)=S(z,F(x)), and G(x)=N(S(z,x)). Direct use of the actual inverse gives F=f,z=0,N(x)=c−x,G=f^(−1). Therefore

    S(G(x),F(y)) = x−y.

Every macro uses only S and its distinguished constant c, with a shared finite argument DAG. Conversely S is built from subtraction,f,f^(−1). Thus the two global real term clones are equal. This is a genuine simplification of the generating-classification question: completeness of S is exactly completeness of those unary inverse operations together with subtraction and c. It is not a sufficient criterion for elementary completeness. The shifted cubic f(x)=x³+x+1,c=1 gives a nonaffine, parity-breaking actual instance, with derivative3x²+1>0 and explicit rational controls. Its previously proved algebraic-language obstruction still prevents exp generation.

For f:R→J with proper image J (for example exp), the inverse and subtraction macros retain x∈J and every intermediate-domain guard. The global clone theorem does not silently apply. No complex branch identity or generic semantic equality oracle is supplied. This reduction is written mathematics plus a formal-expression checker, not a kernel-checked Lean theorem or a native EML interpreter.

## 6. Native correction is naturally compatible up to an integral coboundary

The generic coefficient corrector is now actually composed with both addressed
rank2/rank3 native maps. Let c(h) denote coefficientwise centering modulo Z and
C(f,g,h)=f−g+δc(h). Because each native F has integral chain coefficients and
commutes with δ,

    F* C(f,g,h) − C(F*f,F*g,F*h)
       = δ [F*c(h) − c(F*h)].

The bracket is an **integer** cochain: both terms are congruent to F*h modulo Z.
This proves a natural comparison up to an explicitly supplied integral
coboundary; the choice of centered representatives is not strictly natural.
The coefficient field remains Q and both targets remain the same marked X3.
The proof needs no lattice splitting or existence assertion beyond the actual
supplied correction witnesses.

`correction_naturality_v1.py` builds the pulled certificates from the complete
addressed matrices, sends both through the public correction CLI, and checks all
486 entries of this identity and all324 next-coboundary entries. For rank2 and
rank3 respectively the difference has54 and75 nonzero face coefficients, each
with infinity norm2. The full324 integer edge coefficients of the comparison
are retained in `correction-naturality-receipt-v1.json`. Thus strict naturality
actually fails on these receivers; it is not a hypothetical warning.

This supplies a concrete bridge from the paper's integral correction to native
maps and retained normalization choices. It does not supply a canonical choice,
a universal lifting-volume bound, native Source registration, or a geometric
Hodge realization. Those are separate persistent questions.

There is also exact composition coherence. Write P,Q for composable cochain
pullbacks and q_P(h)=P c(h)−c(Ph). Then

    q_(P Q)(h) = P q_Q(h) + q_P(Qh),   q_id(h)=0.

Expanding both sides cancels the intermediate P c(Qh). Consequently triple
compositions paste associatively with no further discrepancy. This is a theorem
for any actual integral chain maps; it does not identify arbitrary chosen
topological homotopies. `correction-coherence-receipt-v1.json` supplies every
rank2/rank3 ordered pair, all eight ordered triples, the identity case, and the
full integer cochains. Cochain composition reverses the order of the underlying
space maps; the formula is stated in operator order to avoid that ambiguity.


The new rank3 H1 matrix also has a direct Hodge guard: a weight-one Hodge
morphism commutes with the real complex structures, so its image is a complex
subspace and has even real dimension. Rank3 is therefore impossible for any
choice of weight-one Hodge structures on those real4-spaces. This does not
exclude the rank2 matrix or an unrelated actual surface H1 producer.

The nonlinear real EML example has a complementary field control. Over
F9=F3[i]/(i²+1), f(a+bi)=(a+bi)³+(a+bi)+1=2a+1. Its derivative is1, but0,i,−i
all map to1. Thus the exact polynomial used by the global real clone theorem
fails its inverse-pair premise after this coefficient change, despite a unit
Jacobian. The actual finite point table is in `receiver-controls-v1.json`.
