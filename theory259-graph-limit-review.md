# Theory259 skeptical review: fixed-graph coefficient towers

Verdict: the proposed ordinary and derived formulas are correct for a fixed
finite graph, with all bonding maps induced by the given homomorphisms of
abelian coefficient groups. Surjectivity and Mittag–Leffler are unnecessary
for these formulas. The direct-sum coordinates depend on a fixed rooted
spanning forest; coefficient naturality must not be called graph equivariance.
This is an advisory mathematical review, not an atlas or grammar promotion.
It is separate from the bulk source-role denominator, whose proof count stays
zero. `automatic_promotions=0`.

Reviewed on 2026-09-25. The relevant finite receiver snapshots are
`apoly/theory259_receivers.py`, SHA256
`dac1aa1504596b7922675aff95ebed4a137f4ef122d7bbb8e2208b8943d87d45`,
and `theory259-receivers.md`, SHA256
`68777588c4960fcaa739d37d2ac72fa68daae6d9ecbc1b221e5b3547d44e43e6`.
The argument below independently derives the needed identities rather than
inferring an infinite theorem from a finite modular test. No Lean verification
or execution of an infinite-limit constructor is claimed.

## 1. Integral forest retract, with exact variance

Let G have finite vertex set V, oriented edge set E, c connected components,
and no higher cells. Loops, parallel edges and isolated vertices are allowed.
Set b=|E|-|V|+c. Use cellular **cochains**

    C^0(G;A)=A^V,    C^1(G;A)=A^E,
    (df)(e)=f(head(e))-f(tail(e)).

Fix one root in each component and a spanning forest T. Let B=E\T be the
chords; |B|=b. For x in A^E define Sx at a vertex by the signed sum of x along
the unique forest path from that component's root to the vertex. All sums
are finite and all coefficients are 0, 1 or -1. Define

    i0: A^c -> A^V       componentwise constant functions,
    p0: A^V -> A^c       evaluation at the fixed roots,
    i1: A^B -> A^E       extension by zero on forest edges,
    p1: A^E -> A^B       restriction of x-dSx to B.

Along a forest edge, dSx equals x. Along any root-to-vertex path, integration
of df telescopes. Consequently

    Sd = 1-i0p0,          dS = 1-i1p1,
    p0i0 = 1,             p1i1 = 1,
    di0 = 0,              p1d = 0,
    Si1 = 0,              p0S = 0.

The identity p1i1=1 uses Si1=0: an edge cochain supported on chords vanishes
on every forest path. Thus i=(i0,i1), p=(p0,p1), and the degree -1 homotopy
h=S give

    pi=1,    dh+hd=1-ip,    hi=0,    ph=0,    h^2=0,

an integral strong deformation retract onto A^c in degree zero and A^b in
degree one, with zero differential. Applying the same integer matrices to
any abelian group preserves these identities; no tensor-exactness or
flatness hypothesis is being smuggled in.

For every homomorphism u:A'->A, coordinatewise u commutes with i,p,h and d:
homomorphisms commute with the displayed finite signed sums. The forest is
fixed independently of A. This is the exact naturality required below.

## 2. Ordinary inverse limit: no ML assumption

Let A_0 <- A_1 <- ... have arbitrary group homomorphisms u_n:A_(n+1)->A_n.
All graph cochain bonding maps are coordinatewise u_n. Write L=lim A_n.
Finite products commute with inverse limit, so degreewise

    lim C^*(G;A_n) = C^*(G;L).

Alternatively, coefficient naturality lets us apply lim directly to every
map and equality in the forest retract; limits preserve equations even when
they do not preserve arbitrary short exact sequences. Either argument gives

    H^0(lim C^*(G;A_n)) = L^c,
    H^1(lim C^*(G;A_n)) = L^b,

with all other groups zero. The canonical comparison
H^q(lim C_n)->lim H^q(C_n) is an isomorphism: under the coefficient-natural
forest coordinates it is the identity on L^c or L^b. The coordinate
presentation depends on the forest, but the assertion about this canonical
comparison does not. No division, surjectivity, completeness or ML condition
enters this ordinary statement.

## 3. Roos model and the essential homotopy sign

The external source input is limited and explicit. For countable towers in
ordinary abelian groups, the two-term product map 1-shift computes lim and
lim^1, with no higher derived limits. For towers of complexes, its shifted
mapping cone represents derived inverse limit. These precise model claims
are checked against [Stacks Project, tag 07KW](https://stacks.math.columbia.edu/tag/07KW)
and [tag 07KX](https://stacks.math.columbia.edu/tag/07KX), accessed 2026-09-25.
The concrete graph splitting below is independently derived from that model;
no solid, condensed, topological, sheaf-site or perfectoid identification is
imported from the citation.

Let P^q=product_n C^q(G;A_n), with differential d, and let

    delta(x)_n=x_n-u_n(x_(n+1)).

Use the explicit cohomological Roos total complex

    R^k=P^k directsum P^(k-1),
    D(x,y)=(dx, delta(x)-dy).

The relation d delta=delta d proves D^2=0. Product maps I=(i,i), P=(p,p)
are cochain maps because i,p commute with delta. The lifted homotopy is

    H(x,y)=(hx,-hy),

not (hx,hy). Indeed

    (DH+HD)(x,y)
      = ((dh+hd)x, (dh+hd)y + (delta h-h delta)x)
      = (x-IPx, y-IPy).

Coefficient naturality kills the mixed term. The side conditions also lift,
so this is a strong deformation retract of the explicit Roos total complex.
This argument needs a tower of actual cochain complexes and strictly
commuting coefficient maps; it does not pretend that arbitrary stagewise
quasi-isomorphisms constitute compatible tower data.

Put Q=product_n A_n and let delta_A:Q->Q be the coefficient 1-shift map.
After the retract, the entire complex is

    degree 0: Q^c,
    degree 1: Q^b directsum Q^c,
    degree 2: Q^b,

with D0(a)=(0,delta_A(a)) and D1(z,a)=delta_A(z). This directly yields,
writing M=coker(delta_A)=lim^1 A_n and L=ker(delta_A),

    H^0(Rlim C^*(G;A_n)) = L^c,
    H^1(Rlim C^*(G;A_n)) = M^c directsum L^b,
    H^2(Rlim C^*(G;A_n)) = M^b,

and zero elsewhere. The splitting is supplied by the chosen forest, not by
a claim that every Milnor short exact sequence splits canonically. It is
natural for morphisms of coefficient towers with G and the forest fixed.
The ordinary limit complex is not generally a model for this derived limit.

## 4. The multiplication-by-six example, including the cokernel proof

For A_n=Z with all u_n multiplication by six, compatibility forces a_0 to
lie in every 6^n Z, hence lim A_n=0. Let

    Z_6 = lim_n Z/6^n Z

as an abelian group, and let Z sit inside it by the ordinary diagonal map.
For b=(b_n) in product Z, the series

    Phi(b)=sum_(n>=0) 6^n b_n

converges in Z_6, even when the integers b_n are unbounded. Telescoping gives
Phi(delta(a))=a_0, because 6^(N+1)a_(N+1) tends to zero in this completion.
Thus Phi induces coker(delta)->Z_6/Z. Base-six digit expansions make this
map surjective. If Phi(b)=k is an integer, let

    s_n=sum_(j<n)6^j b_j,    a_n=(k-s_n)/6^n.

Each a_n is an integer: k-s_n reduces to zero modulo 6^n. Then
a_n-6a_(n+1)=b_n, proving injectivity on the cokernel. Therefore

    lim^1 (Z, times six) = Z_6/Z.

The constant sequence b_n=-1 maps to 1/5. Five is invertible in Z_6, and
1/5 is not an ordinary integer, so this is an explicit nonzero class. The
quotient here is in ordinary Ab; no Hausdorff topological quotient is asserted.

For a triangle with no filled two-cell, plus one isolated vertex, c=2 and
b=1. The ordinary limit cochain complex is zero. Its ordinary cohomology is
therefore zero, while the derived limit has

    H^0=0,    H^1=(Z_6/Z)^2,    H^2=Z_6/Z.

This verifies rather than contradicts the ordinary comparison theorem:
ordinary and derived limits are different functors. Stagewise finite freeness
does not annihilate lim^1.

## 5. Hostile controls and boundaries

**Coefficient naturality is not graph equivariance.** On a single interval,
root at its first endpoint. Then S(e)=(0,e). Flipping the two vertices moves
the chosen root and does not commute with this S. In fact an integral
vertex-flip-equivariant retraction Z^2->Z of the diagonal inclusion would
have form (a,b)->r(a+b), requiring 2r=1. No such integer r exists. Do not
claim an automorphism-equivariant integral SDR without additional data.

**Arbitrary cochain bonding can even break the ordinary comparison.** Take
the fixed graph with vertices 0,1, one oriented edge 0->1, and one loop at 1.
Write vertex cochains as (a,t), where a is the root value and t=f(1)-f(0),
and edge cochains as (x,y), with y the loop coordinate. Then

    d(a,t)=(t,0).

Use the same bonding maps at each stage:

    F0(a,t)=(a,3t),    F1(x,y)=(3x+y,y).

These are integral cochain maps since F1 d=d F0; they are not induced by one
coefficient homomorphism. Both induced cohomology towers H0=Z and H1=Z have
identity bonding. In the ordinary limit, t=0 and y is constant. Compatibility
for x gives 2x_n+y=3(2x_(n+1)+y), forcing 2x_n+y=0 at every stage. Thus y is
even, x=-y/2, and the comparison H1(lim C_n)->lim H1(C_n)=Z has image 2Z.
It is multiplication by two in natural generators, not an isomorphism. This
is a genuine failure of the comparison, not merely a different coordinate
choice. The term h delta-delta h need not vanish for these bonding maps.

**No automatic extension to higher-cell complexes.** Even the fixed free
complex Z --2--> Z in degrees 0,1, with coefficient tower (Z,times three),
has zero ordinary limit complex but constant cohomology tower H1=Z/2. The
canonical comparison is 0->Z/2. The graph's integral split differential is
doing real work; finite freeness of individual terms is insufficient.

**Keep the model and receiver fixed.** Infinite graphs require a specified
product/direct-sum support convention and fresh analysis. Changing graphs,
local systems, weighted/non-incidence differentials, higher cells, graph
maps, uncountable index categories, or categories without exact products is
outside this theorem. The finite formulas do not provide any site, topology,
completed tensor comparison, native geometric filler, or perfectoid object.

## Review conclusion

The claims are acceptable with the stated guards and the displayed minus sign
in the Roos homotopy. The graph retract and its compatibility are direct
integral arguments; the interpretation of the explicit countable Roos model
as derived inverse limit is source-scoped to ordinary Ab. A second bounded
reviewer independently checked the cone-homotopy sign and the distinction
between coefficient-induced and arbitrary cochain bonding, without consulting
held-out answer keys or rankings. This agreement is a check, not the proof.
