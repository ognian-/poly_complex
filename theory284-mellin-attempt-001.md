# Theory284 Mellin companion — retained failed attempt

First invocation of `apoly/theory284_mellin.py` stopped before numerical
execution at its symbolic matrix equality assertion. SymPy's structural
equality did not identify `-eta*k+k` with `k*(1-eta)`. The intended identity
was algebraically correct; fix the checker to simplify the matrix difference
and compare with zero. No mathematical data, parameter grid or conclusion
was changed, and no successful receipt existed at this point.
