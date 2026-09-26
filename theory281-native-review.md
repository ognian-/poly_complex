# Theory281 native receiver independent review

Recommendation: accept the supplied-input finite dihedral receiver and its
84-rule/90-interface extension. No source inference, analytic limit execution,
automatic promotion or arbitrary group-ring realization is provided.

The adapter requires exactly `n,a,moment_order,coefficient`; its coefficient
must equal literal JSON `"Z"`. The numerical guards reject booleans and
noninteger values, and require `3<=n<=32`, `1<=a<=4`, `0<=p<=4`.
The lower bound on `n` excludes the abelian small dihedral quotients.
The low-level rule helper receives its arity from the typed search engine;
it is not itself a general untyped packet parser.

Independent spot evaluation at `(n,a,p)=(11,4,2)` gives finite moment
`102960`, rank `10`, and pseudodeterminant `4^10 11^8`, with both
`source_record_binding=False` and `analytic_limit_executed=False`.
Twelve malformed/hostile packets are rejected: boolean, float and out-of-range
integers; wrong coefficient; added source-binding field; and missing field.

The reconstructed engine has exactly 84 rules and 90 interfaces, retains
the inherited `relation-lattice-moment-exact` rule, and rejects planning
the supplied-example goal against an empty object registry. With the actual
supplied `DihedralTraceInput`, the shipped example plans and constructs in
one checker call. This is literal arithmetic execution, not a theorem
obtained from an atlas record or parameter metadata.

Inheritance is conservative by inspection: the wrapper copies all parent
nonprimitive rules/interfaces and reuses the same primitive collections,
then appends its one new rule/interface. Pin propagation includes the parent
and both new implementation files. Duplicate names are rejected by the
inherited engine, rather than silently shadowed.

[Independent receipt](theory281-native-review.json) contains the spot value,
full supplied-example execution, guard count and source/example digests.
The checks ran as part of `apoly/theory281_spectral_review.py`, using the
absolute audited interpreter through `glibc-local-run`, bytecode disabled.
The author's test suite was not rerun. The independent spectral review
separately reconstructs the nonabelian multiplication and regular trace;
this adapter review does not pretend that finite arithmetic executes the
analytic infinite-group law. Root alone owns promotion and atlas admission.
