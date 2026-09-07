# Tower shift repairs the finite Frobenius compatibility defect

Status: exact finite `tau`-tower theorem. Date: 2026-09-07.

Let

\[
 f_0\xleftarrow{\tau}f_1\xleftarrow{\tau}\cdots
 \xleftarrow{\tau}f_d                                      \tag{1843.1}
\]

be a compatible finite Laurent-polynomial tower.  Applying exponent
Frobenius levelwise generally destroys compatibility.  At the `n`th edge its
defect is

\[
 f_{n+1}-\varphi(f_n)
 =f_{n+1}-\varphi\tau(f_{n+1})
 =\Delta(f_{n+1}),                                        \tag{1843.2}
\]

the nondivisible-support residual of Work 1842.

By contrast, the shifted tail

\[
 S(f)_n=f_{n+1}                                           \tag{1843.3}
\]

is compatible because `tau(f_{n+2})=f_{n+1}`.  With the level-variable
renaming that identifies the next cyclotomic chart with the current one,
this is the finite form of a shifted Frobenius repair.

The repair is therefore not “add any shift.”  It works because the shift is
the successor operation of the same inverse system.  On a truncated tower it
also consumes the bottom level, which remains a boundary residual.

This exactly mirrors the architecture, not the spectral content, of the
source paper's shifted cyclotomic Frobenius.

