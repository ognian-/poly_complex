# A bounded integral exterior resolution with power comparison

The source2609.37610 proposes sign-preserving syzygy recipes over a field and
retains square-ideal augmentation. Our Theory379 general finite field receiver
could not supply integral saturation. The new actual receiver is narrower but
integral: E=Lambda_Z(x1,...,xn),1<=n<=3, with augmentation E toZ.

For homological degree k use free left E-basis e_alpha indexed by nonnegative
multi-indices of total k, and define

    d(e_alpha)=sum_(j:alpha_j>0) x_j e_(alpha-e_j).

Extend E-linearly on the left, so d(x_I e_alpha)=sum_j(x_I x_j)e_(alpha-e_j).
Canonical exterior signs and square-zero factors are retained explicitly.
The double differential vanishes: equal variables square tozero and distinct
ordered contributions cancel by x_i x_j+x_j x_i=0. The finite checker expands
all these maps over Z in their actual marked bases. Every nonzero Smith
invariant of d_(k+1) is a unit; its image is therefore saturated in the ambient
free Z-module. Exact rational ranks show
rank image d_(k+1)=rank kernel d_k. Together with inclusion and saturation this
proves equality over Z, not only after tensoring with Q. The augmentation
kernel is verified separately atdegree0. This is a bounded checked segment
through the requested degree1..5, using the next differential to verify the
last kernel. A public bounded program is not an assertion that an arbitrary
infinite resolution or arbitrary exterior module is now implemented.

For integer m, the exterior algebra map x_j maps to m*x_j has a semilinear
comparison F_k(e_alpha)=m^k e_alpha. On underlying Z-basis x_I e_alpha it is
the diagonal m^(|I|+k). Every differential moves one unit of degree from alpha
to I, so the sum |I|+k is unchanged and dF=Fd exactly. This supplies an actual
operation-preserving integral higher map for this resolution; m0 is interpreted
with exponent0 coefficient1 and positive exponent0, yielding the augmentation
collapse. Only m=±1 gives an invertible comparison on positive weights.

The positive n2,k4,m2 case has free ranks1,2,3,4,5,6 (last6 supplies the final
kernel cover); the changed n3,k3,m3 case has1,3,6,10,15. Zero and negative powers
are checked as different valid guards, and Boolean variable count, floating
power and excessive degree reject. General marked module presentations, their
integral saturation, PBW/Groebner correctness imports and an original X3-to-
exterior chain/DGA comparison remain explicit missing inputs. The cubical
multiplicative homotopy supplies a first comparison component on X3, but it
does not identify this algebraic augmentation resolution with X3 by itself.
