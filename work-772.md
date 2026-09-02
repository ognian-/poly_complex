# Work 772 — Typed transport groupoids across the lineages

Status: complete. Date: 2026-09-02.

[apoly/cross_lineage_transport_panel.py](apoly/cross_lineage_transport_panel.py)
independently reconstructs all twelve candidates surfaced by Work 771. It does
not use their scores as proof. Evidence is frozen in
[evidence/cross-lineage-transport-panel-v1.json](evidence/cross-lineage-transport-panel-v1.json).

## Catalan convolution is a discrete jet connection

Let `L_C` denote convolution by the Catalan series and

\[
A_x(n)=\binom{2n+x}{n}.
\]

The identity `L_C A_x=A_{x+1}` is verified as an identity of coefficient
polynomials through coefficient twelve—not merely at sampled parameter
values. Differentiation therefore commutes with transport:

\[
D_x^rL_CA_x=L_CD_x^rA_x=D_x^rA_{x+1}.
\]

All 65 coefficient/order panels pass through fourth jets, as do two-step
rebracketings. On every finite coefficient truncation `L_C` is lower
triangular with diagonal one, hence invertible. Twenty-five exact composition
panels show that

\[
m\longmapsto L_C^m
\]

is a representation of the integer path group, including negative steps.
This gives precise meaning to the earlier phrase “flat parameter-shift
connection.”

Outside propagation is the dual `L_Cᵀ`, not the inverse. Twelve new panels
show that it transports value, first-jet, and second-jet covectors and exactly
reconstructs the first and second variations of a weighted quadratic loss.
A fixed coefficient metric is not preserved by `L_C`: flatness and metric
compatibility are separate gates.

## Root covers expose three different residuals

For the pure cover `z ↦ z^d`, degrees two through eight support two path-group
representations over the punctured base:

\[
\pi_1(\mathbb C^\times)\cong\mathbb Z
 \longrightarrow S_d,
\qquad 1\longmapsto(1\;2\;\cdots\;d),
\]

and

\[
\mathbb Z\longrightarrow\mathbb Z,
\qquad n\longmapsto n(d-1),
\]

where the second records discriminant winding/logarithmic residue. The
ramification order, discriminant order, and additive residue all equal `d-1`
for this family, while sheet monodromy has order `d`.

These data cannot be collapsed to ordinary scalar holonomy:

- exponentiating an integral logarithmic residue gives identity and loses the
  integer;
- permutation cycle defect is not additive under composition; and
- a 3-cycle plus a fixed sheet and a double transposition have the same total
  defect two but different orders and conjugacy classes.

Thus the divisor coefficient does not determine monodromy. A relative fold
must retain the coefficient object—additive winding, sheet permutation, or
linear transport—not merely a number called “holonomy.”

## The common relation

The shared structure is a **typed representation of a path groupoid**.
Different lineages choose different fibers and coefficient categories:

- Catalan jets use invertible rational linear maps;
- smooth connections use general linear transport with metric residuals;
- root branches use permutation local systems;
- logarithmic/discriminant data use additive winding;
- Work2 topology supplies cycles and paths; and
- an ETP 2-cell imposes a path relation only when the chosen representation
  sends its boundary loop to the identity.

For a root cover, one base loop cannot be filled in the sheet representation,
but its `d`-fold loop can. For Catalan rebracketing, the boundary transport is
already identity. This gives object-per-dimension concrete traction: objects
or fibers sit in relative rank zero, transports in rank one, and flatness
witnesses or typed curvature residuals in rank two.

Eleven lineage carriers are recorded. This is not a claim that one path
groupoid representation captures every semantic relation; it is a common
interface that explains exactly why the coefficient objects must remain
typed.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import cross_lineage_transport_panel as m; print(m.self_check())'
```

All 23 checks pass. Archive SHA-256:
`51b1484505c60300f8b5a9c4465e58c3736dee6ed750c2b88e567d01cd42a022`.
Report digest:
`015aba2d7716b5139e218563c4b9b4537447e6380078678408f8b675da19bdcc`.

> **Freeze evidence, not ontology.**
