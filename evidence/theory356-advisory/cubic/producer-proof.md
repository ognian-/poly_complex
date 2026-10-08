# Advisory receiver-local residual scroll packet

This packet constructs an actual additional effective surface on the literal
Theory329 cubic. Its class is dependent: `[R]=2h²−[S]`. All results are advisory
for the root's receiver-local adjudication; `automatic_promotions=0`.

## Pins and input authority

Repository baseline: `9982cc20a3544dde6f7e84f5b74e48cdcbd57c6c`.
Receiver file: `theory329-scroll-receiver.json`, SHA256
`52136f8d117b00f4398deafb2b879514986c0532301fab64cec8e523fe8aebaf`.
`theory329-scroll.md` SHA256
`01161cb8c10c9792bd6c7771ea390e7f19628d1ad82a85e4a00358dfbdfd8316`.
`theory329-scroll-evidence.json` SHA256
`b877d9b192ee6a73a5c9fcf7588f805e6da552af1fc32800aff8c94a2ff46f53`.

The smoothness of this exact X, and the original smooth scroll S with Gram
`[[3,3],[3,7]]`, are inherited written geometric results tied to this unchanged
receiver. I did not replay its gradient certificate as a trust ritual. The
current script checks the full literal cubic decomposition before constructing
anything. No mirrored literature was consumed. The construction was found
before the root announced the blind halo freeze.

## Literal construction and inclusion

Work over Q, then base change to C for the Hodge comparison. Write

```
q1 = x0*x2 − x1²
q2 = x0*x4 − x1*x3
q3 = x1*x4 − x2*x3
l1 = x0+2*x2−x4
l2 = −x1−2*x2+x3−2*x4
l3 = x0−2*x1+2*x2−2*x3+x4.
```

The receiver's actual linear forms are `L1=l1+x5`, `L2=l2+2x5`,
`L3=l3−x5`, and its literal quadratic Q is taken from the pinned coefficient
array. Define

```
A = x0*l2+x1*l3
B = x1*l2+x2*l3
I_R = (x5,q1,A,B)
I_Y = (x5,q1,F).
```

The checked polynomial identity is

`F=l1*q1+x4*A−x3*B+x5*(q1+2*q2−q3+Q)`.

It proves scheme-theoretic inclusion R in THIS X. It uses actual coefficients,
with no generic-family substitution. The syzygies are checked literally:

```
x0*q3−x1*q2 = −x3*q1
x1*q3−x2*q2 = −x4*q1
x1*A−x0*B = −l3*q1
x2*A−x1*B =  l2*q1.
```

## A smooth prime saturated surface, including its boundary

On the hyperplane x5=0 set

`(y0,y1,y2,y3,y4)=(x0,x1,x2,−l3,l2)`.

Its Q-linear coordinate matrix has determinant −3. Thus it is an automorphism
of P4 over Q. The ideal of R becomes

`(y0*y2−y1², y0*y4−y1*y3, y1*y4−y2*y3)`.

These are the minors of `[[y0,y1,y3],[y1,y2,y4]]`, the same standard cubic
scroll ideal as the inherited S. The following direct check preserves the
boundary rather than only giving a birational chart. In affine cone charts:

* y0 invertible: solve y2=y1²/y0, y4=y1*y3/y0;
* y2 invertible: solve y0=y1²/y2, y3=y1*y4/y2;
* y3 invertible: solve y1=y0*y4/y3, y2=y0*y4²/y3²;
* y4 invertible: solve y1=y2*y3/y4, y0=y2*y3²/y4².

Each localized quotient is a polynomial ring in three variables with one
variable inverted. These charts cover Proj: if y0=y2=y3=y4=0, the first minor
forces y1=0. The charts overlap on nonempty dense open subsets, proving the
projective scheme is smooth and irreducible of dimension2. They include the
directrix where y0=y1=y2=0. Its projective-bundle parametrization is

`(y0,y1,y2,y3,y4)=(v*lam²,v*lam*mu,v*mu²,u*lam,u*mu)`.

Use the F1=P(O(2)⊕O(1)) weights, as in the original scroll proof; this is not
an unweighted P1×P1 parametrization. The cone ideal has height2. Its
Hilbert–Burch resolution is

`0→P(−3)^2→P(−2)^3→P→P/I→0`,

with syzygy columns `(y4,−y2,y1)` and `(y3,−y1,y0)`. Thus the quotient is
Cohen–Macaulay. Smoothness away from the origin makes the unique top component
generically reduced, and Cohen–Macaulayness excludes an embedded origin.
Consequently the cone ideal is prime. A homogeneous prime not containing the
irrelevant ideal is saturated. Its Hilbert series is
`(1+2t)/(1−t)^3`, degree3, and Hilbert polynomial
`3t²/2+5t/2+1`. The linear transform transports all these facts to R.

The inverse transform gives the checked parametrization in the original x's:

```
x0 = v*lam²
x1 = v*lam*mu
x2 = v*mu²
x3 = (2*v*lam²−5*v*lam*mu+2*v*mu²+2*u*lam−u*mu)/3
x4 = (v*lam²−4*v*lam*mu−2*v*mu²+u*lam−2*u*mu)/3
x5 = 0.
```

All four generators of I_R, and the full F, vanish identically under it.
The rational point `[3:0:0:2:1:0]` lies on R and has q2=3, so R differs from S.
Conversely `[0:0:1:0:0:0]` is on S and has B=2. Both are closed projective
surfaces, hence proper over Q and C; R→X is a proper closed immersion.
The coefficient/characteristic guard is that 3 be invertible. This packet
makes no inference about characteristic3 geometry.

## Exact residual scheme and coefficient-one components

Let `F0=F|x5=0`. The quadric q1 is irreducible. On q1, F0 is nonzero: at
`[1:0:0:0:1]` in P4 it is −2. Thus q1,F0 is a regular sequence in P4,
and Y is a surface complete intersection of type(2,3), degree6, with no
embedded components. Inclusion of S follows from the original decomposition;
inclusion of R follows from the new identity. S and R are distinct prime
surfaces of degree3. The two known components exhaust degree6, forcing their
generic scheme multiplicities to be1 and excluding any further component.
Since the complete intersection is unmixed and generically reduced, it is
reduced. Therefore

`I_Y=I_S∩I_R`, `I_Y:I_S=I_R`, and `I_Y:I_R=I_S`.

This is a written degree/unmixedness proof. The independent exact algebra
checks compute all three homogeneous ideal equalities over Q, with affine
cone dimensions3 and degrees3,3,6. Their Hilbert polynomials are
`P_S=P_R=3t²/2+5t/2+1`, `P_Y=3t²+2`. No reduced-support replacement or
unverified saturation is hidden in the cycle calculation.

## Cycle relation and comparison with V

On the smooth X, the hyperplane divisor x5=0 has class h and the quadric
divisor q1=0 has class2h. Their intersection is proper because Y has
dimension2. Hence the integral Chow relation is

`[S]+[R]=[Y]=h*(2h)=2h² in CH²(X)`.

It follows, before any use of rational Hodge exhaustion, that
`[R]=2h²−[S]`. The class lies in the already proved V, with coordinates(2,−1).
Applying the inherited Gram gives

```
h²·R = 3
S·R = −1
R² = 7.
```

An alternate self-intersection proof is retained: R is the actual smooth F1
scroll, with H=e+2f, K=−2e−3f, H²=3, HK=−5, K²=8, c2(TR)=4. The normal
sequences for R⊂X⊂P5 are exact because X and R are smooth. They give
`c2(N(R/X))=6H²+3HK+K²−c2(TR)=7`, agreeing with the Chow relation. The
complex orientation fixes the sign. Also `R−h²=−(S−h²)`: the new effective
surface gives the opposite primitive direction within V.

The negative S·R is an excess intersection number. These surfaces meet in
a curve, so it is not a negative point count. On the original scroll the
restrictions are

```
A = v*lam*D, B = v*mu*D,
D = u*(lam²−4*lam*mu+mu²)+2*v*mu²*(mu−2*lam).
```

Since lam,mu cannot both vanish, the intersection ideal on S is the Cartier
divisor vD=0. It is e+C, with e:v=0 and C:D=0. The fibre-linear coefficients
`lam²−4lam*mu+mu²` and `2mu²(mu−2lam)` never vanish simultaneously: at mu=0
the first is lam²; at mu=2lam it is −3lam². Thus C is a smooth section ≅P1,
class e+3f and degree4. It meets e at the two simple roots of
`lam²−4lam*mu+mu²`, defined over Q(√3). Hence e+C is reduced, degree5,
arithmetic genus1, class2e+3f=−K_S. The checker confirms the restriction
identities and resultant−12. This also explains the Hilbert polynomial
identity `P_{S∩R}=P_S+P_R−P_Y=5t`.

## Hostile controls and exact limitations

The malformed sign choice `A_wrong=x0*l2−x1*l3` fails at the actual R point
`[1:1:1:0:−2:0]`, where A_wrong=2. The changed receiver F+x0³ fails inclusion
at `[3:0:0:2:1:0]`, where its value is27. The checker also rejects a claim
that a new effective representative implies rank growth: the coordinate
rows `(1,0),(0,1),(2,−1)` have rank2. Its guard reason is
`dependent_effective_representative_no_rank_growth`.

The span stays V, rank2. This packet establishes neither a third independent
rational Hodge class nor rational Hodge exhaustion of the exact fibre. It
does not transfer a very-general rank theorem, compute the effective cone,
or construct an arbitrary-cycle bounding singular chain. No residual surface
construction obstruction remains for this chosen q1 linkage. The strongest
remaining producer question is whether a different actual construction on
the pinned X yields a class outside V, and how exact target-membership inputs
could be acquired without presuming the answer.

## Execution and root-adaptable module boundary

Actual passing execution:

`sage /tmp/theory356-cubic/residual_scroll.py`

Current engine: Sage10.9, Singular4.4.1(44105), Python3.12.13 conda-forge,
GCC14.3.0. The local `sage` wrapper is `/home/ogi-agent/.local/bin/sage`,
executing `/home/ogi-agent/.local/sage-10.9/bin/sage` through `glibc-local-run`.
This current environment differs from the historical Sage10.7 in SETUP.md.
The script explicitly freezes and rejects a changed receiver digest. The
stdout receipt is retained as `execution-output.json`; the structured result
is `residual-scroll-evidence.json`. It does not mutate the repository.

`producer-contract.json` provides a bounded input/output contract root can
adapt to a receiver-local producer module. It distinguishes produced proper
surface, exact cycle coordinates, a dependent result, and rejected stronger
claims. A deterministic checker does not promote geometry or atlas entries;
manual receiver-local adjudication remains required.
