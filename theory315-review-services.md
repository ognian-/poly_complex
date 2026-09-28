# Theory315 — independent literal-service and interface review

Scope: `apoly/theory315_services.py`, `apoly/theory315_interfaces.py`, the
new receivers they call, and explicit derived-packet boundaries. Baseline
`6ad629b9e1cdc4e23a3ef273299922ff79f950f2`. This is a code/API skeptical
review, not mathematical promotion. `automatic_promotions = 0`.

**Closure boundary:** the runtime digest was deliberately
`PENDING_REVIEWED_FREEZE` during this review. Production `verify()` was not
disabled or treated as broken. The main integrator must freeze and validate
the actual dependency closure and run the real native engine afterward.
The tests below are not that validation.

## Findings and corrections

1. The Hom/transfer rational parser and the RDIC trace parser originally
   constructed `Fraction(s)` before checking canonical syntax. A short
   exponent string could therefore expand into a large integer before being
   rejected; the string-length cap was not a computational bound. Both now
   require the exact integer/fraction grammar **before** arithmetic, retain
   their existing length caps, and still require canonical reduced strings.
   Tests instrument the Fraction call on malformed inputs to prove it is
   not reached; no dangerous exponent expansion was executed.
2. The Grushin API originally admitted arbitrary Hermite indices before
   symbolic differentiation/simplification. The service now requires
   integer index0..32 and a nonzero integer Fourier mode whose absolute
   value has at most32 bits, before symbolic work. The mathematical
   `modal()` helper and all-index theorem are unchanged.
3. The inherited rule wrapper constructs an output record even when a Hom
   continuation reports an obstruction. The final sort and schema are
   `NativeVaryingLinearHomAnalysis` / `NativeVaryingLinearHomAnalysis-v1`.
   `positive_comparison` is true exactly when every requested arity is solved;
   otherwise the record preserves the actual lower components and first
   projected obstruction. Outer `constructed` means an **analysis certificate
   was constructed**, not that an obstructed comparison exists. A positive
   comparison consumer must check that flag and the requested bound.
4. The filtered output originally retained phi but omitted the supplied
   W/F weights and word. The final Hom and transfer outputs retain detached
   complete inputs. The path inclusion now reports both its scalar-form
   degree and its total degree including the even coefficient power. This
   prevents an isolated `filtration_checked=true` label from losing the
   filtration to which it referred.
5. RDIC v5 is an append-only provenance update for parser hardening and the
   current producer pin. Its mathematical `certificate()` payload is exactly
   equal to v4 after removing producer metadata. Earlier receipts are not
   overwritten. The active RDIC proof points to v5.

## Literal coordinates and guard checks

Hom f1 decoding uses every native label, including u,v and off-diagonal
contractible gauge coordinates; it is not a diagonal-only or identity-only
interface. The service checks degree and the unary chain equation. Higher
theta coordinates use the inherited cohomology-prefix basis, whereas exact
gauges use the full native basis. A theta row with output u is rejected,
not silently cast to a cohomology coordinate. Duplicate rows, numeric label
aliases, floats, Booleans, unknown receiver/coefficient tags and unsupported
arity keys are rejected. A genuine invertible-chain/non-algebra f1 returns
the arity-two obstruction and only its actual f1 component.

The full mathematical Hom theorem has unrestricted finite coordinate spaces;
the service has an explicit **5000 sparse rows per component** bound and
arity2..5. In particular it does not serialize every dense arity-four/five
theta or gauge point. This is an operational bound, not evidence that those
points or further comparisons do not exist. The scope string now says so.

Filtered input indices mean x^j tensor (e0,e1,u), ordered by index3j+r.
The code validates the actual word against the coefficient truncation,
cohomological degrees, endpoint polynomial, both multiplicative filtrations
and the identical path/cone coefficient object. For word `[3,5,2]`, the
operation is x^2u/12 in total degree5; the path inclusion has scalar degree0,
coefficient degree4 and total degree4, as required for a degree-minus-two
ternary unshifted inclusion. A coefficient power beyond the truncation is
explicitly zero; its displayed scalar polynomial is not promoted to a
nonzero element of A. No noncommutative S,T to MHS conversion is accepted.

Hodge rechecks both supplied raw finite maps, keeps the field/normalizing
root-cover scope, selected channels, beta and complete input, and detaches
the cached tensor normalization. Mutating a returned Gram entry does not
affect a later result. Changing a channel changes the input digest and the
recipe, even when the Gram remains the same. Derived Hodge receipts are not
accepted as raw map inputs.

Geometry accepts the exact versioned integral-chain schema, not an asserted
constructed result. Adding a coefficient claim or using Boolean graph
endpoints is rejected. Its arbitrary-PL-to-Chow nonclaim remains intact.

## Derived metric/RDIC packets and interface composition

The reviewed metric v3 and RDIC v4 guards survive the new service wrappers.
Each first-stage receiver returns detached copies of cached data. Each
second-stage receiver reconstructs from the exact raw input and compares
literal canonical JSON, rather than Python equality. Thus int/Boolean,
int/float and list/tuple aliases do not authorize a derived packet. Tests
mutate nested minimizers, determinants, octonion structure constants and
authority fields; each altered derived input is rejected, and later fresh
first-stage outputs remain correct.

The two composed interfaces really call family→minimum and
trace-module→multiplication-residual. Their intermediate sorts
`NativePrimitiveIntegralFamily` and `NativeOctonionicTraceModule` are excluded
from the new raw-sort allowlist. Isolated registry tests reject fabricated
raw instances and Python tuple payloads. This supports the typed boundary;
it is not a claim to have run the full inherited engine with a frozen runtime
closure. The main integrator owns that subsequent end-to-end test.

## Budgets, residuals and verification authority

Reviewed finite bounds include: Hom arity2..5 and5000 rows/component;
path polynomial degree1..8, coefficient truncation at most4 and arity1..5;
metric32-bit ports,256-bit boundary, period<=20000 and at most3000000 lattice
enumerations; supplied Hodge field degree<=8, coordinate polynomial degree<=6
and map degree1..3; and the new modal cap above. The finite-isogeny service
accepts only the named degree-three system, not arbitrary polynomial systems.
The surrounding ObjectRegistry additionally bounds JSON depth, object size,
object count and total registry size. Checker-call budgets are **not** a
universal CPU-time guarantee for every exact-algebra input: e.g. Hodge
coefficient heights have no separate small bit cap, and the metric helper
checks its port bit limit after constructing its primitive basis. Those
limits are not concealed as general adversarial runtime guarantees.

`tests/test_theory315_services_review.py` contains13 isolated tests. They
patch `services.verify()` only inside test setup, to reach guard code while
the runtime manifest is pending; they do not modify production verification.
The malformed-syntax test additionally instruments Fraction to prove early
rejection, without substituting results of valid mathematical computation.
The suite checks real finite receivers and exact outputs after those isolated
closure patches. All13 pass. No authoritative atlas/grammar records or
commits were created by this reviewer. Final real-closure verification,
actual search composition/checker budgets and publication remain the main
integrator's obligations.
