# Theory297 — higher comparison on a glued 3-sphere and a formal geometric receiver

Advisory construction at baseline `2f35de45688e7b3626891f539dc7034583c61316`.
The exact coefficient field is Q. Vertex order, shifted degrees and every
local operation are inherited unchanged from Theory296. No permutation
naturality, integral comparison or solid topology is inserted.

## 1. A genuinely glued receiver with nontrivial higher data

Let K=boundary Delta^4 on the ordered vertices 0<1<2<3<4. Its five facets
are the four-element subsets, each oriented by increasing order. The chain
counts are (5,10,10,5), the three differential ranks are (4,6,4), and the
rational Betti numbers are (1,0,0,1). This is a glued 3-sphere, not a single
simplex or a contractible duplicate-facet test.

For a face sigma of K write e_sigma for its global indicator cochain.
Apply the all-dimensional comparison by restricting to all facets and
gluing actual common-face coefficients. The inherited gauge gives

    f3(e01,e01,e012) = (25/72)e012,
    f3(e01,e01,e0123) = (1/10)e0123.                       (1)

The first value is actual degree-two boundary data: tetrahedra 0123 and
0124 BOTH restrict to 25/72 on their shared triangle 012. It is not a
vanishing-boundary top-cell example. The second is nonzero degree-three
data. Both satisfy the directed comparison identities, their inverse
identities, and the global higher-operation identities by face restriction.
The companion code tests these equations on every facet. Deliberately
changing the shared triangle value on facet 0124 is rejected by the literal
gluer.

## 2. Compatible polynomial forms are an actual geometric receiver

Define A_PL(K;Q) concretely as the differential graded Q-algebra of tuples
of polynomial differential forms on the affine barycentric tetrahedra,
one form for each facet, agreeing by pullback on every common face.
Products and differential are facetwise. Restricted to the real standard
simplices these are piecewise-polynomial differential forms on |K|.
This is a specified geometric receiver, not a cast into an unspecified
partial-cochain or transversality category.

The Theory296 maps W, I, H commute with all increasing face restrictions,
so they act on these compatible tuples. Their identities hold facetwise
and therefore globally:

    IW=1, dH+Hd=1-WI, IH=HW=H^2=0, H(1)=0.               (2)

There is no extension problem for arbitrary boundary forms here: the
input space is explicitly the compatible tuples, and the prescribed local
operators preserve them. Identity (2) provides a chain contraction from
A_PL(K;Q) to global simplicial cochains. In particular W and I are global
quasi-isomorphisms, with H a specified homotopy.

Use the unchanged local tree recursion

    L1=W, Vn=sum_(i=1)^(n-1) (-1)^degree(Li) Li wedge L_(n-i),
    Ln=H Vn, b_n=I Vn.

Every term is face-natural. Hence all L_n land in A_PL(K;Q), not merely in
independent form spaces on the facets. The inherited transfer theorem and
joint injectivity of facet restriction prove that

    L:(C*(K;Q),b^W) -> A_PL(K;Q)

is a strictly unital A-infinity quasi-isomorphism with linear part W.
This conclusion uses the inherited, source-checked transfer theorem; the
geometric compatible-tuple passage is proved here. It is not an assertion
that a nonlinear map of cochains is a strict DGA map.

Higher form data is nonzero as well. On facet 0123, use barycentric affine
coordinates x1,x2,x3 and the inputs e01,e12,e23. Then

    L3 = (1/12)[x1*x2*(1-x1-x2) dx3
                       +x1*x2*x3(dx1+dx2)].               (3)

It is zero on every face of that tetrahedron and glues to zero on the other
four facets. This is a nonzero relative polynomial one-form, not a newly
invented cochain coefficient. Another tested packet (e0,e01,e12) has
nonzero degree-zero L3 on the two tetrahedra sharing 012; their restrictions
agree on that triangle. The code directly checks the full A-infinity
morphism residual into polynomial forms on these packets.

Let F:C_W->C_AW and G its inverse be the inherited comparison. Then
J=L composed with G gives a geometric A-infinity receiver for ordered AW
cochains, with actual components

    J_n=sum_(ordered compositions n=n1+...+nk)
             L_k(g_n1,...,g_nk).

The equality J F=L follows by composing actual bar maps, not by comparing
only their induced cohomology rings.

## 3. The coefficient-adic completed map has the same receiver

For either cochains or polynomial forms take the direct-sum tensor bar
module M, then its CENTRAL coefficient completion

    M[[h]]=lim_N (M tensor Q[h]/h^N).

Each coefficient of h is a finite sum of finite words. Every uncompleted
bar map above sends a finite word to a finite sum, since each fixed arity
has finitely many ordered compositions and polynomial operations. Thus
F,G,L,J and the differentials extend coefficientwise to continuous maps
on this h-adic restricted product. All identities, including

    G_hat F_hat=F_hat G_hat=1,  J_hat F_hat=L_hat,

hold coefficientwise. The geometric target for J_hat and L_hat is now the
completed tensor coalgebra of the SPECIFIED A_PL(K;Q) coefficient complex.
L_hat remains a map into that geometric model, not an isomorphism onto its
underlying bar module. The coproduct takes values in the h-adically
completed tensor product, as in Theory296.

The exact receipt checks h-adic jets containing the first word in (1)
on both tetrahedra meeting along 012, with inverse and truncation
compatibility. The written coefficientwise argument supplies all orders;
the finite precision-five computation does not supply that quantifier.

The topology is not the polynomial-degree topology, a Banach topology,
an I-adic native topology, or a p-adic/solid topology. Evaluation at h=1
is neither claimed nor generally defined: h^N times a fixed nonzero word
tends to zero h-adically but would have constant nonzero image under that
putative continuous specialization. A smooth-form comparison or geometric
partial-cochain construction with transversality constraints remains a
different receiver problem.

## 4. What advanced and what did not

The all-dimensional theory is now exercised on nontrivial topology with
literal higher boundary and top-cell values, nonzero higher polynomial
forms, and compatible completed maps into an explicitly geometric rational
model. Existing simplex operations, inverse gauge and augmentations are
unchanged. This is no integral Work2 comparison and no native solid
completion theorem; the three coefficient/topology domains remain distinct.
No additional source intake is needed beyond the pinned inherited transfer
input, and `automatic_promotions=0`.
