# Theory279 AC — cyclic streaming: all-word proof and cost separation

Authority: submitted receiver-local written proof, supported separately by
finite native replay; no automatic admission or Lean verification of the
compiler. The only moves below are the fourteen ordinary rank-two native
inversions, right multiplications by the other row or its inverse, and
conjugations `C_l(r)=l r l^-1`. Free reduction is the native representation
of a group word, not permission to perform free cyclic conjugation.

## 1. Input class and its relation to earlier work

Let the freely reduced ordered tuple have a helper at row `i` of the form

`h = c b^p a^epsilon b^q c^-1`,

where `a,b` are distinct positive generators, `epsilon=+/-1`, and `c` is
the maximal literal cyclic-stripping prefix. Its nonempty cyclic core has
exactly one occurrence of `a`. This is a literal recognizer, not an assertion
that an arbitrary primitive word has this form. The other word is `w`.
Write `n=|w|`, `D=|p+q|`, `d=p+q`, `c0=|c|`, and `N0=|h|+n`.
Since the core is cyclically reduced, its two `b` powers have compatible
signs; in particular its length is `D+1`.

The determinant of the exponent matrix is, up to row/column ordering sign,
`epsilon E`, where

`E = exp_b(w) - epsilon d exp_a(w)`.

Thus unimodularity implies `E=+/-1`. It is a checked arithmetic guard, not
an inference that arbitrary unimodular presentations are AC trivial.

Theory265 already proved restored-helper singleton/factor operations;
Theory266 already acquired raw unique-occurrence substitutions and compiled
stable empty-target paths. This paper does not claim that inherited family
or group identity as new. Its new construction is the streaming native
compiler and its quantitative bounds. Paid cyclic-core exposure also accepts
some bare tuples that the raw unique-occurrence scan rejects, without
searching a native prefix. Theory267's bounded native exposure is a distinct
inherited route, not contradicted or superseded universally.

## 2. Paid triangular normalization

If `c=c_1...c_c0`, conjugate the helper successively by
`c_1^-1,...,c_c0^-1`. Each step removes the actual matching first and last
letters, decreasing total length by two. This takes exactly `c0` atoms.
Next rotate every terminal letter of `b^q` to the front by conjugating the
helper by that same signed `b` letter. These `|q|` atoms produce exactly

`H = b^d a^epsilon`.

Core cyclic reduction implies all those normalization lengths equal
`D+1`; even in a more general compatible free-word calculation they cannot
increase. The other row is unchanged. No helper is normalized for free.

## 3. Streaming invariant, including hidden free cancellations

Scan the ORIGINAL word `w` from right to left, stopping after processing its
leftmost `a` occurrence. If it has no `a`, scan zero letters. Suppose the
unprocessed original prefix is `u` and the accumulated signed `b` exponent
is `k`. The invariant is the exact free-group identity

`active = red(b^k u)`, while `helper = H`.

It is an identity about the original prefix, not an assumption that every
original letter remains visible in the reduced active word.

If `u=v b^s`, one paid conjugation by `b^s` gives

`b^s (b^k v b^s) b^-s = b^(k+s) v`.

If `u=v a^epsilon`, right multiplication by `H^-1` gives

`(b^k v a^epsilon)(a^-epsilon b^-d) = b^k v b^-d`.

Conjugation by `b^-d`, expanded into `D` signed-letter conjugations, gives
`b^(k-d) v`. The block takes exactly `D+1` atoms.

If `u=v a^-epsilon`, first turn the HELPER by conjugation with
`a^epsilon`, obtaining `a^epsilon b^d`. Right multiplication of the active
row then gives `b^k v b^d`. Rotate the appended power by `D` conjugations
to obtain `b^(k+d) v`. Restore the helper by `a^-epsilon`. This costs
exactly `D+3` atoms and restores its literal value, not merely its class.

When `d=0`, use one right multiplication with sign `-s epsilon` for either
`a^s`. No helper turn/restore is emitted in this branch. All emitted no-op
conjugations in the other branches remain charged.

These are identities in the ambient free group, so cancellation between
`b^k` and the original prefix cannot falsify the induction. For the length
claim, if a prefix still contains an `a`, its last `a` cannot have been
cancelled by a leading pure `b` power. Thus substitution really removes a
terminal `a` and appends at most `D` letters. During rotation, a non-pure-
`b` word has the displayed terminal signed `b`; rotation removes it and
prepends one letter, possibly causing further cancellation. A pure `b`
word commutes with the conjugating `b`, so the rotation is a paid no-op.
Consequently rotations never increase active length. Helper turns preserve
its length `D+1` exactly.

After the last `a` is processed the unprocessed prefix is also a pure `b`
power. The invariant gives the literal reduced active endpoint `b^E`.
For `E=+/-1` this is a singleton, not a quotient-shadow target.

## 4. Clearing the helper and literal alignment

If `d != 0`, rotate the terminal `a^epsilon` of `H` to the front in one
native conjugation: `b^d a^epsilon -> a^epsilon b^d`. Exactly `D` right
multiplications by the singleton other row, with sign
`-sign(d) E`, clear the terminal `b` power. If `d=0`, omit the entire block.
The two rows are now `a^epsilon` and `b^E` at their original addresses.
Invert each negative row; let the number of these inversions be `v`.

If the resulting ordered tuple is `(y,x)`, use native IDs `[2,5,2,9,1]`:

`(y,x) -> (yx,x) -> (yx,y^-1) -> (yxy^-1,y^-1)`
`       -> (x,y^-1) -> (x,y)`.

The five additional total lengths are `3,3,4,2,2`; its full certificate
has `(A,B,W)=(5,4,16)`. This reorders the commuting final inversion and
helper conjugation of the inherited Theory268 swap (work 18). Neither
ordering is a free row swap; no atom-optimality assertion is made.

## 5. Exact atoms and universal peak/work bounds

Let `m` count original `a` occurrences in `w`, `m_op` those of sign
`-epsilon`, and `K` the number of original letters scanned (from the end
through the leftmost `a`, or zero if absent). Let `s` be 1 for swapped
positive singleton endpoints, otherwise 0. The submitted compiler emits
exactly

`A = c0 + |q| + K + v + 5s`, if `D=0`,

`A = c0 + |q| + K + mD + 2m_op + (D+1) + v + 5s`, if `D>0`.

No simplification of emitted no-op atoms is implicit in these equalities.
Before alignment the peak satisfies the sharper bound

`B <= max(N0, D+1+n+m max(D-1,0))`.

With alignment include `4s` in the maximum. The code checks the convenient
slightly weaker bound `B <= max(N0+m max(D-1,0), 4s)`. Work includes the
initial state, so the universal explicit bound is `W <= (A+1)B_bound`.
This is linear atom complexity in `|c|+|w|` when the core length is bounded;
it is not a general linear-time Python runtime assertion.

There is also an exact all-word work formula, useful when cancellation makes
the coarse bound loose. Stripping including the initial state contributes
`(c0+1)N0-c0(c0+1)`. Normalization contributes `|q|(D+1+n)`.
For each scanned `b^t` with remaining prefix `u`, add

`D+1 + |red(b^(k+t) u)|`.

For a scanned `a^t`, put `r=-t epsilon d`, `delta=sign(r)` when `D>0`.
The multiply-and-rotate block contributes exactly

`sum_(j=0)^D [D+1 + |red(b^(k+j delta) u b^(r-j delta))|]`.

For an opposite-sign occurrence with `D>0`, add the two helper-turn costs

`D+1+|red(b^k u a^t)|` and `D+1+|red(b^(k+r)u)|`.

For `D=0` use just `1+|red(b^k u)|`. Update `k` according to the invariant.
Final singleton clearing contributes `(D+1)(D+4)/2` when `D>0`, zero
otherwise. Sign alignment contributes `2v` and swapped-row alignment `14s`.
These finite free-word expressions specify W exactly, without invoking any
search or treating a family-level bound as an observed native cost.

## 6. Explicit quadratic-versus-linear compiler separation

For integer `m>=1`, define the reduced word

`w_m = (x y x^-1 y^-1)^(m-1) x y x^-1`.

The source `(x,w_m)` has total length `4m`, and is in the already inherited
raw singleton class. Streaming chooses the first helper `x`, `d=0`, scans
all `4m-1` letters and emits

`A_stream=4m-1`, `B_stream=4m`, `W_stream=8m^2+4m`.

For `r>=2`, a reverse-scan block has active lengths

`4r-1 -> 4r-2 -> 4r-2 -> 4r-3 -> 4r-5`.

The last block is `3 -> 2 -> 2 -> 1`. Including the untouched helper,
initial length `4m`, and every repeated length gives the stated W exactly.

For the inherited LEFTMOST occurrence/restored-helper factor policy used by
the frozen ordinary control, the first deletion at stage `r` has suffix
length `4r-2`, costing `8r-3` atoms. Its second deletion has suffix length
`4r-4`, costing `8r-7`. The resulting word is exactly `w_(r-1)`, or `y`
at the last stage. Hence

`A_factor = sum_(r=1)^m (16r-10) = 8m^2-2m`.

This proves a strict native-atom improvement against that named compiler
for every `m>=1`. It does not prove shorter-than-optimal paths or superiority
over the plain/C2 searches; those searches can discover different paths.
It does not assert novelty of the familiar presentation family.

## 7. Guards and non-claims

All input words are literal reduced signed rank-two words; booleans, zero,
out-of-alphabet letters, wrong rank and malformed tuples are rejected.
Nonunimodularity and absence of a cyclic-core unique occurrence reject this
producer, not the whole AC problem. The compiler requires the positive
ordered target, pays all signs/order changes, and never stabilizes. Every
actual atom is checked against path/peak/work limits and native allowance.
Its online budget reserves full final replay. Failed prefixes and the first
cost-violating atom remain visible; a stopped partial trace is not a success
certificate or a bounded infeasibility theorem.

The proof is receiver-local written mathematics. Finite independent native
replay validates code executions, not this universal theorem. Root review
owns any promotion. No claims about general primitive-word recognition,
Tietze moves, arbitrary normal-closure witnesses, generic speedup, learning,
or general AC triviality are made.
