# Theory 130 Fermat cycle-coverage theorem

Status: complete scoped theorem. Date: 2026-09-12. Claim 130.66.

For the smooth degree-seven Fermat fourfold (X_7\subset\mathbf P^5), the
rational cycle map from the span of all root-labelled coordinate-matching
planes is onto the rational primitive Hodge classes:

\[
\operatorname{span}_{\mathbf Q}
 \{[P]_{\mathrm{prim}}:P\text{ belongs to one of the 15 matchings}\}
 =H^4_{\mathrm{prim}}(X_7,\mathbf Q)\cap H^{2,2}(X_7).    \tag{130.66}
\]

Both sides have dimension 1,860.  Adding the ambient class (h^2) gives
the corresponding full codimension-two statement of dimension 1,861.

The proof is a short typed composite:

1. the source-pinned Fermat decomposition makes every primitive character
   eigenspace one-dimensional and identifies its Hodge degree;
2. Galois stability gives the six-unit least-residue criterion;
3. the exact finite census shows that every rational ((2,2)) character is
   complement-pairable;
4. the Theory 121 Fourier calculation says the planes for that matching
   have a nonzero span on exactly those complement-paired characters.

This reconstructs, in this one instance and with an explicit finite
certificate, a case already covered by the classical prime-degree Fermat
theorem of Ran--Shioda.  No priority or novelty is claimed.  It proves neither
integral saturation nor a family/variational statement, and it is not an
unrestricted Hodge theorem.

The campaign's external-carrier question consequently has a two-level
answer: (P_{\mathrm{alt}}) is genuinely external to the original fixed
split packet, but the absolute external residual is zero after the natural
coordinate-matching enlargement.  The new unresolved object is therefore
the 1,380-dimensional cohomological relation space and its nine-dimensional
support-nerve homology, not another rational Hodge character on (X_7).

Evidence: [receipt](evidence/Theory130-fermat-cycle-coverage-theorem-v1.json).

> **Freeze evidence, not ontology.**
