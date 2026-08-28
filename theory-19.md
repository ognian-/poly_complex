# Theory 19 — Higher-Power Degree, Ramification, and Monodromy

Status: promoted theory from Works 299–312.  Date: 2026-08-28.

## 1. Promoted theorem

Let `n>=1`, let `k` have characteristic zero, and set

```text
A=k[x],  B=k[t],  q_n^*(x)=t^n.
```

For integral cellular statements use `Z`; for analytic continuation and
normalized periods use germs on `C*`.  Then the following data are connected
by the explicit adapters below:

```text
relative cotangent       [B --n t^(n-1)--> B dt]
ramification order       n-1
discriminant             (-1)^(n(n-1)/2+n-1) n^n x^(n-1)
cellular degree          n
dlog degree              n
root/factor monodromy    P_n
polygon incidence        P_n-I
symbolic rank at N       nN-1
augmentation determinant (-1)^(n-1)n.
```

The relative complex is acyclic on `t!=0`.  At `t=0` its fiber homology is
zero for `n=1` and `(k,k)` for `n>1`.  The total graph `t^n-x=0` is smooth in
every characteristic because its derivative in `x` is `-1`; ramification of
the projection is not singularity of the graph.

On the puncture, one positive base loop cyclically permutes the `n` ordered
roots.  The coned `n`-gon realizes the same permutation through its boundary
matrix, maps its boundary generator with degree `n`, and kills that generator
when its faces are attached.  The resulting statements are not merely
parallel numerical observations: they commute through chain maps, period
pairings, deck-quotient maps, and symbolic elimination.

This is the **Higher-Power Degree–Ramification–Monodromy Theorem**, identifier
`higher-power-degree-ramification-monodromy/v1`.

## 2. The algebraic carrier

Present `B` over `A` by the relation `f=t^n-x`.  The conormal arrow is

```text
I/I^2 -> Omega_(A[t]/A) tensor B,
[f]   -> n t^(n-1) dt.
```

Thus the relative cotangent complex is the displayed two-term complex.  In
characteristic zero its multiplier is a unit after localizing at `t`, while
its branch fiber is the zero map for `n>1`.  Its vanishing order is `n-1`.

The absolute differential retains the omitted base direction:

```text
df=(-1, n t^(n-1)).
```

The first coordinate prevents the graph from becoming singular even when the
relative differential vanishes.

Ordered roots give

```text
y^n-x = product_(j=0)^(n-1) (y-zeta_n^j r),   r^n=x,
```

and the resultant/root-difference calculation gives

```text
Disc_y(y^n-x)
 = (-1)^(n(n-1)/2+n-1) n^n x^(n-1).
```

The discriminant order and derivative order are both `n-1`, but they are
valuations on different algebraic objects.  Their equality is an adapter to
an integer, not an identity of carriers.

## 3. The object-per-dimension cellular carrier

Let the source disk have center `c`, boundary vertices `p_i`, radial edges
`r_i`, boundary edges `e_i`, and triangular faces `f_i`, indexed by `Z/n`.
Orient them so that

```text
partial r_i = p_i-c,
partial e_i = p_(i+1)-p_i,
partial f_i = r_i+e_i-r_(i+1).
```

Map all boundary vertices to the base boundary vertex, all radial edges to
one radial edge, all boundary edges to one loop `e`, and every face to `F`.
This is a chain map and telescoping gives

```text
partial(sum_i f_i)=sum_i e_i,
q_*(sum_i e_i)=n e,
q_*(sum_i f_i)=n F.
```

Consequently the boundary has `(H0,H1)=(Z,Z)` and the filled disk has
`(H0,H1,H2)=(Z,0,0)`.  Dimension is doing genuine work here:

- dimension zero carries sheet states;
- dimension one carries cyclic transport and its cycle;
- dimension two carries the attachment that kills that cycle;
- the relative two-term algebraic complex separately records failure of the
  projection to be infinitesimally invertible.

The strongest literal bridge of the campaign is

```text
partial_1 on the boundary n-gon = P_n-I.
```

It holds column by column: both send occurrence `j` to
`p_(j+1)-p_j`.  This gives object-per-dimension substantially more traction
than a decorative grading: the 1-dimensional incidence is the monodromy
boundary, and the 2-dimensional attachment records specialization across the
branch.

## 4. Nearby/branch data and its exact boundary

For `V=k^n`, let `P_n` be the regular cyclic permutation, let
`eta(1)=(1,...,1)`, and let `epsilon(v)=sum_i v_i`.  Then

```text
0 -> k --eta--> V --(P_n-I)--> V --epsilon--> k -> 0
```

is exact over every field.  Therefore both kernel and cokernel of `P_n-I`
have dimension one.  A permutation with `c` cycles has dimensions `(c,c)`;
the identity control has `(n,n)`.

The sequence does not automatically split.  Since

```text
epsilon eta=n,
```

averaging gives a retraction only when `n` is invertible.  When `char(k)|n`,
the invariant line lies inside the augmentation kernel.  This finite stalk
calculation is exact, but it is not promoted to a general constructible-sheaf
theorem.

## 5. Dlog, cellular degree, and the period adapter

In characteristic zero,

```text
q_n^*(dx/x)=d(t^n)/t^n=n dt/t.
```

Normalize the period of `dlog` on a positive boundary generator by `2 pi i`.
The cellular and de Rham directions then meet in the typed square

```text
<q_n^* dlog(x), gamma>
  = n
  = <dlog(x), q_(n,*) gamma>.
```

Forms pull back, cycles push forward, and the period pairs them.  The common
integer is therefore transported, rather than obtained by identifying
contravariant and covariant carriers.

## 6. EML, logarithms, roots, and ordered factors

On a chosen analytic germ,

```text
r_n(x)=exp(Log(x)/n)
```

is elementary and hence EML-decodable.  If the base loop has winding `w`,
then `Log` changes by `2 pi i w`, the logarithmic input of
`E(a,b)=exp(a)-Log(b)` contributes normalized cocycle `-w`, and

```text
w -> w mod n -> P_n^w
```

is the root action.  The same `P_n^w` permutes the occurrence-ordered linear
factors.  A source loop of winding `s` maps to base winding `ns`, so its root
sheet closes.  The discriminant winds `(n-1)w` times.

Three forgetful views are intentionally nonreflective:

- principal-value `Log` forgets analytic continuation;
- unordered factorization forgets the permutation;
- reducing the integer winding to a coefficient-field scalar may erase it.

EML supplies a uniform microscopic syntax for the root macro.  It does not by
itself supply the equational, branch, or topological theory proved here.

## 7. Composition retains the intermediate constraint

For

```text
t --q_b--> u=t^b --q_a--> x=u^a,
```

retain `u-t^b` and `x-u^a`.  Relative to `k[x]`, their conormal matrix is

```text
[ -b t^(b-1)       1 ]
[       0      -a u^(a-1) ].
```

It is a regular sequence, and

```text
det = ab t^(b-1)u^(a-1) = ab t^(ab-1).
```

This agrees with elimination to `x-t^(ab)`, dlog degree `ab`, and cellular
degree `ab`.  Ramification composes by

```text
ab-1=(b-1)+b(a-1).
```

Label an `ab`-sheet by `(j,i)` with flattened index `j+a i`.  One base loop
increments `j` and carries into `i`, producing a single `ab`-cycle.  This
mixed-radix action is not an unqualified tensor product `P_a tensor P_b`.

## 8. Fold, AD, conditioning, and jets

Factor the power map as an `n`-fold copy followed by an `n`-ary product.  On
the diagonal each occurrence contributes `t^(n-1)`, so forward copying and
reverse cotangent summation both yield

```text
Delta^T grad(product)=sum_i t^(n-1)=n t^(n-1).
```

This identifies the fold as the operation that assembles occurrence-local
derivatives into the relative differential.  On the puncture the relative
condition number is `n`, while the inverse absolute derivative has pole order
`n-1`.  Cotangent fiber homology detects branch rank loss but does not measure
the magnitude of that conditioning.

In characteristic zero, the first nonconstant ordinary branch jet of `t^n`
is order `n` and has value `n!`.  The modular control sharpened the boundary:
ordinary branch derivatives lose this degree signal whenever `p<=n`, even
when `p` does not divide `n`.  Hasse derivatives retain it:

```text
D^[r](t^n)=binomial(n,r)t^(n-r),
D^[n](t^n)(0)=1.
```

This is a promising reopening toward divided-power and derived structures,
not a replacement for the cotangent carrier.

## 9. Symbolic scale and transformation geometry

On `N` cyclically indexed vertices with fiber `k^n`, place ordinary
differences on `N-1` edges and the complete transition on one seam:

```text
delta_(N-1)(v)=P_n v_0-v_(N-1).
```

Elimination gives the symbolic normal form

```text
delta_P ~ I_(n(N-1)) direct-sum(P_n-I).
```

For `N=10^12`, this proves

```text
rank(delta_P)=nN-1,  (dim H0,dim H1)=(1,1)
```

with zero ambient materialization.  Restriction, 256-tiling, cyclic
reindexing, seam transport, orientation reversal, and typed extraction act on
the schema.  A proper path has homology `(k^n,0)` and cannot see global
holonomy.

Two seams compose their transitions.  Thus two `P_n` seams give `P_n^2` with
`gcd(n,2)` cycles.  For odd `n`, `P_n^2` is conjugate to `P_n`, so it is the
same unpointed cyclic local system after relabeling; it does not preserve the
chosen ordered deck generator.  This separates unpointed topology from the
ordered-factor contract.

## 10. Cyclotomic and Fourier structure

Over characteristic zero,

```text
z^n-1=product_(d|n) Phi_d(z),
F^(-1)P_n F=diag(1,zeta_n,...,zeta_n^(n-1)).
```

Only `Phi_1=z-1` contributes to ordinary kernel and cokernel of `P_n-I`.
On the augmentation sector,

```text
det((P_n-I)|Aug)=(-1)^(n-1)n.
```

At `x=1`, the magnitude of the polynomial discriminant is the `n`th power of
this determinant's magnitude.  The common degree has now appeared as a local
Jacobian coefficient, a global degree, a period, a cycle length, a lattice
determinant, and a discriminant root-product.

If `n=p^s m` with `p` not dividing `m`, then in characteristic `p`

```text
z^n-1=(z^m-1)^(p^s).
```

The generalized block at eigenvalue one has length `p^s`.  Kernel/cokernel
dimensions remain `(1,1)`, so ordinary homology sees the invariant sector but
not the lost semisimplicity.

## 11. What unifies, and what does not

The campaign supports a precise unification principle:

> A complex can carry one conserved semantic charge through differently
> typed dimensional, infinitesimal, analytic, spectral, and symbolic views.

Here that charge is degree `n`.  Its carriers are linked as follows:

```text
occurrence fold -> relative derivative -> ramification valuation
       |                    |
       |                    -> discriminant order/root product
       v
cellular incidence = P_n-I -> nearby exact data -> symbolic seam
       |                    |
       v                    -> Fourier/cyclotomic sectors
cellular degree <-> dlog degree <-> log/root/factor continuation
       |
       -> composition tower and mixed-radix monodromy.
```

Factorization gains ordered monodromy and a spectral decomposition.  EML
gains a branch-aware geometric semantics for a derived root macro.  The fold
gains an exact occurrence-to-derivative role.  Object-per-dimension gains a
literal boundary/monodromy identity and a branch attachment.  The main
polynomial line gains discriminant and regular-sequence composition laws.

ETP remains a proof-relevant boundary rather than a semantic synonym.  The
plain cyclotomic factor certificate is exact, but no frozen ETP constructor
accepts its factor–Fourier signature.  The missing object is
`missing/cyclotomic-spectral-proof-cell/v1`.

## 12. Characteristic boundary

The theorem is not extended by slogan across coefficients.

| trigger | surviving fact | failed reflection |
|---|---|---|
| `p|n` | graph remains smooth; `rank(P-I)=n-1` | relative derivative and discriminant coefficient vanish |
| `p|n` | invariant/coinvariant dimensions stay one | averaging and Fourier semisimplicity fail |
| `p<=n` | Hasse order `n` remains visible | ordinary branch derivative jet loses `n!` |
| any finite `p` | reduced degree squares may commute | the residue does not reflect the integral degree globally |

Positive-characteristic algebraic de Rham cohomology is not asserted to have
the characteristic-zero one-dimensional normal form.

## 13. Promotion and reopening boundary

Promoted:

- the all-degree cotangent, ramification, discriminant, cellular, period,
  monodromy, composition, AD, symbolic, and cyclotomic formulas above;
- the literal polygon-incidence/`P_n-I` adapter;
- the characteristic-zero theorem and explicit modular controls;
- the distinction between ordered and unpointed monodromy.

Retained for discovery:

- a Hasse/divided-power adapter to cotangent and derived structures;
- a genuine constructible or sheaf realization with restriction and gluing;
- `missing/cyclotomic-spectral-proof-cell/v1`;
- metric and conditioning theorems beyond monomials;
- higher-dimensional coherence for independent transformations.

Not claimed:

- one ontology identifying cells, forms, stalks, germs, factors, and spectra;
- EML or ETP equational completeness;
- a general sheaf theorem from bounded stalk data;
- characteristic-independent reflection;
- materialization of the trillion-index family.

> **Freeze evidence, not ontology.**
