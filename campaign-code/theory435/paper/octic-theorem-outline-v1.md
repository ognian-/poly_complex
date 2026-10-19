# The class of an explicit degree128 surface on the Fermat octic fourfold

Working theorem and proof outline for a short paper. This is not a finished
submission or a claim of priority. The same classes' algebraicity is classical;
the target contribution is an explicit class calculation for the stated surface.

Let X⊂P5_C have equation
F=x0⁸+x1⁸−x2⁸+x3⁸+x4⁸−x5⁸=0, and let h be its hyperplane class.
Write A=x0x1, B=x3x4, U=x0⁴+x1⁴, V=x3⁴+x4⁴. Fix s²=2 and define

Q1=A x5²−B x2²,
Q2=s A²U−x2⁴V,
Q3=2A⁴−V²+2B⁴,
I_S=(Q1,Q2,Q3):(x0x1x2x3x4x5)^infinity.

For each c⁴=−2, put t=c²/s and define the complete intersection

Z_c=(x2²−cA, x5²−cB, U−tV).

**Theorem.** The ideal I_S defines a reduced degree128 surface S⊂X, with Hilbert
polynomial64n²−512n+1184. The four Z_c are reduced complete intersections of
degrees(2,2,4), and

[S]=24h²−sum_c[Z_c] in CH²(X).

In the fixed Griffiths residue convention, its cohomology class is

[S]=16h²+Res(Q_S Omega/F³),
Q_S=−2048s(x0⁴−x1⁴)(x3⁴−x4⁴)x2x5(x2⁴x5⁴−2x0²x1²x3²x4²).

Thus S lies outside the span of all coordinate planes in X, S²=3072, and
(S−16h²)²=1024. Each Z_c is a degree4 proper image of a product of two explicitly
specified phase-translated Aoki standard curves; this comparison is part of the
statement, not a claim that their Hodge characters are newly algebraic.

**Proof organization.**

1. Present the inherited geometric construction that motivated I_S. Supply a
   compact, inspectable ideal/linkage certificate and the exact coefficient field.
   The existing reproducible computation identifies the same sixteen-generator
   ideal as the earlier construction; the paper still needs a concise origin
   explanation independent of repository history.
2. Form J=(F,Q1,Q2), E=J:I_S. Prove I_S∩E=J and no common surface component.
   Identify E's four Z_c components and the two coordinate sections
   T0=(x0,x2,F), T1=(x1,x2,F), each with generic length4. Derive the Chow identity
   from [J]=32h² and [T_i]=h². State why torus saturation alone misses this step.
3. Use F=sum f_i g_i with the literal quadratic/quartic f_i to apply Villaflor's
   complete-intersection residue formula, including its interleaved determinant
   order and factor−1/4. Expand the eight reduced coefficients. Enumerate the
   fifteen complementary pairings; none contains any of these character lines.
4. Independently compute the Z_c Gram by regular-embedding self-intersection
   and proper intersections. In order c,−c,ic,−ic it has diagonal320, opposite
   entries64, and other entries0. Recover S² from the Chow identity. This avoids
   assigning a smooth normal bundle to singular S.
5. Write the actual Shioda map [a:r],[b:s] -> [s*a:eta*r*b], eta⁴=i, on the two
   standard curves; prove its four-point generic fibre and identify phases with
   Aoki's convention. Distinguish existing algebraicity from this object's formula.

**Inspectable evidence.** The full current proofs are
../octic/octic-linkage-proof-v1.md, ../octic/geometric-gram-proof-v1.md and
../octic/aoki-shioda-map-comparison-v1.md. Their exact scripts, pinned sources and
independent reconstruction are retained in ../octic/ and ../review-math/.
The theorem has receiver-local written review; arithmetic is not a substitute
for the global Chow and local-intersection arguments.

**Before a review-ready manuscript.** Explain the surface's original geometric
map, provide readable ideal certificates, and compare the exact object/formula
with primary Fermat-cycle literature. A focused integral orbit-lattice extension
may add value; its saturation is currently unproved. Original24 calibration is
required for any claim about those prescribed classes but is not a premise of
this theorem on the literal S. No general Hodge conjecture, all-class equation
compiler, or user acceptance of a satisfactory paper is claimed.
