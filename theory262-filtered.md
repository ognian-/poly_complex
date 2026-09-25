# Theory262 — exact filtered compilation, quotient transport, and three-term transfer

Baseline: `a2a15ffcd221b500a7f80146a6ccfe6a7800609e`.
Scope: finite, explicitly based, filtered **Q-vector spaces** and exact
rational matrices. Filtration grades and cochain degrees are separate inputs.
The finite compiler, quotient transport theorem, and supplied-contraction
perturbation result below have direct algebraic proofs. The executable receiver
checks each supplied finite instance. There is no new Lean verification claim,
automatic promotion, analytic convergence theorem, or native ETP filtration.

Owned artifacts are `apoly/theory262_filtered.py`,
`tests/test_theory262_filtered.py`, this note and `theory262-filtered.json`.
The JSON pins inherited local arguments and formal kernels, current code and
this argument. The parent campaign owns authoritative integration and its
separate fresh benchmark/corpus lanes. No new corpus input was used here.

## 1. Exact finite-target certificate

Let X have basis e_1,...,e_n with supplied nonnegative integer grades g_i.
Define F^rX=span_Q{e_i:g_i>=r}. This is a decreasing filtration with
F^0X=X and F^(1+max g_i)X=0. A matrix A has gain at least c exactly when

\[
 A_{ij}\ne0\Longrightarrow g_i\ge g_j+c.                 \tag{1}
\]

Thus filtration preservation and positive gain are universal linear statements
checked by inspecting every nonzero entry, not estimates inferred from a graph
label or sample vector. The zero map has every gain. Multiple right-hand sides
are columns of the same equation; the proof applies to each column.

Consider x=b+D_0x+Rx. Assume D_0 preserves the filtration and a supplied m
satisfies D_0^m=0. The compiler actually checks this matrix identity and forms

\[
 S_0=\sum_{j=0}^{m-1}D_0^j,
 \qquad (1-D_0)S_0=S_0(1-D_0)=1.                         \tag{2}
\]

The geometric sum proves existence and uniqueness of the horizontal solve and
its filtration preservation. A finite acyclic off-diagonal dependency graph is
one way to provide nilpotence, not a substitute for (2). Conversely a nilpotent
matrix with cancellations may have cyclic support: the receiver claims the
checked algebraic solver, not an acyclic support theorem. General invertible
non-nilpotent local blocks are outside this particular horizontal interface.

Assume R has a checked integer gain delta>=1. Then L=S_0R has the same gain,
and T(x)=S_0b+Lx is a globally defined affine return on X. Given x_0, inspect
the actual initial increment T(x_0)-x_0 and let r_0 be its minimum nonzero
grade. If it is zero, use 1+max g_i; all later increments are zero. Induction
gives

\[
 x_{k+1}-x_k=L^k(T(x_0)-x_0)\in F^{r_0+k\delta}X.
                                                               \tag{3}
\]

For target A>=0, let N=max(0,ceil((A-r_0)/delta)). Equation (3) gives
x_N-T(x_N) in F^AX. Since D_0 preserves F^A,

\[
 x_N-b-D_0x_N-Rx_N=(1-D_0)(x_N-T(x_N))\in F^AX.           \tag{4}
\]

Finite telescoping gives the same target class for every later iterate. Two
fixed classes differ by L times their difference, hence repeatedly gain grade;
F^AX is eventually reached from grade0. The target-quotient solution is unique.
No completeness or infinite series enters this argument.

**Effectivity.** X/F^AX has the explicitly retained basis indices g_i<A;
projection drops the other coordinates and its chosen representative fills them
with zero. Equation (1) proves every operator descends. The algorithm computes
the N iterates directly on this finite quotient. It returns the representative
and its **full original-equation residual**, so a nonzero high-grade residual
is not called an exact upstairs solution. A separate rational Gauss–Jordan
solve of (1-D_0-R)x=b on the target quotient checks the result independently.
The finite receiver is capped at dimension96 and target grade64. These are
implementation budgets, not theorem bounds.

### Lossless expansion receipt

Every horizontal evaluation retains its ordered sum of D_0 powers. Every
return records R and the preceding expression DAG. Literal origins distinguish
`rhs` from `seed`; nodes are only literal matrices, ordered operator applications,
and addition. The bound input, quotient basis, operators, iteration outputs,
DAG and digest are retained. Replaying the DAG reproduces the exact value.
`expand_history` recovers every distributive ordered operator word, including
zero or cancelling terms; it never identifies D_0R with RD_0. An expansion cap
returns an explicit budget rejection while the full compact DAG remains intact.
This is a lossless history of the **linear expression**, not a claim to have
reconstructed the proof cells of an unrelated ETP system. The quotient discards
high-grade values only under the explicit projection; their input operators
remain in the bound source packet.

The six-basis example has grades(0,0,1,1,2,2), horizontal arrows
e_0->e_1,e_2->e_3,e_4->e_5, and return arrows e_1->e_2,e_3->e_4.
With b=e_0,x_0=0,A=3, the output is sum e_i after three passes. Its DAG
has22 distributive terms, some zero. D_0 and R do not commute. At A=1 the
quotient answer e_0+e_1 has a nonzero upstairs residual in grade1, correctly
retained rather than erased.

## 2. Transport across a quotient: kernel stability is substantive

Let q:X->Y be a surjective rational matrix and j:Y->X a supplied right inverse.
Give Y explicit basis grades. Require qj=1 and both q and j filtration
preserving. These conditions establish the strict quotient filtration:
q(F^rX)=F^rY. Define

\[
 \bar D=qD_0j,\qquad \bar R=qRj,\qquad
 \bar b=qb,\quad \bar x_0=qx_0.
\]

The extra guard is

\[
 qD_0=\bar Dq,\qquad qR=\bar Rq.                         \tag{5}
\]

For a surjective q these identities are equivalent to D_0 and R preserving
ker q. Indeed (5) annihilates vectors in ker q. Conversely, x-jqx belongs
to ker q, so kernel stability gives qAx=qAjqx for A=D_0,R. The induced
operators therefore do not depend on the chosen section. The section is a
checked effective presentation and strictness witness, not extra mathematics
in the quotient operator.

Equation (5) implies qD_0^k=bar D^k q, hence bar D^m=0. The checked filtered
section makes bar D filtration preserving and bar R gain delta. Polynomial
evaluation gives qS_0=bar S_0q and qT=bar Tq, so induction transports every
iterate and its original-equation residual. Independently compiled source and
quotient answers may use different sufficient depths; uniqueness in the target
quotient identifies their projections nonetheless. Both expression histories
remain present; this theorem does not identify individual source histories.

The exact implementation tests (5), not a declared `same-family` flag. If it
fails, it returns an explicit witness from a column of (1-jq): a vector v
with qv=0 but qD_0v or qRv nonzero.

**Positive instance.** Take two labelled copies of the six-basis example and
q(x,y)=x+y, j(z)=(z,0). Both operators are block diagonal with equal blocks,
so the kernel {(x,-x)} is stable. With source constants (b,2b), the quotient
answer has every retained coefficient3. The filtered section (z/2,z/2)
produces the same induced operators and result, but does not delete the two
source labels or their histories.

**Hostile instance.** X has basis grades0,1,2, D_0=0 and R(e_1)=e_2.
Forget e_1 and retain e_0,e_2. R still has positive gain, and the projection
has a filtered section, but ker q is not R-stable. The representatives0 and
e_1 of the same quotient class have return images with distinct projections.
Positive gain is therefore insufficient for quotient transport. A second
hostile perturbs one horizontal block of the two-copy example: horizontal
kernel stability fails even though each source compiler is valid.

## 3. Finite filtered perturbation theorem, including three-term complexes

All complexes in this section use **cochain** conventions. Let (C,d) be a
finite graded filtered Q-vector space with d of degree+1. Supply a normalized
contraction onto a graded zero-differential space H:

\[
 d^2=0,\quad di=0,\quad pd=0,\quad pi=1,
 \quad 1-ip=dh+hd,\quad hi=ph=h^2=0.                    \tag{6}
\]

Here h has degree-1 and i,p degree0. Every map preserves the supplied
filtration. Give delta:C->C of degree+1 preserving filtration, and require

\[
 D=d+\delta,\quad D^2=0,\qquad
 h\delta,\delta h\text{ have a uniform positive gain}.  \tag{7}
\]

The receiver checks (6),(7) as exact matrix identities and entrywise gains.
It does **not** infer D^2=0 from a gain estimate. The base target differential
is zero in this interface; a nonzero initial target differential needs a
separately extended contract.

Finite filtration makes h delta and delta h nilpotent. Apply the compiler to
the matrix-valued equations Uinv=1-h delta Uinv and
Vinv=1-delta h Vinv. These are actual finite-target return problems with
horizontal block zero and all basis columns as simultaneous right-hand sides.
At the terminal grade 1+max g_i they give the exact inverses

\[
 U^{-1}=(1+h\delta)^{-1},\quad V^{-1}=(1+\delta h)^{-1}.
\]

Define

\[
 I=U^{-1}i,\quad P=pV^{-1},\quad K=U^{-1}h=hV^{-1},
 \qquad q=p\delta I.                                    \tag{8}
\]

Then q^2=0, DI=Iq, PD=qP, PI=1, and

\[
 1-IP=DK+KD,\qquad KI=PK=K^2=0.                          \tag{9}
\]

**Proof with signs retained.** The finite resolvent identity
Uinv h=h Vinv follows by multiplying Uh=hV by the inverses. The formula
I=i-h delta I and (6) give

\[
 DI=i q+h d\delta I.
\]

Since d delta+delta d+delta^2=0, this becomes
DI=i q-h delta DI. Multiplication by Uinv yields DI=Iq. Also pI=1,
so D^2I=I q^2 forces q^2=0. Symmetrically P=p-P delta h gives
PD=(P delta i)p-PD delta h, hence
PD=(P delta i)p Vinv=(P delta i)P. The identity delta Uinv=Vinv delta implies
P delta i=p delta I=q, proving PD=qP.

For the contraction identity, multiply E=DK+KD+IP on the left by U and
on the right by V. Since UK=h, KV=h, UI=i and PV=p,

\[
 UEV=UDh+hDV+ip
     =1+\delta h+h\delta+h(\delta D+D\delta)h.
\]

The square-zero equation gives delta D+D delta=delta^2. The last expression
is precisely UV, so E=1. The side conditions give hUinv=h and
Vinv h=h. Thus Ph=0, PI=Pi-P h delta I=1, KI=0, PK=0 and K^2=0.
Every step is a finite polynomial or exact inverse identity. This is the
standard normalized perturbation mechanism with this sign convention; the
contribution here is its checked finite receiver, retained compiler expansions,
quotient guards and explicit longer-chain instance, not novelty of HPL.

## 4. A genuinely three-term coupled instance

Work over R_A=Q[t]/t^A, represented as a finite rational vector space with
grade-major coefficient basis. Let

\[
 C^0=\langle u,a\rangle,\quad
 C^1=\langle v,w,b,c\rangle,\quad
 C^2=\langle z,e\rangle,
 \qquad da=b,\quad dc=e.
\]

All other base differentials vanish. Retain H=span(u,v,w,z), with zero base
differential; h(b)=a and h(e)=c. Inclusion and projection on these displayed
summands give (6). Define a reduced perturbation q_ref by

\[
 q_{ref}u=t(v+w),\quad q_{ref}v=tz,\quad q_{ref}w=-tz.
                                                               \tag{10}
\]

Both reduced differentials are nonzero, and their product cancels t^2-t^2;
the middle degree has genuine compatibility content. Let
E=(1+t)d+i q_ref p. The disjoint retained/contractible summands prove E^2=0.
Its independent contraction onto (H,q_ref) is (i,p,h_E), where
h_E=(1+t)^(-1)h, with the inverse taken in R_A.

Let N have the following degree-preserving nonzero entries, all others zero:

| Input | N(input) |
|---|---|
| u | a |
| a | u |
| v | b+w |
| w | c |
| b | v |
| c | w |
| z | e |
| e | 2z |

Set G=1+tN and D=GEG^(-1), delta=D-d. In the finite quotient, G is
invertible by its positive-grade nilpotent tail; the independent comparator
uses ordinary exact Gauss–Jordan, not the compiler's return iteration. Thus
D^2=G E^2 G^(-1)=0, while delta has positive grade and preserves cochain
degree. The general receiver constructs (I,P,K,q) from (8).

The **independent** contraction is

\[
 I_{ref}=Gi,\quad P_{ref}=pG^{-1},\quad
 K_{ref}=G h_E G^{-1},\quad q_{ref}\text{ as in (10)}.
\]

These maps are checked directly and are not generally identical to the HPL
maps. J=P_ref I has constant coefficient1 and is therefore invertible in R_A.
The chain-map identities prove

\[
 Jq=q_{ref}J,\qquad q=J^{-1}q_{ref}J,
\]

while the explicit homotopy K_ref I satisfies

\[
 I-I_{ref}J=D(K_{ref}I)+(K_{ref}I)q.                       \tag{11}
\]

At A=5 the compiled reduced matrices are nontrivial:

\[
\begin{aligned}
 qu&=(t-t^3+t^4)v+(t+t^2+t^4)w,\\
 qv&=(t+t^2-t^3-2t^4)z,\\
 qw&=(-t+2t^3+t^4)z.
\end{aligned}
\]

All equations are modulo t^5 here. At A>=3 the exact matrices have
delta^2 nonzero and d delta+delta d=-delta^2 nonzero. Hence the square-zero
check is not vacuous two-term typing. Removing delta's grade>=2 compatibility
terms leaves positive gain but produces D^2!=0; the receiver rejects with the
full nonzero square witness. Uncorrected base inclusions also fail the new
chain-map equation. Exact tests cover A=1,2,3,5 and compare independently
compiled A=3 versus A=5 matrices after coefficient projection. The formulas
from one fixed G,E explain compatibility at every finite target; the finite
tests do not themselves certify an arbitrary unrelated tower.

## 5. A real bridge to the Roos correction

The preceding theorem specializes to Theory261's two-column construction,
including its degree-minus-two term. On C plus C[-1], put

\[
 d_0=\begin{pmatrix}d&0\\0&-d\end{pmatrix},\quad
 \delta=\begin{pmatrix}0&0\\1-F&0\end{pmatrix},\quad
 h_0=\begin{pmatrix}s&0\\0&-s\end{pmatrix}.
\]

Give the first column filtration grade0 and the second grade1. The return
raises column grade, so its square vanishes; no t-adic or analytic smallness
is needed. D^2=0 is exactly the cochain compatibility dF=Fd. Use diagonal
base i_0,p_0 and stage side conditions ps=si=s^2=0. The finite perturbation
formulas simplify to

\[
 I=\begin{pmatrix}i&0\\-sFi&i\end{pmatrix},\quad
 P=\begin{pmatrix}p&0\\pFs&p\end{pmatrix},\quad
 K=\begin{pmatrix}s&0\\-sFs&-s\end{pmatrix},\quad
 q=\begin{pmatrix}0&0\\1-pFi&0\end{pmatrix}.
\]

Thus the Roos correction is literally a finite-column perturbation expansion,
not a renamed filtration analogy. For the countable product, the same algebra
applies componentwise because each displayed component has finite dependence;
the all-stage cochain/contraction hypotheses remain essential.

The finite pilot takes a->b, c->e, and a retained degree-zero u, with
s(b)=a,s(e)=c and cochain F(c)=b. Then sFs(e)=a is nonzero. The general HPL
receiver recovers lower-left -sFs and exhibits a nonzero contraction defect
if it is omitted. This tests the term that vanishes for graph cochains and
therefore could not be stressed by the older two-term pilot.

Ordinary inverse limits, unspecified all-stage compatibility, integral torsion,
and native solid/condensed realization are not supplied by this finite
Q-module interface. The bridge identifies a valid algebraic mechanism; it
does not close the completed-realization gate.

## 6. Interface, verification and remaining frontier

`construct(kind,payload)` provides five bounded actions:

- `filtered-spc`: checked horizontal solve, positive return, effective quotient,
  residual, independent solve and expression history;
- `filtered-quotient`: filtered split presentation plus actual kernel-stability
  checks and transported compiler result;
- `filtered-hpl`: supplied finite normalized contraction, perturbation, both
  return certificates and every corrected chain/retract identity;
- `filtered-three-term`: the explicit above fixture, requested precision1..8,
  with independent conjugation/gauge/homotopy comparison;
- `filtered-roos`: fixed finite three-term-column calibration with nonzero
  degree-minus-two correction.

Unknown fields and coefficient coercions are rejected. Integral arithmetic
labels, native-effectivity declarations and floating values do not substitute
for Q matrices. The exact bounds belong to this receiver only. Certificate
verification binds the entire input and recomputes the finite result; stale
or altered receipts do not authenticate themselves by carrying a digest.

Validation:

```bash
PYTHONPATH=apoly python -m unittest discover -s tests -p 'test_theory262_filtered.py' -v
PYTHONPATH=apoly python apoly/theory262_filtered.py --write
```

The31 tests include source residual retention, target0, arbitrary basis order,
multiple right-hand sides, histories with noncommuting operators, expansion
budget preservation, stale certificates, nilpotence/gain failures, two kinds
of quotient-kernel failure, nonfiltered section, full three-term identities,
independent comparison, precision compatibility and the omitted Roos correction.
No historical generator or Lean build is replayed merely for trust. The
inherited Lean249/252/253 kernels are read and pinned as provenance; the new
quotient/HPL theorem is not mislabeled kernel checked.

The standard content is finite nilpotent inversion, filtered fixed-point
iteration, induced quotient maps and normalized homological perturbation.
The campaign-local advance beyond Theory249/253 is the reusable exact compiler
with checked quotient transport and reconstructible expansions, a substantive
three-term perturbation with independently compared reduced maps, and an actual
specialization explaining the nonzero Theory261 Roos correction. ETP retains
its native additive-grade/difference-gain gap: this module does not turn
post-enumeration path length into a proof-system filtration. Nonlinear returns,
general invertible horizontal blocks, arbitrary initial target differential,
integral coefficient transport, completed receivers and analytic convergence
are separate successor work. `automatic_promotions=0` throughout.

## Append-only v2 robustness receipt

After the search strategy freeze and before its execution, a concrete admitted
20-basis,target64 history exposed Python recursion exhaustion in the optional
word-expansion helper before its explicit word cap could fire. The compiler
and ordinary DAG replay were already iterative and were unaffected. The
expansion traversal is now iterative, dependency-ordered and limited to nodes
reachable from the output. The same ordered terms are retained; the hostile
now returns the specified expansion-budget rejection without altering the DAG.

The32-test suite passes, including this regression. The mathematical theorem,
compiler result and strategy are unchanged. `theory262-filtered.json` retains
the pre-repair bytes and pins; `theory262-filtered-v2.json` records the repair,
prior receipt hash and updated code/test/argument pins. The `--write` command
now targets the v2 artifact. No frozen search module is changed by this repair.
