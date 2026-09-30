# Theory327 — a variance-correct derived Artin tower and its limits

Baseline `178580730367ed6e159134840d6da87153a1aced`. This constructs the
coordinate family's actual derived comparison, beyond its inherited group
dimension/rank census. Blind packets were frozen before source intake.
`automatic_promotions=0`; no specified perfectoid site or effective descent
is constructed.

## 1. Named geometric and coefficient hypotheses

Let `A=E^g` be a complex abelian variety with marked oriented topological
torus coordinates, `B=E^b times {0}` and
`P=i_* F_ell[b]`, where ell is prime and `0<=b<=g`. Cohomology is ordinary
complex-topological cohomology here. Proper algebraic étale comparison is an
additional standard source input if this is regarded on the étale site.
The source's general theorem permits algebraically closed k of any
characteristic different from ell, middle perversity and constructible
`F_ell` coefficients; that broader native construction is source-scoped,
not independently proved by the complex coordinate calculation.

Mark the Tate basis compatible with B and let

```text
S=F_ell[[x1,...,x2g]], x_i=[gamma_i]-1,
S_n=S/(x_i^m for all i), m=ell^n,
M=S/(x1,...,x2b),
K=Koszul_S(x1,...,x2b), K^{-r}=S tensor wedge^r F_ell^(2b).
```

The regular sequence resolves M. The completed transform is represented by
the fixed finite-free complex `C=K[-b]`. Its finite level is
`C_n=K tensor_S S_n[-b]`, not an underived tensor of its cohomology.
The map from level n+1 to n is the degreewise quotient on S_n, with the
same exterior basis and the same differential x_i. Consequently its outer
bonds are actual strict chain maps; their compositions are the literal
quotient compositions.

## 2. The native finite-level comparison is trace compatible

The tautological rank-one S_n local system on A has monodromy `1+x_i`.
Its restriction to B has monodromies for the first2b marked coordinates.
The standard cubical universal-cover resolution of the real2b torus computes
its cochains by the cochain Koszul complex on x_i. Complementing exterior
indices using the fixed orientation identifies it with `K tensor S_n[-2b]`;
the perverse shift [b] gives exactly `C_n=K tensor S_n[-b]`.
This is an **S_n-linear derived model**, including its nonsplit chain data.

For the multiplication cover `[m]:A->A`, S_n is the regular representation
`F_ell[A[m]]`, since `(1+x)^m-1=x^m` in characteristic ell.
Choose the marked lift so the regular representation is realized on sheet
basis vectors. Its local system is `[m]_*F_ell`; the finite-cover projection
formula gives a native derived comparison

`C_n ~=RΓ(A,[m]^* P)`.                                  (1)

Reduction `S_(n+1)->S_n` sends a sheet basis vector to its reduced sheet.
On pushed-forward local systems this is the fibre-sum **trace** map, not
replication pullback. The cellular comparison is natural for these quotient
local systems, so (1) commutes with actual trace bonds at every level. This
is a chain comparison with variance, orientation, marking and shift retained,
not just equal cohomology dimensions.

The mirrored source proves this projection-formula comparison for arbitrary
constructible complexes in `lem:finite-level`, and perfect completed-transform
base change in `lem:FM-finiteness`; its diagram explicitly uses trace. For
the marked complex coordinate family, the cellular argument above independently
constructs the finite-free transform. The source's general étale finiteness
foundations and universal vanishing theorem remain source-scoped.

## 3. Explicit cycles and the first linearity hostile

In one coordinate, the two-term chain `S_n --x-->S_n` has H0 represented
by1 and H1 represented by `x^(m-1)`. Tensoring these elementary calculations
over the coefficient field gives, in Tor degree r,

`H^(b-r)(C_n) ~= wedge^r F_ell^(2b)
          tensor F_ell[x_(2b+1),...,x_(2g)]/(x_i^m)`.

Explicit cycles multiply `x_i^(m-1)` for each exterior index i in the
chosen subset. Every differential kills its selected coordinate at exponent
m. Quotient to the prior level kills each positive-r cycle because
`ell*m-1>=m`; r=0 survives by the transverse quotient. Thus the trace
transition is zero on positive Tor and is the transverse group-algebra
quotient on Tor0, with perverse degree `i=b-r` and ordinary degree `2b-r`.
In the g=2,b=1,ell=2 pilot, Tor-ordered dimensions are `(4,8,4)` and
trace ranks `(4,0,0)`; **ordinary-degree**-ordered trace ranks are `(0,0,4)`.
Reversing this ordering would silently swap the two surviving ends.

These cycle sections are linear over the transverse truncated ring and over
F_ell. For b>0 they are **not S_n-linear**: H0 is killed by x1, but its
chosen representative1 in K degree0 is not killed by x1 when m>1. The
finite-free Koszul complex, not this split section, is the canonical derived
S_n model. We do not promote a field-level cohomology splitting to an
S_n-linear splitting. The section is strict across the trace tower: positive
Tor maps are zero and its representatives reduce to zero, while Tor0's
constant section commutes with transverse quotients. The n=0 level m=1
is harmless; x=0 there and the next positive-Tor representative still dies.

## 4. Actual derived inverse limit and valid exchange

The ideals `(x_i^(ell^n))` are cofinal with maximal-ideal powers, since

`m_max^(2g(m-1)+1) subset (x_i^m) subset m_max^m`.

Hence `lim S_n=S`. Degreewise quotient bonds are surjective, so their
countable derived inverse limit has no lim1. C is one **fixed bounded
finite-free complex**. Its finite direct sums and differential therefore
commute with the actual inverse limit; equivalently C is perfect and its
tensor functor is dualizable and preserves limits in D(S). This proves
the canonical exchange and realization

```text
C tensor_S^L Rlim S_n -> Rlim(C tensor_S^L S_n) is an equivalence,
Rlim_trace RΓ(A,[ell^n]^*P) ~= C ~= M[-b].                 (2)
```

There is precisely one cohomology module, M, in degree b. We did not exchange
an arbitrary nonperfect tensor with a limit or infer the result from the
finite numerical census. The finite-level cohomology systems independently
have no lim1: positive Tor bonds are already zero (Mittag–Leffler with image
zero), and the surviving transverse quotient system is surjective. This
second route checks the degree b result. Growing dimensions at finite levels
and dying positive-Tor bonds coexist without contradiction.

## 5. The opposite variance and dual limit

At finite level the inverse image of B is indexed by
`T_n=(Z/ell^n)^(2(g-b))`. In ordinary degree j, pullback is replication
on component functions multiplied by `ell^j`, while trace is component
fibre-sum multiplied by `ell^(2b-j)`. Modulo ell, pullback survives only
j=0 and trace only j=2b. Poincaré pairing in complementary degrees makes
them transposes; P is Verdier self-dual with the fixed orientation (Tate
twists are suppressed only over the named algebraically closed field).

Let `T=Z_ell^(2(g-b))` and let `LC(T,F_ell)` be its locally constant
functions with the discrete/inductive-limit structure. Actual pullback bonds
give

`colim_pullback RΓ(A,[ell^n]^*P) ~=LC(T,F_ell)[b]`.        (3)

Its only cohomology is degree -b, not +b. Filtered colimits of vector spaces
are exact; every positive ordinary-degree class dies in one step. The
cohomological amplitude is uniformly finite. The finite sheet pairing
identifies the dual of replicated functions with trace-reduced group-ring
coefficients. Thus

`RHom_Fell(LC(T,F_ell)[b],F_ell)
                    ~=F_ell[[T]][-b]=M[-b]`.             (4)

This is the dual of a discrete colimit; its inverse-limit topology is retained.
Conversely continuous duality from the compact inverse limit to the discrete
field returns LC. No continuous and algebraic duals of arbitrary topological
modules are equated. For b=0, constants pull back nontrivially; the positive
degree vanishing claim is vacuous, and the whole transverse limit remains.

## 6. Source pins, exact tests and guard boundary

Read-only post-blind source: `2609.35404v1`, submitted 2026-09-28.
Archive SHA256
`b8c5104619371758c5200ea330905842429f71bea96f44b74cffcbef1994b14a`;
`source/main.tex` SHA256
`81028ad89623c6eaf9038fa93f10d1b384a2808b507579e0bf6aca94c6d1157d`.
Read sections: statements A–C (lines124–206), conventions/group algebra,
tautological system and finite/perfect-base-change lemmas (438–650), complete
tower-vanishing proof (683–767), and the coordinate example near1345.
The rest of the characteristic-cycle/Betti-bound proof was not reconstructed.
The source's uniform general exponent uses an Artin–Rees constant for an
actual bounded free resolution; coordinate e=1 is not substituted for it.

`apoly/theory327_artin.py` supplies strict `fixture()/receive_packet()`;
the finite budget is `(ell^(n+1))^(2g)*2^(2b)<=1024`, g<=2, n<=2.
Exact tests independently form differential matrices, verify d²=0,
compute mod-ell homology ranks, verify the quotient chain square and the
cycle sections, and reject changed coefficient/variance/degree/site and
unknown fields. `theory327-artin-evidence.json` records the finite companions.
The written limit proof is unbounded in n; the computation is not.

This gives a native `DerivedTraceTowerComparison` and a fixed-perfect-complex
`TensorLimitExchange` in D(S), plus the opposite-variance colimit. It does
not identify S with Theory271's `Z[t,(1+t)^-1]` solid receiver, assert that
ordinary-to-solid embedding preserves infinite products, construct a p-adic
perfectoid tower over a specified untilt, or supply effective ComparisonNerve
descent. Theory271's all-solid scoped exchange remains intact and distinct.
The remaining geometric transport is a missing producer, not a theorem that
such realization is impossible. Broad standing condensed gates remain open.
