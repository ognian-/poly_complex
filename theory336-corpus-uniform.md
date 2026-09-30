# Theory336 corpus challenge — support approximation is not solid truncation

This is the **reused** blind sentinel's exact-source/receiver-skeptic role,
started only after the blind packet was frozen. It is not a fresh independent
training sample. Mirror access was read-only; automatic promotions remain zero.

Source: Brav–Konovalov, *Beilinson-Parshin adeles via solid algebraic geometry*,
arXiv `2403.08472v3` (July2025), entire mirrored
`source/general_solid.tex` read. Source SHA256:
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
Exact passage, archive and target hashes are in
[theory336-corpus-uniform.json](theory336-corpus-uniform.json).

## Receiver-local result

I independently reconstructed the two producer formulas. Positive weights
make their finite inner-coordinate fibres clopen. The box and projection rows
are genuinely globally discrete-continuous, and both residuals have pointwise
finite outer support. Their difference has eventual value0, placing it in
`Y/Wu`, not the weak-selection summand `Xw/Xu`.

The two-coordinate point `(r+1,0)` gives
`y_r=e_(2r+1)a` for every `r>=1`; varying the point with `r` is essential.
A fixed point instead yields eventual vanishing. Consequently constant
pullback kills this nonzero kernel class, while surjective pullback preserves
the nonzero-row witnesses. This is compatible with actual naturality and
disproves any implicit faithfulness claim. The one-factor equality control
and possible multi-term collisions are retained.

The12 supplied unit tests and912 independent finite formula checks passed.
The all-r nonzero statement rests on the written argument, not the sample
count. The formula is A-linear after extension to all coefficient tuples;
the API's nonzero-input subset is not itself an A-submodule.

## Exact source challenge

`general_solid.tex:15–36` places the source in static finite-type-over-Z
coefficients and warns that the ordinary-to-solid embedding need not preserve
infinite products. Solid products are internal to the solid category.
`lem-solid-synth-cmp-obj` (39–55) uses finite-length projective complexes
and contravariant duality to produce compact solid objects.

`lem-tensor-vs-prods` (116–126) requires a compact **solid module** C and one
uniform upper **cohomological** bound on the entire family. Its proof
(127–162) uses derived AB6, exact products/filtered colimits and cohomological
naive truncations.

None of these hypotheses is supplied by an ordinary section quotient over
`F_ell[[x]]`, compactness of the parameter T, pointwise outer stabilization,
or inner-coordinate projection `P_b`. In particular, spatial support
truncation is not cohomological truncation, and a compact parameter is not a
compact solid object. The selected source theorem is therefore an informative
guard challenge, not a completed tensor/limit adapter.

A worthwhile successor is an actual category-correct functor carrying the
ordinary section receiver, quotient and support filtration into a named
solid/analytic coefficient category, with product, compactness and bound
certificates. Until then the source remains source-scoped and all broad
benchmark gates remain open.
