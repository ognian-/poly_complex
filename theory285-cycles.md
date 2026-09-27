# Theory285 — an explicit admissible Bloch two-cube for the corrected pencil

ADVISORY native construction for independent review and main admission.
Baseline `4363af2c3`; design frozen before finite execution;
`automatic_promotions=0`. This is the ACTUAL Theory149/284 rational surface
S=P1_u×P1_t over C, a!=b finite, c=a−b, not the octic fourfold.

The outcome is stronger than a Gersten or Lambda witness: the corrected
Theory284 one-cube chain has an explicit sum of THREE admissible native
Bloch two-cube surfaces as primitive. The original graph (ell,f) remains
inadmissible; no inverse Bloch-to-Lambda comparison is used.

## 1. Global coordinates on the same receiver

Put

    x=u/c²,       v=f=(t−a)/(t−b).

These are independent P1 coordinates, defining an automorphism of S.
Inverting v gives t=(bv−a)/(v−1), and consequently

    (t−a)(t−b)=c²v/(1−v)²,
    ell=u/((t−a)(t−b))=x(1−v)²/v.                     (1)

Theory284's corrected chain, with its literal functions, is now

    Z=[x=0,v]+[x=infinity,1/v]
         +[v=0,1/x]+[v=infinity,x].                  (2)

This is not a newly invented cycle on an analogous model: the four curves
are U0,Uinfinity,Ta,Tb, respectively, and 1/x=c²/u, x=u/c².
The inherited parameter renormalization connects exactly this chain to
the finite pencil; it is not repeated or replaced here.

Let square=P1\{1}. Use the integral cubical Bloch complex modulo degenerates,
with differential

    partial=(partial_1^0−partial_1^infinity)
                  −(partial_2^0−partial_2^infinity).  (3)

All displayed cycles also define rational cycles by tensoring with Q.
For a curve C⊂S and rational function z on C, [C,z] denotes its graph
intersected with S×square, including the closure at zeros and poles.

The graph Gamma of the globally regular map (x,v):S->(P1)^2 is an
admissible codimension-two cycle in S×square². Each single face is a
curve and each double face is one point; all multiplicities are one.
Its boundary is

    partial Gamma=[x=0,v]−[x=infinity,v]
                    −[v=0,x]+[v=infinity,x].          (4)

The signs in (4) cannot be replaced at RAW chain level by inverse functions.
The difference between (2) and (4) is two inversion sums. We bound them
explicitly, instead of silently imposing function additivity on Bloch chains.

## 2. A native inversion surface, with all degenerate faces retained

Let C=P1_z be either curve needed below, with its specified degree-one
coordinate z. Define W_C⊂C×square²⊂S×square² by the closure of

    w=(s−1)/(s−z),                                  (5)

where s,w are the two cube coordinates. In homogeneous coordinates
z=[Z0:Z1], s=[S0:S1], w=[W0:W1], its equation is

    Z1(W0 S0−W1 S0+W1 S1)−Z0 W0 S1=0.               (6)

The polynomial is irreducible: over C(z,s) it is linear in w with coprime
numerator and denominator, and (6) is the graph closure of that rational
function, not an added vertical component. W_C is an integral surface,
hence has codimension2 in S×square². It need not be smooth to be a Bloch
cycle; admissibility is what must be checked.

The FOUR single-face equations and their surviving components are:

| face | equation | surviving cycle after excluding cube value1 |
|---|---|---|
| s=0 | Z1 W1−Z0 W0=0 | graph w=1/z |
| s=infinity | Z1(W0−W1)=0 | [z=infinity]×square_w |
| w=0 | Z1(S1−S0)=0 | [z=infinity]×square_s |
| w=infinity | Z1 S0−Z0 S1=0 | graph s=z |

The two middle fibers are genuine components with multiplicity one.
They are not discarded as functions equal to zero; they are degenerate
Bloch cycles, namely pullbacks of the point p_C={z=infinity} in S along
S×square->S. Every surviving single-face component has dimension1.

The FOUR double-face equations are

| (s,w) | remaining equation on C | intersection |
|---|---|---|
| (0,0) | Z1=0 | z=infinity |
| (0,infinity) | −Z0=0 | z=0 |
| (infinity,0) | −Z1=0 | z=infinity |
| (infinity,infinity) | Z1=0 | z=infinity |

Each has dimension0 with multiplicity one. Thus W_C meets EVERY face
properly. At z=1, equation(6) factors as (S0−S1)(W0−W1)=0; this entire
fiber is excluded from square², so it hides no extra admissible component
or face excess. No face dimension is inferred only from generic points.

Applying (3) gives the raw boundary, before quotienting degenerates,

    partial W_C=[C,z]+[C,1/z]−2[p_C×square].          (7)

In z²(S,1), which is the quotient by degenerate cycles, this is exactly
[C,z]+[C,1/z]. Formula(7) is an INTEGRAL cubical identity; rational
coefficient conventions are not needed to throw away a spurious factor2.
The factor2 multiplies a degenerate cycle, not an allegedly torsion
graph. This distinction also checks the face orientation.

## 3. The explicit primitive and its exact boundary

Take C1={x=infinity} with z=v, and C2={v=0} with z=x. Define

    B=Gamma+W_C1+W_C2 in z²(S,2).                     (8)

All three summands are individually admissible. Adding (4) and (7),

    partial B=Z                                      (9)

in the native cubical complex modulo degenerates. More precisely, in the
prequotient group of admissible cycles the difference is

    partial B−Z=−2[(x=infinity,v=infinity)×square]
                −2[(x=infinity,v=0)×square].         (10)

These are two explicitly specified degenerate pullbacks. They should not
be confused with exceptional curves in a blowup or with zero rational
functions. In particular

    [Z]=0 in CH²(S,1),                               (11)

even with integral Bloch coefficients. This is a native, displayed
integral bounding relation for THIS chain. It does not upgrade the
rational Lambda alteration relations or Theory284's discarded order-two
signs to general integral statements. The conclusion over Q follows
immediately and is the inherited campaign coefficient convention.

Every term of the original corrected chain retains its literal curve and
function. The cancellation does not assume [C,1/z]=−[C,z] in the free
chain group: (5)–(7) provide precisely that homotopy relation modulo
degenerates. No abstract Gersten comparison, existence moving lemma,
analytic deformation or reverse Lambda arrow is needed for (9).

## 4. Why this does not declare the old graph admissible

Along v=0, the original ell in (1) has a pole and v=0, so graph(ell,v)
still has a curve on the codimension-two face (infinity,0). Along
v=infinity, ell has a pole and v=infinity, with the analogous violation.
The previous exact bad-graph and positive-modulus obstructions therefore
remain valid. An admissible bounding cycle for its corrected one-cube
residues does not change the dimensions of that inadmissible graph.

Formula(1) explains the successful coordinate choice: the extra factor
(1−v)²/v depends only on v; in rational Milnor-symbol language the
difference from x wedge v is a Steinberg expression. That observation
motivates the construction but is NOT used as a reverse map from symbols
to Bloch cycles. The proof is the explicit face calculation above.

No flat admissible family between graph(ell,v) and B is supplied or needed
for (9). Such a family would have to start from a cycle that is not even
admissible, so its formulation requires care. Similarly this construction
does not supply a general modulus correction functor, a nonzero regulator,
an octic-fourfold transport, or a relative motivic comparison outside its
degree range. The remaining higher-cycle frontier is such a parameterized
admissible family or a genuinely nonexact receiver, not existence of a
two-cube primitive for this corrected chain: that specific debt is closed
if the independent review admits (5)–(10).

## 5. Source, authority, hostile checks and provenance

After main's blind packet freeze, the read-only source
`2311.07567v2/source/main.tex:105-112` was checked for the cubical definition:
proper intersection with all faces, quotient by degenerates, signed face
differential. Its lines804–811 give a ONE-WAY map from Bloch to Lambda;
we use no inverse or conjectural quasi-isomorphism. The inversion surface
and all its face computations are receiver-local reconstruction here, not
an assertion that this source computes the pencil. The mirror was not
modified.

The finite companion checks (1), all eight projective face equations,
the excluded z=1 fiber and the free-chain coefficient cancellation.
The written proof supplies irreducibility, dimensions, support, multiplicity
and the interpretation of degenerates. Neither alone is represented as a
formalization of higher Chow groups. Falsifiers are an extra face component,
a positive-dimensional double face, a wrong sign in (7), a coordinate
change that is not globally invertible, or identifying inverse functions
as negatives before constructing W. All are explicitly addressed above.
