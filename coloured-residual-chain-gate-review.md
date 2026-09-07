# Coloured residual chain gate review

Status: gate closed. Date: 2026-09-07.

## 1. Stacky and chain corrections are complementary

The coarse coefficient-orbit tower has nonuniform fibre counts.  Passing to
action groupoids and weighting by inverse stabilizer restores uniform degree
nine at each reduction step.  This corrects the **base-fibre count**.

Linearizing the norm and trace transports as local systems answers a
different question.  At modulus 27 there are 245 orbit bases and 60 cyclic
trace fibres.  Relative to the rank-one norm colour, each cyclic trace colour
adds two generators and a rank-two rational boundary.  Hence

\[
 365-245=120=2\cdot60.                                  \tag{1888.1}
\]

The rational complement is acyclic, but its integral differential has
determinant three and leaves `Z/3` in both adjacent degrees.

## 2. One obstruction, three presentations

The same prime-three obstruction is now visible as:

1. trace-after-unit multiplication by the subgroup index;
2. the determinant of the norm-to-trace relative differential; and
3. the nonzero Bockstein in coefficient reduction.

These are not analogies.  The diagonal map on `H0` is multiplication by
three, and the quotient matrix has determinant three.  Reduction kills the
displayed `H1` generator, while the comparison prism retains it in higher
homology and the Bockstein sends it to the `H0` generator.

## 3. A useful decategorification ladder

The gate establishes the guarded sequence

\[
 \text{parented coefficient prism}
 \to\text{action groupoid}
 \to\text{coloured local system}
 \to\text{integral homology}
 \to\text{rational Betti shadow}.                       \tag{1888.2}
\]

Each arrow answers a different question and may lose information.  Groupoid
weight remembers isotropy; the local system remembers monodromy; integral
homology remembers the transfer prime; rational Betti numbers forget it.

## 4. Handoff

The chain realization is exact and finite, but it is not `THH` or a
cyclotomic spectrum.  The next gate turns to the orthogonal blind spot from
Theory 92: first relative Kähler `dlog` is zero on all principal units.  It
will determine the first divided-log response order that reconstructs those
81 units and compare the resulting carry data with the new Bockstein.

Evidence: [gate certificate](evidence/coloured-residual-chain-gate-review-v1.json).

> **Freeze evidence, not ontology.**
