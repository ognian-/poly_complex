# Curved-incidence boundaries and the first noncoordinate correction

Status: native negative controls and scoped residual theorem.
Date: 2026-09-11.

## 1. Four guards are independent

### Signedness

The Unsigned tensor of two or three odd factorization differentials has

\[
d_{\rm uns}^2=(W_1+W_2+W_3)\operatorname{id}
+2\sum_{i<j}d_i d_j.                                     \tag{119.15}
\]

The exact polynomial panel has 24 nonzero cross-curvature matrix entries.
This failure occurs before incidence.

### Potential compatibility

For a closed even map `f:(E,d_E,W)->(F,d_F,V)`, commuting with the
differentials implies

\[
(V-W)f=0.                                                 \tag{119.16}
\]

Thus the identity from the `t^2+u^2+v^2` object to the
`t^2+u^2` object is rejected: its defect is multiplication by `v^2`.
A shared underlying module is not a curved morphism.

### Flatness

For `N=Q[t]/(t)`, tensoring the resolution `Q[t] --t--> Q[t]` with `N`
gives `N --0--> N`. Nonflat coefficient compression discards

\[
\operatorname{Tor}_1^{\mathbb Q[t]}(N,N)=N.              \tag{119.17}
\]

Curvature does not repair this underived loss.

### Incidence distributivity

The coordinate theorem uses a distributive ideal lattice. It therefore does
not extend merely because another diagram has seven quotient objects.

## 2. A noncoordinate three-line arrangement

Let

\[
A_N=\mathbb Q[x,y]/(x,y)^N,
\quad I=(x),\quad J=(y),\quad K=(x+y),\qquad N=2,3,4.     \tag{119.18}
\]

All intersections, sums, quotient maps, and signed incidence maps are
computed as rational vector spaces. The augmented complex has `d^2=0`, but
its homology dimensions are

```text
N=2: (0,1,0,0)
N=3: (0,1,0,0)
N=4: (0,1,0,0).
```

The missing class is not numerical noise. In each truncation,

\[
R_N=
\frac{I\cap(J+K)}{(I\cap J)+(I\cap K)}\cong\mathbb Q.    \tag{119.19}
\]

This is precisely the nondistributivity object, and its dimension equals the
first incidence homology dimension. It is the first source-native answer to
the arbitrary-arrangement near-miss.

## 3. Residual-corrected totalization

Choose a representative of `R_N` in the kernel of the singleton-to-pair
map, modulo the image of the augmented source. Adjoin it as one extra source
generator. Literal rank calculation then gives an exact finite complex for
all three truncations:

\[
(A_N/(I\cap J\cap K))\oplus R_N
\longrightarrow\bigoplus A_N/I_i
\longrightarrow\bigoplus A_N/(I_i+I_j)
\longrightarrow A_N/(I+J+K).                             \tag{119.20}
\]

This Residual-corrected construction is canonical only at the level of the
homology object; the displayed chain injection uses a representative. It is
an exact finite complex in the frozen laboratories, not universal descent for
arbitrary arrangements.

Tensoring a finite-flat curved object through this corrected complex again
produces an absolutely acyclic cone. The correction must be carried as a new
relative-dimension object; it cannot be hidden in the word “Čech”.

## 4. Metric and count shadows

Each of the three lines has the same branch codimension and every pair has
the same quotient colength. Metric and count shadows of individual faces do
not record the rank of the assembled incidence differential. The missing
incidence rank is detected by `R_N`; another symmetric scalar face count is
nonconservative.

This complements the coordinate metric theorem. Elementary symmetric orders
are conservative on the named monomial family, while a noncoordinate
arrangement needs the attachment maps and their homology.

## Theorem 119.B -- boundary factorization and residual repair

Signedness, potential preservation, coefficient flatness, and ideal-lattice
distributivity are four independent guards of Theorem 119.A. Removing them
produces, respectively, a cross-curvature matrix, a potential annihilator
condition, `Tor_1`, and incidence homology.

For the three-line truncations, the last residual is naturally the
nondistributivity quotient (119.19), is one-dimensional, and adjoining one
representative repairs the finite incidence complex. This is a residual
correction theorem, not unrestricted multibranch descent.

> **Freeze evidence, not ontology.**
