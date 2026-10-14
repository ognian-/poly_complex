# Theory412 detached runtime and trajectory derivations

## Actual guarded services

The three proposals execute (1) the leading-power regularized original k1,r2
normalizer, (2) the fixed-table binary adder lowered into the literal seven-rule
recorder, and (3) principal-function recipes on the exact36-divisor catalog.
The underlying analytic and geometric arguments remain primary-lane proofs,
subject to independent mathematical review. This runtime packet does not
relabel a successful command as that review or as a native grammar action.

The wrapper bounds request bytes before parsing, refuses duplicate keys and
nonfinite JSON, enforces depth and scalar size, and requires an exact request
schema. The primary entrypoint is compiled from a verified byte buffer. Its
pinned data and proof dependencies are checked before and after execution.
The principal constructor still rereads data paths internally; interpreter
libraries are environment dependencies. This is not an atomic multi-file
snapshot and does not rule out changed-and-restored (ABA) histories. Nine
copied-manifest hostile tests check digest refusal without changing any
sealed primary file.

The adder accepts at most4096bits per input; unlike the older generic wrapper,
its scalar bound must accommodate those4096characters. The bound is selected
by the immutable manifest, not by an untrusted request. The normalizer retains
its tighter rational-string bound and may refuse otherwise valid mathematical
inputs when the finite tail/quadrature/positivity certificate fails. A valid
principal-divisor nonrelation is a mathematical negative answer, distinct
from malformed input rejection.

## A new exact linear recorder cost for this adder

Let n>=1 be the maximum of the two input-string lengths, including leading
zeros. The source adder reads n padded bit pairs from left to right on the
least-significant-bit-first tape. At pair j it writes (a_j+b_j+c_j) mod2,
retains carry floor((a_j+b_j+c_j)/2), and moves one cell right. After exactly
n such transitions the head encounters the blank pair, writes the final
carry, and halts without moving. Induction on j gives the usual binary-sum
invariant. Thus there are n+1 source transitions, with moves1 repeated n
times followed by move0, regardless of the values of the bits or carry.

For a recorder macrostep with new source head h' and current history frontier
f, write g=f-h'. The seven literal phase counts are

    (1, 1, g-1, 1, 1, g, 1).

Indeed rules1 and2 update the source and mark h'; the rightward scan starts
at h'+1 and applies rule3 until the frontier f, hence g-1 times. Rule4 writes
the retained history at f; rule5 creates the next frontier at f+1 and starts
the return scan at f. Rule6 returns to the marked h', hence g times. Rule7
clears the mark and restores source control. The total is2g+4. This is the
literal count in the original recorder implementation, not a new macro-cost
unit.

Initially h=0,f=2. At bit macrostep j=0,...,n-1, h=j,f=j+2 and h'=j+1, so g=1
and the cost is6. The frontier and source head advance together. At the final
blank/carry macrostep, h'=n,f=n+2, so g=2 and the cost is8. Summing gives

    source_steps = n+1,
    recorder_steps = 6n+8,
    rule_counts = (n+1,n+1,1,n+1,n+1,n+2,n+1).

The only rule3 step occurs during the final stationary source transition.
Assuming that final transition moves right would falsely give6n+6 and remove
one rule3 and one rule6 application. Independent phase arithmetic detects
this hostile at every tested length, including carry0 and carry1 cases.
The primary entrypoint is not imported by the independent reconstruction.
Five actual strict-wrapper calls at n=1,2,17,257,4096 agree, and980 independent
small binary additions check the carry/output and phase formulas (the exact
count is recorded in independent-cost-reconstruction-v1.json).

This improves the previous unspecialized recorder-cost question for this
monotone adder: a moving history frontier gives constant literal overhead.
It does not prove linear Python running time. In particular the implementation
checks all recorded marks at each macrostep. Nor does it identify this
transition count with any prescribed physical clock. A useful successor is
to lower this exact moving-frontier invariant into the actual native action
API and compare cost on compositions that pause or revisit earlier cells.

## Conditioned trajectory evaluation

The suite was frozen before its commands ran. Two symbolic full scans use
only the supplied exact service ID and request schema. Their forward/reverse
orders inspect every visible contract and count UTF8 positions and bytes,
so scan effort and checker allocations are compared case by case rather
than inferred from a nominal call count. Each has12 actual calls:6 positive,
3 hostile and3 useful partial computations retaining a missing native tail.
The13 no-path states per policy comprise3 temporal masks,3 operational-family
masks,3 zero-budget cases and4 standing benchmark sentinels. No no-path result
is a theorem about the full atlas or a benchmark impossibility.

There are50 raw policy traces,25 typed states and3 executed operational
families. Companion outputs and both policy orders count within one family.
The four benchmark labels are unexecuted sentinels, not four mathematical
samples. Temporal masks remove all412candidate actions; family masks remove
the tested operational contract. Neither claims exhaustive hidden ancestry
or independent research discovery. No model is fitted, training effective
sample size is0, and no return-conditioning or reinforcement gate opens.

The equal call budget is supplemented by exact within-family quadrature,
transition and relation/factor counters. Those primitive currencies are not
identified across unrelated families. Root admission and postactivation
public commands are separate pending closure obligations.
