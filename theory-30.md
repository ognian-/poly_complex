# Theory 30 — The Completed Categorical Fold Tower

Status: additive theorem synthesis. Date: 2026-08-30. Predecessor:
theory-29.md.

## 1. The completed intersection has become categorical

Let

~~~text
A = Q[x,y],
W = x^3+y^4,
K = the Koszul stabilization of A/(x,y),
B = End_A(K).
~~~

Works 443–453 close five of Theory 29's seven principal frontiers. The
resulting diagram is

~~~text
CC^-_II(B)
    |  Psi = j sigma tr_nabla iota_*
    v
product-completed curved negative-cyclic bars
    | q                         ^ j
    v                           |
(Omega_A[[u]], dW wedge + u d)
    | r                         ^ s
    v                           |
Jac(W)[[u]] dxdy.
~~~

The first arrow is a theorem-backed cyclic Morita/HKR quasi-isomorphism. The
next two rows are explicit special deformation retracts. The six-dimensional
bottom object carries the canonical categorical pairing and the
suspension-corrected E6 Coxeter action.

This is the first point at which the matrix-factorization, completed
poly/bar, analytic, topological, and fold lineages meet on a common derived
carrier with explicit chain maps in both analytic reduction stages.

It is not a universal global theory. In particular, the inverse to Psi is
not displayed by corrected End(K) words, complex EML branches remain
unbuilt, and rapid-decay topology remains global input.

> **Freeze evidence, not ontology.**

## 2. Factorial HKR is a continuous deformation retract

Theory 29 had a strict projection and right inverse but no contraction of the
completed kernel. Works 444–446 close that gap.

Start with the ordered bar–Koszul special retract

~~~text
(p,I,H),
pI=id,
D H+H D=id-I p.
~~~

After filtered curvature/Connes perturbation, every correction raises
normalized bar length by two. Therefore the Neumann histories define
continuous maps into the product over bar lengths.

Let q be standard factorial HKR. The finite gauge

~~~text
F=qI=id+N,       N^2=0
~~~

is invertible. Set

~~~text
j=I F^-1,
H_q=(1-jq)H.
~~~

Then

~~~text
qj=id,
D H_q+H_q D=id-jq,
qH_q=H_qj=H_q^2=0.
~~~

Thus ker(q) is continuously contractible. The product-completed curved
negative-cyclic bar complex and the full twisted de Rham complex are
homotopy equivalent, not merely split as modules.

The factorial 1/2! is load-bearing. Omitting it scales the induced
two-variable pairing by four.

## 3. Coordinate order is resolved by an internal cell

The x-first and y-first corrected sections are not equal. Their first
difference occurs at perturbation weight two and contains 26 bar terms.
However,

~~~text
Delta=j_x-j_y
~~~

is a chain map into ker(q). The completed contraction supplies

~~~text
S=H_q Delta,
D S+S d=Delta.
~~~

Coordinate order therefore survives as presentation geometry while
disappearing from the derived comparison. This is the first clean instance
of the general principle:

~~~text
different geometric lifts of one fold
  = literal representatives upstairs,
  = one map after contracting the fold fiber.
~~~

The section is canonical up to the constructed internal homotopy, not as a
literal chain map.

## 4. The compact generator reaches the completed carrier

The rank-four factorization K gives the dg algebra B=End_A(K).

Work 448 constructs K^vee, K^vee boxtimes K, balanced evaluation, and the
virtual two-sided Morita bar kernel. At the generator, the unit and counit
triangles contract by the usual bar extra degeneracy. Dyckerhoff's
compact-generator and integral-transform theorems promote the construction
and identify

~~~text
K^vee tensor_B^L K
~~~

with the stabilized diagonal.

This explains why the unary cohomology algebra of B was insufficient:

~~~text
H(B) is exterior on theta_x,theta_y,
m_3(theta_x^3) records x^3,
m_4(theta_y^4) records y^4.
~~~

The categorical meaning sits in higher composition, not in additional unary
classes.

The negative-cyclic source is the composite

~~~text
CC^-_II(B)
  --iota_*--> CC^-_II(MF(A,W))
  --tr_nabla--> (Omega[[u]],-dW wedge+u d)
  --sigma-->    (Omega[[u]],+dW wedge+u d)
  --j-->        completed bars.
~~~

Here

~~~text
sigma(omega u^n)=(-1)^(deg(omega)+n) omega u^n.
~~~

The first map is Morita, the affine connection/supertrace map is the
chain-level second-kind HKR quasi-isomorphism of Chung–Kim–Kim, and j is
the completed section just constructed. Consequently

~~~text
Psi=j sigma tr_nabla iota_*
~~~

is a negative-cyclic quasi-isomorphism. The use of complexes of the second
kind is structural: their Hochschild-length product totalization is exactly
the completion independently forced by the curvature recursion.

The six inverse homology classes exist through Psi; explicit corrected
End(K) bar-word representatives remain a chain-model refinement.

## 5. The categorical pairing is exactly negative residue

For the ordered basis

~~~text
1, y, y^2, x, xy, xy^2
~~~

the Grothendieck residue form is

~~~text
Res(x^a y^b, x^c y^d)
  = 1/12  if a+c=1 and b+d=2,
  = 0     otherwise.
~~~

Its rank is six and determinant is -1/2985984. Brown–Walker's comparison
constant in n=2 variables is

~~~text
(-1)^(n(n+1)/2)=-1.
~~~

Therefore

~~~text
eta_MF = -Res,
K_W(Ia,Ib) = -u^2 K_MF(a,b).
~~~

This is an exact normalization statement, not equality up to an unknown
scalar. Pulling it through the completed fold gives a form whose radical is
precisely the contractible HKR kernel on every materialized prefix.

The pairing promotion uses isolation and properness. It does not follow from
the completed HKR retract alone.

## 6. Product monodromy and Coxeter are separated correctly

Weighted coordinate scaling

~~~text
x -> zeta_12^4 x,
y -> zeta_12^3 y
~~~

acts slotwise on every completed bar length and preserves b, curvature
insertion, B, and the completion. On E6 top modes its exponents are

~~~text
(7,10,1,11,2,5) mod 12
~~~

and its characteristic polynomial is

~~~text
t^6-t^5+t^3-t+1.
~~~

This is the raw Thom–Sebastiani product monodromy. Work 452 detects the
one-fold suspension correction:

~~~text
C=-T_weight.
~~~

The corrected exponents are

~~~text
(1,4,7,5,8,11),
~~~

whose sorted list (1,4,5,7,8,11) and characteristic polynomial

~~~text
t^6+t^5-t^3+t+1
~~~

are the integral E6 Coxeter data.

Work 451's construction of the whole-carrier action, its pairing
preservation, and its kernel comparison remain valid; only the raw-Coxeter
identification is superseded.

For any target action T, the special retract gives

~~~text
T_split=j T q+(1-jq).
~~~

A geometric lift U with qU=Tq is homotopic to this kernel-fixed lift by

~~~text
H_q(U-T_split).
~~~

Thus the semantic symmetry is canonical in the derived carrier while its
contractible-kernel realization retains geometric information.

The strict Moser connection also extends componentwise to the completion.
Its factorial chart correction is nonzero off top degree and vanishes on all
six semantic modes, so Gauss–Manin transport and the canonical pairing are
horizontal on homology.

## 7. A2 confirms the mechanism; non-isolation locates its boundary

For

~~~text
W_A2=x^3+y^2,
Jac(W_A2)=<1,x>,
~~~

the completed retract, cyclic categorical source, and pairing all survive.
The forms are

~~~text
G_Res = [[0,1/6],[1/6,0]],
G_cat = -G_Res,
det(G_Res)=-1/36.
~~~

Raw product monodromy has exponents (5,1) modulo six and order six.
Suspension shifts them to (2,4), the order-three A2 Coxeter spectrum.

This control reveals that derived order need not be literal on a chosen
resolution. Splitting only the bar HKR kernel leaves exact-form directions
of order six. Splitting the second forms-to-Jacobian kernel gives a
whole-carrier action of literal order three.

For the non-isolated control

~~~text
W=x^3 in Q[x,y],
Jac(W)=Q[y] direct-sum x Q[y],
~~~

the completed HKR retract still survives. Its finite-degree truncations grow
as

~~~text
1,3,5,7,9,11,13,...
~~~

and the factorization (x,x^2) has

~~~text
H^even End = H^odd End = Q[y].
~~~

The category is not proper, the finite Grothendieck residue pairing is
unavailable, and the isolated compact-generator/pairing promotion is outside
its hypotheses. The algebraic completed comparison and finite categorical
closure are therefore distinct theorem layers.

## 8. The two analytic folds compose

Write the completed bar-to-form retract as (q,j,H_q) and the formal
form-to-Jacobian retract as (r,s,h_H). Their composite is

~~~text
P=rq,
I=js,
H_tot=H_q+j h_H q.
~~~

It is again special:

~~~text
P I=id,
D H_tot+H_tot D=id-I P,
P H_tot=H_tot I=H_tot^2=0.
~~~

The total fiber splits relative to the supplied sections:

~~~text
ker(rq)=ker(q) direct-sum j(ker(r)).
~~~

This turns the HDAG fold intuition into a chain theorem. The semantic object
is the quotient/retract target; the discarded representation histories form
explicitly contracted fibers. Here the two fibers retain different data:

~~~text
outer fiber: bar slots, f/u histories, coordinate order, geometric phases;
inner fiber: exact forms, reduction witnesses, HPL gauge.
~~~

Neither fiber is semantically essential, but both can carry useful geometry.

Split symmetry extension is strictly associative:

~~~text
Split_(rq)(T)=Split_q(Split_r(T)).
~~~

Moreover, the direct homotopy from a geometric lift to the final split lift
equals the sum of the outer comparison homotopy and the lifted inner
comparison homotopy. This gives a literal pasting coherence.

## 9. Object per dimension becomes object per coherence degree

The selected completed carrier now has witnessed objects in four consecutive
degrees:

| degree | witnessed role |
|---:|---|
| 0 | completed bars, twisted forms, Jacobian forms |
| 1 | folds, sections, and symmetry maps |
| 2 | contractions, lift comparisons, coupled curvature/Connes filler |
| 3 | direct-versus-pasted homotopy coherence |

This is substantial support for object-per-dimension, with an important
qualification:

~~~text
dimension records the degree of a supplied relation;
type records what that relation means.
~~~

A chain homotopy, analytic mixed filler, and proof constructor may occupy the
same degree without being the same ontology.

Two new rewrite:2 cells and one rewrite:3 cell are admitted through an
external dg-fold signature. Their boundaries and constructors are explicit.
They do not mutate the frozen Work-126 magma-term ETP signature.

The Work-438 mixed cell remains coupled. Six of eight separate fu/uf route
equations fail; only the oriented sum with filler I_fu+I_uf closes. Higher
structure is therefore created by the differential relations, not by drawing
a square around compatible endpoints.

## 10. EML reaches the Euler port, not the missing topology

Use EML_op for the elementary operator to distinguish it from
Eilenberg–Mac Lane objects. On the guarded real chart t>0, derived macros
give

~~~text
x(t)=exp(log(t)/3)x,
y(t)=exp(log(t)/4)y.
~~~

At t=1 their first jets are (1,1/3) and (1,1/4). Occurrence folding recovers

~~~text
E(x^a y^b)=(a/3+b/4)x^a y^b,
E(W)=W.
~~~

Those weights recover the raw E6 monodromy exponents. This is a useful exact
port from uniform elementary syntax and automatic differentiation to the
Euler/Gauss–Manin chart.

The real chart has no loop around zero. A complex LogLift and deck class are
required to construct monodromy, and the suspension sign is independent
Thom–Sebastiani data. EML therefore supplies the infinitesimal analytic
adapter; topology supplies continuation and suspension.

## 11. The unified theorem

The strongest supported statement is:

> For the isolated E6 singularity, the second-kind negative-cyclic complex
> of the compact-generator dg algebra, the product-completed curved
> Hochschild bars, the twisted de Rham complex, and the finite Jacobian
> complex lie in one paired, symmetry-compatible derived equivalence
> diagram. The two analytic reductions are explicit composable special
> deformation retracts. Their contracted fibers retain representation
> geometry, their split symmetry lifts compose strictly, and their
> comparison homotopies carry a witnessed degree-three pasting coherence.

The lineages contribute complementary structure:

| lineage | contribution to the common theorem |
|---|---|
| main poly/bar | local resolution, completion, explicit contraction |
| factorization | compact generator, diagonal kernel, higher products |
| ETP | proof-relevant boundaries and declared higher constructors |
| EML | uniform safe-real syntax, jets, Euler/AD port |
| Work2/topological | monodromy, suspension, Coxeter, polarization |
| HDAG/fold | semantic quotient plus retained resolution fibers |
| object-per-dimension | degree assignment for maps, homotopies, coherences |

The unification is not that these are one kind of object. It is that they now
act on a common comparison tower and can be transported through named
adapters with exact obstruction boundaries.

## 12. Remaining frontier

The highest-value open ports are now narrower:

1. materialize corrected inverse End(K) negative-cyclic cycles and a strict
   chain inverse/homotopy for Psi;
2. construct complex LogLift/deck-aware EML semantics and compare it with the
   completed bar action;
3. attach global rapid-decay thimbles and analytic continuation;
4. generalize from E6/A2 to a hypothesis-level class of isolated
   singularities;
5. replace the finite/proper categorical layer in the non-isolated case; and
6. search for generators and coherences of the local semantic move theory.

Five former Theory-29 frontiers are closed: completed-kernel contraction,
cyclic Morita source, categorical pairing, whole-carrier symmetry, and
coordinate-order homotopy. Complex EML and rapid decay remain genuinely
open rather than being renamed as solved.

The compact registry is completed-categorical-fold-atlas.md; the versioned
records are in theorem-ledger-30.json.

## Primary theorem sources

- [Dyckerhoff, *Compact generators in categories of matrix
  factorizations*](https://arxiv.org/abs/0904.4713).
- [Chung–Kim–Kim, *A chain-level HKR-type map and a Chern character
  formula*](https://arxiv.org/abs/2109.14372).
- [Brown–Walker, *A Chern–Weil formula for the Chern character of a perfect
  curved module*](https://arxiv.org/abs/1909.04088).
- [Shklyarov, *On a Hodge theoretic property of the Künneth map in periodic
  cyclic homology*](https://arxiv.org/abs/1306.4878).
