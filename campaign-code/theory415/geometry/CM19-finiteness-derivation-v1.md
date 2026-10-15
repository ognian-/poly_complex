# The literal CM19 family has finitely many CM fibers

This is a candidate mathematical result for root review. It is an ineffective finiteness statement, not a list of exceptional parameters or an actual rank-one donor. The receiver is the smooth projective normalization of

\[C_\lambda:y^{19}=x(1-x)^{18}(1-\lambda x),\qquad \lambda\in U=\mathbf P^1\setminus\{0,1,\infty\}.\]

The specified field is \(E=\mathbf Q(\zeta_{19})\), acting by the actual deck transformation. We do not substitute an arbitrary abelian factor or another order-19 family.

## Product monodromy, including the finite-cover issue

The genus is 18. The four cyclic weights are \((1,18,1,18)\). For every nontrivial character the Chevalley–Weil dimension is
\(-1+\sum_i\langle-ja_i/19\rangle=1\). Thus each of the nine conjugate pairs has Hermitian signature \((1,1)\), and \(H^1\) has E-rank two.

Theory413, `geometry/geometry-derivations-v1.md`, established the actual period equation
\[\theta^2-\lambda(\theta+j/19)(\theta+1-j/19)=0\]
and showed, using its Wronskian and the two distinct unipotent fixed lines, that each rank-two monodromy representation is Zariski dense in SL2. This is an input, not new proof credit. Its determinant is one. At infinity its projective conjugacy invariant \(\operatorname{tr}(M)^2/\det(M)\) equals
\[c_j=(\zeta_{19}^j+\zeta_{19}^{-j})^2,\quad 1\leq j\leq9.\]
These nine exact cyclotomic numbers are distinct: equality forces \(j\equiv\pm k\pmod{19}\), since multiplication by two is invertible modulo 19. The exact program also checks this independently and checks every Hodge signature.

Let G be the common Zariski closure of the **same** fundamental-group representation in the product of these nine projective factors, and let G0 be its identity component. Each projection of G0 is PGL2. The Lie-algebra version of Goursat says that a proper connected subdirect product of copies of the simple Lie algebra sl2 identifies at least two factors by an automorphism. Hence a proper G0 would project to the graph of an automorphism in some pair of PGL2 factors. Over C every automorphism of PGL2 is inner.

Crucially, the whole G normalizes G0. The normalizer of an inner graph in PGL2 × PGL2 is that graph itself: after conjugation it is the diagonal, and \((a,b)\) normalizes the diagonal only if \(b^{-1}a\) centralizes PGL2, hence is one. It follows that the original two projective representations, on the original fundamental group, would be conjugate. Their invariants at the original infinity loop would then agree, contradicting \(c_j\ne c_k\). This uses the original loop and the normalizer, **not** a claim that distinct inertia eigenvalues remain distinct after arbitrary powers. It proves G0 = PGL2^9, and therefore the connected linear monodromy is SL2^9. Passing to any finite-index fundamental group preserves this identity component.

## The moduli image is an algebraic non-special curve

The normalized cyclic cover over U is a smooth proper algebraic family of curves; its relative Jacobian gives an algebraic moduli map \(U\to\mathcal A_{18}\). A finite étale level cover may be used to obtain a fine moduli space. This makes no change to connected monodromy. The image is not a point: an isotrivial principally polarized family has finite monodromy after a finite cover, contradicting the nontrivial unipotent monodromies. Its Zariski closure Z is consequently an irreducible algebraic curve. A nonconstant morphism of irreducible finite-type curves has finite fibers, which will be needed below when passing back from moduli points to parameters.

The deck action preserves the Jacobian principal polarization, so Rosati sends \(\zeta_{19}\) to its inverse. The generic Mumford–Tate group centralizes E and lies in the corresponding unitary similitude group with nine signatures \((1,1)\). Its derived group contains connected algebraic monodromy; the standard monodromy containment theorem applies to this polarized integral H1 variation. One explicit statement is Moonen, *An introduction to Mumford–Tate groups* (11 May 2004), Theorem 6.8(i), PDF page 17, attributing the theorem to André and the containment to Deligne. The hypotheses are smooth connected U, polarized integral VHS, and a Hodge-generic base point, all present here. It follows that the generic derived group is the full product of the nine unitary derived factors. Its Hodge domain has dimension nine, one upper half-plane for each \((1,1)\) factor.

If Z were a special curve, its generic Mumford–Tate datum would have the one-dimensional domain defining that curve. The computed nine-dimensional generic domain contradicts this. Equivalently, the smallest generic PEL/Mumford–Tate special subvariety has dimension nine, and this nonconstant one-dimensional family is a proper non-special subvariety. This is not merely a count of the ambient PEL dimension: the full product monodromy is the step ruling out a smaller diagonal Shimura curve.

## An E-rank-one factor forces a CM point

Suppose a fiber contains an E-stable rational Hodge substructure L of E-rank one. Its dimension over Q is 18, so it corresponds, up to isogeny, to a 9-dimensional abelian subvariety. The restricted polarization is nondegenerate. The polarized orthogonal complement Lperp is also E-stable because the Rosati involution on E is conjugation. It too has E-rank one. A polarizable weight-one Hodge structure of rank one over a CM field is of CM type: its Hodge homomorphism lies in the torus of E-linear automorphisms. Thus both factors are CM and their product, hence the original principally polarized Jacobian, is a CM abelian variety. Its point in the fixed ambient \(\mathcal A_{18}\) is therefore a special point. No assertion is made for a factor that is not stable under this specified E action.

Jacob Tsimerman, *The André–Oort conjecture for Ag*, Annals of Mathematics 187 (2018), 379–390, Theorem 1.3 (page 380), establishes André–Oort for every Ag. The paper states the needed conclusion as finiteness of maximal special subvarieties. Applying it to the non-special irreducible curve Z shows that Z contains only finitely many CM points: infinitely many would be Zariski dense in the curve, forcing the curve to be special. Since the moduli map has finite fibers, only finitely many parameters in U have CM Jacobian. In particular, only finitely many parameters admit the specified E-rank-one factor.

Both sources are pinned in `sources/CM19-source-provenance-v1.json`; the exact local receiver checks are in `CM19-monodromy-product-output-v1.json`. The use of André–Oort is a source theorem with its hypotheses checked, not a computational proof of that theorem. The group normalizer argument is the new receiver-specific mechanism that makes the theorem applicable.

## Scope and successor

This does not decide whether the finite exceptional set is empty, locate a parameter, determine a CM type, give effective height/degree bounds, or supply the maps needed for an original marked compiler target. The prior finite-prime sieves remain useful filters but cannot be relabeled an exhaustive classification. The next constructive test is to evaluate explicitly named symmetry-enhanced parameters with exact endomorphism/period data, and to determine whether their CM factors have the required retained type and polarization. A positive fiber would not contradict finiteness. Changing the family, omitting E-linearity, or identifying the nine factors only after a changed representation would invalidate this argument and reopen the question.
