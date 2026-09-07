# Fork characteristic and Newton atlas

Status: exact. Date: 2026-09-07.

With \(s=p+q\), the flattened live-fork characteristic polynomial is

\[
 \chi_{\rm flat}=\lambda^3-s^2\lambda
 =\lambda^3-p^2\lambda-2pq\lambda-q^2\lambda.               \tag{FCN.1}
\]

For the source-incidence diagonal it is

\[
 \chi_{\rm src}^{\pm}
 =\lambda^3-(p^2+pq+q^2)\lambda
 \mathbin{\pm}(p^2q+pq^2),                                  \tag{FCN.2}
\]

where the constant sign distinguishes source and sink forks.  The flattened
polynomial factors as \(\lambda(\lambda-s)(\lambda+s)\); the source shadow
factors according to its three diagonal entries.

Their Newton supports already differ: (FCN.2) has two constant-in-\(\lambda\)
points absent from (FCN.1), while the mixed \(pq\lambda\) term has coefficient
\(-2\) versus \(-1\).  Newton geometry detects part of the spectral
discrepancy, but it forgets coefficient magnitude unless valuations/residues
are retained.

> **Freeze evidence, not ontology.**
