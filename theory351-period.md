# Theory351 exact retained four-flux distance

The unrestricted one-third attachment family admits an exact formula for
**arbitrary simultaneous four torus phases**. The essential new step is an
integer branch lemma: the best combined signed phase can always be attained
without increasing any of the four color2 coefficients beyond the sharp
Latin-layer bound. Keeping all coordinate phases centered independently can
miss that optimum. This extends Theory350's single-flux theorem within the
actual rank84 retained receiver; the global covering-radius bounds remain
`[10/81,55/162]`.

Code: [apoly/theory351_period.py](apoly/theory351_period.py).
Independent cubical incidence and hostile checks:
[tests/test_theory351_period.py](tests/test_theory351_period.py).
Addressed constructions and certificates:
[theory351-period-evidence.json](theory351-period-evidence.json).
Authority is a written receiver-local proof with exact rational construction
checks, not a formal kernel proof. `automatic_promotions=0`.

## Receiver and theorem

Keep the original ranks `(81,324,486,324)`, retained top rank84 and **C4=0**.
The81 existing attachment cycles `B_v` obey `sum B_v=0`. They remain cycles,
not newly attached boundaries. Keep all four primitive increasing-orientation
coordinate tori `T_j`, missing axis `j`, and the signed fluxes

\[
\Phi_j(f)=(-1)^j f(T_j).
\]

The norm is the infinity norm of the actual324 three-cell coefficients.
Two cochains lie in the same period class precisely when all85 entered
periods differ integrally; the inherited primitive integral decomposition
then supplies an actual integral cochain `J` and retained two-cochain `h`
with `g-f=J+delta h`.

Let `F` be any real subfield. Suppose all81 attachment phases of `f` are
`1/3`, or all are `2/3`. Write `t_j=Phi_j(f) mod Z`, and define

\[
 d_*(t)=\min_{\sigma\in\{\pm1\}^4}
       \operatorname{dist}\!\left(\sum_{j=0}^3\sigma_jt_j,\mathbb Z\right).
\]

Then the **unrestricted distance of this period class** is

\[
 \boxed{\operatorname{dist}([f],0)=\frac1{12}+\frac{d_*(t)}{108}.} \tag{1}
\]

Only eight sign choices need comparison because simultaneous sign reversal
preserves the distance. The family maximum is exactly `19/216`: every
combined centered phase is at most `1/2`, and the actual class
`(t_0,t_1,t_2,t_3)=(1/2,0,0,0)` attains that endpoint. In particular,
even this stronger family does not attain the previous global lower example
`10/81`. No assertion about arbitrary attachment phases follows.

## Branch lemma

Fix any sign vector, and let
`a_j=centered(sigma_j t_j)` lie in `[-1/2,1/2)`. Set `s=sum a_j`, choose
`S=centered(s)`, and write `k=s-S`, an integer in `[-2,2]`.
We will choose `u_j=a_j+n_j`, with integral `n_j`, such that

\[
 \sum_j u_j=S,\qquad |12u_j-2S|\le9+|S|\quad\text{for every }j. \tag{2}
\]

The permitted interval for each `u_j` is

\[
 I_S=\left[\frac{2S-9-|S|}{12},
           \frac{2S+9+|S|}{12}\right].                 \tag{3}
\]

For `|S|<=1/2`, it contains `[-1/2,1/2]`. Thus any unchanged component
already satisfies (2). If `k=0`, change none.

If `k=1`, subtract one from a largest component `a_max`. Since there are
four components, `a_max>=s/4=(1+S)/4`. The lower endpoint condition for
`a_max-1` is

\[
 a_{\max}\ge \frac{3+2S-|S|}{12}
   =\begin{cases}1/4+S/12,&S\ge0,\\1/4+S/4,&S\le0.\end{cases}
\]

The average bound implies this condition in both cases. Its upper endpoint
condition is immediate from `a_max-1<=-1/2` and the inclusion above.
The sum decreases by exactly one.

If `k=2`, then `s=2+S` lies in `[3/2,2]` and `S<=0`. Subtract one from
the two largest components, `a_(1)>=a_(2)`. Because each component is at
most `1/2`,

\[
 a_{(2)}\ge\frac{s-1/2}{3}
             \ge\frac{s-1}{4}=1/4+S/4.
\]

This is precisely their required lower endpoint condition; the upper
endpoint is again immediate. The sum decreases by two. These arguments
also cover the closed endpoint values used in the next symmetry step.

For `k=-1` or `-2`, apply the preceding construction to `(-a_j,-S)` and
negate the result. Equivalently, add one to the smallest one or two original
components. The reflected feasibility interval is `I_{-S}=-I_S`.
This proves (2) for every signed phase vector, including half-phase ties
and both two-unit wrap cases. Sorting equal components by axis index gives
a deterministic implementation; it does not make the branch natural.

## Actual reflected producer

First reduce the two-thirds family to the one-third family by negation.
For a minimizing sign vector, use its representatives `u_j` from the branch
lemma and `S=sum u_j`. Color vertices by
`chi(v)=sum sigma_j v_j-c mod3`, with any retained offset `c`.
Reorient the native dual edge `v-e_j -> v` so it increases that color.
Define its forward values by its **forward endpoint color**:

\[
 H_j(q)=\begin{cases}
  1/12+S/108,&q=0,\\
 -1/12+S/108,&q=1,\\
  u_j/9-S/54,&q=2.
 \end{cases}                                           \tag{4}
\]

For `sigma_j=+1` the endpoint is `v`; for `sigma_j=-1` the reversed edge
ends at `v-e_j`, whose color is `chi(v)+1`. Thus the actual native signed
edge coefficient is

\[
 G_j(v)=\sigma_j H_j\bigl(\chi(v)+1_{\sigma_j=-1}\bigr),
 \qquad g(v,\widehat j)=(-1)^jG_j(v).                  \tag{5}
\]

This endpoint shift is essential: reversing only a coefficient sign would
give incorrect attachment periods. The sum of the four forward values at
the three colors is `1/3+S/27,-1/3+S/27,S/27`. Their successive differences
give actual divergences `-2/3,1/3,1/3`. Every entered attachment phase is
therefore correct. Each coordinate hyperplane has nine vertices of each
color, and the actual signed flux is
`Phi_j(g)=sigma_j*9*(H_j(0)+H_j(1)+H_j(2))=sigma_j u_j`.
It differs integrally from the entered flux phase in every axis.

The largest magnitude of the first two values is `(9+|S|)/108`.
Condition (2) bounds the color2 magnitude by exactly the same value.
This proves the upper bound in (1). Negating the entire cochain transports
the construction to the two-thirds family with every orientation unchanged.

For every arbitrary admitted representative, the producer compares all85
periods, emits `J` using the original primitive integral omitted-root dual,
and constructs `h` from the inherited retained dual contraction. It checks
`delta h=g-f-J` on every one of the324 actual cells. The repaired cochain
`g-J=f+delta h` retains the literal original81-entry completed diagnostic
defect. No four-cell or completed filler enters this retained construction.

## Unrestricted lower bound

Consider any lift of the same class. After the same polarity normalization,
if its norm is at least `2/21`, the desired lower bound follows because
`19/216<2/21`. Below that threshold, Theory350's receiver-local cut proof
applies unchanged: the attachment periods can only be `-2/3,1/3`, exactly27
vertices are negative, and an adjacent negative pair would pair the literal
fourteen-cell cycle at `-4/3`, forcing radius at least `2/21`.

The negatives therefore form a maximum independent set in `H(4,3)`.
The proved order3 Latin rigidity identifies it as an affine signed color
class. This classification does not depend on any torus phase being zero.
The three actual108-cell closed layer cycles for those signs have pairings

\[
 Y_0=9+S',\qquad Y_1=-9+S',\qquad Y_2=S',
 \qquad S'=\sum_j\sigma_j\Phi_j(g).                  \tag{6}
\]

The slice divergence sums are zero, so parallel axis fluxes agree and the
same literal layer identities hold. Their l1 norms yield

\[
 \|g\|_\infty\ge\frac{9+|S'|}{108}
 \ge\frac1{12}+\frac{\operatorname{dist}(\sum_j\sigma_jt_j,\mathbb Z)}{108}
 \ge\frac1{12}+\frac{d_*(t)}{108}.                    \tag{7}
\]

Together with (4)-(5), this proves the exact unrestricted family formula.
The word unrestricted refers to all integral repairs and all240 retained
coboundary directions inside this declared family, not to a theorem about
every rank84 period class.

## Wrapped hostile and validation

For the four actual flux phases `(3/10,3/10,3/10,1/100)`, the best
unwrapped sign sum has magnitude `29/100`. Yet the all-positive sum is
`91/100`, whose centered phase is `-9/100`. The branch lemma shifts the
first `3/10` to `-7/10`, with the other three unchanged. All color2 values
remain feasible. The actual class distance is therefore
`1/12+(9/100)/108=101/1200`; keeping every coordinate branch centered
would give an incorrect larger answer. The emitted class comparison
verifies all four primitive fluxes and every attachment phase.

Six tests independently reconstruct cubical boundaries and periods; check
each of the eight reflected signs and three offsets; cover both attachment
polarities, the sharp maximum and all branch shift counts; reject generic
attachment phases, changed classes, wrong receiver casts and malformed native
inputs; and perturb the representative by an independently constructed
coboundary and integral cells. A324-coefficient stress representative uses
486 distinct31-bit prime denominators in the entered two-cochain before
coboundary expansion. Its ingress remains below256bits while a returned
primitive exceeds256bits. Native JSON and all324 primitive equalities pass.
These receipts support the written lemma and are one mathematical family,
not an independent-example census or a formal proof of the analytic norm.

## Scope and successor

The native mode `four-flux-latin-period-lift` computes the phases from an
actual addressed retained cochain. Its strict input has schema, mode,
receiver, root and rational coefficient rows; a phase-vector card alone
cannot invoke it. The256-bit limit belongs only to ingress; generated exact
arithmetic remains uncapped. Floats, booleans, duplicate addresses, completed
receivers and nonuniform attachment phases are rejected.

Affine signs, tie-breaking, integer branches and omitted root remain retained
choices. No natural section, parallel-compatible splitting, polynomial
completion upgrade or canonical class representative is claimed. The prior
parallel-choice obstruction remains. Generic retained optimization and the
global bounds are unchanged; no standing benchmark hard gate is discharged.

The strongest period successor is to leave the uniform attachment family:
find actual nonuniform phase patterns whose low-radius cuts force different
divergence geometry, and construct exact coupled cut/flow primal-dual
certificates for those patterns. A failure of Latin rigidity outside its
proved hypothesis is a reopened mathematical question, not a universal
classifier or a bounded-search no-path theorem.
