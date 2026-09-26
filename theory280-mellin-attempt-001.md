# Theory280 Mellin companion — retained first test failure

The first companion run passed recurrence and basis tests but failed its
characteristic-polynomial comparison: SymPy's generated polynomial variable
had the same printed name as the supplied nonzero-assumption symbol but a
different identity. The resulting expression contained `(z-z)` with unequal
symbols. No numerical diagnostics ran and no mathematical result receipt was
emitted. The exact original script is retained as
`apoly/theory280_mellin_attempt001.py` and is not rerun as validation.

Correction: use an assumption-free characteristic variable. Remove the unused
dead helper branch. The mathematical proof, recurrence, target matrix and
test expectations are unchanged; the next run is a helper correction, not
an independently new experiment or analytical proof.
