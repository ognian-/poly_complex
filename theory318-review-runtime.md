# Theory318 independent native-runtime review

Reviewer: RDIC lane author, independent of the root-owned service/interface
integration. Mathematical authority is not promoted by these tests.
`automatic_promotions=0`. No mathematical evidence, inherited source,
shared configuration or atlas file was edited by this audit.

Disposition: no blocker found in the reviewed literal-input, trusted-process
boundary. All 17 independent tests pass against the real frozen closure.
The review does not assert protection from a malicious Python interpreter,
arbitrary process monkeypatching, or changes in external native libraries.

## 1. Complete declaration preservation

Compared a fresh actual Theory317 engine with both Theory318 variants.
The former has 221 rules and 233 interfaces. The new engine has 229 and
241: exactly the eight declared additions, in the expected order. Every
old rule and interface retains its name, input/output sorts, callable,
contract and template. The old declarations are preserved as the initial
ordered segment. No old name is shadowed.

`include_new=False` retains precisely the Theory317 declarations and raw
sorts; it still uses the newer, wider source-verification boundary. With
the new declarations enabled, the raw-sort addition is exactly the eight
input sorts. None of the eight output sorts is accepted as raw data.
Every inherited source pin is retained unchanged in both variants.

## 2. Literal and object-bound authority boundaries

Executed all eight direct services and all eight typed interfaces on their
actual native fixtures. Caller inputs remain unchanged, nested outputs are
detached, and mutating a returned input or a caller registry payload does
not affect later execution. Interface templates are detached between engine
instances; a mutated internal template fails the engine's contract check.

Every service rejects both an extra asserted-certificate field and an
unbound source-record field. All eight output sorts reject attempted raw
certificate uploads. A supplied stale payload digest rejects. The global
literal envelope rejects floats, tuples, arbitrary objects, non-string
keys, overlong strings, oversized integers/lists and overdeep nesting before
the native parser can run.

The typed layer keeps its independent requested-goal check and reconstructs
the current object-bound derivation. A rehashed forged plan and a changed
external goal reject. Zero checker budget yields a budget stop with no
native calls. A native extra-field rejection produces `no-certificate`,
with no positive result, rather than an apparent mathematical realization.

## 3. Constructed analyses retain negative mathematics

Through the full typed engine, a constructed envelope preserves the actual
negative flags: RDIC missing L2 primitive/nonclosed image/no uniform bound;
the ruler's absent global quartic or exact moving path claim; the nonzero
Hodge class not representable over the smaller base; unsupported arbitrary
caps and PL-to-Chow comparison; the missing-p2 failure of all-arity equations;
the logarithm obstruction; and the nonassociative corner witness.

Nested geometry receipts likewise keep both the closed-sphere primitive
obstruction and the failure of a punctured primitive vanishing on its
boundary. Thus the outer execution status certifies a completed analysis,
not a positive answer to every existence predicate inside that analysis.

## 4. Actual live dependency verification, including warm caches

The frozen mathematical manifest has 507 unique file pins and SHA256
`73af1d2227522be0e358111c20243092cec4ce433aab3773647ab3a3bd2ba3f0`.
It explicitly includes all eight new receiver implementations and the
inherited `theory315-rdic-v5.json` tensor. The manifest and the two new
service/interface wrapper files are additionally engine-pinned.

Two consecutive calls after warming the service traced the real file-hash
function and observed all 507 rows re-read, in manifest order, each time.
No successful verification was stubbed. A changed final dependency row was
simulated only in the hash return value and was rejected before a patched
native parser could execute. The same test specifically warmed the corner
table cache, then simulated a changed inherited octonion tensor; verification
again rejected before the native parser. Restoring the real hash function
restored ordinary successful verification.

A separate in-memory interception changed the bytes returned for the
manifest, without changing any file on disk. Its fixed SHA rejected those
bytes. A pending-authority sentinel also rejected. These checks address the
previous mathematical review's explicit warm-cache dependency condition.

Independently walked local Python imports from the two wrappers, all eight
receivers, and the explicit historical module list used by the one-pass
builder. All 329 reached local Python files occur in the mathematical
closure or the two directly pinned wrappers. This is a static local-import
audit with that declared dynamic seed, not a claim that every possible
Python dynamic import or external library is content-addressed here.

## 5. Reproduction and execution result

The test file is `tests/test_theory318_native.py`. The actual passing command,
run at the repository root, was:

```sh
sage -c 'import runpy,sys; sys.argv=["/home/ogi-agent/github/poly_complex/tests/test_theory318_native.py","-v"]; runpy.run_path(sys.argv[0],run_name="__main__")'
```

Result: 17 tests, all passed, unittest-reported time 7.093 seconds. This is
a single runtime observation, not a performance benchmark. The launcher
uses `/home/ogi-agent/.local/sage-10.9/bin/python` and supplies the required
Sage/Singular environment. A preliminary direct audit-Python Sage import
lacked the Singular executable path; no mathematical test was judged on
that incomplete environment. The real manifest was required from setup;
there was no skipped or synthetic passing run while it was pending.

## SHA256 pins at review

```text
3b9a665ee588bc4b38ca1de330fa1221e45f22de4fac14dc9a0d65728bdb6ce8  tests/test_theory318_native.py
e666a2ba1d4c7e06c3205994dd34e0fc0898c3cd9409b0e0eb205856bb508ec7  apoly/theory318_services.py
adb171f24b9ddb8092b497c791f719dd654c903049f0a1eaf7fb6428b088e680  apoly/theory318_interfaces.py
73af1d2227522be0e358111c20243092cec4ce433aab3773647ab3a3bd2ba3f0  theory318-runtime-dependencies.json
967e6158a4f556a3e5e233d0b2a4607da46ae8ef0f1fb32cc3653ab187fa5505  theory315-rdic-v5.json
da24e63413031f98ff9b00e4b12a3b2d2cb21dea5ac998fc39ca64d92cf068f1  apoly/theory317_runtime.py
8f8e083eb2030fbd932a88e640827e93cfcea906f6e7be8b6844c7088ddd8064  apoly/theory317_interfaces.py
```
