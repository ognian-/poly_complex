# Theory284 AC — literal row-acquisition composition and paid bounds

Written receiver-local proof, advisory until root adjudication. The receiver
is ordinary rank two, fourteen literal moves, ordered positive target `(x,y)`.
This is not a theorem about unrestricted AC or a new terminal primitive-word
recognizer. `automatic_promotions=0`.

## Different producer and composition lemma

For relators `(r,s)`, move IDs 2,3 replace r by `r s^(+/-1)` and IDs 4,5
replace s by `s r^(+/-1)`, followed by free reduction. These act on RELATOR
rows. They are not the generator automorphisms used in the inherited
coordinate-exposure compiler. Each preserves normal closure and determinant
up to the unchanged unimodular row operation, but those invariants alone
never certify the target.

Let C be one of the sixteen nonempty length-at-most-two row prefixes with
no adjacent inverse pair. Execute C on the native source S and pay its
observed-prefix replay. If this actually reaches U inside the box, the
Theory283 all-helper compiler at the FIXED coordinate depth two supplies
finite proposed paths P from U to `(x,y)`. Its written streaming/transport
lemma applies to this literal U exactly as to an original source. Therefore
concatenation CP is a literal native path from S to `(x,y)`. No free source
coordinate transport, inverse generator map or missing row acquisition is
inserted between the two parts. The complete concatenation is independently
executed and replayed from S before it enters the certificate archive.

The empty C retains the entire depth-two all-helper baseline family. A
cap-violating C produces no inspected endpoint; all later tails would still
contain that violating prefix. A prefix without a helper is a PAID dead end,
not a mathematical obstruction. Each nonempty prefix is acquired separately,
including repeat visits to a state and legal no-ops. This is intentionally
not a shared-prefix tree optimization.

For complete C and P with intermediate total relator length L(U), the exact
resource laws are

    A(CP) = A(C) + A(P),
    B(CP) = max(B(C), B(P)),
    W(CP) = W(C) + W(P) - L(U).

They follow by concatenating the two literal state lists and counting the
common intermediate state once. The actual checker uses the combined list,
not merely these formulas. Theory282's lower-bound recurrence applies to
any literal14 sequence, so its certified cap and strict-Pareto rejection
rules remain sound for CP. Equality alone does not prune. Already completed
same-source certificates are the only dominance witnesses.

## Accounting and finite-family conclusion

Before acquiring C, reserve `2|C|`; a completed or first-cap-violating prefix
of k atoms costs exactly 2k native calls: execution and full observed-prefix
replay. No terminal helper inspection occurs until a successful acquisition.
Before attempting CP, separately reserve `2|CP|`. Its observed k atoms again
cost 2k, with the initial/endpoint costs included in the literal replay.
Thus acquisition costs are not amortized away, and prefix atoms may honestly
be paid in both acquisition and later completion attempts.

The total per-arm author cost is

    2 sum(acquired observed lengths) + 2 sum(completion observed lengths).

Every summand is recorded and the implementation counts actual receiver
calls to check equality. Symbolic substitutions, helper scans, schedule
production and bound propagation are separate computations, not native
transitions and not zero CPU. Additional independent-kernel validation calls
are outside the author allowance and separately reported.

If there are no acquisition/completion reserve skips, the retained archive
is the Pareto frontier of box-feasible paths in this finite acquired family,
with equal-cost distinct paths retained. Cap-failed prefixes cannot hide a
box-feasible continuation. Under a limited allowance, extra acquisition and
attempts can consume reserves, so family inclusion does NOT imply success
monotonicity. No-path remains bounded by prefixes, depth-two coordinates,
all-helper grammar, caps and allowance.

## One prospective path tradeoff, not expanded source recognition

The frozen source `row-5-5` is

    r = x^-3 y x,
    s = y^-1 x^-1 y x y^-1 x.

Prefix `(2,5)` takes `(r,s)` to `(rs,r^-1)`, since the second multiplication
is `s(rs)^-1=r^-1`. The literal acquired second row is
`x^-1 y^-1 x^3`. The inherited coordinate witness `(5,5)` sends generator
y to `y x^-2`; its inverse sends y to `y x^2`. In those coordinates the
second row becomes `x^-3 y^-1 x^3`, exposing the singleton cyclic helper.
The helper's row/generator choice is `(1,2)`, with negative orientation.

The full native path is

    (2,5,10,10,10,6,3,6,2,7,3,6,2,1,0,4,4).

The last `(4,4)` is the PAID inverse-basis correction, not an implicit
endpoint equivalence. The exact checked vector `(atoms,peak,work)` is
`(17,17,167)` versus baseline `(19,11,120)`. It is a shorter atom-first
selection but is NOT Pareto domination and is not tight-box feasible. This
source was already recognized by the baseline. All literal states and the
alternate baseline path remain in the receipt. No outcome-informed source
family or positive refill is added.
