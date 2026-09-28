# Theory305 independent supplied-interface review

Advisory review dated 2026-09-28, continuing
`theory305-metric-review.md`. This review read the four new supplied service
implementations, their mathematical receivers, the Theory304 interfaces
and live facade, the inherited exact-input wrapper, object registry,
dependency scanner and source-routing methods. No mirror or corpus was
read, no probe files were frozen, and no atlas/grammar publication was
performed. `automatic_promotions = 0`.

## Outcome and repaired literal boundary

All four supplied interfaces match the bounded conclusions of their
receivers. The first noisy interface draft had an additional input-boundary
gap: it forwarded directly to the internal exact-arithmetic parser, which
accepts arbitrary-size Python integers and SymPy Rational objects. I
confirmed that a valid fixture with SymPy Integer(2) as its intervention
was accepted, and used a mocked solver to confirm that a 1025-bit integer
reached the solver without front-end rejection. The raw engine's JSON
registry already excludes SymPy objects, but direct service calls still
need their own literal guard, and JSON alone does not impose the desired
number-size bound.

With the main agent's authorization I changed only the new noisy service
boundary. It now checks a literal address list of size1..4 before mapping
it, requires exactly2m literal sample records, checks each record's exact
field set and literal2x2 matrix shape, and passes every intervention,
address, frequency, entry error and response entry through Theory304's
reviewed `_literal` guard. That guard admits only Python integer or
rational-string literals, with numerator and denominator bounded to512
bits after reduction and a320-character text cap. Booleans, binary floats,
Python-only rationals, expression strings and oversized numbers reject
before exact interpolation is called. The internal Theory305 `q` function
is deliberately unchanged: generated exact interval endpoints are not
untrusted inputs and may exceed the front-end cap.

The mathematical sign/domain, symmetry, interpolation, root, residue,
address, remaining-sample and energy checks remain in the receiver. This
front-end change narrows executable inputs without changing the enclosure
theorem or asserting that failure proves nonexistence.

## Four contract checks

The noisy service returns a universal-conditional enclosure in the stated
known-addressed triangle model. It preserves
`native_existence_certified=False` and
`unrestricted_black_box_authenticated=False`; wrapping it as a constructed
certificate must not be read as changing either flag.

The Laurent service accepts only bounded words in C,Cinv,e,s,u,uinv and
delegates to the independently reviewed native completion receiver. It
does not expose arbitrary inverse differences, inverse e, arbitrary
univariate q(C) parsing, or a whole-A section theorem. Its symbolic
Laurent-Q[u] output remains a coefficient shadow, not an actual-E
nonvanishing oracle. Inherited precision, word-count, token and coefficient
budgets reject invalid inputs.

The K7 service accepts exactly three literal Boolean switches. It loads
the pinned actual addressed carrier; callers cannot provide an arbitrary
matrix and label it K7. The constructor retains the pulled-back metric,
discarded pencil and reconstruction data, while explicitly denying that
the small constant matrix alone preserves the full spectrum. Integer0/1,
floating0/1, strings, None and SymPy booleans are rejected in every switch.

The ordered Massey service is literal evaluation on the named integer
Heisenberg-circle group. Group coordinates and scaling parameters must
be Python integers of absolute value at most10^6. The coefficient
q(p-p^2)/2 is integral for every integer p,q, including signed or zero
scalings. The returned discrepancy matches the explicit coboundary, not
strict cochain naturality. No holomorphic-map or full-DGA comparison
claim is added. An independent signed example with scaling(-2,3,0)
produces correction coefficient-9 and discrepancy-27 as predicted.

For each service, the exact field-set and receiver/coefficient guards
reject an alternate receiver, coefficient Z, an extra `source_record`, or
an injected `native_existence_certified=True` assertion. The actual noisy
physical provenance is still an external premise; a matching receiver
label is not an apparatus-authentication test.

## Native/source routing and pin discipline

The new engine has151 rules and157 interfaces, precisely four additions
to the inherited engine. The actual Theory304 rule objects are retained,
not reconstructed with different callbacks or silently rebound. Each new
interface consumes its own supplied input sort and returns a distinct
certificate sort. The latter sorts are not registered as raw types:
attempts to supply a forged output certificate fail at the object registry.

Independent in-memory question-to-goal, plan and execution checks passed
for all four positive fixtures and for one forged-receiver rejection per
service. Failed receiver guards yield `no-certificate` with a `rejected`
event, rather than an obstruction theorem. These tests do not call the
probe builder and do not write its campaign-owned artifacts.

The Theory305 live facade is the Theory304 initialization pattern with
the new engine, Theory305 data paths and one additional wrapper pin. Its
reviewed source-proposal, native-proposal, execution, verification,
closing and interface-discovery methods are the same inherited function
objects. Source search remains lazy; `DirectQuestionSearch` uses the
explicit selected configuration and its pins must fit the facade's pin
boundary before the source object is retained. No new source-reading
result is cast to one of the new native operand types. Dependency pins
include the new interface/facade code, the mathematical receiver code and
proofs, and the actual K7 carrier. The conservative Python-import closure
also binds the newly used Theory304 literal checker.

This is a service/routing review, not a claim that the not-yet-published
default Theory305 manifest paths had been materialized at the beginning
of review. The main agent owns current-data publication and final frozen
backend/probe validation. Inherited retrieval ranking, catalogue contents,
trajectory training and performance claims are unchanged by these services.

## Tests and pins

The new `apoly/test_theory305_interfaces.py` runs11 tests, all passing in
49.510 seconds. It covers four positive raw receivers, sixteen supplied
hostiles,55 numeric-before-solver cases, early container bounds, forged
field/receiver/source claims,24 non-Boolean K7 switch cases, native and
ordered integer budgets, a signed ordered example, four engine successes,
four engine rejections, forged-certificate raw-sort rejection, unchanged
Theory304 rules and unchanged reviewed source-routing methods.

Audited command:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex:/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest apoly.test_theory305_interfaces -v

Reviewed final code SHA256 pins:

    apoly/theory305_interfaces.py 4b52b07f1a5473b93de8ce3c50c8f2e1d13b9ae407b117d898788974b7b84a05
    apoly/theory305_live_search_current.py 16e4a6ae8c07500886529749369972d2f3991e96ed2a0b5d15c238910c315a82
    apoly/test_theory305_interfaces.py 94e18de3bf43796d736cedfa90cde6a8af4f492c1bdbc28427d5680f457fe3d8
    apoly/theory305_massey.py 10857bf0264f7edc4ab2a3e4ea7f36818e493f5a255d810f01eeee896e108e89
    theory305-massey.md 6ace060accd901a0379e14bc0b0fabdd25fbd5c981f5ec61be9fab5920fda22a

The other receiver pins are those already recorded in the mathematical
review. For clarity about development history, the initially inspected
`theory305-metric.md` had SHA256
`1842aa76927b084f48755489f88711328c431c3660764e2cfba1450d0671ab45`.
The main agent then added the remaining-node residual paragraph and the
explicit description of the initial inconsistent-input acceptance. The
current hash is
`3a9842079a7e336d992e54a9e2f52377c84973e7e506d3c9461906b3f12c5989`.
I read that paragraph before closing the mathematical review; that review
already pins this updated hash. This addendum records the change rather
than replacing or retrospectively rewriting the earlier development event.

Remaining debt is mathematical simultaneous noisy-model feasibility,
general univariate native parsing, whole-A directions, arbitrary carrier
refinement, full ordered DGA comparison and final current-data publication
validation. None is promoted by successful literal interface execution.
