# Theory405: original transcendental tensors now produce actual ideals

This is a restricted original-input adapter, using the actual C matrix proved
in `correspondence-derivations-v1.md` and the unchanged reviewed Theory404
full40 constructor. Its source is K_Q tensor W_Q, with64 rational tensor
coordinates in the literal sixteen Pham-complement cycles and the explicit
four elliptic product cycles. The tensor convention identifies homology and
degree-two cohomology by Poincare duality. It is not an adapter for all134
geometric coordinates or the full original compact H4 marking.

Write B for this16-by4 raw tensor matrix, M for C and D for its adjoint.
The original transcendental projection is Pi. A rational Hodge tensor in
K tensor W has Pi B=B: the complementary part is NS(K) tensor W, which
has no rational(2,2) class because W has no rational(1,1) class. This uses
the fixed nonisogenous elliptic factors, and cannot be reused at the special
CM fibre without changing the receiver.

In the geometric T basis e_i=D(w_i)/12, the raw tensor is M B. The Gram
of this T basis is S/12. A tensor X_ij e_i tensor w_j acts as the map
X^t S/12 from T to W. Therefore the exact endomorphism block required by
the full40 constructor is

    E=(M B)^t S/12.

The already proved Hodge-map criterion is E=aI+b Sigma, with Sigma acting
on the Eomega factor. Supplying this block and zero for the other118
geometric coordinates invokes the actual signed ideal constructor. Its
factor/divisor corrections center the raw graph cycles and retain their
scheme multiplicities. They are part of the resulting equations, not
discarded because the requested tensor is transcendental.

For a direct control, the actual C tensor is B=D S: then M B=12S and
E=I. The sigma C tensor is B=D S Sigma^t and gives E=Sigma. These are
two actual original-coordinate positive inputs. Signed rational mixtures
exercise both graph ideals and the inherited lower-block corrections.
A nonzero NS(K) tensor or a transverse non-Hodge endomorphism is rejected
by an exact residual. No approximate period recognition occurs at runtime.

The adapter returns actual projective ideal generators with signed rational
coefficients, inherited field bindings, dimension2 and multiplicity1 for
the resulting cycles. The full marked class equality on this restricted
64-coordinate source follows from the comparison above and the unchanged
reviewed constructor. The original named divisor coordinate matrix remains
the missing producer for extending this to the complete original H4 input.
