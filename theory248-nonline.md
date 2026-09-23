# Theory 248 — explicit nonline divisors on the Fermat octic surface

The [orthogonal construction](theory248-orthogonal-agent.md) gives an
explicit algebraic curve class outside the 127-dimensional line span
on the Fermat octic surface, and its coordinate translates cover all
48 missing primitive rational Hodge-character directions. The
[finite audit](theory248-nonline.json) checks the 175/127/48 census,
the selected character, and the 12 rational-orbit closure. The
geometric nonvanishing needs the graph pairing and generically finite
transfer below; mere character counting would not suffice.

Let \(S=\{\sum_{i=0}^3z_i^8=0\}\subset\mathbf P^3\), choose
\(\lambda^4=2\), and put
\[
 C_\pm:\quad z_3^2=\lambda z_0z_2,\qquad
 z_0^4+z_2^4=\pm i z_1^4.
\tag{1}
\]
The quadric section splits as \(S\cap Q=C_++C_-\), since on
\(Q:z_3^2=\lambda z_0z_2\),
\[
 \sum z_i^8=(z_0^4+z_2^4)^2+z_1^8
 =(z_0^4+z_2^4-i z_1^4)(z_0^4+z_2^4+i z_1^4).
\]
Each \(C_\pm\) is an integral degree-eight curve. On \(z_0=1\),
its function field has a fourth root of a polynomial with eight
simple zeros, proving irreducibility; the finite \(z_0=0\) boundary
adds no component. The sum relation is \([C_+]+[C_-]=2h_S\).
Being nonplanar alone would show only that an individual curve is
not a hyperplane section, **not** that its class escapes the line span.

For the missing-character test, take the Fermat curve
\(F:x^8+y^8=1\), the genus-three quotient
\(D:X^8+Y^2=1\), and \(c^4=2i\). There are two degree-typed maps
\[
 \phi_A(x,y)=(x,y^4),\qquad
 \phi_B(u,v)=\bigl(cu/v^2,\ (1+u^8)/v^8\bigr)
\tag{2}
\]
from \(F\) to \(D\), of generic degrees four and eight.
The second equation follows from \(c^8=-4\) and
\(u^8+v^8=1\). Pull back the graph of
\(j(X,Y)=(X^{-1},iY/X^4)\) under \(\phi_A\times\phi_B\).
Call the resulting algebraic divisor \(Z\subset F\times F\).
Its \(H^1\otimes H^1\) component in character
\[
 (1,4,3)\mid(5,6,5)
\tag{3}
\]
is nonzero: the graph integral pairs the first quotient
differential with the third, giving
\(32i\int_D\overline{\omega_1}\wedge\omega_1\ne0\).
The graph orientation and factors \(4\cdot8\) are explicit in
the advisory packet.

Choose \(\xi^8=-1,\ \xi^4=-i,\ \lambda=c\xi\). The rational
split map
\[
 q:F\times F\dashrightarrow S,\qquad
 (x,y;u,v)\mapsto[x:y:\xi u:\xi v]
\tag{4}
\]
becomes a generically degree-eight proper map after blowing up its
64 base points. On the dense domain the graph equations are
\(v^2=cxu\) and
\((1+u^8)/v^8=i y^4/x^4\). Using the two Fermat equations,
these become exactly (1) for \(C_+\). Every generic point has
eight graph lifts, so the graph's strict transform pushes to
\(8[C_+]\); exceptional corrections have no component in (3).
The surface character is
\[
 a=(1,4,5,6).
\tag{5}
\]
The pullback on the one-dimensional \(a\)-eigenspace of
\(H^2(S)\) is an isomorphism onto the corresponding
\(H^1(F)\otimes H^1(F)\) line: generically finite transfer gives
\(q_*q^*=8\), and blowup-point modules have pair-sum-zero
characters, while \(1+4\) and \(5+6\) are nonzero mod eight.
Hence the nonzero pairing of \(Z\) proves \([C_+]_a\ne0\).

The tuple (5) is a rational Hodge character: every unit
\(1,3,5,7\) preserves residue sum 16. It has no complementary
pair of entries summing to eight, so it cannot occur in the line
span. The exact census gives 175 primitive rational Hodge
characters, 127 line-supported, and 48 missing; the missing
addresses have multisets \((1,4,5,6)\) and \((2,3,4,7)\),
24 each. Coordinate permutations of \(C_+\), followed by the
rational Galois-orbit projector, therefore give explicit
\(\mathbf Q\)-divisor **recipes** for all twelve missing
four-character orbits. This refines the old existential surface
divisor input in Theory 246; it does not raise the known
175-dimensional rank or prove a new general Hodge case.

The result is rational and cohomological. No full integral divisor
list, Smith matrix, saturation index, or algebraic family over a
general octic is inferred. The exact next test is to assemble the
permuted curves with the 127-line packet into an integral intersection
matrix, then compute its Smith invariants against a separately
certified lattice. A character-level rational span does not settle
the 2-primary or integral problem. Automatic promotions: zero.
