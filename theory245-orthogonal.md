# Theory 245 orthogonal surprise — the root-collision fold of the join lattice

The smooth split-octic join construction has a second client, independent of the classical-Hodge benchmark. Let (U=\ker(\mathbf Z^8\xrightarrow{\sum}\mathbf Z)) be the addressed root-augmentation lattice and choose a free rank-175 divisor-address lattice (V\subset NS(S)\cap H_S^\perp), modulo torsion. The join map

\[
\Phi(c\otimes z)=\sum_i c_i\,[J(p_i,Z)]
\]

has, over (\mathbf Q), pairing

\[
\langle\Phi(c\otimes z),\Phi(d\otimes w)\rangle
   =-8(c\cdot d)(z\cdot w)_S.
\]

The root factor is positive definite and Hodge index makes the primitive divisor factor negative definite. Thus the 1225-dimensional rational image is injective. This is an exact algebraic-cycle **address packet** on the fixed-Fermat split family, not an assertion that its chosen integral lattice is saturated in ambient Chow or cohomology.

Around the selected two-root collision, the transposition τ exchanges (p_+) and (p_-). Its sign subspace is ((e_+-e_-)\otimes V_{\mathbf Q}), rank 175; the invariant subspace has rank 1050. A nonzero sign class cannot be an untwisted single-valued flat class on the unordered (t=s^2) disc. For a line (L), the exact square (D_{+-}(L)^2=98) is a concrete falsifier of the erased-root claim: descent would force (D=-D) and hence (2D=0), contrary to its nonzero rational square. A sign-twisted local-system realization remains legitimate.

More generally, for a root-permutation subgroup (K\le S_8), an invariant augmentation vector is constant on each (K)-orbit and satisfies one weighted sum-zero relation. Therefore

\[
\operatorname{rank}_{\mathbf Q}(U_{\mathbf Q}\otimes V_{\mathbf Q})^K
 =175\bigl(\#(K\backslash\{1,\ldots,8\})-1\bigr).
\]

The transposition has seven root orbits; full (S_8) has one and leaves no invariant direction *inside this join packet*. This is not a statement about all algebraic cycles or all of (H^4(X_f)).

There is also a precise addressed integral fold residual. With (b_i=e_i-e_8), (i=1,\ldots,7), τ swaps (b_1,b_2). The map from invariants to coinvariants sends (b_1+b_2\mapsto2[b_1]) and fixes the other five basis addresses. Its Smith profile is (2,1^5); after tensoring with (V), it is (2^{175},1^{875}), with cokernel ((\mathbf Z/2)^{175}). This extends the *address-level* two-primary fold calculation of Theory 240 from 49 to 175. It does not compute the index in the integral Chow lattice, the nearby lattice, or the ambient cohomology lattice.

The next atlas adapter is `RootCollisionOrbitFold`: input the ordered root augmentation and primitive divisor address, output the transposition-invariant quotient together with the rank-175 sign kernel, (2)-primary invariant/coinvariant residual, and sign-local-system option. A bare label-forgetting morphism must be rejected. This is a receiver-local fold theorem and a guarded search seed, not a benchmark hard discharge.
