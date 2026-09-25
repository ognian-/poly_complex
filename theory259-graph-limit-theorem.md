# A fixed graph separates ordinary limit comparison from derived-limit debt

Let G be a fixed finite oriented graph, with v vertices, e edges and c
components, and put b=e-v+c. Loops and parallel edges are allowed. Choose a
rooted spanning forest once. For **any** abelian group A, ordinary graph
cochains have a coefficient-natural integral strong deformation retraction

    C*(G;A)  ⇄  A^c in degree 0 ⊕ A^b in degree 1.

The differential on the right is zero. This assertion concerns ordinary
untwisted graph cochains, not an arbitrary cellular complex, local system,
condensed completion, or graph-changing tower.

## Proof of the coefficient-natural retraction

For a vertex potential f, subtract its value at each component root. Tree-edge
differences recover the resulting potential uniquely by signed path sums.
For an edge cochain a, let h(a) be the root-zero potential whose tree-edge
differences equal a on the tree. Then a-dh(a) vanishes on all tree edges and
is freely specified on the b non-tree edges. Root evaluation, path sums,
zero extension from non-tree edges and subtraction define the retraction,
section and homotopy. They have integer entries and use no division.

Thus these identities hold for every A, and every homomorphism A→A' commutes
with all the chosen maps. This is coefficient naturality; changing the forest
changes the displayed splitting, so graph-automorphism equivariance is not
claimed. This argument is also the integral mechanism behind the finite
Z/n receiver, with n composite or one allowed.

## Arbitrary towers: ordinary and derived statements

Let A_n be any countable inverse sequence of abelian groups with specified
bonding homomorphisms. Apply the SAME forest maps at every stage. Taking the
ordinary inverse limit preserves their explicit identities, irrespective of
exactness of the limit functor. Finite products commute with inverse limits.
Consequently

    H^0(lim C*(G;A_n)) = (lim A_n)^c,
    H^1(lim C*(G;A_n)) = (lim A_n)^b.

The usual comparison with lim H^q is an isomorphism here **without a
surjectivity or Mittag-Leffler hypothesis**. The shared integral contraction,
not an assertion that inverse limits are always exact, is the reason.

For derived limits, the countable abelian-group Roos model is the two-term
product map Δ(a)_n=a_n-f_(n+1)(a_(n+1)). Its kernel is lim and cokernel is
lim¹; higher derived limits vanish. This standard model and the
Mittag-Leffler vanishing criterion are source-authorized by
[Stacks, Lemma 15.88.1](https://stacks.math.columbia.edu/tag/07KV), accessed
2026-09-25. No new claim about derived limits in arbitrary categories follows.

The coefficient-natural retraction commutes with Δ on products and hence
with its signed two-column total complex. Explicitly use
R^k=P^k⊕P^(k-1), D(x,y)=(dx,Δx-dy), and H(x,y)=(hx,-hy).
Then DH+HD=1-IP because Δh=hΔ; the minus sign is essential.
The stable source lemmas are [07KW](https://stacks.math.columbia.edu/tag/07KW)
and [07KX](https://stacks.math.columbia.edu/tag/07KX).
Equivalently, it is a homotopy
equivalence of towers before applying Rlim. Therefore, with the chosen forest,

    Rlim C*(G;A_n) ≃ (Rlim A_n)^c ⊕ (Rlim A_n)^b[-1],
    H^0 = (lim A_n)^c,
    H^1 = (lim¹ A_n)^c ⊕ (lim A_n)^b,
    H^2 = (lim¹ A_n)^b.

The split is coefficient-natural for the chosen graph contraction. The
[-1] is the cohomological shift placing A in degree one. The sum is not
claimed canonically equivariant under arbitrary graph symmetries.

## An actual nonzero residual

Take a triangle plus an isolated vertex: c=2,b=1. Let each A_n=Z with bonding
map multiplication by six. Then lim A_n=0. The map from product sequences
y to sum_(n≥0)6^n y_n modulo Z identifies coker Δ with Z_6/Z:
telescoping sends Δa to a_0; if the sum is integral, successive integer
tail quotients construct a preimage under Δ; base-six digits prove
surjectivity. The constant sequence y_n=-1 gives the nonzero class 1/5.

Thus ordinary limit graph cochains are zero, while derived-limit cohomology
is (Z_6/Z)^2 in degree one and Z_6/Z in degree two. This is a sharp witness
that **finite free stages and ordinary cohomology-limit comparison do not
eliminate derived completion debt**. For surjective Z/5^(n+1)→Z/5^n the
lim¹ terms instead vanish and the ordinary and derived answers agree.

## Origin and scope

This receiver-local synthesis joins the new integral forest constructor,
signed totalization, independently authored tower questions and the mirrored
oplax-limit paper's warning to distinguish a comparison map from equivalence.
The proof is manual, reviewed, and not a Lean formalization or a claim of
literature novelty. Search exposed bounded constituent interfaces; it did not
prove this statement. It opens a useful ordinary/derived comparison adapter
for the condensed-adjacent line but does not discharge a solid/perfectoid,
unbounded realization or benchmark obligation.

## Sharp hostile: arbitrary chain bonding on the same graph

An interval with one loop has cochains d(a,t)=(t,0), with a the root value,
t the endpoint difference and the second edge coordinate the loop. Let
F0(a,t)=(a,3t), F1(x,y)=(3x+y,y). These commute with d and induce identity
on both cohomology groups Z. They are not induced by a coefficient map.
In their ordinary inverse limit t=0, y is constant, and
2x_n+y=3(2x_(n+1)+y) forces 2x_n+y=0. Thus only even y occur: the
comparison H1(lim C_n)→lim H1(C_n)=Z has image 2Z. Coefficient-induced
bonding is a genuine guard, not just a convenient proof choice. The full
independent derivation and further equivariance/higher-cell hostiles are in
[the skeptical review](theory259-graph-limit-review.md).
