# Work 628 — Secondary-fibre calculus

Status: complete. Date: 2026-09-01.

The common mechanism is now exact at the level needed by the campaign.

Let \(F:E\twoheadrightarrow B\) be a surjective homomorphism. For every
\(b\in B\), translation by \(\ker F\) acts freely and transitively on
\(F^{-1}(b)\). Thus

\[
\boxed{F^{-1}(b)\text{ is a }\ker F\text{-torsor}.}
\tag{SF.1}
\]

More generally, for a surjection of sets, an observer \(O:E\to S\) is
constant on every strict fibre exactly when there is a unique
\(\bar O:B\to S\) with

\[
O=\bar O\circ F.
\tag{SF.2}
\]

This is the precise factorization-blindness theorem. It replaces sampled
collisions by a structural reason that an observer cannot distinguish two
realizations.

If a group \(G\) acts equivariantly and \(G_b\) is the stabilizer of
\(b\), then the fibre of the induced orbit map over \([b]\) is

\[
\boxed{F^{-1}(b)/G_b.}
\tag{SF.3}
\]

The stabilizer cannot be omitted: quotient fibres need not be raw fibres or
quotients by the whole group. Eighty-seven exact inversion controls verify
this distinction.

For two surjections

\[
E\xrightarrow{F}B\xrightarrow{G}C,
\]

restriction gives the exact sequence

\[
\boxed{
0\longrightarrow\ker F\longrightarrow\ker(GF)
\longrightarrow\ker G\longrightarrow0.}
\tag{SF.4}
\]

This is the elementary nested-fibre law. Seventy-three composite cyclic
reductions verify the maps and kernel orders directly.

The ETP prototype follows immediately. In a chain fragment

\[
C_3\xrightarrow{d_3}C_2\xrightarrow{d_2}C_1,
\qquad d_2d_3=0,
\]

the fillers of a fixed boundary \(z\in\operatorname{im}d_2\) form a
\(Z_2=\ker d_2\)-torsor. Modulo higher fillers from
\(B_2=\operatorname{im}d_3\), their classes form an

\[
\boxed{H_2=Z_2/B_2\text{-torsor}.}
\tag{SF.5}
\]

All 944 bounded chain complexes and all 2828 represented boundaries over
\(\mathbb F_2\) and \(\mathbb F_3\) satisfy these formulas.

Finally let \(T\) be a torsor under a finite abelian group \(K\), and let
\(w:T\to\mathbb C\). Choosing an origin \(t\) defines

\[
\widehat w_t(\chi)
=\sum_{k\in K}w(t+k)\overline{\chi(k)}.
\tag{SF.6}
\]

Changing the origin to \(t+a\) gives

\[
\boxed{
\widehat w_{t+a}(\chi)=\chi(a)\widehat w_t(\chi).}
\tag{SF.7}
\]

Thus a nontrivial coefficient is covariant, not a canonical scalar. Its
vanishing and, over \(\mathbb C\), its norm are origin-independent.
Fourier inversion proves

\[
w\text{ constant}
\iff
\widehat w_t(\chi)=0
\quad\text{for every nontrivial }\chi.
\tag{SF.8}
\]

An exact finite-field Fourier model verifies covariance and inversion for
every cyclic order two through twelve. Consequently every chain-derived
weight on the \(X_A\) attaching-lift torsor has zero nontrivial sector. A
path-integral transform cannot create secondary information; it can only
expose variation already supplied by a legitimate lift-sensitive weight.

The strict fibre, kernel torsor, orbit fibre, and homotopy fibre remain
different types. The current theorem does not compute the full
self-equivalence group of \(X_A\), and it does not identify the typed
realizations merely because they instantiate the same calculus.

Evidence summary:

```text
cyclic reduction controls        34
orbit/stabilizer controls        87
nested-kernel controls           73
bounded proof complexes         944
fixed proof boundaries         2828
Fourier kernel orders            11
checks                           20 / 20
```

> **Freeze evidence, not ontology.**
