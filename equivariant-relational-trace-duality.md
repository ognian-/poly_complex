# Relational trace and its dual share one representative span

Status: general finite theorem established at Work 2102.

Let a finite group act on `X` and let `f:X->Y` be any function.  Before
assuming invariance, its quotient direct image is the relation

\[
 [x]\,R_f\,y
 \quad\Longleftrightarrow\quad
 \exists x'\in[x],\ f(x')=y.                             \tag{QR.1}
\]

Then

\[
 \boxed{R_f\text{ is functional exactly when }f
 \text{ is constant on every source orbit}.}             \tag{QR.2}
\]

The lossless carrier is the representative span

\[
 X/G\xleftarrow{q}X\xrightarrow{f}Y.                     \tag{QR.3}
\]

Its Boolean shadow records (QR.1); its natural-number matrix records how
many representatives realize every pair.  If `Y` also carries an action and
`f` is equivariant, quotienting the target makes the induced orbit map
functional, while (QR.3) still retains representatives and action arrows.

The exact dual is not an inverse trace.  It is span reversal

\[
 Y\xleftarrow{f}X\xrightarrow{q}X/G,                     \tag{QR.4}
\]

which becomes matrix transpose.  Relational converse obeys

\[
 (SR)^\mathsf{op}=R^\mathsf{op}S^\mathsf{op},            \tag{QR.5}
\]

but need not be functional.  All 256 binary relation compositions pass.

For `B=F_5[t]/(t^2-2)` with sign action, there are 25 representatives and 13
source orbits.  The trace `2a` is multivalued before target quotient and
equivariant for target sign; quotienting the target makes it functional.
The representative span retains all 25 witnesses, including multiplicities
lost by the Boolean relation.

Evidence: [relational-duality certificate](evidence/Equivariant-relational-trace-duality-v1.json).

