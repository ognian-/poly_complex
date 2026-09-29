# Theory317 — iterated integral elimination is coherent only with its residual

Use the same native lattice Z³ and positive Gram
A=[[48,-16,16],[-16,20,-10],[16,-10,25]]. Retain n=x2 and eliminate x0,x1.
For D=A[:2,:2], b=(16,-10), completion of the square gives

    E(x0,x1,n)=200*n²/11+(z-v*n)^t D (z-v*n),
    v=(-5,7)/22, det(D)=704.

Hence the exact integral minimum has a22-periodic correction, with all
minimizers at n+22 obtained from those at n by z->z+(-5,7). The correction
vanishes exactly for n divisible by22. Positive definiteness makes this
equivalent to the rational center being an integral vector.

## Two honest elimination orders

Eliminating x0 first gives the Theory316 formula, rewritten as

    200*n²/11 + (44/3)(x1-7n/22)²
      +48 dist((x1-n)/3,Z)².                         (1)

The last term depends only on x1 modulo3. On each of the three residue
classes, choose every nearest integer to (7n/22-r)/3, set x1=r+3k, and
recover every nearest x0 to (x1-n)/3. Compare the six-or-fewer class minima.

Eliminating x1 first gives

    200*n²/11 + (176/5)(x0+5n/22)²
      +20 dist((16x0+10n)/20,Z)².                    (2)

Here the last term depends on x0 modulo5 (for fixed n). The five residue
classes and their nearest representatives recover all minima. The two
orders agree because each partitions the entire integer fibre, not because
ordinary Schur complements happen to associate. Ties are retained, not
broken by an undocumented rounding convention.

An independent joint check enumerates around v*n with a proof-derived radius:
coordinatewise rounding gives D-distance at most tr(D)/4+|D01|/2=25,
while lambda_min(D)>=det(D)/tr(D)=176/17. Every minimizing displacement
therefore has Euclidean norm at most sqrt(425/176)<2. A floor-centered
radius3 integer box contains every minimizer for every n. This is an exact
bound, not an empirical search cutoff. The checker compares joint,(1),(2)
on all22 residues and additional signed boundary values.

## What glues, and what does not

The congruence class is part of the transported metric object. In the first
order it is modulo3 at the intermediate stage; in the second it is modulo5.
Those labels are not identical interfaces. Their common target is the full
minimum/minimizer relation on the original Z³ fibre. Omitting either residual
can change both the energy and the minimizing set; examples are recorded
explicitly. In particular, eliminating over R twice gives200*n²/11, which is
strictly below the integer minimum whenever22 does not divide n.

This supplies a precise higher comparison between two integral elimination
paths. It does not identify this lattice with the octonion law space, solve
general integer programming, or infer an algebraic cycle from a minimum.
