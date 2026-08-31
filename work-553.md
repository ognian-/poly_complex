# Work 553 — Reflective proof-complex format r1

Status: complete. Date: 2026-08-31.

The additive r1 envelope gives the project a small, deliberately weak
reflective language.  It serializes:

\[
\text{subjects},\quad
\text{assertions},\quad
\text{derivations},\quad
\text{comparison cells},\quad
\text{observers},\quad
\text{obligations},\quad
\text{external certificates}.
\]

It is not carrier format v5 and does not reinterpret v1–v4.  A subject may
point to a frozen carrier archive; a derivation may connect typed states; and a
comparison cell may have two composable parallel derivation paths as its
boundary.  Every observer declares both what it retains and what it forgets.

The decisive separation is between an obligation and its certificate.  The
format accepts only a small whitelist of exact checker opcodes, and a
discharged assertion or comparison cell must cite a unique successful
certificate issued by `external-exact-kernel/v1`.  Structural validation does
not execute the checker and does not establish the assertion's truth.

Sixteen hostile mutations are rejected, including a represented complex
issuing its own certificate, a missing certificate, an untyped checker, a
noncomposable comparison boundary, an observer without a loss contract, and a
cross-layer identifier collision.

This is enough reflectivity to make proof architecture an object of study
without installing a self-verifying ontology:

\[
\boxed{\text{the complex proposes and organizes; the external kernel certifies}.}
\]

> **Freeze evidence, not ontology.**
