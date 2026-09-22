# Relative projector and nested sign fold on the selected octic packet

The Theory 241 ordered pair-plane incidence family gives more than a
fibrewise cycle. Let `B` be its smooth open of octic fourfolds containing an
**ordered, distinct** pair of planes `P,Q` meeting in a line, with universal
fourfold `X_B -> B`. Put `alpha=[P]-[Q] in CH²(X_B)_Q`. The normal-bundle and
excess-intersection calculations are constant in this family:
\[
 [P]^2=[Q]^2=43,
 \qquad [P]\cdot[Q]=-6,
 \qquad \pi_*(\alpha^2)=98[B].
\]
Therefore the degree-correct relative correspondence
\[
 C_B=\frac{\alpha\boxtimes_B\alpha}{98}
 \in CH^4(X_B\times_B X_B)_{\mathbb Q}
\]
is **idempotent**. In the threefold fibre product, correspondence composition
contracts the middle factors to `pi_*(alpha²)=98[B]`, giving `C_B²=C_B`.
This is a native rank-one *relative Chow* summand on a nonsplit incidence
family. It is not the still-open relative sheaf-side Orlov projector and not
a relative rank-49 projector on that family.

Swapping the pair sends `alpha` to `-alpha`, but fixes `C_B`. The swap is free
on the distinct-pair open. If `q:B->U` is its finite étale unordered quotient,
then rational transfer gives
\[
 C_U=\tfrac12q_*C_B,
 \qquad q^*C_U=C_B.
\]
Thus the projector descends even though an ordinary rational generator does
not. Its cohomological image is a rank-one Tate-type local system with sign
monodromy. The immediate obstruction to descending `alpha` is failure of
`H^0` invariance, not a canonical `H^1` class attached to `alpha`. The
abstract group `H¹(C₂,L_sign)=L/2L` is a separate 2-primary ledger.

On the named collision family, Theory 240 has `t=s²` and semistable reduction
has `t=r⁸`; hence `s=r⁴`. The order-eight deck generator
`sigma:r->zeta8*r` sends `s->-s`. On the selected labelled integral
rank-49 lattice `L`, `sigma=-I`; its order-four kernel acts trivially.
Unnormalized trace is `4I` for `r->s`, then `I+(-I)=0` for `s->t`, and
therefore zero for `r->t`. The rank-49 information is lost at the **sign
quotient**, not at the extra semistable fourfold refinement. The labelled
strict-transform map is sign-equivariant on the displayed basis; ordinary
central Chow specialization still kills the anti-difference. This is a
nested-fold statement only on their common one-parameter collision family,
not an identification of the entire unordered incidence space with that
cover tower.

The projector hierarchy is also strict. On full local vanishing cohomology
`V` of dimension 2401, the order-eight sign projector
\[
 E=\frac18\sum_{j=0}^7(-1)^j\sigma^j
\]
has rank 301. The Chow Casimir projector `Pi_49` has image in `E(V)` and,
because deck action preserves the polarization, `E Pi_49=Pi_49 E=Pi_49`.
Hence `E-Pi_49` is idempotent of rank **252**; within the degree-12
middle minus-one band its complement rank is **182** (`231-49`). These are
unresolved complements, not proven transcendental or nonalgebraic classes.

Finally, the 64 labelled exceptional differences form an exact tight frame.
Writing `v_b=e_b-(1/8)sum_i e_i in Aug(Q^8)`, the intersections obey
`<D_bc,D_de>=128<v_b,v_d><v_c,v_e>`. The `v_b` are a Parseval frame on
the augmentation space, so each `D_bc²=98` and
\[
 \Pi_{49}=\frac1{128}\sum_{b,c}D_{bc}\boxtimes D_{bc}
 =\frac{49}{64}\sum_{b,c}
   \frac{D_{bc}\boxtimes D_{bc}}{98}.
\]
This relates the new rank-one projectors to the old rank-49 Casimir **only
where all 64 cycles coexist**. A general pair-incidence point carries its
one projector, not a global 49-frame.

The independent rational frame and finite deck checks are in
[`theory242-fold-projector.json`](theory242-fold-projector.json) and
[`apoly/theory242_fold_projector.py`](apoly/theory242_fold_projector.py).
The correspondence calculation above supplies the geometric proof; the
finite checker verifies its scalar inputs and guards. In particular, `98`
proves nonzero and Lefschetz-primitivity follows from cancellation of the
two plane degrees, but neither proves indivisibility in ambient integral
cohomology. The `L/2L` group, coefficient `1/128`, and Gram discriminant
`2^385` must not be conflated.

**Authority:** rational relative-Chow correspondence argument on the named
smooth incidence family, exact finite frame/deck algebra, and inherited
source-scoped geometric existence. No arbitrary Hodge-locus component is
covered by this result.
