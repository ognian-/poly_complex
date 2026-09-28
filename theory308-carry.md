# Theory308 — the abstract code-carry group

Let H:F2^n→F2^r have full row rank and C=kerH. On C×F2^r define

    (c,a)+(d,b)=(c+d, a+b+H(c·d)),

where the dot is coordinatewise multiplication. The carry B(c,d)=H(c·d)
is symmetric bilinear overF2 and B(c,c)=Hc=0. Bilinearity proves the cocycle
identity B(c,d)+B(c+d,e)=B(d,e)+B(c,d+e), so addition is associative;
symmetry makes it commutative; zero is the identity and every element is its
own inverse. This is an elementary abelian extension of C byF2^r, of total
dimension n. The literal zero-carry section is generally not additive.

For H=(1,1,1), c=(1,1,0), d=(1,0,1), the sum of their zero-carry lifts has
tail(0,1,1) and carry1. Erasing that bit changes the element, despite retaining
its tail. The pure Python API checks exact binary fields, row rank and tail
membership; its result is this abstract group operation only. It does not
invent a lattice or a norm from H.

The actual octic embedding, native action and norm consequences are proved
separately in theory308-integral.md. A syndrome a lying in the span of H's
columns on support(c) is a finite membership statement; interpreting it as
sharp minimum attainment requires that actual rational orthogonal frame.
This is the explicit producer boundary for the search interface.

The Lean kernels formalize bilinear-carry associativity, commutativity,
identity and exponent-two behavior for arbitrary additive carriers. They
do not formalize the octic Gram, S4 action or geometric cycle claims.
