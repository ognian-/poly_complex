# Work 325 — Polynomial Branch-Profile Transport Theorem

Status: complete. Date: 2026-08-29.

## Theorem

Let `f:P1_C -> P1_C` be a nonconstant polynomial of degree `n`.  At a finite
point `c`, write

```text
f(c+s)-f(c)=a_c s^(e_c)+...,
beta_b=sum_(f(c)=b)(e_c-1).
```

Then the following are connected by exact, separately typed adapters:

```text
ord_c(f')                              = e_c-1,
ord_b Disc_t(f(t)-x)                   = beta_b,
cycle defect of local monodromy M_b    = beta_b,
rank(P_b-I)                            = beta_b,
nearby rank minus branch-stalk rank    = beta_b,
normalized local cone excess           = beta_b.
```

The cellular carrier is the coned-cycle attachment with boundary `P_b-I`;
the branch stalk is the cycle-indicator invariant space.  At infinity,
`e_infinity=n`, so the finite budget `n-1` and infinity budget `n-1` give
`2n-2`.  The normalized large-boundary period of `f'/f` and generic cellular
degree both give `n`.

For ordered positive meridians including infinity,

```text
M_1...M_m=I.
```

With column vectors and right Fox derivatives, `d1*d2=0`; transitivity gives
twisted homology `(1,n(m-2)+1,0)`.  Hurwitz moves and their braid, distant,
inverse, and conjugation coherences preserve the product and Fox homology.

If `f=h o g`, the intermediate coordinate and its blocks are retained:

```text
e_f-1=(e_g-1)+e_g(e_h-1),
B_f=h_*B_g+deg(g) B_h,
Mon(f) <= S_deg(g) wr S_deg(h).
```

The exact leading-unit discriminant product, pullback cone angle `2*pi*e`,
inverse pole exponent `(e-1)/e`, multi-seam elimination, and Fox subdivision
laws are included as typed clauses.  Twenty symbolic proof steps establish
the theorem for all complex polynomials; the fixtures are witnesses, not the
source of generality.

In positive characteristic, the boundary is explicit: for separable smooth
maps `df` and the discriminant measure the different exponent `delta`, while
inertia cycle defect sees `e-1`; equality is the tame case.  Hasse jets recover
local multiplicity, and inseparable maps do not acquire sheet monodromy.

```text
theorem  polynomial-branch-profile-transport/v1
theorem digest  fc4fab00db1e9c29f4a085fa667dd77f2ffefa0191654003c738c4b805a09fc4
report   Coh_poly/work325-branch-profile-transport-theorem/v1
digest   47a08cc6d3a9b3428230a2e8d7660bc3286a6336c39136c5e67511615abc2f8b
source   3ed8ffb47d73544574eeb82b24616f3cf577a0109c713af3bfd81d7170007c24
```

The theorem does not identify its carriers, claim a general sheaf theorem,
or manufacture an ETP constructor.

**Freeze evidence, not ontology.**
