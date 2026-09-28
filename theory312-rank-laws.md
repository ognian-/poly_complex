# Theory312 — hypothesis-producing rank laws and strict/coherent separation

Review-ready rank-lane packet at baseline
`d8cb5070dbdf54c1c982ce7a113cd8b2526fc82a`. This lane owns no atlas or
grammar mutation and makes no automatic promotion. It adds three executable
receiver-local producers, not a rank-labelled list of classical laws:

1. restrict actual crossed-module composition to its doubly based kernel,
   then derive operation equality, commutativity and associativity;
2. check an actual DGA contraction and produce either a strict quotient
   receiver or an exact missing-hypothesis witness;
3. compute the complete lower-component ambiguity of a ternary comparison
   obstruction on a noncontractible receiver and retain separating observers.

The classical Eckmann–Hilton theorem and homotopy transfer theorem are not
claimed new. The project-specific addition is their actual input production,
the strictly descending but nonmultiplicative-inclusion example, and the
full-ambiguity obstruction port beyond the contractible-simplex comparison.
The inherited work124–126/129 operation/rank distinctions remain binding.

## 1. Typed interchange produces laws only after a restriction

Let h and v be total binary operations on the **same** carrier E with common
two-sided unit e, satisfying

    v(h(a,b),h(c,d)) = h(v(a,c),v(b,d)).                    (1)

No associativity assumption is needed. Substituting (a,e,e,b) gives
v(a,b)=h(a,b); substituting (e,a,b,e) gives v(a,b)=h(b,a).
Thus the operations coincide and are commutative. Substitution (a,b,e,c)
then gives h(h(a,b),c)=h(a,h(b,c)). This is an actual law producer for E43
and E4512, not a claim that increasing a rank forces additional laws.

For a strict 2-category the appropriate E is End_2(id_x), not all 2-cells
and not generally End_2(f) for arbitrary f. Boundary composability and
identity matching produce the common carrier and unit before (1) applies.
This does not identify cell composition with Work124's unrelated semantic,
carrier-aggregation or chain-linearization operations.

### Nonabelian crossed-module input with nontrivial kernel

Take the central quotient crossed module

    boundary: Q8 -> V4=Q8/{+1,-1}.

The V4 action on Q8 is conjugation by a lift; independence from the lift is
exactly centrality of {+1,-1}. The boundary is nontrivial, Q8 is nonabelian,
and its kernel has two elements, unlike Work129's identity-boundary kernel.
Equivariance and Peiffer follow from conjugation and are checked exactly.
The associated arrows are (h,g), source g, target boundary(h)g, with

    (h,g) horizontal (k,l) = (h (g acts on k), gl),
    (k,boundary(h)g) vertical (h,g) = (kh,g).

The executable checks all 65,536 typed interchange configurations. Restricting
to arrows (h,1) with boundary(h)=1 gives E={+1,-1}; horizontal and vertical
operations have their common identity there, and the producer derives their
shared commutative associative law. The surrounding group stays nonabelian.

Three hypothesis-removal controls are exact:

- With h=v=Q8 multiplication the common unit exists but interchange fails.
- Left and right projection operations on a two-element set satisfy (1),
  but lack a common two-sided unit and do not coincide.
- At a nonidentity g in V4, horizontal multiplication sends End(g)×End(g)
  into End(g²), not End(g); omitting the doubly based guard is ill-typed.
  Replacing conjugation by the trivial action separately violates Peiffer
  on i,j, where conjugation gives -j instead of j.

`derive_eckmann_hilton` validates tables, common units and interchange before
returning laws. Finite tables are the executable scope; the above proof is
universal. The Lean theorem `interchange_law_producer` verifies precisely that
universal algebraic implication without axioms, not the whole 2-category or
crossed-module construction.

## 2. Strict descent is an input-sensitive theorem

Let A be a differential graded associative algebra over Q, B a cochain
complex, and let chain maps i:B->A, p:A->B and h:A->A[-1] satisfy

    pi=1,       dh+hd=1-ip,       ph=hi=h²=0.               (2)

Define m2(x,y)=p(ix iy). Use the inherited shifted convention |sx|=|x|-1,
D=-d, T(a,b)=(-1)^|a|ab, and the actual tree recursion

    L1=i,  Vn=sum_(j=1..n-1) T(Lj,L_(n-j)),
    Ln=hVn,  b_n=pVn.                                    (3)

These are the sign conventions of Theory291/296. The general fact that
(3) gives a transferred A-infinity algebra and comparison is the inherited
primary-source input, [Cheng–Getzler, math/0610912v2, Theorem 6 and Lemma 7](https://arxiv.org/html/math/0610912v2).
The following strictness implications are reconstructed directly, not inferred
from finite arity checks.

### Ideal-kernel route

If K=ker p is a two-sided graded ideal, then p is a surjective DGA map for
the product m2 and **every b_n for n>=3 is zero**.

Proof: a-ip(a) belongs to K. Replacing either a or b by its ip projection
therefore gives p(ab)=p(ip(a)ip(b)), hence m2(pa,pb)=p(ab). Surjectivity
of p passes associativity, the unit p(1), and Leibniz to B. In every binary
tree with at least three leaves, at least one input to its root comes through
an h edge. It belongs to K because ph=0. The ideal property makes the root
product belong to K, and its final p kills it. This kills each tree separately,
so no cancellation or infinite convergence is involved. An extra h-stability
assumption is unnecessary under the normalized condition ph=0; indeed h(A)
already lies in K. The formal kernel `higher_tree_root_killed` proves this
root argument for arbitrarily labelled leaves and an abstract kernel predicate.
It does not formalize the whole transfer theorem.

### Multiplicative-inclusion route

If i(B) is a subalgebra, then i is multiplicative for m2, h mu(i,i)=0 by
hi=0, and L2=0. Induction on the tree recursion gives Ln=0 for all n>=2
and b_n=0 for all n>=3. The checker also exposes h mu(i,i)=0 directly.
Under (2) and the chain-map conditions these two tests are equivalent: apply
dh+hd=1-ip to mu(ix,iy); h mu(ix,iy)=0, and its differentiated terms also
vanish by Leibniz and the same hypothesis on d_Bx,y and x,d_By. Thus the
product lies in i(B). Neither route is claimed necessary for higher vanishing;
failure of both tests alone is not an obstruction theorem.

### Strict descent with a genuinely nonmultiplicative inclusion

Take A with basis (1,x,u,v), degrees (0,1,1,2), differential du=v,
and sole nonunit product x²=v. All other products between x,u,v vanish.
Its unit, d², Leibniz and associativity follow immediately from these tables
and are exhaustively checked. Put B=(1,x), d_B=0, x²=0; let i retain the
displayed representatives, p kill u,v, and h(v)=u, h(1)=h(x)=h(u)=0.
Then (2) holds and K=span(u,v) is a two-sided ideal. Hence every higher
transfer product vanishes. But

    i(x)i(x)=v != 0=i(x²),       L2(x,x)=-u !=0.

So strict output does not require a strict chosen inclusion. The higher
comparison component is retained, rather than discarded when the target's
law portfolio becomes strict. This example is not contractible: H has ranks
(1,1). The 120 exact basis checks in arities 3 through 6 corroborate, but do
not supply, the all-arity theorem.

### Whitney hostile remains live

For interval polynomial forms and integration I, f=t²-t has I(f)=0 since
its endpoint values vanish, but I(f dt)=1/3-1/2=-1/6. Thus ker I is not an
ideal. This blocks the ideal-kernel route, not general transfer. The inherited
nonzero Whitney associator and higher operations remain unchanged. Neither
the strict AW operation of Theory291 nor Theory296's coherent comparison is
relabelled as strict Whitney descent.

## 3. Noncontractible obstruction with the entire f2 ambiguity

The new finite exact receiver is

    A=Lambda_Q(a,b,c,t), |a|=|b|=|c|=|t|=1, dc=ab.

Use bit masks (a,b,c,t)=(1,2,4,8). Its only nonzero differential columns are
d(c)=ab and d(ct)=abt. Let H have the twelve representative monomials other
than c,ab,ct,abt, with i inclusion, p killing those four monomials, and
h(ab)=c,h(abt)=ct. The other h values are zero. Equation (2) is checked on
every basis vector. H has Betti ranks (1,3,4,3,1); it is not the acyclic
normalized tensor input used to solve Theory296's simplex obstructions.

The projected cohomology product is associative (all 1,728 basis triples
are checked) and graded commutative. It is NOT ordinary E43-commutative:
a*t=at whereas t*a=-at. Thus ungraded E4512 survives but ordinary E43 does
not follow merely from graded commutativity. The projection kernel is not
an ideal: c belongs to it but ac is a nonzero representative.

Recursion (3) produces, with signs retained,

    b3(a,a,b)=ac,               b3(b,b,a)=-bc.              (4)

Indeed L2(a,b)=-c and L2(b,a)=c. Since both b1=0 and the projected b2 is
associative, strict cohomology with this b2 is itself an A-infinity target.
Can the transferred source be compared to it with f1=id? The arity-two
morphism equation places **no restriction at all** on homogeneous f2.
At arity three the equation is delta f3=R3. Here delta=0, and, because
aa=ab=ba=bb=0 in H, every f2 term containing an inserted source product
vanishes on the two named triples. The surviving equations are

    0 = ac  + a f2(a,b) + f2(a,a)b,
    0 = -bc + b f2(b,a) + f2(b,b)a.                        (5)

Each of the four distinct f2 slots takes an arbitrary value in
H¹=span(a,b,t). This is the **entire** twelve-parameter space relevant to
(5), not one selected primitive, a preferred gauge or a sampled search.
Every choice extends to a homogeneous f2 on all H⊗H and satisfies arity two.
In each equation its image is exactly span(at,bt), of rank two. Across the
pair of equations the image has rank four. Projection to the ac coefficient
of the first equation and bc coefficient of the second annihilates every
ambiguity column and returns (1,-1) on (4). Thus no f2 and no f3 can solve
the third equation. Modulo the common ambiguity, ac and -bc are independent:
their quotient span has rank two.

This is an actual producer of an affine obstruction certificate for a
noncontractible input: it returns the full ambiguity matrix, exact ranks,
detecting covectors and nonzero detected residual. The formal theorem
`affine_obstruction` checks the final logical implication from an annihilator
and nonzero detection; the rational matrices and full A-infinity derivation
are not claimed formalized. The conclusion fixes f1=id and the named strict
cohomology target. It is not a universal algorithm for higher obstructions,
nor a claim about every possible larger strict replacement DGA.

### Relation to the native ordered Massey receivers

Under the cohomology comparison actually proved in Theory305/306, ac and
-bc have torus-period rows (-1,0,0,0) and (0,+1,0,0); their common full
ambiguity is span([at],[bt]). Those works supply the native K(pi,1), Gysin,
orientation and integral period guards. Our shifted b3 convention yields
the representatives in (4); a desuspended convention may change their
overall signs, never whether the affine sets contain zero. This packet does
not invent a strict CE-to-ordered-cochain DGA map. It reuses only the named
cohomology-class/ambiguity identification. In particular strict associativity
of ordered cup products coexists with nonzero higher comparison obstruction;
operation law and full coherent structure remain separate evidence.

## 4. Verification, bounds and handoff

`apoly/theory312_rank_laws.py` is standard-library exact rational arithmetic.
The generic finite DGA checker validates coefficient types, grading, d²,
unit, Leibniz, associativity and every contraction identity. It computes
kernel generators as columns of 1-ip; these span ker p because pi=1. Testing
both products with every ambient basis vector therefore certifies the whole
two-sided-ideal condition, not selected products. The tree evaluator accepts
arities 2..6, but the strictness proofs are all-arity. Booleans/floats and
ill-shaped tables are rejected. No external search or corpus mirror is used.

Run:

    python -m unittest discover -s tests -p 'test_theory312_rank_laws.py' -v
    python apoly/theory312_rank_laws.py
    ./lean-env.sh lake env lean EnvLean/Theory312RankCore.lean

The Lean kernel prints no axioms for interchange or tree-root killing and
only propext for affine separation. There is no sorry/admit/custom axiom.
The first unoptimized dense rational test process was stopped for runtime;
the sparse exact rewrite passes the complete suite in seconds. It did not
fail a mathematical assertion. The companion receipts preserve the actual
finite bounds, source/version pins, authority classes and automatic_promotions=0.

Remaining debt: arbitrary-arity affine lower-component moduli; a generic
Hom-complex obstruction solver when b1 is nonzero; native geometric/cochain
strict comparison maps beyond the retained class comparison; fully typed
2-categorical formalization; formal transfer theorem and exact rational
matrix certificates. No benchmark hard gate or atlas authority is changed
by this advisory packet. Campaign recurrent lanes are integrated by the root
agent, separately from this bounded rank-lane work.
