# Theory333 — actual face-union source descent without a global contraction

Baseline is Theory332 closure `1c60af2fcaa8c462a83e342c850bb5debbe3ff3b`.
The fresh blind packet was frozen before this conditioned construction and
read-only corpus work. Its SHA256 is
`d2778bcc9517a543dc2875f37f68034009115f10d7f5ded783f6011c1bbcef5b`.
This role constructs and challenges; root alone adjudicates or integrates.
No atlas/grammar change, source-mirror mutation or automatic promotion occurs.

## 1. The genuinely changed smooth receiver

Let U0,...,U(m-1) be a finite cover by convex open subsets of R^n. The union
V need not be contractible, and the total intersection may be empty. Index
only the ordered nonempty faces I whose intersection X_I is nonempty. Put

`X_I=intersection_{i in I} U_i`, `V_I=union_{i in I} U_i`,
`A_I=Omega(V_I) tensor Omega(V_I)`, `C_I=C_sm(X_I)`.

The tensor is the algebraic tensor over the declared real coefficient field;
use its full graded tensor differential. C_sm denotes normalized smooth
singular cochains, with the entered simplex order and front/back AW cup.
No completed tensor, compact support, filtration or Tate normalization is
inserted. The rational polynomial service is an exact companion, not a
replacement of smooth forms by a rational geometric theorem.

For each face supply r_I and q_I in X_I. V_I is star-shaped at r_I: if x
belongs to any member U_i with i in I, its segment to r_I stays in that
convex member. Thus the actual smooth homotopy
`H_I(t,x)=r_I+t(x-r_I)` has image in V_I. Its form integration operator
h_I satisfies `d h_I+h_I d=id-epsilon_I`, where epsilon is evaluation at
r_I on functions, made constant, and zero in positive degrees. It also
annihilates constant functions. The chain identity follows by integrating
the homotopy pullback's dt component and differentiating in t; both endpoint
maps are actual maps on V_I. This does not use any contraction on V.

For a singleton retain its original own-member center p_i in U_i for K_i;
its face reference need not equal p_i. Target contraction uses q_I only
inside the convex X_I. It has the literal smooth-singular product-prism
triangulation, with vertices
`(0,v0),...,(0,vj),(1,vj),...,(1,vk)` and coefficient (-1)^j.
Internal faces cancel, leaving `boundary P+P boundary=id-constant_q`.
This is the standard normalized prism: degeneracy terms descend to the
normalized quotient. Its dual S_I satisfies
`delta S_I+S_I delta=id-P_I`, retaining the degree-zero evaluation projector.
Even an affine simplex has generally nonlinear polynomial prism maps;
the backend evaluates those actual maps, not an affine vertex cone.

## 2. Correct source variance and commuting Hom restrictions

If I is a subface of J, then V_I is contained in V_J but X_J is contained
in X_I. Smooth input forms restrict from V_J to V_I, and output cochains
restrict from X_I to X_J. Therefore the actual map on graded Hom objects is

`rho_IJ(T)=res_C(X_I -> X_J) o T o res_A(V_J -> V_I)`.

The two restrictions are chain maps: restriction commutes with d, and a
smooth singular simplex in X_J is the identical smooth simplex in X_I,
with identical boundary faces. Tensor restriction preserves its graded
differential. In degree k, use

`partial T=delta T-(-1)^k T d_A`.

Substituting the two commuting restrictions gives
`partial(rho_IJ T)=rho_IJ(partial T)`. For I subset J subset K, input
restriction V_K->V_J->V_I and output restriction X_I->X_J->X_K compose
to the direct maps, so `rho_JK rho_IJ=rho_IK` literally. There is no
backwards smooth extension or identification of different Hom receivers.

Define the Čech differential on these Hom objects by the alternating sum
of rho over omitted indices. Strict composition cancels each pair of
omissions, hence delta_Cech squared is zero. It commutes with partial.
Thus `D=delta_Cech+(-1)^p partial` on Čech degree p has D squared zero.
Neither r_I nor q_I must restrict compatibly with other chosen centers:
the restrictions act on already constructed operations, not on an imagined
equality of different contraction operators.

## 3. Native primitive lemma on each actual source union

Let R:A_I->C_I have degree k, partial R=0, and annihilate constant first
inputs. On A_I put `H_A=h_I tensor id`. The full tensor signs give
`d_A H_A+H_A d_A=id-epsilon_I tensor id`; the two second-factor cross
terms cancel. Put

`L_I(R)=S_I R+(-1)^k P_I R H_A`.

The graded composition rule gives
`partial(S_I R)=(id-P_I)R`,
`partial(P_I R H_A)=(-1)^k P_I R(id-epsilon_I tensor id)`.
Since R kills the epsilon image, the signed second term has boundary P_I R.
Consequently `partial L_I(R)=R`. Both terms still kill constant first inputs:
S_I R inherits that property, and h_I kills constants in the second term.
These are operations on the actual source complex; the correction is not
an independently inserted scalar or a source-cohomology assumption on V.

## 4. Pair/triple/quad recursion, including nonclosed forms

On each face integrate the restrictions of source forms to X_I and let
`E_I(alpha,beta)=I(alpha wedge beta)-Ialpha cup Ibeta`.
Stokes and the AW differential identity imply partial E_I=0; integration
and products commute with the restrictions in section2, so E is natural.
For a constant first function both products agree exactly.

On Ui put `K_i(alpha,beta)=E_i(h_pi alpha,beta)`. The same contraction
calculation gives partial K_i=E_i and K_i kills constant first inputs.
On a pair, restrict K_j and K_i to its Hom receiver and set
`R_ij=rho_j,ij K_j-rho_i,ij K_i`, `J_ij=L_ij(R_ij)`.
Naturality of E makes R_ij closed, so partial J_ij=R_ij.

Inductively, on an s-member face I, take the actual alternating restriction
sum R_I of the previously constructed (s-1)-face operations. Its degree is
-(s-1). Commutation of partial with restriction and delta_Cech squared zero
show partial R_I=0; for s=2 use delta E=0 as above. Every summand kills
constant first inputs on V_I after pre-restriction. Hence
`T_I=L_I(R_I)` has degree -s and `partial T_I=R_I`.
This constructs J, N and Q in the pair, triple and quadruple cases, or the
next coherence in every finite nerve dimension. Faces with empty
intersection have no component; they are not fabricated zero-domain fillers.

For p=0,1,2,3 totalize the degree-minus-one element as

`F=(K,J,-N,-Q)`.

The equations are partial K=E; delta K-partial J=0;
delta J-partial N=0; -delta N+partial Q=0. Thus DF=E on a cover with at
most four members. For larger finite covers the continuing signs satisfy
`s_p=(-1)^(p+1)s_(p-1)`, starting s0=1, equivalently
`s_p=(-1)^(p(p+3)/2)`. There is no terminal unfilled face: every nerve face
is constructed and no face above the nerve dimension exists.

This is a finite-cover written Hom theorem with changing source A_I. It
does not yet provide multiplication on arbitrary Čech-de-Rham input tuples,
an all-arity A-infinity morphism, a globally natural multiplicative comparison,
or a native categorical Kähler arrow. Global forms on V may be restricted
to every V_I as a useful consequence, but contraction of their full global
source is neither used nor deduced.

## 5. A genuinely noncontractible receiver, with its degree/rank fixed

Use the four actual open rectangles in R²:

`U0=(-3,3)x(-3,-1)`, `U1=(1,3)x(-3,3)`,
`U2=(-3,3)x(1,3)`, `U3=(-3,-1)x(-3,3)`.

Their union is exactly `(-3,3)^2 minus [-1,1]^2`, not an abstract graph.
Only adjacent pairs 01,03,12,23 meet; opposite pairs and all triples are
empty. There is no total-intersection point. The nerve has C0=C1=Q⁴,
C2=C3=0; its entered edge-boundary matrix has rank3. The cycle
`[01]-[03]+[12]+[23]` is nonzero and is not a boundary. Its rational Betti
numbers are (1,1,0,0). The checker computes the literal intersections,
boundary matrices/ranks and boundary-square equations exactly.

Independently of the nerve calculation, the actual union has the strong
deformation retraction
`H(t,x)=((1-t)+2t/||x||_infinity)*x`
onto the square `||x||_infinity=2`. The norm interpolates inside (1,3), so
every intermediate point stays in the union. The square is homeomorphic to
the circle. More pointedly, the smooth closed one-form
`theta=(-y dx+x dy)/(x²+y²)` is defined throughout the union and has period
2*pi on the radius-two circle, which also lies wholly in this union.
If a global form contraction satisfied dh+hd=id-epsilon, this closed
positive-degree theta would be exact, contradicting its nonzero period.
Thus the old global-source contraction does not exist in this receiver.
All V_I that actually occur are nevertheless star-shaped by section1,
and the native pair operations are nonzero. This proves the changed
receiver is substantive; graph labels or polynomial probes alone would not.

## 6. Useful common-reference alternative, where it actually exists

If a point r lies in every member, h_r is available on every Ui and V_I.
Retain `Delta_i=h_pi-h_r` and
`B_i(alpha,beta)=-E_i(Delta_i h_r alpha,beta)`.
The unary composition identity gives
`partial(-Delta_i h_r)=Delta_i-(epsilon_r-epsilon_pi)h_r`;
the second term is constant-valued and E_i kills it. Hence
partial B_i=K_i-K_r. Pair differences B_j-B_i restrict natively and their
Čech differential vanishes literally; all higher components can be zero.
This is an alternate gauge under its real additional reference guard.
It is retained by common-reference mode and rejected on the rectangle ring.
The nonzero prism/quad witnesses are not replaced by zero higher operations.

## 7. Exact native companion, hostile controls and remaining scope

`apoly/theory333_overlap.py` exposes MODES=('ring-prism','facewise-prism',
'common-reference'), fresh literal fixture(mode), strict analyze/receive_packet,
and deterministic certificate(). Actual nonempty faces are computed from
the entered boxes. Every such face has its own r_I,q_I and nondegenerate
ordered probe simplex in X_I. Restriction, radial contraction, actual
nonlinear prism pullback, wedge/AW, factorial integration, Hom boundary
and exact rational nerve ranks are executed; no floating arithmetic is used.

Bounds: two to four distinct rational open boxes in R² or R³; canonical
rational coordinates with numerator/denominator at most64 and absolute
value at most8; homogeneous forms with at most32 unique nonzero monomials,
coefficient numerator/denominator at most64, coefficient polynomial degree
at most2 and ordered differential axes. These bound the companion, not
the smooth written theorem. At most fifteen faces and fifty proper
restriction squares occur. Input and returned nested structures are copied.

The 3D facewise-prism fixture supplies a genuine nonclosed triple/quad
control with independently chosen local references. Omitting the source
projector correction gives constant triple Hom residuals -16/9 and +16/9
on two faces. With the correction every entered boundary residual vanishes.
On the displayed quadruple, Q(alpha,d beta) at the first vertex is
-1184/243: its full Hom boundary is essential; dropping d beta or changing
the final total sign leaves a nonzero defect. Missing actual faces, inserted
empty faces, a target simplex in Ui but outside Xij, reversed source
variance, invalid references, bool integers, duplicate terms, unknown fields
and casts to arbitrary Čech/global categorical outputs are rejected.

The source role read and byte-pinned Li–Newell and Binda–Saito mirror
passages, retained in theory333-corpus-overlap.md/json. Actual overlap
comparison before graph assembly is a useful challenge, not imported
spherical rigidity. The algebraic supported Čech fundamental class retains
support, modulus and truncation; it does not provide our smooth receiver
or a normalized regulator. The new producer is the receiver-local derivation
above, not a source-similarity promotion. All fifteen standing hard gates
remain open. Root owns conditioned halo and trajectory-policy integration.

The first focused run passed13 tests in67.255 seconds. After adding an
explicit missing-face/wrong-target-restriction test and avoiding redundant
receipt regeneration inside the tests, the focused run passed14 tests
in46.092 seconds. After freezing theory333-overlap.json, the isolated
JSON/nonmutation replay test passed in21.065 seconds. Its shared deterministic
test receipt cache also permits isolated test invocation without duplicating
the constructor run. These are finite exact checks, not a formal verification
of the smooth written theorem.

Successor: build operations on arbitrary addressed Čech inputs with their
actual source tensors, then test support/filtration and homotopy-invariance
of gauge choices. Face-union primitives do not erase global H¹, the
categorical off-diagonal/native-arrow/moment residuals or regulator debt.

## 8. Bounded cross-lane challenge: compactness is essential to the split

Read the complete new theory333-uniform.md at SHA256
`9f25662e91bfa83ac98062f1a439b3d3390af3d0a16f7d0baf6ac2bf5c878c77`.
This conditioned peer reconstruction is advisory, not another fresh blind
sample, a native replay, a proof vote or a claim of formal verification.
No colleague file was edited.

The kernel proof retains three distinct steps: finite inner projections of
weak-continuous sections are globally-discrete continuous; compactness of
the parameter makes a discrete-continuous section have finite image and
therefore a uniform inner bound; this makes the projection splitting
descend modulo the uniform finite-outer denominator. Eventual values are
unique because nonzero diagonals have infinite outer support at a point.
For omega+1 surjectivity, the full support of each q_r at0,...,r,infinity
is covered by b(r), not sampled. Triangular remainders have pointwise finite
outer support, while continuity follows separately from the declared
product topology. These arguments reconstruct the stated split kernel
and surjectivity; they do not construct a linear splitting of the entire F.

A hostile omitted-compactness witness is explicit. On noncompact discrete
T=N let c(n)=d in inner copy n, with fixed nonzero d. Then c is continuous
even into globally discrete D, so c belongs to Xu, but its inner support
has no global bound. For S(c)_r=P_r c, the difference S(c)-Delta(c) has a
nonzero outer row r at parameter n=r+1 for every r, hence is not in Wu.
If S(c) were v+Delta(a) with v in Wu, eventual values force a=c; the same
unbounded-row difference contradicts v in Wu. Thus [S(c)] is nonzero
although [c]=0 in Xw/Xu, and the proposed quotient splitting would not
descend without compactness. This does not contradict the compact theorem;
it verifies that its guard and the separation from noncompact/global solid
claims are mathematical rather than decorative.
