# Theory311 prepublication service and documentation corrections

The original theory311-native-probes.json and theory311-tests.json are
retained as early-stage evidence. They precede independent review's addition
of the explicit root-dependent elliptic scaling and symbolic normalization
maps to the Prym response. The current receipts are native-probes-v2 and
tests-v2: four positive/nine hostile executions, and31 tests with29 passes
plus two Sage-only skips. The mathematical proof packets did not change.

The first theory311-search-manual-snapshot.md also abbreviated the scaling
direction incorrectly as native-to-normalized. The literal returned map is
normalized-to-native: u=zeta*t, w=zeta²*v. The maintained manual and current
theory311-search-manual-snapshot-v2.md say this correctly. The inverse is
t=u/zeta, v=w/zeta². The first snapshot remains historical, not current.

Attempts to regenerate the same immutable receipt names after the changed
service correctly raised append-only collisions. Those stops were not
mathematical test failures. The next executions used new v2 names rather
than overwriting their early evidence. Likewise the blind-packet validator
was corrected to read the actual source_pins field; the blind evidence was
never changed. Publication includes the reviewed finite-index gluing guard,
integer count coefficient and explicit paid-Hodge-component transition.
