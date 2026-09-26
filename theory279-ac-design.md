# Theory279 AC — prospective cyclic-streaming substitution

Baseline `bc224f56132d652ea8eb3d18b9de4e9fd31a8e06`. Ordinary rank-two
receiver `ac-r2-v1`, its fourteen native moves, and literal ordered target
`((1,),(2,))` only. `automatic_promotions=0`. This design and its JSON
freeze precede all new native tests and solver comparisons.

## Mathematical question and new construction

Theory265 already compiles unchanged-row factors and singleton clearing;
Theory266 already acquires substitutions from a raw unique occurrence, and
Theory267 searches for that guard. Those are inherited, not new discoveries.
The new mechanism is a cyclic streaming substitution, with paid cyclic-core
exposure, whose cost is linear in the scanned word for a fixed helper core.
It is not a new restart policy, target quotient, or general AC theorem.

Recognize a helper `c b^p a^epsilon b^q c^-1` by maximal cyclic stripping
and one literal occurrence of generator `a` in its cyclic core. Here
`{a,b}={x,y}`, `epsilon=+/-1`, and powers are signed integer powers.
Strip `c` by paid letter conjugations; rotate the suffix `b^q` to the front,
obtaining `b^d a^epsilon`, `d=p+q`. For the other relator `w`, scan original
letters right-to-left through its leftmost `a` occurrence. Maintain the
literal group identity `active=red(b^k unprocessed_prefix)`.

An original `b^s` is processed by conjugation by `b^s`. An `a^epsilon`
is removed by right multiplication by the helper inverse, then the newly
appended `b^-d` is rotated to the front with `|d|` paid conjugations. An
`a^-epsilon` uses the helper conjugated by `a^epsilon`, right multiplication,
`|d|` rotations of `b^d`, and restoration of the helper by `a^-epsilon`.
For `d=0`, both signs need only one multiplication. No-op atoms remain paid.

The resulting other row is `b^E`, where
`E=exp_b(w)-epsilon*d*exp_a(w)`. Under determinant `+/-1`, `E=+/-1`.
Use that singleton to clear `b^d` from the helper by one terminal `a`
rotation and `|d|` multiplications (zero if `d=0`), invert negative singleton
rows, and align swapped positive rows with the literal five-atom sequence
`[2,5,2,9,1]`. The sequence has additional lengths `3,3,4,2,2`, not a free
row swap. Derive all-word atom, peak and work bounds before acceptance.

## Frozen prospective panel

Choose six fresh signed orbits in each of two strata, without native probes:

- Raw unique-occurrence: total length ten; row lengths `(3,7)`, `(4,6)`,
  `(6,4)`, `(7,3)`; unimodular; the deterministic cyclic-core recognizer
  chooses a core with `d != 0` and at least two occurrences of its eliminated
  generator in the other row; the raw Theory266 guard is present.
- Cyclic-core-only: row lengths `(5,5)`; unimodular; no generator has exactly
  one occurrence in either raw row; the cyclic-core recognizer succeeds.

Exclude every signed source orbit found in the Theory265–273 freezes and
Theory274 design JSON. Select least SHA256 of salt
`theory279-cyclic-stream-v1:` plus compact literal-source JSON, one per signed
orbit, independently within each stratum. Inputs are bare words, not authored
native paths. This is an intentionally structural panel, not a generic AC
distribution, temporal holdout, or whole-lineage holdout. All generated
receipts remain one mathematical construction family.

Run four arms once per case, rotating arm order by case index:

1. Inherited plain literal search from Theory272.
2. Inherited strongest single-worker target-fixed C2 search, unchanged.
3. Restored-factor control: the same cyclic-core exposure, then the inherited
   unchanged-row factor compiler per occurrence, with ordinary singleton
   clearing and the same paid sign/order alignment. This is explicitly an
   ordinary adaptation, not a claim that an old stable solver had this API.
4. New cyclic-streaming compiler.

Every arm receives native caps `(atoms,peak,work)=(64,48,3072)` and at most
4096 author-native applications, including attempted atoms and full final
replay. A final-replay reserve is enforced; every macro interior is expanded
into the actual fourteen native IDs. There are no extra resets, hidden native
precomputation, free cyclic reductions, source relabellings, or target-orbit
successes. Non-native recognition and free-word identity work are reported
separately. Equal ceilings do not imply equal consumed work or equal CPU.
Retain all failures, prefixes, exact selected paths/costs, and independent
replays. No native comparison is used to change this panel or policy.

## Validation, hostile controls and authority

Prove streaming identities for all words, including cancellations at the
processed-prefix boundary. Test all reduced active words through length five
against short triangular helpers, all signs/addresses, selected nontrivial
conjugators, and an independently implemented repeated-pair reducer/native
kernel. Exact test domains and call counts are recorded. Guard malformed
letters/types, nonunique cyclic cores, nonunimodular tuples, wrong targets,
rank changes, atom/peak/work undercaps, and inadequate native-replay budget.
Keep concrete raw-guard rejection and cyclic-core success witnesses.

The written construction and bounds can earn a receiver-local proved status
only after main review; finite tests are computational, not universal proof.
No Lean claim, general speedup, optimality, general primitive-word recognition,
or AC conjecture claim follows. Nonrecognition and quota stops are bounded by
this grammar, exact receiver and frozen budgets; reopen on a changed producer,
resource box or input scope. Root campaign owns recurring halo/corpus/policy
lanes and every authoritative atlas/grammar admission.
