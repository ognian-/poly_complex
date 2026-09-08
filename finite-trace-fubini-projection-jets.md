# Finite trace composes, projects, and lifts coefficientwise to jets

Status: general finite theorem established at Work 2100.

For finite maps `X --p--> S --r--> B`, fibrewise trace satisfies

\[
 \boxed{(rp)_!=r_!p_!.}                                  \tag{FT.1}
\]

The witness behind (FT.1) is not reassociation of anonymous sums.  It is the
bijection

\[
 \{x:rp(x)=b\}
 \longleftrightarrow
 \{(s,x):r(s)=b,\ p(x)=s\},\qquad x\mapsto(p(x),x).       \tag{FT.2}
\]

The intermediate address `s` is therefore retained.  This is the finite
trace analogue of an ordered residual tower.

For a scalar function `psi` on `S`, the same carrier proves the projection
formula

\[
 p_!(\varphi\,p^*\psi)=(p_!\varphi)\psi.                 \tag{FT.3}
\]

If weights take values in truncated jets

\[
 R[\epsilon]/(\epsilon^{n+1}),
\]

linearity gives

\[
 J^n(p_!)=p_!J^n                                         \tag{FT.4}
\]

coefficient by coefficient.  The audit checks orders zero through four.
Together with Work 2099, (FT.1)--(FT.4) live on one finite pull--push
correspondence rather than being four analogous formulas.

The guard on (FT.4) is essential: the finite fibre itself is fixed.  A
parameterized family that gains a point at a wall changes carrier
cardinality and requires a stratified correspondence; it is not the jet of
one linear trace map.

Evidence: [Fubini/projection/jet certificate](evidence/Finite-trace-Fubini-projection-jets-v1.json).

