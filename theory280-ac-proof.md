# Theory280 AC proof — witnessed coordinate closure with native costs

Advisory receiver-local written mathematics. Root adjudication alone owns
admission; `automatic_promotions=0`. Finite replay does not prove this theorem.
All words below lie in the ambient free group on the two positive letters
`x,y`, and every endpoint is an ordered literal freely reduced tuple.

## 1. A paid automorphism-transport lemma

Suppose freely reduced generator images `beta(x),beta(y)` and inverse images
`gamma(x),gamma(y)` are supplied and checked by substitution to satisfy
`beta gamma(x)=gamma beta(x)=x` and the analogous identities for `y`.
Thus they induce inverse homomorphisms of the free group. Suppose additionally
there is a literal native path `Q:(x,y)->(beta(x),beta(y))`. Let a native path
`P:gamma(S)->(x,y)` be given. Then the following paid path solves `S`:

1. Leave every row inversion and right multiplication in `P` unchanged.
2. Replace conjugation of row `i` by letter `a` with conjugation by the entire
   word `beta(a)`, expanded in **reverse letter order** into native letter
   conjugations of row `i`.
3. Append the reversed inverse native path `Q^-1`.

The first two operations yield a path `beta(P):S->beta(x,y)`. Indeed a
homomorphism preserves inverses and products. If the coordinate atom is
`r_i -> a r_i a^-1`, its image is
`beta(r_i) -> beta(a) beta(r_i) beta(a)^-1`. For
`beta(a)=a_1 ... a_l`, executing `C_(a_l),...,C_(a_1)` produces precisely
this image. Induction on the coordinate path proves every complete block
endpoint; each interior remains an actual native state. The final `Q^-1`
has exact endpoint `(x,y)`, with no free target orbit, relabeling or swap.

This is a general receiver-local proof. It does not assert that applying
`gamma` to the source is itself a zero-cost native path. Coordinate substitution
is only a proposal calculation; it is never inserted into the certificate.
The actual certificate starts at the original literal source `S`.

## 2. Explicit witnessed right Nielsen coordinates

The implementation uses words `Q` in the four right row-multiplication IDs
`2,3,4,5`, interpreted as the corresponding generator shears
`tau:g_i -> g_i g_j^epsilon`, leaving the other generator fixed.
Its inverse is `g_i -> g_i g_j^-epsilon`. Starting from identity images,
update `beta_new=beta_old tau` and `gamma_new=tau^-1 gamma_old`.
The two displayed inverse identities are checked exactly after composition.

The same atom `i <- i*j^epsilon` sends the current image basis
`(beta_old(x),beta_old(y))` to the new image basis, because its changed row
is `beta_old(g_i) beta_old(g_j)^epsilon`. Induction proves that the shear
word `Q` itself is the required native basis certificate. Consequently its
reverse inverse sequence is a paid, length-`|Q|` endpoint correction.
No native calls are made while deriving these homomorphism images or their
symbolic schedules; their substitution operations and expanded letter counts
are separately reported. Every actual execution and replay is charged.

In the bounded producer, enumerate words of length at most two, excluding
adjacent inverse pairs: `1+4+12=17` witnesses. Duplicates not cancelled by
that local rule are harmless distinct proposals. Transform the source by
`gamma`, apply the inherited Theory279 cyclic-core recognizer and derive
its proved streaming schedule, then transport as in Section 1. The general
theorem allows any finite shear word; the deployed bounded enumeration is
not claimed to recognize every primitive core.

## 3. Costs and guarded composition

Let `P` have `A0` atoms, and let `C` be its conjugation positions with
letters `a_t`. Its expanded atom count including final correction is exactly

`A = A0 - |C| + sum_(t in C) |beta(a_t)| + |Q|`.

This counts legal no-op atoms and does not cancel boundaries. It is computed
before execution, not estimated from unexpanded coordinate length. Put
`L=max(|beta(x)|,|beta(y)|)`. If the coordinate path has peak `B0`, every
complete block endpoint has literal length at most `L B0`. An intermediate
conjugation block adds at most twice the length of a suffix of `beta(a_t)`,
so it has length at most `L(B0+2)`. If `B_Q` is the largest total basis length
along `Q`, the reverse correction has exactly the same length sequence.
Thus valid conservative bounds, with initial state included in work, are

`A <= L A0+|Q|`,
`B <= max(L(B0+2), B_Q)`,
`W <= (A+1) max(L(B0+2), B_Q)`.

Use Theory279's explicit bound for `B0` to obtain an input-computable universal
bound. The executable does not waive the native resource box in favor of
these bounds: each expanded atom is checked against `(A,B,W)` caps, and twice
every would-be emitted prefix length is reserved in the native allowance
for execution plus final replay. A first peak/work-violating atom is retained
and independently replayed. A stopped proposal is not a completed path.

When the identity witness is recognized, it is among the 17 proposals.
Therefore minimum-expanded-atom selection predicts no more atoms than the
inherited deterministic streaming path. This is only an **atom** comparison:
another coordinate plan can have a worse peak or work and may hit those caps.
The execution is not a search over every feasible coordinate plan and no
completeness under finite caps is claimed.

## 4. A strict all-word-family guard extension

For each integer `m>=2`, set

`S_m = ((xy)^m y, (xy)^(m+1) y)`.

The rows are positive, hence already cyclically reduced. Their generator
occurrence counts are `(m,m+1)` and `(m+1,m+2)`, none equal to one. Therefore
both the raw Theory266 and cyclic-core Theory279 guards reject every `S_m`.
The exponent determinant is `m(m+2)-(m+1)^2=-1`.

Take `beta(x)=xy,beta(y)=y`, witnessed by `Q=[2]`, and
`gamma(x)=xy^-1,gamma(y)=y`. Then

`gamma(S_m)=(x^m y,x^(m+1)y)`.

The first helper contains `y` uniquely. Theory279 recognizes helper row zero,
eliminated generator `y`, remaining generator `x`, `epsilon=1,d=m,E=1`.
Its schedule first multiplies row one by row zero inverse to obtain `x`,
then emits `m` paid conjugations by `x^-1`; these are no-ops in coordinate
space but remain charged. It turns the helper by `y`, clears it with `m`
right multiplications, and pays the five-atom swapped-row alignment.

In original coordinates, each of the first `m` conjugations expands into
two native atoms (`x^-1` then `y^-1`); the other coordinate conjugations are
by `y` and have length one. Append the final basis correction `[3]`.
For this explicit witnessed route, not necessarily the bounded selector's
chosen route, the exact native costs are

`A=3m+8`, `B=4m+4`, `W=5m^2+16m+30`.

For completeness, the initial total length is `4m+4`. The first multiplication
and `2m` pullback conjugations each have length `2m+3`; the helper turn also
has length `2m+3`. The next `m` lengths are `2(m-j)+3`, `j=1,...,m`.
The lifted swapped-row alignment has lengths `5,4,3,3,3`, followed by final
basis correction of length `2`. Their sum is the displayed quadratic work.
For `m>=2` the initial length dominates every other length. The endpoint is
literally `(x,y)`. No hard-instance claim or novelty of the presentations is
made; this demonstrates a strict producer-guard enlargement with an explicit
paid construction, not a newly discovered AC theorem for arbitrary primitives.

## 5. Cost-aware proposal policy and limits of dominance

The fixed policy reserves `2A` calls for the chosen proposal and runs C2 with
at most 512 calls (including its replay). If a complete C2 incumbent has at
most `A` atoms, the constructor is skipped. Otherwise it constructs the
proposal and keeps the smaller `(A,W,B,path)` complete certificate. If no
proposal fits the atom and call box, the full allowance is given to C2.

The skip decision is valid for the policy's primary atom objective, since
the schedule's expanded atom count is exact. It is **not** a theorem that
an equal-atom proposal cannot improve work. The policy can lose opportunities
relative to full C2 because it spends fewer calls on C2, and can lose against
streaming alone by paying for a failed C2 prefix. No runtime, native-call,
path-cost or success dominance over full C2 is claimed. The frozen panel
measures those quantities separately and cannot establish generic deployment
benefit or whole-lineage learning generalization.

## 6. Inheritance, guards and authority

Theory265 supplies restored-factor/singleton native lemmas. Theory266 supplies
the raw unique-occurrence acquisition theorem. Theory268 supplies paid row
transport and cost-labelled orientation. Theory272/273 supply signed/C2
controls; Theory279 supplies cyclic streaming and its all-word schedule.
The present contribution is explicitly paid *generator-shear* transport of
that schedule, inverse-basis alignment, a strict structural guard extension,
and a prospectively frozen cost-aware proposal test. None of the inherited
unique-occurrence mathematics is relabeled as new.

Inputs, inverse identities, ordered target, unimodularity, symbolic schedules,
expanded costs and native resource caps are checked. The determinant is only
a necessary guard; the exact nontrivial order-60 quotient control has determinant
one and is not accepted by the bounded producer. Nonrecognition is bounded by
the finite witness depth and grammar, never a proof of nonprimitivity or AC
nonreachability. Root review owns promotion. No universal Python correctness,
Lean proof of this compiler, generic AC success, arbitrary normal-closure
acquisition, stabilization or challenge success is asserted.
