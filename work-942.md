# Work 942 — braided phase globalizes as a finite local-system sheaf

Status: complete. Date: 2026-09-03.

The executable chart is
[apoly/cyclotomic_phase_sheaf.py](apoly/cyclotomic_phase_sheaf.py), with
evidence in [evidence/cyclotomic-phase-sheaf-v1.json](evidence/cyclotomic-phase-sheaf-v1.json).

## Result

On a three-open cyclic nerve, all `6^3 = 216` transition cochains are
quotiented by vertex rephasings.  They form exactly six gauge classes,
classified by total `mu_6` holonomy.  Every class has 36 representatives
and a six-element constant-gauge stabilizer.

The twisted circle complex has cohomology only at the trivial character.
Its exact Hodge energies are

\[
(0,1,3,4,3,1).
\]

Thus the cohomology jump locus is the zero-energy locus, but the metric is
still not a complete phase observer: characters `k` and `-k` have equal
energy and distinct oriented holonomy.  All six characters also have the
same harmonic-Catalan scalar fiber.  The maps

\[
\mathbf Z\to\mu_6\to\text{Hodge energy}\to\text{scalar}
\]

therefore lose different information at different stages.

This is a finite good-cover nerve model of a locally constant sheaf, not a
claim that it already supplies the analytic or derived sheaf required by
the global theory.  It does establish a concrete place where branch,
braid, metric, fold, and Catalan data coexist without collapsing.

> **Freeze evidence, not ontology.**
