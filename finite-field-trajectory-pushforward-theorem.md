# Finite-field trajectory pushforward theorem

Status: proved for finite-dimensional linear relations over finite fields.
Date: 2026-09-05.

For a relation fold with exact trajectory sequence

\[
 0\longrightarrow E\longrightarrow T
 \xrightarrow{\pi}R'\longrightarrow0
 \tag{1}
\]

over \(\mathbb F_q\), every endpoint fibre is an affine \(E\)-torsor and has
exactly \(q^e\) elements, where \(e=\dim E\). Therefore the normalized
counting chain

\[
 q^{-e}\sum_{\tau\in T}[\tau]
 \tag{2}
\]

pushes forward to the unit chain
\(\sum_{r\in R'}[r]\). This is the finite-linear analogue of the
Theory 75 coefficient-fibre weight \(1/c_\mu\): the normalizer is derived
from an exact fibre count, not chosen.

For \(B\subset C\subset U\), the excess sequence

\[
 0\to E_{U,C}\to E_{U,B}\to E_{C,B}\to0
 \tag{3}
\]

gives

\[
 q^{-e_{U,B}}
 =q^{-e_{U,C}}q^{-e_{C,B}}.
 \tag{4}
\]

Sequential normalized pushforward is consequently equal to direct
pushforward. This is Fubini for finite affine trajectory fibres and supplies
the scalar shadow of the determinant-line associator.

Equation (2) is normalized counting on a finite set. It does not turn signed
grove coordinates, zero packets, or a field-valued network into a positive
probability model. Over infinite fields there is no finite uniform counting
weight; the determinant/density line remains the native object.

> **Freeze evidence, not ontology.**
