# Theory282 spectral companion — retained implementation correction

The first companion run stopped at the finite K5 pseudodeterminant assertion.
The matrix had rank9 and the correct characteristic polynomial. SymPy's
charpoly generator did not retain the positive assumptions of the supplied
symbol; extracting `.coeff(z,1)` with that different symbol gave zero.
The repaired code uses the characteristic polynomial coefficient list.
No mathematical formula, receiver, frozen test panel or result was changed.
