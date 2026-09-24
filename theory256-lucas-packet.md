# Theory 256 advisory — Lucas complete-factor packet handoff

**Authority:** receiver-local source audit and finite exact control, not an atlas/grammar promotion. Baseline `bdd38de43f95eeedcafdbf61b3ddf994f2c02c1c`; `automatic_promotions = 0`. The question is `B010-MA-001` in `../wiring-assist/batch-010-manual-adjudication-backlog.jsonl`.

## Verdict

There **is** a source-native bounded packet producer: `make_packet(n)` in `apoly/theory192_lucas_nplus1.py:135–155` constructs the Theory 192 Lucas certificate using trial-division factor acquisition from `apoly/theory192_common.py:124–138`. Its stored `odd_prime_clients` in `theory192-lucas-n-plus-one-certificates.json:8` are exactly the records read by the Theory 193 recursive-DAG constructor at `apoly/theory193_recursive_lucas.py:137–142`. The latter's acceptance routine at `:90–134` checks the complete factor product and recursively certifies every distinct factor (terminal `2` excepted). Thus the *bounded Theory 192 → Theory 193 receiver handoff* is real and already exercised for the 167 prime clients below 1000; it is not a new prime-index route.

The more ambitious **atlas-record-to-grammar-port binding is not declared**. `P19943` has `TypedPacket → BuildPrimeIndexObserverResult` and `P19947` independently has `TypedPacket → BuildRecursiveLucasDAGResult` (`atlas-deltas/theory193/grammar.jsonl:333,337`). The former result is not the latter input. A scan of the pinned `atlas-deltas/**/grammar.jsonl` found no declaration whose `output_sort` is `TypedPacket`. More importantly, `TypedPacket` here is a broad placeholder: the `P19947` grammar declaration does not state a refined schema for the source fixture or a binding from the Theory 192 records. A sort label alone must not be treated as a source-native adapter. This negative statement is bounded to the pinned grammar declarations and this receiver, not to all conceivable constructors.

The **uniform/fast producer** remains open. Theory 192 explicitly calls complete `N+1` factorization an input obligation (`theory192-factorization-acquisition-debt.md:3`; `theory192-lucas-n-plus-one-contract.json:2–20`). Theory 193 prices complete factorization of every `N+1` and bounded `P,Q` search as construction inputs; its finite fixture uses trial division during construction, not verification (`theory193-recursive-lucas-cost.json:2–8`; `theory193-factorization-acquisition-cost.md:3`). The recursive verifier removes trusted *prime-factor leaves*, not factor acquisition (`theory193-recursive-lucas-adapter.json:4–17`, `theory193-recursive-lucas-residuals.json:9–16`).

## Receiver-local exact control

The stored packet for `N=5` has `N+1=6=2·3`, `P=-8`, `Q=-7`, `D=92`, and two factor rows (`theory192-lucas-n-plus-one-certificates.json:49–89`). The `N=3` packet has `4=2²` and supplies the needed child. Loading these two rows into `arithmetic_checks` and `recursive_verify` from `apoly/theory193_recursive_lucas.py` returned `True` for both nodes. Deleting the factor `3` from the `N=5` list made the product check and acceptance `False`; deleting the `N=3` child packet also made `N=5` acceptance `False`. This was run read-only with the repository Python code, not with a newly invented adapter. Reconstructing `make_packet(5)` matched the stored `N=5` row exactly, with two parameter attempts and `valid=True`.

The two hostiles test distinct obligations: exact product/completeness and recursive factor-primality evidence. They do not establish a general factorization algorithm. The existing mutation ledger already records these control families (`theory193-recursive-lucas-hostiles.json:2–30`); our local run is a receiver check because the packet is a necessary input to the present handoff, not a ritual replay of all Theory 193 work.

## Cheapest next receiver check and guards

If a typed grammar binding is desired, define a *narrow* input such as `CompleteLucasPacket(N)` (or a family/DAG packet) rather than silently identifying generic `TypedPacket` with `BuildPrimeIndexObserverResult`. For one `N=5` instance, an adapter must specify: the exact source row and `N`, `P,Q,D`; the complete prime/exponent list with product `N+1`; provenance and construction cost for acquiring it; factor-child certificate references down to `2`; terminal Lucas residue and each proper-rank gcd gate; and the receiver function/normalization. Then run the existing verifier on the source row and the two hostiles above. This would establish a **finite receiver binding**, still not a uniform factor constructor. The hard-fail falsifier is a packet that passes only the product equality while missing a child prime certificate, or a prime-index observer result that cannot supply the complete `N+1` factor list.

Guard the coefficient domain as integer arithmetic, the odd-`N` theorem scope with terminal `2`, exact factor multiplicities, Jacobi/discriminant and gcd conditions, strict recursive descent, source provenance, construction-vs-verification cost, and bounded-vs-uniform authority. No ECPP or sublinear/fast factor acquisition follows.

## Novelty and recommendation

Theory 254 already named this as a *receiver-construction attempt* (`theory254-wiring-feedback.md:45–54`); Theory 255 did not close it. The new adjudication is the **three-level separation**: finite source-native fixture succeeds; `P19943 → P19947` is a sort mismatch; a reviewed grammar-level producer/binding and general acquisition remain absent. Reclassify `B010-MA-001` from wholly unadjudicated to `bounded native fixture / unbound grammar port / uniform producer open`. Do not add an executable atlas edge yet. A small explicit wrapper/binding, if useful for search, is the legitimate next implementation task; its evidence should be checked on held-out and hostile packets before promotion.

### Pinned source digests

- `atlas-deltas/theory193/grammar.jsonl`: `ccb013c8c6e7504ac5b24dc830ff08b58a76a8fda68b85b752b5c58294351e6b`
- `theory192-lucas-n-plus-one-certificates.json`: `a75db9515b8053ae36b46a3d791fd38097361349d1da44157886f0177fadea33`
- `apoly/theory192_lucas_nplus1.py`: `9e43c90d707a7a77a47a6ab3caac0a2630eaca8e27c32c6c0f6451e1a9c68a8d`
- `apoly/theory192_common.py`: `6ecc5ad7464363fb54662606fbf9b45c77a7881c16065a5536c106ecd5208580`
- `apoly/theory193_recursive_lucas.py`: `51d8e703683b894693c32b1ae2726490d00f3b157b6e4801d04210ecfa9c0650`
