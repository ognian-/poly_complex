# Work 717 — Candidate-blind amplituhedron relational corpus

Status: complete. Date: 2026-09-02.

The reflection input is now frozen before any query or ranking.  The
executable corpus builder is
[apoly/amplituhedron_relational_corpus.py](apoly/amplituhedron_relational_corpus.py),
with archive
[evidence/amplituhedron-relational-corpus-v1.json](evidence/amplituhedron-relational-corpus-v1.json).

## Frozen objects

The corpus contains 23 typed entities and the 20 already-known relation
atoms of Work 716.  The entities include, without cross-pairing them:

- five source maps;
- five active-wall arrangements;
- five canonical forms;
- the \(\mathcal A_{5,2,2}\) positive certificate system;
- the cyclic flip chain and its proof shells;
- the projective metric field; and
- the declared ETP, EML, Work2/XA, and analytic boundary objects.

Each of the five geometry rows independently records:

\[
\begin{array}{l}
\text{source-map shape and rank},\\
\text{kernel and lift-fiber dimensions},\\
\text{active-wall coefficient matrix and rank},\\
\text{wall-relation dimension},\\
\text{canonical numerator and degree},\\
\text{denominator-factor and triangulation counts}.
\end{array}
\]

These are literal fields, not compared signatures.

## Positive certificate fibers

For each of the six inactive \(\mathcal A_{5,2,2}\) Plücker inequalities,
the corpus solves only the declared feasibility problem

\[
W^{\mathsf T}\lambda=v,
\qquad \lambda\ge0,
\]

where the columns correspond to the four active wall functions.  It freezes
the exact rational vertices and dimension of each solution polytope:

- four one-dimensional segments; and
- two rigid points;

with ten vertices in total.  The affine solution direction is stored, but
no relation to another observer is proposed in this Work.

## Metric and coherence literals

Three exact samples of the nonaffine projective map store:

\[
J,\qquad\det J,\qquad J^{\mathsf T}J,
\qquad\det(J^{\mathsf T}J),
\]

together with the orientation sign.  No equation among these fields is
queried here.

The higher-coherence block stores only the already-proved counts:

\[
111\text{ flip tetrahedra},\quad
31\text{ square shells},\quad
35\text{ pentagon shells},\quad
35\text{ four-simplex fillers}.
\]

## Search boundary

The archive certifies

\[
\boxed{
\text{queries executed}=0,
\quad
\text{candidate fields}=0,
\quad
\text{candidate scores}=0.}
\]

It does not replay any historical Work.  The next Work may apply only the
query shapes frozen in Work 705 to this immutable corpus.  Candidate
visibility will then be a search output, not a feature smuggled into the
input.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import amplituhedron_relational_corpus as m; print(m.self_check())'

Frozen report digest:

    289523181fe00f51e20ff3ed8f175eec4bfc019ddb2603f3e8201d57e287010a

> **Freeze evidence, not ontology.**
