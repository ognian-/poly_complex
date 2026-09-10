# Koszul occurrence-derived fibre

Status: proved for the marked complete intersection. Date: 2026-09-10.

For \(R=k[x,y]\) and \(N=R/(x^a,y^b)\), the Koszul resolution is

\[
 0\longrightarrow R
 \xrightarrow{(-y^b,x^a)^T}R^2
 \xrightarrow{(x^a,y^b)}R
 \longrightarrow N\longrightarrow0.                 \tag{KF.1}
\]

If an occurrence fold loses \(d=n-b\) copies, its kernel \(N^d\) has the
direct-sum resolution

\[
 0\longrightarrow R^d\longrightarrow R^{2d}
 \longrightarrow R^d\longrightarrow N^d\longrightarrow0.       \tag{KF.2}
\]

After derived base change to the closed point \(k=R/(x,y)\), both
differentials become zero. Hence

\[
 \dim_k\operatorname{Tor}^R_i(N^d,k)=(d,2d,d),
 \qquad i=0,1,2.                                      \tag{KF.3}
\]

The underived fibre sees only the \(d\)-dimensional degree-zero term. The
derived fibre retains two further homological degrees and total dimension
\(4d\). Its Euler characteristic is nevertheless zero:

\[
 d-2d+d=0.
\]

Thus Euler characteristic forgets occurrence multiplicity even when the full
derived fibre remembers it. This packet is a useful derived companion to the
Fitting ideal, but it is not named a universal derived Fitting invariant.
That broader construction remains a separate frontier.

> **Freeze evidence, not ontology.**
