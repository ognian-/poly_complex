# Theory281 retained implementation corrections

The first new spectral test run rejected two tests before comparison because
Python `(-1)**j` returns a float for negative integer j, which `Fraction(x,2)`
rejects. Replaced this with an exact parity sign. No mathematical identity
or successful receipt was changed; the two other test groups had passed.
The final regular-matrix checks and new receiver use only exact integers.
