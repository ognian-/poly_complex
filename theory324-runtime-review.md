# Theory324 independent staged runtime and chart-interoperability review

Reviewer: `/root/t324_blind_geometry`. Scope: root's four service wrappers,
interface registration, current live backend, dependency-freeze builder and
their interaction with the separately guarded advisory chart. This is a
pre-activation review: `DEPENDENCY_SHA='PENDING'` remains deliberate until
the review files and runtime closure are frozen. No atlas mutation or
activation was performed by this reviewer. Automatic promotions=0.

## Reviewed implementation pins

| File | SHA256 |
|---|---|
| `apoly/theory324_services.py` (PENDING draft) | `7c81b085d2b566872edf4e0025024f97ba23848091fd963be63ea956544c22df` |
| `apoly/theory324_interfaces.py` | `8804f8670568f407eec57b151cb3a7abc7b58008b351cd5a8db9ef941a31e782` |
| `apoly/theory324_live_search_current.py` | `70de89e83655061b87ae01d1fe26797ce190e2c6c14d27711f5b43a5f8ad76af` |
| `apoly/theory324_dependencies.py` | `b72ff3ca03170ab2b473e606b94ad1d78142cb508135ac8aaa2823ae9ebfb2a1` |
| `apoly/theory324_search.py` | `946257fcdd00f6a57244d90f64785d19bdf80c5bde1f07696bc32b8ba6942e55` |
| `apoly/theory324_chart_guard.py` | `00ef3f939039bbf0e82b58fd04428d8891bb365b9da76854a530b9448a5a8e5e` |
| `theory324-chart-code-pins-v1.json` | `fb23a1cb6e567871a3a004b32d01273d1fdd66e748be873ec13a5a6c71946576` |
| `tests/test_theory324_chart_guard.py` | `a9c5783ef22fc2d590c1c07217d53babfb605301b8e4be80c85d82d9a8c94816` |

## Findings repaired before this snapshot

1. The first service draft imported `theory324_rdic.receive_packet`, but
   that mathematical module exposes `analysis`. Root changed the service
   import/call to `analysis`, leaving mathematical evidence unchanged.
   All four current dispatch functions now match their native fixture APIs.
2. The copied live-wrapper pin loop originally ended at323, and the new
   frozen dependency builder omitted the current live backend. Root added
   `apoly/theory324_live_search_current.py` to the frozen closure and extended
   the live loop through324. The current wrapper can no longer evade its
   instance pins merely because it is the new version.

The two repairs above were confirmed in the pinned files, not inferred
from a promised later change.

## Service and interface boundary

The wrapper verifies its expected closure before validating the literal
envelope or dispatching to the native receiver. Inputs and outputs are
deep-copied. The inherited literal validator rejects non-JSON objects and
floats, controls depth/node/size budgets, and does not replace native
mathematical guards. Current native fixtures are dispatched as follows:

| Interface | Input sort | Native entry |
|---|---|---|
| `star-collision-metric` | `StarCollisionMetricInput` | specialization `receive_packet` |
| `spectral-response-certificate` | `SpectralResponseInput` | RDIC `analysis` |
| `algebraic-relative-gauge` | `AlgebraicRelativeGaugeInput` | fold `receive_packet` |
| `projected-K3-detector` | `ProjectedK3Input` | Hodge `receive_packet` |

There are exactly four new rules, interfaces and raw sorts. Existing
Theory317–323 extension tuples are appended to the frozen earlier runtime
declarations without replacing their names or contracts. The inherited
engine still checks duplicate declarations, source pins, exact object
types and independently supplied execution goals. A constructed analysis
packet is not permission to promote its mathematical conclusions.

The dependency builder first checks all inherited expected digests, then
adds the current mathematical proofs/receipts, independent reviews,
chart trust root/manifest and live implementation. It does not rewrite
old evidence or install an unreviewed closure during an ordinary service
call. The expected manifest digest remains a literal service trust root,
not an input parameter accepted from a caller.

## Live search and advisory chart remain separate

The live constructor performs one native-engine initialization and retains
lazy direct-source construction. Its source getter validates all direct
source pins against the instance boundary and closes a failed source.
Its inherited closed-instance, issued-envelope and independently supplied
goal checks remain in force. Source cards and indexed declarations are
not converted into native input values. A full post-activation live run
against the newly published atlas is intentionally left to root's
publication validation; no such run is claimed here while services are
PENDING and the new data publication is incomplete.

The CLI chart branch calls the standard-library-first chart guard without
loading the native backend. Thus advisory chart use is not blocked by
native PENDING state, and chart success is not evidence of native activation.
The chart guard checks its separately anchored eleven-file closure before
imports/construction and after run/close, verifies constructor-frozen
canonical atlas sources, and preserves the actual V3 result unchanged.
The managed cache, 2GiB logical cap, three-snapshot cap and leases remain
the inherited implementation. No legacy cache constructor is introduced.

The scopes differ deliberately: current native services have a pre-call
expected-source check; the chart wrapper additionally has defined
post-execution checks. This review does not describe native service calls
as a hermetic import system, a sandbox, or protection from arbitrary
in-process monkeypatching or change-and-restore races. The chart document
states its analogous trusted-interpreter/trust-root limitations explicitly.

## Executed diagnostics

- All 14 `test_theory324_chart_guard.py` tests passed, including real
  managed-driver equality, CLI operation without native import, each code
  mutation, expected-manifest forgery, source changes during execution,
  close-time changes, cold/cached missing sources and strict query guards.
  Deliberate mutations occurred only in temporary copied trees.
- A read-only dispatch smoke test called each wrapper's undecorated body
  and compared its result exactly with the native fixture result. All four
  matched. This checks dispatch wiring, not activation of the guarded API.
- Calling the guarded services in their actual PENDING state failed closed.
  Instrumented in-process tests confirmed the verifier executes first,
  deep copies isolate caller data, and a float is rejected by the literal
  envelope. These deliberately patched verification only for an isolated
  copy/validation test; they are not evidence of an accepted frozen call.
- Imported interface declarations have exactly four new rules/interfaces/
  sorts, and the independent chart closure verifier passes.

System Python successfully runs the new rational RDIC/chart tests, but
cannot import the inherited native interface stack because it lacks SymPy.
The dispatch/interface diagnostic was rerun successfully with the documented
`glibc-local-run` launcher and installed Sage10.9 Python, absolute repository
PYTHONPATH and `PYTHONDONTWRITEBYTECODE=1`. No packages were installed and
that environment failure was not called a mathematical rejection.

## Activation handoff

After freezing this review, root must build the runtime dependency manifest,
replace only the PENDING expected-digest literal, pin that activated service
at the outer interface/publication layer, and perform the live/native
positive and hostile smoke tests on the published Theory324 data. The
service hash recorded above intentionally refers to the reviewed PENDING
draft; the activation receipt must record the resulting literal-only change.

Conclusion: the two concrete integration issues were repaired. The staged
implementation and independent chart interoperability pass this bounded
review. Final activation/publication validation remains explicit root work,
not an inferred success from advisory chart tests.
