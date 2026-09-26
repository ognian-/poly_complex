# Theory280 solid — validation attempt history

The original `theory280-solid-design.json` and `theory280-solid.json`
are retained, unchanged. The first frozen finite run failed the Toeplitz
product companion, and the seven-test run independently failed at r=1 on
the same helper. The implementation's polynomial convolution summed
`range(j)` instead of `range(j+1)`, omitting one term even at j=0.
The written formula and native proof were unchanged by this correction.

The script now computes the full coefficient sum and accepts a positive
attempt index to install subsequent freezes and receipts under new names.
Its exclusive-create writer continues to refuse overwrites. The corrected
run is pinned separately by `theory280-solid-design-attempt-002.json` and
`theory280-solid-attempt-002.json`. No failed or superseded receipt is
silently replaced, and the original freeze is not claimed to pin the
corrected script. Tests and finite receipts are computational companions,
not native-category evaluations or independent mathematical families.

## Corrected receipt

The second frozen run completed with exit code0 and no failed check groups.
Its canonical packet digest is
`a5cebf6475a77bf830919c4d5f734ab86406263ec622bf3aec27ea671ac6bce4`;
the second design's canonical digest is
`a33da869d2db5b99880f70e8ebf097eb372b2eebd4c33fb800478cf2acd42b41`.
It retains 92 finite fixtures: 12 coefficient-resolution comparisons,
48 finite quotient rings, 12 formal units, 12 completion-tail prefixes
and 8 Toeplitz jet algebras. They comprise one mathematical family, not
92 independent discoveries or training examples.

The test runner completed all seven tests with exit code0 after the fix
(reported test duration0.133s). Both successful commands used
`PYTHONDONTWRITEBYTECODE=1`, the glibc-local-run wrapper, and the absolute
apoly-audit4 Python path. No general benchmark or historical campaign was
replayed. The exact invocation suffixes were:

```text
/home/ogi-agent/github/poly_complex/apoly/theory280_solid.py --run-frozen --attempt 2
/home/ogi-agent/github/poly_complex/apoly/test_theory280_solid.py
```

The receipt records Python/SymPy versions, executable and bytecode flag.
Fresh mathematical/native independent review remains a separate gate;
passing these author fixtures does not replace it.
