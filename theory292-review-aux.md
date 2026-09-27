# Theory292 — independent skeptical review of auxiliary receivers

Recommendation: accept the scoped results after the two corrections below.
This review was independent of the root-owned implementations. No reviewed
code was edited by the reviewer, no broad benchmark was replayed, and no
standing obligation was discharged. Exact source hashes and checks are in
`theory292-review-aux.json`; `automatic_promotions=0`.

## Findings and resolutions

1. **Exact spectral input gap, resolved.** The initial callback check rejected
   symbols and wrong dimensions but not SymPy Float atoms. Root added explicit
   float rejection to both the callback matrix and reference projection, with
   two regression tests. An inexact callback now returns `invalid-response`
   after exactly one paid attempted address. Rational family results are
   unchanged; the executable guard now matches the proof's exact-data scope.
2. **AC cost-label overreach, resolved by scope correction.** Heap sifts,
   comparisons and Python hashing internals are not individually charged.
   Queue/lookup calls have declared event tariffs. The frozen design/receipt
   is therefore an event-weighted comparison, not a fully metered primitive
   word-RAM execution. `theory292-ac-cost-clarification.md` preserves this
   correction append-only, without changing recorded outcomes or costs.

## Mathematical reconstruction

For Mellin, the pole locations, multiplicity-q leading factor `beta^-q`,
harmonic-number logarithmic jets and scaled branch sector agree. Recurrence
moves the right Gamma factor to a positive strip; `T>=max(1,1/beta)` is
exactly what permits discarding its denominator factors in the upper bound.
The beta-integral/half-integer anchor supplies a uniform horizontal-strip
majorant. The recorded polynomial/exponential tails and two-cap bounds have
the correct normalization, and right-upward minus left-upward is the positive
residue orientation. One extra direct Taylor product with p=q=3 and unequal
slopes2,1/2 matched the logarithmic formula. The primary identities were
checked at [DLMF5.7.E3](https://dlmf.nist.gov/5.7.E3),
[5.12.E1](https://dlmf.nist.gov/5.12.E1), and
[5.4.E4](https://dlmf.nist.gov/5.4.E4). No individual contour value or arbitrary
Fox-H construction is thereby certified.

For spectral recovery, `delta<c/2` separates the zero and support bands;
the first shortlex support contact is the unique shortened neighbor under
the supplied long-word family hypothesis. Its three longer candidates are
separated by the center threshold. The address count is
`(|B(R-1)|-1)+3=2*3^(R-1)+1`. The frame estimate follows by two unitary
differences and contributes at most `2 eta M`. The decoder correctly keeps
family/error certification and phase recovery false: supplying a number
called delta does not itself prove that the oracle satisfies the bound.

For AC, append/cancellation plus interning gives canonical reduced-word
IDs; inversion, multiplication and conjugation retain the ordinary move
semantics. Certificates are expanded and replayed in the original receiver.
The outcome-known panel, representation-plus-scheduling change, state-pruned
search bounds and event-weighted model remain explicit. Both arms still
solve0/1/1 cases, and the DAG's extra intern hits do not establish a new
certificate or a general search advantage. Bounded failures are not
nonreachability results.

## Services and formal boundary

The four recorded supplied service outputs were independently reconstructed
exactly. All twenty Theory292 source-pin occurrences in their four proposals
match current code. The packet retains four checker calls, eight hostile
guard rejections, 115 interfaces, 109 rules and zero source-record bindings.
The generic de Rham projector does not certify rational Betti coordinates,
cycle membership or cover descent. The cochain services retain their actual
carriers, shifted conventions and arity bounds; higher comparison is not
strict-magma transport.

All eleven auxiliary tests passed. Independent compilation with
`./lean-env.sh lake env lean EnvLean/Theory292Core.lean` succeeded. The raw
`lean` wrapper initially lacked Mathlib search paths; this was an invocation
issue, resolved by the Lake environment. The three compiled statements are
the projection residual, uniqueness of a supplied fixed/kernel split, and
odd powers of a nontrivial order-two detector. They use the standard printed
Lean axioms only, with none for the last statement. They do not formalize
the geometric projector, Hodge filtration, native fields, higher-Chow
admissibility, contour convergence, or the complete cochain transfer.

No unresolved correctness finding remains in this bounded review. These
receipts support main-agent adjudication of the named scopes only.
