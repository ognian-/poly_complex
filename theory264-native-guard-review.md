# Theory264 independent native guard review

Scope: bounded execution review by the transport construction author of the
root's Fisher, plane-cover and search-wrapper code. Source and current
receiver code were visible; this is not a blind or whole-lineage holdout.
This review did not modify the reviewed native modules or publication files.

## Three concrete defects, found and repaired

1. `fisher_pair` called `len(measure['masses'])` before a list guard. With an
   otherwise matching named carrier and ordered support, `masses: null` or
   `masses: 7` raised an uncaught TypeError through the search executor.
   Root added the explicit list guard. Both now yield `no-certificate` with
   a native `rejected` event.
2. `rational` passed strings directly to Fraction. A mass or feature entry
   `"1/0"` raised ZeroDivisionError, escaping the wrapper's ValueError guard.
   Root normalized undefined rational inputs to ValueError. Both mass and
   feature cases now yield typed native rejection, as does a bad parameter
   column passed directly to `pullback`.
3. `pullback` did not validate its supplied matrix. In particular
   `pullback([[0.5]], [[1]])` silently returned `[[0.5]]`, outside the exact
   rational contract. Root added square-matrix, dimension, coefficient and
   column guards. Float, nonsquare, zero-denominator and boolean cases now
   reject; the exact control `[[2,1],[1,3]]` with tangent column `[1,2]`
   returns `[[18]]`.

The JSON receipt preserves the pre-repair Fisher and search-wrapper hashes
from the unchanged `theory264-search-freeze.json`, alongside the reviewed
post-repair hashes. The new question packet had already been authored when
these repairs were made; the independent search author owns the separate
v2 freeze disclosure. This review does not retrospectively call v1 tests
post-repair tests.

## Coinput and plane packet checks

The receiver checks the actual pair's carrier ID and **ordered** support
IDs. Wrong carrier, reordered support, duplicate support, short feature or
label arrays, and boolean labels all reject. The context resolver correctly
distinguishes unique from ambiguous matching candidates. Its `resolved-input`
is context matching only, and its explicit native-validation debt remains:
it is not positivity, feature-chart or theorem authority.

For the plane-cover port, central parameter bool/float, non-boolean scheme
flag, bool/string unit exponent, foreign/null family, and reduced source
are rejected. Both named collisions t=−2 and t=2 construct with the explicit
scheme-source flag. No concrete plane-wrapper guard defect was found in
this bounded pass. This is not independent reconstruction of the entire
finite-flat geometric proof: the chart checks accompany that proof, and
the native output does not claim an octic join receiver.

## Evidence and limits

The direct post-repair table contains 26 bounded cases, all passing. A
separate execution of the current repository suites passed 6 search tests,
9 Fisher tests and 5 plane-cover tests (20 total). The full table and exact
source/test pins are in `theory264-native-guard-review.json`.

These are implementation guard repairs, not new impossibility theorems or
statistical holdout results. No completeness claim over all malformed
Python objects, resource-complexity bounds for arbitrary rational bit
lengths, or new mathematical promotion is made. `automatic_promotions = 0`.
