# Theory283 AC: deeper witnessed coordinates and complete helper alternatives

Receiver-local written proofs, advisory until root adjudication. All groups
and words below refer to the free group on the ordered generators `x,y`;
the native endpoint is literally `(x,y)`. `automatic_promotions=0`. No claim
below is inferred solely from finite searches or agreement among agents.

## 1. All-helper streaming lemma

Let the freely reduced ordered source be `S=(r_0,r_1)` with exponent
determinant `+/-1`. Pick ANY row `i` and generator `a` that appears exactly
once (with sign `epsilon`) in that row's cyclically reduced core. Write the
other generator as `b`. For the uniquely determined cyclic trimming word
`u`, the helper has the shape

`r_i = u b^p a^epsilon b^q u^-1`.

There are no other letters before/after the unique `a`; reduced powers of
`b` therefore give integers `p,q`. This statement includes `p=0` or `q=0`.
Remove the exterior conjugator by the native conjugations corresponding to
the letters of `u` in forward order with negative signs. Conjugation by
`b^q`, expanded in reverse letter order, changes the helper to

`h = b^d a^epsilon`, with `d=p+q`.

Let `w` denote the original other row. The projected exponent after imposing
`a=b^(-epsilon*d)` is

`E=e_b(w)-epsilon*d*e_a(w)`.

The exponent determinant is, up to the row/generator permutation signs,
`epsilon*E`, so `|E|=1`. No conclusion about the group is obtained merely
from that determinant: the unique-occurrence hypothesis supplies the actual
native elimination below.

Apply Theory279's streaming induction to THIS chosen helper, not necessarily
the first helper found by a scan. At each processed suffix position the
active row is the freely reduced word `b^carry * unprocessed_prefix` and
the restored helper is `b^d a^epsilon`. A processed `b^sign` is rotated by
one conjugation; a processed `a^sign` is cancelled against the helper or
its inverse. When `sign!=epsilon` first conjugate the helper by `a^epsilon`,
multiply, then undo that helper turn. The appended `b`-power is rotated
through `|d|` paid letter conjugations. If `d=0`, just one signed right
multiplication removes the processed `a`. These literal identities are the
Theory279 schedule and do not depend on the order in which helpers were
enumerated. The process stops when the unprocessed prefix contains no `a`.
The active row is then exactly `b^E`.

If `d!=0`, conjugate the helper by `a^epsilon` to obtain `a^epsilon b^d`;
then `|d|` right multiplications by the now-singleton active row (with sign
`-sign(d)*E`) clear its `b` letters. Sign inversions and, if needed, the
five native moves `(2,5,2,9,1)` align the positive ordered target.

Let `c=|u|`, let `s` be the number of scanned suffix letters through the
leftmost `a` in `w` (zero when there is none), `m` the number of `a`
occurrences, and `o` the number with sign opposite to `epsilon`. The exact
coordinate atom count, legal no-ops included, is

`A0 = c+|q|+s + [d!=0]*(m|d|+2o+|d|+1)`
`     + [epsilon<0]+[E<0]+5[generator/row order differs]`.

The inherited bounds `B0<=max(|r_0|+|r_1|+m*max(|d|-1,0),4 if swapped)`
and `W0<=(A0+1)*B0` apply separately to each such path. Enumerating all at
most four `(row,generator)` choices is therefore a finite family of valid
native schedules, not a broader primitive-word recognition assertion.

## 2. Depth-four paid transport

Theory280's paid transport lemma applies to every finite right-Nielsen shear
word `Q`, not just its historical depth-two exposure. Enumerate all words
over native IDs `2,3,4,5` of length at most four with no adjacent inverse
pair: `1+4+12+36+108=161` witnesses. Both compositions of the symbolic
generator images `beta_Q` and their inverse `gamma_Q` are checked exactly.
The literal native witness from the positive basis to `beta_Q(x,y)` is `Q`
itself, by induction on its right multiplications.

For each helper choice on `gamma_Q(S)`, lift the coordinate path `P`:
inversions and right multiplications are unchanged, while conjugation by
letter `a` becomes all letters of `beta_Q(a)` in reverse order. Append the
reversed inverse of `Q`. By the homomorphism identities this runs

`S -> beta_Q(x,y) -> (x,y)`.

The exact paid length is

`A = |P|-number_of_conjugations(P)`
`    + sum_(conjugations by a in P) |beta_Q(a)| + |Q|`.

Nothing cancels no-ops or coordinate-boundary atoms. Every actual interior
state, including inverse-basis alignment, remains subject to the native peak
and work caps. Symbolic application of `gamma_Q` is a proposal calculation,
not a zero-cost path pretending to move the native source.

The implementation regenerates the full chosen helper, maps, coordinate and
native paths, phase labels and exact cost before execution. Its equality
check rejects forged metadata, not only forged endpoints. The code's finite
family allows exactly the witnessed depths above; the mathematical transport
lemma itself has no depth-four restriction.

## 3. Actual family extension versus resource guarantees

Let `F2` be the depth-two, first-helper family, `F4` the depth-four first-helper
family, and `H4` the depth-four all-helper family. Every old witness occurs
among the new witnesses. Scanning `(row,generator)` in the old order puts
the old helper first among all helpers, with identical metadata and literal
expansion. Therefore, with source and paths labelled,

`F2 subset F4 subset H4`.

The inclusions are inputwise statements, not claims that they are strict
on every source. Any observed strictness is reported by an explicit extra
literal path or a success difference on the frozen panel. Removing the
first-return restriction changes schedules, not merely their ranking.

The Theory282 lower-bound and strict-dominance proofs apply verbatim to any
of these finite path families. In each family, prune exact atom violations,
certified peak/work violations, or strict domination by a previously paid
completed same-source/target path. Identical vectors alone never suffice.
When there are no reserve skips, the retained archive is exactly the finite
Pareto frontier of that family's box-feasible paths (distinct equal-cost
paths included). Thus complete-family enlargement cannot destroy the
existence of a feasible path, though it can change the selected path.

Under a limited reserve, the inputwise inclusions do NOT imply success or
call monotonicity. Extra earlier candidates may consume the reserve before
an older candidate can be attempted. Therefore all reserve skips explicitly
remain unknown, and experiment success/call counts are recorded rather than
asserted by a dominance theorem.

## 4. Accounting, evidence and non-claims

For a proposed path of `A` atoms, reserve `2A` before execution. A completion
or first-cap-violating prefix of length `k` executes `k` native transitions
and replays all `k`; its exact author-native charge is `2k`. Hence the arm's
total charge is `2 sum k <= 4096`. The initial state and endpoint contribute
to both peak/work conventions. External independent replay is additional
validation, outside that allowance and separately charged in the receipt.

Bound propagation makes no native transition. Its full trace is uniquely
reconstructible from the source and retained literal path; the evidence keeps
its resource vector and canonical trace digest. Source-level registries keep
every complete alternative expansion and all coordinate/helper provenance,
including infeasible/pruned paths; those remain proposals, not certificates.

This is a new bounded producer built from inherited streaming and transport
lemmas, not new general AC mathematics. It proves neither all-primitive
recognition nor ordinary/stable AC in general, and makes no hard-presentation
or runtime claim. Determinant-one nontriviality controls remain essential.
Nonrecognition is bounded by the finite coordinate exposure and unique-core
grammar. Failure with recognized candidates additionally depends on the
resource box and reserve. No oracle, learned policy, hidden native profiling,
Fox extension, or new free-group Lean correctness theorem is introduced.
