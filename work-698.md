# Work 698 — Raw EML has an associahedral defect, not an associator

Status: complete. Date: 2026-09-01.

The associahedron organizes every binary parenthesization of an operation,
but it does not make that operation associative.  Work 695 established flat
normal forms for compositional fold maps.  This Work puts the raw EML
primitive

\[
E(x,y)=e^x-\log y
\]

on the same pentagon and measures exactly what fails.

The executable certificate is
[`apoly/eml_associahedral_associator.py`](apoly/eml_associahedral_associator.py),
with archive
[`evidence/eml-associahedral-associator-v1.json`](evidence/eml-associahedral-associator-v1.json).

## An exact associator witness

At the safe-real point ((x,y,z)=(0,1,1)), both bracketings and all their
intermediate logarithm arguments are defined, but

\[
E(E(0,1),1)=e,
\qquad
E(0,E(1,1))=0.
\]

Hence the raw associator defect is exactly

\[
\boxed{\alpha_E(0,1,1)=e.}
\tag{698.1}
\]

Its gradient at the same point is

\[
\nabla\alpha_E
=
(e-1,,1-e,,-1-e^{-1}),
\]

so the failure persists at first-jet level.

## The complete four-input pentagon

All five bracketings of four inputs were evaluated at
((1,1,1,1)) with rigorous 192-bit real balls.  Every one of the 15 internal
right arguments is certified positive.  Nevertheless:

```text
10 / 10 pairs have separated values
10 / 10 pairs have separated first jets
10 / 10 pairs have separated jet-pullback Gram matrices
 5 /  5 flips have nonzero value residuals.
```

For a scalar output (F), the last observer is

\[
G_F=(dF)^{\mathsf T}dF.
\tag{698.2}
\]

It is a base-point pullback metric induced by the computation, not an
intrinsic metric declared on the input space.  Rebracketing raw EML changes
even this local metric response.

There is a useful trap.  Orient the five flip residuals as value differences
around the pentagon.  Their sum encloses zero exactly because any such edge
field is a coboundary:

\[
\sum_{i\in C_5}(F_{i+1}-F_i)=0.
\tag{698.3}
\]

But every summand is nonzero and the five vertex values are distinct.
Therefore zero scalar cycle-sum is not semantic coherence.  Work 695's
coherence is stronger: all parenthesizations reach the same typed normal
form.

As a hostile control, replacing (E) by addition makes all five values
equal to (4), all first jets equal to ((1,1,1,1)), and all pullback Grams
equal.  The carrier is the same pentagon; the operation supplies the
coherence.

## Branch periods depend on occurrence role

A logarithm branch choice at one gate gives

\[
E_k(x,y)=E_0(x,y)-2\pi i k.
\tag{698.4}
\]

If that output feeds the left port of the next EML gate, exponentiation kills
the deck period:

\[
e^{u-2\pi i k}=e^u.
\]

If it feeds the right port, the next logarithm generally retains it.  At
(u=e), the shifted right input has

\[
|e-2\pi i|^2-e^2=4\pi^2\ne0.
\tag{698.5}
\]

Thus a branch record cannot be attached only to the scalar output.  It must
retain the occurrence path and whether each value enters a later left or
right port.  This connects Work 507's deck observer to Work 280's
provenance-preserving AD fold.

## Consequence for EML adapters

EML remains a compelling uniform microscopic syntax, but its nodes do not
themselves supply reassociation moves.  An associative source operation such
as (+) or (	imes) must be compiled to EML macrocomplexes and related by a
proof-producing adapter through their common source semantics:

\[
\text{EML macro}_1
\longleftarrow
\text{associative source operation}
\longrightarrow
\text{EML macro}_2.
\tag{698.6}
\]

The associahedron is then the search and coherence carrier; the adapter, its
domain guards, jets, and branch local system determine which edges are
semantic.  Raw EML reassociation is deliberately not promoted.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" sage -c \
  'import eml_associahedral_associator as m; m.self_check()'
```

Frozen report digest:

```text
5766a99f01b1be33a5de50079bab5176a28dad6bd5bafbb9d982007defe76371
```
