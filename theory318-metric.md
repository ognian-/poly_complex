# Theory318 — two-boundary integral response and its quotient lattice

This is an exact finite integral metric receiver, not a new ruler apparatus.
It extends the Theory317 elimination mechanism to two independent boundary
coordinates. The rational calculations are proved for every integer input;
the finite census is a companion, not the source of universal quantifiers.

Let u=(x,y), b=(p,q) be integer vectors and

    D=[[48,-16],[-16,20]],
    E(u,b)=u^t D u+2u^t b+b^t b.

The four-variable Gram has blocks D,I,I,I. It is positive definite: D-I
has positive leading minor47 and determinant637, so D>I. Completing the
square gives

    E(u,b)=b^t(I-D^-1)b+(u+D^-1 b)^t D(u+D^-1 b),
    -D^-1 b=(-(5p+4q)/176, -(p+3q)/44).                 (1)

## 1. The residual is genuinely two-boundary data

The minimum correction c(b) depends only on b modulo D Z². For a in Z²,
the minimizer set transforms as U(b+Da)=U(b)-a, preserving every tie.
The zero correction condition is exactly b in D Z², not separate scalar
rounding of p and q. A Hermite basis of the period lattice is

    (176,0), (32,4),

since these are 5D e1+4D e2 and D e1+D e2, and their determinant is704.
Thus representatives are 0<=p<176,0<=q<4, after first reducing q modulo4
and subtracting the corresponding multiple of(32,4). Smith invariants are
(4,176): gcd of D's entries is4 and det D=704. The memory group is
Z/4 + Z/176, not two independent copies of the previous scalar mod22.
The zero set shows this period lattice is minimal among translation periods
of c: any period must translate c(0)=0 to another zero.

## 2. Complete staged minimization

Eliminating x first gives

    48 dist((16y-p)/48,Z)^2
      +(44/3)y²+2(q+p/3)y+p²+q²-p²/48.                (2)

The distance term depends only on y modulo3. On each of three residue
classes the remaining quadratic is minimized at all nearest representatives
to y0=-(p+3q)/44; recover all nearest x to(16y-p)/48.

In the reverse order the residual depends only on x modulo5:

    20 dist((16x-q)/20,Z)^2
      +(176/5)x²+2(p+4q/5)x+p²+q²-q²/20.             (3)

Choose every nearest representative to x0=-(5p+4q)/176 in each class,
then recover all nearest y to(16x-q)/20. These partitions cover the entire
integer fibre, so both orders return exactly the same minimum and all
minimizers. Equality of continuous Schur complements alone would not prove it.

An independent joint enumeration is complete: coordinatewise rounding of
the center in(1) costs at most tr(D)/4+|D01|/2=25, while
lambda_min(D)>=det(D)/tr(D)=176/17. Every minimizer is within distance
sqrt(425/176)<2 of the center. A floor-centered radius3 box therefore
contains all minimizers, uniformly for unbounded b. The literal service caps
integer bit length for resource control, not as a theorem hypothesis.

## 3. Relationship to the inherited one-boundary client

On b=(16n,-10n), the minimizing u and correction are exactly Theory317's:
the u-dependent quadratic is identical. The new boundary norm is356n²,
whereas the old norm was25n²; subtract331n² to recover the old energy.
This is an explicit comparison, not an unnoticed change of the receiver.
The old correction's period22 is the order of(16,-10) in Z²/DZ².
The two-boundary quotient has704 elements, so the old line does not exhaust
the new arithmetic memory.

The exact service rejects nonintegral/Boolean inputs, unknown fields and
receiver changes. It returns quotient class, continuous minimum, correction
and every minimizing lift. It neither constructs algebraic cycles nor solves
general integer quadratic programming. Automatic promotions=0.
