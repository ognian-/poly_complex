# A global analytic inverse pair whose laws do not generate multiplication

The prospective question froze the actual pair `f=sinh:R->R`, `g=asinh:R->R`,
`M(x,y)=x-y`, distinguished constant0, after reading the generic extraction
proof in arXiv2604.23893v1. This example is our independent specialization;
the source does not establish it or its completeness invariant.

The derivative `sinh'=cosh>0` and the limits at both real infinities prove that
`sinh` is a bijection of R onto R. Its inverse is the real principal `asinh`,
which is odd, real analytic everywhere and satisfies both inverse identities
on all R. Thus this pair has the actual global domains absent from the cosine
example. `M` satisfies all three source axioms and the distinguished inverse
condition `g(0)=0`.

Let the sole primitive be `S(x,y)=sinh(x)-asinh(y)`, with the sole constant0.
The source extraction expands, without any intermediate chart restriction,
as `F(x)=S(x,0)=sinh(x)` and
`G(x)=S(0,F(S(0,x)))=asinh(x)`. Indeed the inner value is `-asinh(x)`;
its image under F is `sinh(-asinh(x))=-x`, and S with first argument0
returns `-asinh(-x)=asinh(x)`. Then
`D(x,y)=S(G(x),F(y))=x-y`,
`N(x)=D(0,x)=-x`, and `A(x,y)=D(x,N(y))=x+y`.
Every intermediate expression is real, on the global domain of its next gate.
`odd_inverse_constructor.py` stores the fully expanded literal DAG, retaining
all gates rather than replacing a macro by its expected output. Its512bit
Arb execution checks actual values of F,G,D,N,A against independently
computed targets, also at negative inputs. The interval checks verify the
finite execution; the preceding inverse argument proves the identities.

Nevertheless this genuine global primitive/inverse pair is not an elementary
generator in the zero-constant syntax. The primitive obeys
`S(-x,-y)=-S(x,y)`. A structural induction on literal terms proves
`t(-x_1,...,-x_n)=-t(x_1,...,x_n)`: variable leaves and0 have this property,
and oddness is preserved by each S gate. All such terms also vanish at the
allzero tuple. Multiplication `x*y` is even under simultaneous negation and
nonzero at(1,1), so it cannot be any such term on R² or on a symmetric open
receiver where it is nonzero. Reciprocals are odd and are not excluded by
this particular invariant. No assertion about their definability is made.
A nonzero constant, nonsymmetric restricted domain or additional primitive
breaks the exact invariant and is a reopening condition, not an automatic
construction. This supplies a second independently useful syntax separator
and actual extracted group laws while leaving generating-pair classification
pending. It also rules out confusing chart-free group-law reconstruction
with the multiplication obligation.
