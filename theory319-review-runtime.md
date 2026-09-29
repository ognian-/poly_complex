# Theory319 — independent native runtime review

Result: **PASS, 18 tests**, 10.845 seconds reported by unittest; audited
Sage-enabled Python process exit0. Tested repository commit
`f61a9185e20528d50f3f20bea3defd4b19c88e73`.
`automatic_promotions=0`.

The fresh test file adapts the completed Theory318 runtime-boundary audit to
the eight actual Theory319 receiver schemas and guards. Positive verification
used the real frozen runtime closure. It was not mocked or bypassed. No test
repair or production-file change was necessary after the first production
run. This reviewer owns the separate supported-geometry implementation, but
did not write the services, interface registry, or runtime dependency freezer.

## 1. Actual invocation and result

Executed the absolute path
`/home/ogi-agent/github/poly_complex/tests/test_theory319_native.py` with
`/home/ogi-agent/.local/sage-10.9/bin/python` through
`/home/ogi-agent/.local/bin/glibc-local-run`. The process used the documented
Sage/Singular environment, the repository apoly directory on PYTHONPATH,
`PYTHONDONTWRITEBYTECODE=1`, and a fresh disk-backed temporary directory
under `/home/ogi-agent/.cache/poly-complex/native319.*`.

The terminal result was:

```text
Ran 18 tests in 10.845s

OK
```

The tested dependency manifest SHA-256 exactly matched the literal
`DEPENDENCY_SHA` in the production services module. Test, services,
interfaces and dependency-manifest hashes were read before and after the
run and were unchanged. The entire manifest closure was rehashed by the
actual services verification, including repeated warm calls.

## 2. Verified boundaries

- Exact eight new rule/interface declarations match the independently listed
  receiver table. Theory318's229 rules and241 interfaces are preserved in
  order and value; the new engine has237 rules and249 interfaces. Disabling
  the new delta reconstructs the complete inherited registry and raw sorts.
- The supplied historical catalogue remains54 detached objects. No new
  Theory319 raw input or unverified output certificate is silently inserted
  into that catalogue; the old and new registry payloads agree.
- All eight native services execute their actual literal fixtures, and all
  eight typed interfaces bind, plan and execute with one exact checker call.
  Their typed results equal direct guarded-service results.
- Each receiver rejects an independently selected malformed fixture both
  directly and through the typed engine. The typed result is
  `no-certificate`, with a rejected event and no result—not a positive
  certificate. Unknown assertion/source fields reject in every receiver.
- New result sorts cannot be uploaded as raw verified certificates. Stale
  supplied raw-object digests reject. Literal-envelope limits reject floats,
  tuples, symbolic objects, non-string keys, overlong strings/integers/lists
  and excessive nesting before the native parser.
- Successful `constructed` envelopes preserve negative conclusions:
  missing weighted primitives/determinant class, ordinary associativity
  non-claims, absent general geometric comparison, non-Galois changed branch,
  missing integral saturation, a failed C-infinity map, rank-zero
  reconstruction failure, obstructed Dolbeault tangent, and a formal Chern
  check that supplies no geometric cycle. Constructed analysis is not
  synonymous with a solved mathematical obstruction.
- Every runtime dependency is rehashed after a warm success. In-memory
  tampering with the last dependency or the inherited octonion tensor
  rejects before the native parser, even when the tensor cache is warm.
  Changed manifest bytes and `PENDING` authority reject as unreviewed.
- Input/output payloads and registry reads are deeply detached. Mutating one
  engine's interface template is detected without contaminating a newly
  created engine. Zero checker budget stops without a call; changed goals
  and forged object-bound plans reject.

Negative dependency tests intercepted hash results or read bytes **in memory**.
No mathematical evidence, pinned tensor, dependency manifest, service, or
atlas file was modified by those controls.

## 3. Exact tested file identities

Raw SHA-256 pins for the test and native boundary:

```text
d4e454375fd04a1fd74a8af9941f9d4ec2f82a1fc07e0ac6b2320f40222a1ccc  tests/test_theory319_native.py
c53e39db83d02789cfd10f43a1b30b03fac218af2f9e6d1ec7347a3af573e71f  apoly/theory319_services.py
213346a84581a393d24a4a4cb3a008f14555d643823a02137678b0dbe9b306c3  apoly/theory319_interfaces.py
16b4f93075568b6605f98d56a136b6fe125812beb0ac4700e7f76711de3628bd  theory319-runtime-dependencies.json
6418120a2e68ff524545b0a3dc7bc7c00da99300ed09020bbdcd2c786456980c  apoly/theory319_rdic.py
3d3606334c0d3b4c3cad1837e2d29360bef61b1881ee2a79853b61ac5407ede0  apoly/theory319_fold.py
834927b1c65e6f58e3a484cb4808f6151ef5fd64776643ca6e84ef8a8fca2cf7  apoly/theory319_geometry.py
dbb35ab16f4c48c7ef2173939f9c52b3673b87c6a301f4e6f89b8a3a95f0ca3a  apoly/theory319_hodge.py
e84fc38251b739e990339025d4778cf66404ee6b737e969329baed43c6fd7d0b  apoly/theory319_transfer.py
fc37450c247988ee0a8f789fbac8a523de5d0d9c1025782ea9094d55e1774a86  apoly/theory319_metric.py
a39b8571e5d54c6d220e15fd707adce22da651dfc03ab8cefe32f22c4267deda  apoly/theory319_hyperkahler.py
b105a499161cc42b5b009c6dd674f82ac69db5998273192d9df6d409d87e8c48  apoly/theory319_producer.py
adb171f24b9ddb8092b497c791f719dd654c903049f0a1eaf7fb6428b088e680  apoly/theory318_interfaces.py
945492e2cefcbad8bb9903edff3736cb4b65ea8f5aa3de11a1ddced0fcc15dd1  apoly/theory316_services.py
85097a93ba63a2d302742db7a0f6028656f79130828bc7a5008d7283411a61d7  apoly/theory269_live_search.py
967e6158a4f556a3e5e233d0b2a4607da46ae8ef0f1fb32cc3653ab187fa5505  theory315-rdic-v5.json
```

The pinned runtime manifest supplies the complete transitive file list and
individual digests; the explicit list above is the audit-facing boundary,
not a replacement for that manifest.

## 4. Scope and remaining validation

No blocking runtime issue was found in this run. The result covers the
literal fixtures, selected hostile inputs and exact frozen production
closure. It is not exhaustive testing of every allowed numerical packet,
not a formal proof of the receiver mathematics, and not automatic theorem
promotion.

This audit intentionally does not claim to validate the later current-data
CLI/backend publication, atlas/grammar/coordinate manifests, source retrieval,
or trajectory-policy lane. Those need their own integration receipts.
All mathematical authority and unresolved broad benchmark gates remain as
stated in their receiver-local proofs and main-agent adjudication.
