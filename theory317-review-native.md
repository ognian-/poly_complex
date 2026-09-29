# Theory317 independent runtime and native-service review

Reviewer: mathematical geometry/chart agent, independent of runtime/service
implementation. Baseline `f353c86b90853b7d9015e4554d85fa5a27730d79`.
Reviewed source hashes are pinned in the JSON. No implementation, old file,
atlas or grammar was changed by this review. Automatic promotions=0.

Disposition: no blocker found within the declared trusted-process and
literal-input boundary. This is a source/behavior review, not a proof that
arbitrary monkeypatching or a malicious Python interpreter is impossible.

## 1. Source closure remains live after cache warming

The mathematical closure has474 pinned files; its own fixed hash is
`2519b739aaedc15e2b831f036d9a6d07e3765793532ca37a50327e76d461997e`.
`services.verify()` rereads and hashes the manifest, then rehashes every row
on every call. The guard runs before literal validation and native parsing.
There is no successful-verification cache in that path.

An independent AST walk from the new service/interface/runtime and all eight
mathematical modules found236 local Python files. Every reached file is in
the closure except the service and interface wrappers themselves, which the
engine pins separately. The manifest retains all438 predecessor pins; the
runtime's dynamic historical-module list also stays within that inherited
boundary. External Python/Sage/library versions remain environmental
dependencies, not magically covered by local-file SHA256s.

New executed checks instrumented real file hashing, without a mocked-success
shortcut: the first direct metric call hashed474 files and a second warmed
call hashed474 again. A simulated changed last row (`theory317-transfer.md`)
was rejected before a patched native parser could run. Restoring the hash
function restored normal verification. No historical or proof file was
actually edited for this test.

The ordinary SearchEngine also verifies the registry, bytecode/contract
fingerprint and source pins at operations. The per-construction portable
declaration fingerprint is an extra source-pinned equality check, not a
replacement for the live bytecode check.

## 2. Cache boundary and exact declaration preservation

The cache stores rule declarations, frozen raw-sort membership and serialized
interface templates. Each caller receives fresh dataclass wrappers and newly
deserialized template trees. Plans, input/output payloads and object registries
are not shared. The new builder includes the full Theory316 declaration set
before adding any Theory317 rules. Duplicate names and conflicting old pins
are rejected by the retained engine and new merge boundary.

I inspected the13-test predecessor-equivalence suite and its executed receipt,
including exact rule/callable/order, interface/order, raw-sort and438-pin
equality against one freshly built original engine. I did not rerun that
183-second original-constructor comparison as a trust ritual; no relevant
source changed. Independently constructed new baseline engines satisfy the
frozen declaration check, and mutating a detached cached-interface tree did
not alter their contract digest. The source hashes and test receipt remain
separately distinguishable from my independently executed checks.

The timing prose correctly reports constructor observations with warmed imports
and a separate fresh-process run; it does not claim statistical speedup,
whole-search cost, or removal of verification. Declaration caching is not
a mathematical authority promotion.

## 3. A constructed analysis is not a positive realization

The nine new interface output sorts are not registered as raw inputs. Each
interface binds one explicit native input to the guarded function. The wrapper
deep-copies both sides and preserves the whole result dictionary. An outer
`constructed` envelope means that the analysis was computed, not that every
inner mathematical existence predicate is true.

The independent novel test supplied tangent projections of the same rank1,
each idempotent and selfadjoint for its actual Fubini–Study metric, but with
nonzero overlap-intertwining defects. Through the typed engine it returned:

    execution status = constructed
    positive_orthogonal_fibre_projection = false
    global_tangent_subbundle_certified = false
    law_bundle.same_fixed_law_glues = false.

Thus neither matching dimensions nor orthogonality was silently promoted to
gluing. Mutating the returned nested input did not affect a second execution.
Uploading `NativeProjectiveChartTransport` as raw data was rejected; all nine
new output sorts remain outside the raw registry.

Source inspection and the author's separate eight-test service suite preserve
the other negative boundaries: strict-real filtered map nonexistence,
singular strict inverse, absent arbitrary S,T comparison, failed nested
exact-cochain pullback, non-determinant-class flat weight, Laurent period,
and no same-object product on pM. Service names and outer statuses do not
erase these native fields. Source-record labels remain unbound inputs and
extra asserted-certificate fields reject.

## 4. Integration wording boundary

The chart-bearing psRDIC sector document keeps actual chart dimension,
incidence degree, bundle rank and trace rank separate. It does not claim
every RDIC is a manifold or that local eigenvalues create a global measure.
Its P² instance has no nontrivial boundary attachment; describing it as
realizing packet items1–4 should be read with empty boundary data, not as
an implementation of arbitrary stratum gluing. The (P¹)³ chain receiver is
explicitly separate and its comparison obstruction remains visible.

The main-integration synthesis was not yet available when this native review
was frozen. No claim of having reviewed that absent text is made; any later
synthesis audit must be an additional receipt. This does not block the
already reviewed native services or mathematical receiver packets.
