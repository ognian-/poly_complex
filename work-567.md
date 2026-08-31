# Work 567 — Exact truncated-jet and derived-homology kernel

Status: complete. Date: 2026-08-31.

The external finite kernel now represents

\[
D_{p,n}=\mathbb F_p[q]/(q^{n+1})
\]

exactly as an \((n+1)\)-dimensional \(\mathbb F_p\)-algebra.  Polynomial
matrices are expanded into finite-field linear maps, so no symbolic package,
floating-point rank, or evaluation sample enters the calculation.

For a block

\[
B_{a,m}=R/(a,q^m),
\]

the kernel base-changes the complete Koszul resolution

\[
0\longrightarrow R
\xrightarrow{(-q^m,a)^T}R^2
\xrightarrow{(a,q^m)}R
\longrightarrow B_{a,m}\longrightarrow0.
\]

If the residue characteristic \(\ell\) differs from the prime \(a\), the
complex is contractible.  If \(\ell=a\), put

\[
t=\min(m,n+1).
\]

The exact computation gives

\[
\bigl(\dim H_0,\dim H_1,\dim H_2\bigr)=(t,2t,t).
\]

Thus \(H_0\) is the ordinary specialized cokernel, while \(H_1,H_2\) are the
nonflat derived information.  They are recorded separately.

The quotient \(D_{p,n}\to D_{p,n-1}\) also induces directional homology
maps.  From source order \(n\) to target width \(n\), their ranks in degrees
\((0,1,2)\) are

\[
\left(
\min(m,n),\;
\min(m,n)+\min(m-1,n),\;
\min(m-1,n)
\right)
\]

in the matching characteristic, and zero otherwise.  In particular, the
top Tor class does not behave like the surjective cokernel transition.  This
is the first reason to retain the tower maps rather than only a table of
dimensions.

One hundred block/characteristic/depth records and 285 exact ring, chain,
homology, and transition checks are frozen.  The kernel is an arithmetic
checker for later obligations; it is not a theorem prover and does not infer
that survival through its bounded tower is equivalence.

> **Freeze evidence, not ontology.**
