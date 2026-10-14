# Theory412 independent runtime and trajectory review

The three proposed public services have distinct mathematical receivers. Their
shared wrapper gives a bounded execution interface; it does not combine them
into a native construction or strengthen their producer theorems.

## Exact adder cost and its limits

For two nonempty inputs of padded length n, the source machine reads exactly n
bit pairs, moving right at each pair, and then reads the blank pair, writes the
last carry and halts without moving. The source transition count is n+1. The
invariant after j pairs is that the low j output bits and retained carry encode
the sum of the low j input bits. Leading zeros change the padded length but not
the represented number. This proves the addition invariant for every finite n;
the callable implementation separately limits each input to 4096 bits.

At source head h and history frontier f, the new source head h' is marked.
Rules 1,2,4,5,7 each run once. Rule 3 scans from h'+1 to f and therefore runs
f-h'-1 times; rule 6 returns from f to h' and runs f-h' times. Thus one
macrostep costs 2(f-h')+4 literal transitions. Initially h=0,f=2. Each moving
bit step has f-h'=1, hence costs 6; the final stationary carry step has gap 2,
hence costs 8. The seven rule totals are

    (n+1, n+1, 1, n+1, n+1, n+2, n+1),

and their sum is 6n+8. Treating the halting step as moving right gives 6n+6 and
incorrectly removes one rule-3 and one rule-6 transition. The independent
reviewer reimplemented school addition and explicit head/frontier scans without
importing the producer, checked all 5460 padded pairs through six bits, and
joined that reconstruction to changed actual wrapper calls, including 4096-bit
no-carry and all-carry cases. Actual wrapper code checks the literal inverse row
at each transition. A separate code inspection confirms that the mark dictionary
is scanned after every macrostep: linear literal transition count does not
assert linear Python running time. No physical clock identification follows.

## Principal functions and normalizer

The principal-function service accepts exactly 36 integer coefficients, with
booleans and coefficients outside the declared bound rejected. It reconstructs
an integral combination of 22 fixed relation rows and emits powers of the exact
28 factors. Independent changed combinations verify that the factor divisors
sum to the requested vector and the total homogeneous weight is zero. A vector
outside the relation lattice returns a successful CHECKED-NONRELATION response,
distinct from malformed-input refusal. These arithmetic joins consume the
separately reviewed geometry of the fixed factors; they do not independently
prove those factors' geometric divisors, expand the remaining catalog, or solve
arbitrary rational equivalence.

The normalizer retains the original k1,r2 clock and the specified rational
parameter and work bounds. Leading-power subtraction changes the convergence
estimate, not the receiver. The independent changed a=1 case uses exponential
Gamma survival to compare the returned ball with the closed expression
1-L_u(1), evaluated using an independently written real special-function
formula. The balls overlap and the returned radius satisfies the requested
bound. This checks a sensitive normalization and sign boundary while generic
contour correctness remains subject to the independent analytic review. A
mathematically admissible parameter may still fail the bounded work or
positivity certificate; service availability is not totality of the theorem.

## Execution, pins, and metadata

All three wrappers reject duplicate keys, unexpected fields, wrong receiver or
type, and copied transitive dependency digests in fresh independent calls. The
primary adds its own byte, depth, nonfinite and size controls. A verified buffer
supplies the executed primary entrypoint. Transitive data are checked before and
after execution, but some are reread internally. Neither these tests nor the
wrapper provide an atomic multi-file snapshot or exclude changed-and-restored
histories. The Python/Sage/library environment is declared, not content-frozen
by these repository pins. Repository-facing publication pins are relative.

Review found inherited metadata in the raw record: four services, predecessor
schema and old review counts despite three current services and pending review.
It also found that trajectory targets had been labeled by input request schemas,
and that the pre-execution state carried a terminal residual narrative. The
producer preserves those historical bytes and issues explicit corrected views.
The corrections are retrospective semantic metadata; they do not retroactively
become prospective policy features or new evidence of a successful search.

## Policy evaluation and native boundary

The policies perform opposite full scans of the same three literal contracts.
They use exact supplied service ID and request schema, not inferred intent,
benchmark labels, output values, mathematical claims or learned scores. The
comparison is a deterministic environment audit. It is not a contest between a
learned policy and a symbolic baseline. Per-case call budgets, scan work and
receiver-specific primitive counters are compared; a quadrature evaluation is
not equated with a recorder transition or a divisor coefficient.

The 50 traces comprise 25 paired typed states, three executed operational
families, and four unexecuted benchmark labels. Policy twins, companion receipts
and variants are grouped. Training ESS is zero. Temporal masks remove all
current proposals; whole-lineage masks remove the tested exact operational
family, not every hidden historical ancestor. A bounded no-path result carries
its frozen slice and reopening condition. Useful partials retain their missing
native continuation. No learned gain, independent discovery generalization,
reinforcement readiness or automatic promotion is established.

Four fresh actual native API calls independently test a changed rational Euler
construction, a two-call useful partial, an exact zero-shape rejection, and a
zero-budget abstention. They use six constructor callbacks and constitute one
inherited mathematical family. They add no native interface or rule and do not
cast any Theory412 service into a native action. Root adoption and actual
postactivation public validation remain separate obligations.
